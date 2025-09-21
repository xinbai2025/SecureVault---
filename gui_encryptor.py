#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
银行级文件加密工具 - 图形用户界面
提供直观易用的加密解密操作界面
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading
import os
import sys
from file_encryptor import BankGradeFileEncryptor


class EncryptorGUI:
    """加密工具图形界面"""
    
    def __init__(self, root):
        self.root = root
        self.encryptor = BankGradeFileEncryptor()
        self.setup_ui()
        
    def setup_ui(self):
        """设置用户界面"""
        self.root.title("银行级文件加密工具 v1.0")
        self.root.geometry("800x700")
        self.root.resizable(True, True)
        
        # 设置主题样式
        style = ttk.Style()
        style.theme_use('clam')
        
        # 创建主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 配置网格权重
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        
        # 标题
        title_label = ttk.Label(main_frame, text="🔐 银行级文件加密工具", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # 操作选择
        operation_frame = ttk.LabelFrame(main_frame, text="操作选择", padding="10")
        operation_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        operation_frame.columnconfigure(1, weight=1)
        
        self.operation_var = tk.StringVar(value="encrypt")
        encrypt_radio = ttk.Radiobutton(operation_frame, text="🔒 加密文件", 
                                       variable=self.operation_var, value="encrypt",
                                       command=self.on_operation_change)
        encrypt_radio.grid(row=0, column=0, sticky=tk.W, padx=(0, 20))
        
        decrypt_radio = ttk.Radiobutton(operation_frame, text="🔓 解密文件", 
                                       variable=self.operation_var, value="decrypt",
                                       command=self.on_operation_change)
        decrypt_radio.grid(row=0, column=1, sticky=tk.W)
        
        # 文件选择
        file_frame = ttk.LabelFrame(main_frame, text="文件选择", padding="10")
        file_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        file_frame.columnconfigure(1, weight=1)
        
        ttk.Label(file_frame, text="选择文件:").grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        
        self.file_path_var = tk.StringVar()
        file_entry = ttk.Entry(file_frame, textvariable=self.file_path_var, width=50)
        file_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(10, 10), pady=(0, 5))
        
        browse_btn = ttk.Button(file_frame, text="浏览", command=self.browse_file)
        browse_btn.grid(row=0, column=2, pady=(0, 5))
        
        # 输出文件选择
        ttk.Label(file_frame, text="输出文件:").grid(row=1, column=0, sticky=tk.W, pady=(5, 0))
        
        self.output_path_var = tk.StringVar()
        output_entry = ttk.Entry(file_frame, textvariable=self.output_path_var, width=50)
        output_entry.grid(row=1, column=1, sticky=(tk.W, tk.E), padx=(10, 10), pady=(5, 0))
        
        output_browse_btn = ttk.Button(file_frame, text="浏览", command=self.browse_output)
        output_browse_btn.grid(row=1, column=2, pady=(5, 0))
        
        # 密码设置
        password_frame = ttk.LabelFrame(main_frame, text="密码设置", padding="10")
        password_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        password_frame.columnconfigure(1, weight=1)
        
        ttk.Label(password_frame, text="密码:").grid(row=0, column=0, sticky=tk.W, pady=(0, 5))
        
        self.password_var = tk.StringVar()
        self.password_entry = ttk.Entry(password_frame, textvariable=self.password_var, 
                                       show="*", width=30)
        self.password_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(10, 10), pady=(0, 5))
        self.password_entry.bind('<KeyRelease>', self.on_password_change)
        
        self.show_password_var = tk.BooleanVar()
        show_password_cb = ttk.Checkbutton(password_frame, text="显示密码", 
                                          variable=self.show_password_var,
                                          command=self.toggle_password_visibility)
        show_password_cb.grid(row=0, column=2, pady=(0, 5))
        
        # 密码强度指示器
        self.strength_frame = ttk.Frame(password_frame)
        self.strength_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(5, 0))
        self.strength_frame.columnconfigure(1, weight=1)
        
        ttk.Label(self.strength_frame, text="密码强度:").grid(row=0, column=0, sticky=tk.W)
        
        self.strength_var = tk.StringVar(value="未设置")
        self.strength_label = ttk.Label(self.strength_frame, textvariable=self.strength_var)
        self.strength_label.grid(row=0, column=1, sticky=tk.W, padx=(10, 0))
        
        # 密码生成按钮
        generate_btn = ttk.Button(password_frame, text="生成安全密码", 
                                 command=self.generate_password)
        generate_btn.grid(row=2, column=0, columnspan=3, pady=(10, 0))
        
        # 操作按钮
        button_frame = ttk.Frame(main_frame)
        button_frame.grid(row=4, column=0, columnspan=3, pady=(10, 0))
        
        self.process_btn = ttk.Button(button_frame, text="🔒 开始加密", 
                                     command=self.process_file, style='Accent.TButton')
        self.process_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        clear_btn = ttk.Button(button_frame, text="清空", command=self.clear_all)
        clear_btn.pack(side=tk.LEFT)
        
        # 进度条
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(main_frame, variable=self.progress_var, 
                                           mode='indeterminate')
        self.progress_bar.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E), 
                              pady=(20, 10))
        
        # 日志输出
        log_frame = ttk.LabelFrame(main_frame, text="操作日志", padding="10")
        log_frame.grid(row=6, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), 
                      pady=(0, 10))
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)
        main_frame.rowconfigure(6, weight=1)
        
        self.log_text = scrolledtext.ScrolledText(log_frame, height=10, width=70)
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # 状态栏
        self.status_var = tk.StringVar(value="就绪")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, 
                              relief=tk.SUNKEN, anchor=tk.W)
        status_bar.grid(row=7, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
        
        # 初始化界面状态
        self.on_operation_change()
        self.log_message("银行级文件加密工具已启动")
        self.log_message("支持AES-256加密算法，提供银行级安全保护")
        
    def on_operation_change(self):
        """操作类型改变时的处理"""
        if self.operation_var.get() == "encrypt":
            self.process_btn.config(text="🔒 开始加密")
            self.strength_frame.grid()
        else:
            self.process_btn.config(text="🔓 开始解密")
            self.strength_frame.grid_remove()
    
    def browse_file(self):
        """浏览选择文件"""
        if self.operation_var.get() == "encrypt":
            file_path = filedialog.askopenfilename(
                title="选择要加密的文件",
                filetypes=[("所有文件", "*.*")]
            )
        else:
            file_path = filedialog.askopenfilename(
                title="选择要解密的文件",
                filetypes=[("加密文件", "*.encrypted"), ("所有文件", "*.*")]
            )
        
        if file_path:
            self.file_path_var.set(file_path)
            # 自动设置输出文件名
            if self.operation_var.get() == "encrypt":
                self.output_path_var.set(file_path + ".encrypted")
            else:
                if file_path.endswith(".encrypted"):
                    base_name = file_path[:-10]  # 移除.encrypted后缀
                    self.output_path_var.set(f"{base_name}_decrypted{os.path.splitext(base_name)[1]}")
                else:
                    self.output_path_var.set(file_path + "_decrypted")
    
    def browse_output(self):
        """浏览选择输出文件"""
        if self.operation_var.get() == "encrypt":
            file_path = filedialog.asksaveasfilename(
                title="保存加密文件",
                defaultextension=".encrypted",
                filetypes=[("加密文件", "*.encrypted"), ("所有文件", "*.*")]
            )
        else:
            file_path = filedialog.asksaveasfilename(
                title="保存解密文件",
                filetypes=[("所有文件", "*.*")]
            )
        
        if file_path:
            self.output_path_var.set(file_path)
    
    def toggle_password_visibility(self):
        """切换密码显示/隐藏"""
        if self.show_password_var.get():
            self.password_entry.config(show="")
        else:
            self.password_entry.config(show="*")
    
    def on_password_change(self, event=None):
        """密码改变时更新强度指示器"""
        if self.operation_var.get() == "encrypt":
            password = self.password_var.get()
            if password:
                strength = self.encryptor.verify_password_strength(password)
                self.strength_var.set(f"{strength['strength']} ({strength['score']}/{strength['max_score']})")
                
                # 根据强度设置颜色
                color_map = {
                    'green': '#2E7D32',
                    'blue': '#1976D2', 
                    'orange': '#F57C00',
                    'red': '#D32F2F'
                }
                self.strength_label.config(foreground=color_map.get(strength['color'], 'black'))
            else:
                self.strength_var.set("未设置")
                self.strength_label.config(foreground='black')
    
    def generate_password(self):
        """生成安全密码"""
        password = self.encryptor.generate_secure_password(16)
        self.password_var.set(password)
        self.on_password_change()
        self.log_message("已生成16位安全密码")
        messagebox.showinfo("密码生成", f"已生成安全密码，请妥善保存！\n\n密码: {password}")
    
    def clear_all(self):
        """清空所有输入"""
        self.file_path_var.set("")
        self.output_path_var.set("")
        self.password_var.set("")
        self.strength_var.set("未设置")
        self.strength_label.config(foreground='black')
        self.log_message("已清空所有输入")
    
    def log_message(self, message):
        """添加日志消息"""
        import datetime
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        self.log_text.insert(tk.END, f"[{timestamp}] {message}\n")
        self.log_text.see(tk.END)
        self.root.update_idletasks()
    
    def update_status(self, status):
        """更新状态栏"""
        self.status_var.set(status)
        self.root.update_idletasks()
    
    def process_file(self):
        """处理文件加密/解密"""
        # 验证输入
        if not self.file_path_var.get():
            messagebox.showerror("错误", "请选择要处理的文件")
            return
        
        if not self.password_var.get():
            messagebox.showerror("错误", "请输入密码")
            return
        
        if not os.path.exists(self.file_path_var.get()):
            messagebox.showerror("错误", "选择的文件不存在")
            return
        
        # 对于加密操作，检查密码强度
        if self.operation_var.get() == "encrypt":
            strength = self.encryptor.verify_password_strength(self.password_var.get())
            if not strength['is_strong']:
                result = messagebox.askyesno(
                    "密码强度警告", 
                    f"密码强度较弱（{strength['strength']}），建议使用更强的密码。\n\n"
                    f"建议改进：\n" + "\n".join(f"• {tip}" for tip in strength['feedback']) + 
                    "\n\n是否继续使用当前密码？"
                )
                if not result:
                    return
        
        # 在新线程中执行操作
        self.process_btn.config(state='disabled')
        self.progress_bar.start()
        
        thread = threading.Thread(target=self._process_file_thread)
        thread.daemon = True
        thread.start()
    
    def _process_file_thread(self):
        """在后台线程中处理文件"""
        try:
            file_path = self.file_path_var.get()
            password = self.password_var.get()
            output_path = self.output_path_var.get() if self.output_path_var.get() else None
            
            if self.operation_var.get() == "encrypt":
                self.root.after(0, lambda: self.update_status("正在加密文件..."))
                self.root.after(0, lambda: self.log_message(f"开始加密文件: {os.path.basename(file_path)}"))
                
                result = self.encryptor.encrypt_file(file_path, password, output_path)
            else:
                self.root.after(0, lambda: self.update_status("正在解密文件..."))
                self.root.after(0, lambda: self.log_message(f"开始解密文件: {os.path.basename(file_path)}"))
                
                result = self.encryptor.decrypt_file(file_path, password, output_path)
            
            # 在主线程中更新UI
            self.root.after(0, lambda: self._process_complete(result))
            
        except Exception as e:
            error_msg = f"处理过程中发生错误: {str(e)}"
            self.root.after(0, lambda: self._process_error(error_msg))
    
    def _process_complete(self, result):
        """处理完成后的UI更新"""
        self.progress_bar.stop()
        self.process_btn.config(state='normal')
        
        if result['success']:
            self.log_message(result['message'])
            self.log_message(f"输出文件: {result['output_file']}")
            
            if 'original_size' in result and 'encrypted_size' in result:
                self.log_message(f"原始大小: {result['original_size']} 字节")
                self.log_message(f"加密后大小: {result['encrypted_size']} 字节")
            elif 'decrypted_size' in result:
                self.log_message(f"解密后大小: {result['decrypted_size']} 字节")
            
            self.update_status("操作完成")
            messagebox.showinfo("成功", result['message'] + f"\n\n输出文件: {result['output_file']}")
        else:
            self.log_message(f"错误: {result['message']}")
            self.update_status("操作失败")
            messagebox.showerror("错误", result['message'])
    
    def _process_error(self, error_msg):
        """处理错误的UI更新"""
        self.progress_bar.stop()
        self.process_btn.config(state='normal')
        self.log_message(error_msg)
        self.update_status("操作失败")
        messagebox.showerror("错误", error_msg)


def main():
    """主函数"""
    root = tk.Tk()
    
    # 设置应用图标（如果有的话）
    try:
        # 可以在这里设置应用图标
        # root.iconbitmap('icon.ico')
        pass
    except:
        pass
    
    app = EncryptorGUI(root)
    
    # 设置窗口关闭事件
    def on_closing():
        if messagebox.askokcancel("退出", "确定要退出银行级文件加密工具吗？"):
            root.destroy()
    
    root.protocol("WM_DELETE_WINDOW", on_closing)
    
    # 启动GUI
    root.mainloop()


if __name__ == '__main__':
    main()