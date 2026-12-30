# Apple TV 多语言直播

## JamRun

选 **M3U URL** 添加以下地址。已订阅的设备刷新原列表即可。

```text
https://raw.githubusercontent.com/fr8kjpmzf2-glitch/iptv/main/AppleTV.m3u
```

英语组为美国频道。ABC News Live 和 CNN Headlines 是各自独立的新闻流，播出内容和美国 ABC 综合台、CNN 有线主台会有不同。第三方直播源会随时间、地区和节目授权而变化。

**[CC]** 表示抽样时检测到字幕内容。直播各时段的字幕可用性和播放器解码能力会影响显示。Apple TV 可启用 **Settings → Accessibility → Subtitles and Captioning → Closed Captions + SDH**。播放时在字幕菜单选择 English、CC1 或 Español。节目单不提供字幕。

M3U 首行包含 [XMLTV 节目单](https://raw.githubusercontent.com/fr8kjpmzf2-glitch/iptv/main/guide.xml)。每天 09:21 UTC 计划更新，按频道 ID 匹配。数据来源为 [EPGShare](https://epgshare01.online/epgshare01/)、[epg.pw](https://epg.pw/xmltv.html)、[FreeEPG](https://free-epg.de/) 和 [MJH](https://i.mjh.nz/)。[查看最近运行记录](https://github.com/fr8kjpmzf2-glitch/iptv/actions/workflows/guide.yml)。未匹配的频道可正常尝试播放，节目时间可能与区域版本有差异。

## Shadowrocket · Optional module

在 iPhone 上保留已选配置文件，**Home → Global Routing → Config**。在 **Config → Modules → +** 中粘贴下方模块链接并下载，启用 **IPTV Regional Routes**。不要把模块作为新的主配置导入。已有自定义 IPTV 规则时先检查重复策略。

```text
https://raw.githubusercontent.com/fr8kjpmzf2-glitch/iptv/main/IPTV.sgmodule
```

模块只含精确域名规则，依赖两端现有节点的 **Remarks** 与 [模块](IPTV.sgmodule) 完全一致。它优先处理所列域名，也可能影响其他应用对相同主机的请求。网站、跳转服务、未列出的分片域名及拉美频道继续走原配置。未修改 DNS、证书、默认策略或订阅。停用此模块即可撤销它的分流。

两端使用同一 Apple Account 时，在 **Data → iCloud** 查看自动同步选项。开启前留意，其他配置和节点数据也可能同步。到 Apple TV 检查模块、服务器和路由模式，再播放并检查连接记录。若模块未同步，可在支持 Modules 的版本手动添加同一链接。勿公开服务器 JSON、订阅网址、UUID 或二维码。

[JamRun EPG 帮助](https://jamrun.app/guides/add-epg-xmltv) · [Shadowrocket 手册](https://lowertop.github.io/Shadowrocket/) · [频道及台标索引](https://iptv-org.github.io/)
