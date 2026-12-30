# Apple TV 多语言直播

在 JamRun 选择 **M3U URL**，将下面的固定地址添加一次。已导入的用户刷新原列表即可。

```text
https://raw.githubusercontent.com/fr8kjpmzf2-glitch/iptv/main/AppleTV.m3u
```

[查看播放列表](AppleTV.m3u) · [XMLTV 节目单](https://raw.githubusercontent.com/fr8kjpmzf2-glitch/iptv/main/guide.xml) · [查看每日更新状态](https://github.com/fr8kjpmzf2-glitch/iptv/actions/workflows/guide.yml)

## 节目单

M3U 首行已设置 `url-tvg`。JamRun 可以直接读取。其他播放器若需要单独指定 XMLTV，复制下方地址。

```text
https://raw.githubusercontent.com/fr8kjpmzf2-glitch/iptv/main/guide.xml
```

GitHub Actions 计划于每天 09:21 UTC 从 [EPGShare](https://epgshare01.online/epgshare01/) 和 [epg.pw](https://epg.pw/xmltv.html) 提取节目标题、开始和结束时间，转换为 UTC。显示时间以播放器的时区为准。各地的节目版本可能有差异。部分频道尚无匹配的节目单。此任务只更新节目单，不检测或替换直播地址。

## 在 iPhone 配置 Shadowrocket

1. 打开「配置」，备份当前配置，使用本地副本进行调整。保留原有规则和默认策略。
2. 轻点配置文件旁的 ⓘ → 代理分组 → ＋。每个需要分流的地区建一个 select 组。点策略旁的 … 选择已导入的对应地区节点，保存。没有节点的地区先跳过。
3. 返回 ⓘ → 规则 → ＋。选择 RULE-SET，策略选上一步的同名组，内容粘贴对应链接。把这些规则放在会提前匹配的宽泛规则和 FINAL 之前。下面每条地址独立添加。

**IPTV-GR（希腊）**

```text
https://raw.githubusercontent.com/fr8kjpmzf2-glitch/iptv/main/rules/GR.list
```

**IPTV-ES（西班牙，仅 RTVE）**

```text
https://raw.githubusercontent.com/fr8kjpmzf2-glitch/iptv/main/rules/ES.list
```

**IPTV-TW（台湾）**

```text
https://raw.githubusercontent.com/fr8kjpmzf2-glitch/iptv/main/rules/TW.list
```

**IPTV-TH（泰国）**

```text
https://raw.githubusercontent.com/fr8kjpmzf2-glitch/iptv/main/rules/TH.list
```

4. 启用新配置，将全局路由设为「配置」。第一次为每组选定节点后，切台时域名会自动匹配。英语和拉美频道沿用原规则。同域名的其他流量也会受到影响。
5. 两台设备使用同一 iCloud 账户且允许同步时，在手机 Shadowrocket 的「数据 → iCloud」检查同步选项。同步可能包含节点和订阅信息。Apple TV 上刷新或重新打开 Shadowrocket，核实配置、分组和节点是否到位，再选用配置模式。
6. 先打开一个频道，在电视端网络记录中查看命中的域名和节点。节目如使用其他 CDN 域名还需补规则。出现异常切回原配置即可。

只在有观看权限的地区使用。请勿将私人订阅、节点凭证和二维码提交到公开仓库。

[JamRun 节目单说明](https://jamrun.app/guides/add-epg-xmltv) · [Shadowrocket 使用手册](https://lowertop.github.io/Shadowrocket/) · [部分频道和台标索引](https://iptv-org.github.io/)
