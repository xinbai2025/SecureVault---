#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
银行级文件加密工具
使用AES-256加密算法提供最高级别的安全保护
"""

import os
import hashlib
import secrets
import base64
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.backends import default_backend
import json
import time


class BankGradeFileEncryptor:
    """银行级文件加密器"""
    
    def __init__(self):
        self.backend = default_backend()
        self.key_iterations = 100000  # PBKDF2迭代次数，符合银行级标准
        self.salt_length = 32  # 盐值长度
        self.iv_length = 16    # 初始化向量长度
        
    def generate_key(self, password: str, salt: bytes) -> bytes:
        """
        使用PBKDF2生成密钥
        Args:
            password: 用户密码
            salt: 盐值
        Returns:
            生成的256位密钥
        """
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,  # 256位密钥
            salt=salt,
            iterations=self.key_iterations,
            backend=self.backend
        )
        return kdf.derive(password.encode('utf-8'))
    
    def encrypt_file(self, file_path: str, password: str, output_path: str = None) -> dict:
        """
        加密文件
        Args:
            file_path: 要加密的文件路径
            password: 加密密码
            output_path: 输出文件路径（可选）
        Returns:
            包含加密信息的字典
        """
        try:
            # 检查文件是否存在
            if not os.path.exists(file_path):
                raise FileNotFoundError(f"文件不存在: {file_path}")
            
            # 生成随机盐值和IV
            salt = secrets.token_bytes(self.salt_length)
            iv = secrets.token_bytes(self.iv_length)
            
            # 生成密钥
            key = self.generate_key(password, salt)
            
            # 读取原文件
            with open(file_path, 'rb') as f:
                plaintext = f.read()
            
            # 创建加密器
            cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=self.backend)
            encryptor = cipher.encryptor()
            
            # 添加PKCS7填充
            padder = padding.PKCS7(128).padder()
            padded_data = padder.update(plaintext)
            padded_data += padder.finalize()
            
            # 加密数据
            ciphertext = encryptor.update(padded_data) + encryptor.finalize()
            
            # 创建加密文件头信息
            file_info = {
                'version': '1.0',
                'algorithm': 'AES-256-CBC',
                'kdf': 'PBKDF2-SHA256',
                'iterations': self.key_iterations,
                'original_filename': os.path.basename(file_path),
                'original_size': len(plaintext),
                'timestamp': int(time.time()),
                'salt': base64.b64encode(salt).decode('utf-8'),
                'iv': base64.b64encode(iv).decode('utf-8')
            }
            
            # 确定输出文件路径
            if output_path is None:
                output_path = file_path + '.encrypted'
            
            # 写入加密文件
            with open(output_path, 'wb') as f:
                # 写入文件头（JSON格式）
                header = json.dumps(file_info).encode('utf-8')
                header_length = len(header)
                f.write(header_length.to_bytes(4, byteorder='big'))
                f.write(header)
                # 写入加密数据
                f.write(ciphertext)
            
            return {
                'success': True,
                'message': '文件加密成功',
                'output_file': output_path,
                'original_size': len(plaintext),
                'encrypted_size': os.path.getsize(output_path)
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f'加密失败: {str(e)}'
            }
    
    def decrypt_file(self, encrypted_file_path: str, password: str, output_path: str = None) -> dict:
        """
        解密文件
        Args:
            encrypted_file_path: 加密文件路径
            password: 解密密码
            output_path: 输出文件路径（可选）
        Returns:
            包含解密信息的字典
        """
        try:
            # 检查加密文件是否存在
            if not os.path.exists(encrypted_file_path):
                raise FileNotFoundError(f"加密文件不存在: {encrypted_file_path}")
            
            # 检查文件大小
            file_size = os.path.getsize(encrypted_file_path)
            if file_size < 8:  # 至少需要4字节头长度 + 4字节最小头数据
                raise ValueError("文件格式错误：文件太小")
            
            # 读取加密文件
            with open(encrypted_file_path, 'rb') as f:
                # 读取文件头长度
                header_length_bytes = f.read(4)
                if len(header_length_bytes) != 4:
                    raise ValueError("文件格式错误：无法读取文件头长度")
                
                header_length = int.from_bytes(header_length_bytes, byteorder='big')
                
                # 验证头长度合理性
                if header_length <= 0 or header_length > file_size - 4:
                    raise ValueError(f"文件格式错误：文件头长度异常 ({header_length})")
                
                # 读取文件头
                header_data = f.read(header_length)
                if len(header_data) != header_length:
                    raise ValueError("文件格式错误：无法读取完整文件头")
                
                try:
                    file_info = json.loads(header_data.decode('utf-8'))
                except json.JSONDecodeError as e:
                    raise ValueError(f"文件格式错误：文件头JSON解析失败 - {str(e)}")
                
                # 读取加密数据
                ciphertext = f.read()
                if len(ciphertext) == 0:
                    raise ValueError("文件格式错误：没有加密数据")
            
            # 验证文件格式
            if file_info.get('algorithm') != 'AES-256-CBC':
                raise ValueError(f"不支持的加密算法: {file_info.get('algorithm')}")
            
            # 验证必要字段
            required_fields = ['salt', 'iv', 'original_filename']
            for field in required_fields:
                if field not in file_info:
                    raise ValueError(f"文件格式错误：缺少必要字段 '{field}'")
            
            try:
                # 提取加密参数
                salt = base64.b64decode(file_info['salt'])
                iv = base64.b64decode(file_info['iv'])
            except Exception as e:
                raise ValueError(f"文件格式错误：无法解码加密参数 - {str(e)}")
            
            # 验证参数长度
            if len(salt) != self.salt_length:
                raise ValueError(f"文件格式错误：盐值长度错误 (期望{self.salt_length}，实际{len(salt)})")
            if len(iv) != self.iv_length:
                raise ValueError(f"文件格式错误：IV长度错误 (期望{self.iv_length}，实际{len(iv)})")
            
            iterations = file_info.get('iterations', self.key_iterations)
            
            # 生成密钥
            key = self.generate_key(password, salt)
            
            # 创建解密器
            cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=self.backend)
            decryptor = cipher.decryptor()
            
            try:
                # 解密数据
                padded_plaintext = decryptor.update(ciphertext) + decryptor.finalize()
            except Exception as e:
                raise ValueError(f"解密失败：可能是密码错误或文件损坏 - {str(e)}")
            
            try:
                # 移除填充
                unpadder = padding.PKCS7(128).unpadder()
                plaintext = unpadder.update(padded_plaintext)
                plaintext += unpadder.finalize()
            except ValueError as e:
                if "Invalid padding bytes" in str(e):
                    raise ValueError("解密失败：密码错误或文件已损坏。请检查：\n1. 密码是否正确\n2. 文件是否完整\n3. 文件是否被修改过")
                else:
                    raise ValueError(f"填充移除失败: {str(e)}")
            
            # 确定输出文件路径
            if output_path is None:
                original_name = file_info.get('original_filename', 'decrypted_file')
                output_path = os.path.join(os.path.dirname(encrypted_file_path), 
                                         f"decrypted_{original_name}")
            
            # 写入解密文件
            with open(output_path, 'wb') as f:
                f.write(plaintext)
            
            return {
                'success': True,
                'message': '文件解密成功',
                'output_file': output_path,
                'original_filename': file_info.get('original_filename'),
                'decrypted_size': len(plaintext)
            }
            
        except Exception as e:
            error_msg = str(e)
            # 为常见错误提供更友好的提示
            if "Invalid padding bytes" in error_msg:
                error_msg = "解密失败：密码错误或文件已损坏"
            elif "FileNotFoundError" in str(type(e)):
                error_msg = f"文件不存在: {encrypted_file_path}"
            elif "PermissionError" in str(type(e)):
                error_msg = "权限错误：无法访问文件"
            
            return {
                'success': False,
                'message': f'解密失败: {error_msg}'
            }
    
    def verify_password_strength(self, password: str) -> dict:
        """
        验证密码强度
        Args:
            password: 要验证的密码
        Returns:
            包含验证结果的字典
        """
        score = 0
        feedback = []
        
        # 长度检查
        if len(password) >= 12:
            score += 2
        elif len(password) >= 8:
            score += 1
        else:
            feedback.append("密码长度至少需要8位字符")
        
        # 字符类型检查
        has_lower = any(c.islower() for c in password)
        has_upper = any(c.isupper() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_special = any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in password)
        
        if has_lower:
            score += 1
        else:
            feedback.append("建议包含小写字母")
            
        if has_upper:
            score += 1
        else:
            feedback.append("建议包含大写字母")
            
        if has_digit:
            score += 1
        else:
            feedback.append("建议包含数字")
            
        if has_special:
            score += 2
        else:
            feedback.append("建议包含特殊字符")
        
        # 评估强度等级
        if score >= 7:
            strength = "非常强"
            color = "green"
        elif score >= 5:
            strength = "强"
            color = "blue"
        elif score >= 3:
            strength = "中等"
            color = "orange"
        else:
            strength = "弱"
            color = "red"
        
        return {
            'score': score,
            'max_score': 8,
            'strength': strength,
            'color': color,
            'feedback': feedback,
            'is_strong': score >= 5
        }
    
    def generate_secure_password(self, length: int = 16) -> str:
        """
        生成安全密码
        Args:
            length: 密码长度
        Returns:
            生成的安全密码
        """
        import string
        
        # 确保包含各种字符类型
        chars = string.ascii_letters + string.digits + "!@#$%^&*()_+-="
        
        # 生成密码
        password = ''.join(secrets.choice(chars) for _ in range(length))
        
        # 确保至少包含一个大写字母、小写字母、数字和特殊字符
        if not any(c.islower() for c in password):
            password = password[:-1] + secrets.choice(string.ascii_lowercase)
        if not any(c.isupper() for c in password):
            password = password[:-1] + secrets.choice(string.ascii_uppercase)
        if not any(c.isdigit() for c in password):
            password = password[:-1] + secrets.choice(string.digits)
        if not any(c in "!@#$%^&*()_+-=" for c in password):
            password = password[:-1] + secrets.choice("!@#$%^&*()_+-=")
        
        return password


def main():
    """命令行接口"""
    import argparse
    
    parser = argparse.ArgumentParser(description='银行级文件加密工具')
    parser.add_argument('action', choices=['encrypt', 'decrypt'], help='操作类型')
    parser.add_argument('file', help='文件路径')
    parser.add_argument('-p', '--password', help='密码')
    parser.add_argument('-o', '--output', help='输出文件路径')
    
    args = parser.parse_args()
    
    encryptor = BankGradeFileEncryptor()
    
    # 如果没有提供密码，提示用户输入
    if not args.password:
        import getpass
        args.password = getpass.getpass("请输入密码: ")
    
    # 验证密码强度
    if args.action == 'encrypt':
        strength = encryptor.verify_password_strength(args.password)
        print(f"密码强度: {strength['strength']}")
        if not strength['is_strong']:
            print("警告: 密码强度较弱，建议使用更强的密码")
            for tip in strength['feedback']:
                print(f"  - {tip}")
    
    # 执行操作
    if args.action == 'encrypt':
        result = encryptor.encrypt_file(args.file, args.password, args.output)
    else:
        result = encryptor.decrypt_file(args.file, args.password, args.output)
    
    # 显示结果
    print(result['message'])
    if result['success']:
        print(f"输出文件: {result['output_file']}")


if __name__ == '__main__':
    main()