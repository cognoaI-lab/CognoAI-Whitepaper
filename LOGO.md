![Cogno AI Logo](logo.png)

# Cogno AI 视觉标识

**8×8 网格、16 个色块、上下严格对称；纯代码可复现，不需要图片素材或第三方库。**

![grid](https://img.shields.io/badge/grid-8%20%C3%97%208-B91C1C?style=for-the-badge) ![blocks](https://img.shields.io/badge/blocks-16-B45309?style=for-the-badge) ![python](https://img.shields.io/badge/reproduce-python%20stdlib-78350F?style=for-the-badge) ![size](https://img.shields.io/badge/base-320%20%C3%97%20320-7C2D12?style=for-the-badge)

> [!IMPORTANT]
> **想直接用**：拿 [`logo.png`](logo.png) 就行；**想自己画一遍**：运行 `python3 gen_logo.py`，零依赖生成同一张 320×320 PNG。

## 画法

| 项 | 取值 | 说明 |
|---|---|---|
| **色板** | `R = #FF0000` · `G = #00FF00` · `B = #0000FF` | 底色 `#000000`，透明底同样成立 |
| **色块配比** | **红 2 · 绿 6 · 蓝 8**，共 16 个 | 以 y4 与 y5 之间为轴严格镜像 |
| **基准尺寸** | **320 × 320** | 每格 40 px，色块 39 px，格间留 1 px 缝 |
| **放大方式** | 只按整数倍最近邻（2x / 4x / 8x） | 否则边缘会发虚 |
| **权威源** | `[bitmap]` | 任何语言照着画都与原图一致 |

## 文件与校验

| 文件 | 用途 | 入口 |
|---|---|---|
| [`COGNO_logo_spec.txt`](COGNO_logo_spec.txt) | 便携规格：点阵、渲染参数、推导记录、校验值 | [查看](COGNO_logo_spec.txt) |
| [`gen_logo.py`](gen_logo.py) | 纯 Python 标准库复现脚本 | [查看](gen_logo.py) |

```text
320×320 不透明 RGBA 的 SHA-256：
2b84e636a326982a4ea2adaf9ffac812e19e70cbfcdb2b80436f27ef7329646c
包围盒 x 2..6、y 2..7  ·  色块 16 个  ·  上下严格镜像
```

> [!NOTE]
> 哈希**只用来验，不用来画**。若不一致，以 `[bitmap]` 为准重查渲染参数，别拿哈希反推点阵。

---

**Cogno AI Lab** · [理念倡议](README.md) · [呼吸之芯](https://github.com/cognoaI-lab/breathing-core) · [III STUDIO](https://iii-studio.app.workbuddy.host/?sharecode=RSGKU6U52T)
