# Lanterns-of-Fortune
please check the description on modrinth: [modrinth link](https://modrinth.com/resourcepack/lanterns-of-fortune)
# 如何构建
## 你需要准备

- `source.zip`
- `build_pack.py`
- **Python 3.8 或更新版本**
- 不需要 Minecraft、Java、Pillow、numpy，也不需要联网

> 构建脚本只会读取已经解压出来的 `source/` 文件夹，它**不会自动解压 `source.zip`**。

## 1. 放好两个文件

新建一个空文件夹（例如 `Lanterns-of-Fortune-build`），把 `build_pack.py` 和 `source.zip` 放进去。

## 2. 解压 source.zip

把 `source.zip` 解压到**同一个文件夹**。解压完成后，目录结构应该像这样：

```text
Lanterns-of-Fortune-build/
├─ build_pack.py
├─ source.zip              ← 保留或删除都可以
└─ source/
   ├─ pack/
   │  ├─ pack.png
   │  └─ assets/
   └─ gui/
      ├─ 1.19.2/
      │  └─ assets/
      └─ 1.20.1/
         └─ assets/
```

几个要点：

- `source` 文件夹必须和 `build_pack.py` **同级**。
- 不要在 `source` 里面再套一层 `source`。如果解压后看到 `source/source/pack`，把里面那一层 `source` 移出来。
- `source/pack` 里**没有** `pack.mcmeta` 是正常的，这个文件由构建脚本自动生成。

> Windows 自带解压：右键 `source.zip` →“全部解压缩”，把目标文件夹选成当前文件夹即可。  
> 7-Zip / WinRAR 用户直接选“解压到当前文件夹”。

## 3. 运行构建

在这个文件夹里打开终端，执行：

```bash
python build_pack.py
```

如果 Windows 上 `python` 命令找不到或弹出了应用商店，可以改用：

```bash
py build_pack.py
```

macOS / Linux 通常使用：

```bash
python3 build_pack.py
```

> 路径可以包含空格。在终端里切换目录时记得加引号，例如：
> `cd "C:\Users\你的名字\Downloads\Lanterns-of-Fortune-build"`。

构建成功后会看到类似输出（以当前源码和 Python 环境为例）：

```text
Lanterns of Fortune-1.19.2.zip: 155,864 bytes, 93 entries
Lanterns of Fortune-1.20.1.zip: 171,803 bytes, 102 entries
```

不同 Python / zlib 版本的压缩字节数可能略有差异；**文件名、条目的完整性，以及能否加载**不受影响。

## 4. 找到构建结果

脚本会在 `build_pack.py` 所在的文件夹下创建 `dist`，里面是两个已经可以直接安装的 ZIP：

```text
dist/
├─ Lanterns of Fortune-1.19.2.zip
└─ Lanterns of Fortune-1.20.1.zip
```

| 文件 | 用途 | `pack_format` |
| --- | --- | --- |
| `Lanterns of Fortune-1.19.2.zip` | Minecraft Java 1.19.2 | 9 |
| `Lanterns of Fortune-1.20.1.zip` | Minecraft Java 1.20.1 | 15 |

两个 ZIP 使用同一套主题美术，但 GUI 覆盖层按版本分别打包，文件数量略有不同（1.19.2 为 93 项，1.20.1 为 102 项）。请按对应版本使用。**不需要解压最终 ZIP**；把它们直接放进 `.minecraft/resourcepacks`，在游戏内“选项 → 资源包”中启用即可。

> 重复运行构建时，`dist/` 里的同名 ZIP 会被覆盖。

## 一键式命令

只想复制命令的话，在已经放好两个文件的文件夹里执行：

**Windows PowerShell**

```powershell
Expand-Archive -Path .\source.zip -DestinationPath .
py .\build_pack.py
```

**macOS / Linux**

```bash
unzip source.zip
python3 build_pack.py
```

如果你的系统没有 `unzip`，先用图形界面解压即可。

## 构建脚本做了什么

`build_pack.py` 的逻辑很短，便于自己检查或修改：

1. 读取 `source/pack`（两个版本共用的贴图、图标、语言文件）。
2. 读取 `source/gui/1.19.2` 或 `source/gui/1.20.1`（版本专用的 GUI 覆盖层）。
3. 按当前目标版本生成 `pack.mcmeta`，其中写入对应的 `pack_format` 和包描述。
4. 把所有文件写进 ZIP 根目录，保证压缩包一打开就能看到 `pack.mcmeta` 和 `pack.png`。
5. 依次生成 1.19.2 和 1.20.1 两个 ZIP。

同名文件以 GUI 覆盖层为准，其余文件来自 `source/pack`。构建使用固定时间戳，**在相同的 Python/zlib 环境下重复构建可得到相同结果**。

## 想改东西时

- 两个版本都要改：修改 `source/pack` 里的文件。
- 只改 1.19.2：修改 `source/gui/1.19.2`。
- 只改 1.20.1：修改 `source/gui/1.20.1`。
- 修改后回到项目根目录再运行一次 `python build_pack.py` 即可。
- 包名和游戏内描述在 `build_pack.py` 顶部的 `PACK_NAME`、`DESCRIPTION` 中调整。
- **不要**手动往 `source/pack` 放 `pack.mcmeta`；脚本会检测并拒绝这种状态，因为每个版本的 `pack_format` 是由脚本写入的。

## 常见问题

**`python` 不是内部或外部命令 / 打开了 Microsoft Store**

安装 Python 3.8+；安装时勾选 “Add python.exe to PATH”，或使用 Windows 的 `py` 启动器。

**双击 `build_pack.py` 没反应，或者窗口一闪而过**

请按第 3 步在终端中运行，不要直接双击脚本；双击可能只是用编辑器打开文件，或执行完后立即关闭窗口。

**`Missing source directory: ...\source\pack`**

`source` 没有和 `build_pack.py` 放在一起，或者解压出了 `source/source/pack`。按第 2 步整理目录结构。

**`source/pack/pack.mcmeta should not exist; it is generated per version`**

`source/pack` 里混入了 `pack.mcmeta`。删掉它，再运行构建。每个版本需要不同的 `pack_format`，所以这个文件必须由脚本生成。

**`PermissionError` / `WinError 32` / 文件被占用**

有程序正在占用 `dist` 里的旧 ZIP，或正在占用要写入的文件。关闭资源包界面、文件管理器预览、解压软件等，再重新运行。

**构建完成后找不到 ZIP**

构建结果总是在 `build_pack.py` 所在的目录下的 `dist/` 中。哪怕你是在别的目录用完整路径运行脚本，也去脚本所在文件夹里找结果。

**Python 版本太旧**

脚本使用 Python 3.8+ 的特性。运行 `python --version` 检查版本，必要时安装新版本。
