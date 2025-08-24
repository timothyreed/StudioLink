# StudioLink 🎭

**Seamlessly bridge LM Studio and OpenWebUI with zero configuration**

StudioLink is an intelligent OpenWebUI Function that automatically discovers and connects to your local LM Studio installation, making your downloaded models instantly available through OpenWebUI's superior chat interface.

![StudioLink Logo](./logo.svg)

## ✨ Features

- 🔍 **Auto-Discovery**: Automatically detects running LM Studio instances
- 🚀 **One-Click Setup**: Zero manual configuration required  
- 🎭 **Model Integration**: Your LM Studio models appear natively in OpenWebUI
- ⚡ **Real-time Sync**: New models automatically appear when loaded in LM Studio
- 🔄 **Health Monitoring**: Built-in connection health checks
- 🌊 **Streaming Support**: Real-time response streaming
- 🛡️ **Error Handling**: Graceful error handling and user feedback
- ⚙️ **Configurable**: Advanced settings via OpenWebUI valves

## 🚀 Quick Start

### Prerequisites

- [OpenWebUI](https://github.com/open-webui/open-webui) installed and running
- [LM Studio](https://lmstudio.ai/) installed with at least one model downloaded

### Installation

1. **Copy the Function**
   - Copy the contents of [`studiolink.py`](./studiolink.py)

2. **Install in OpenWebUI**
   - Open OpenWebUI in your browser
   - Go to **Settings** → **Admin Settings** → **Functions**
   - Click **"+"** to add a new function
   - Paste the StudioLink code
   - Click **"Save"**

3. **Enable StudioLink**
   - Toggle the function **ON**
   - StudioLink models will appear in your model selector with 🎭 icons

4. **Start Chatting!**
   - Select any "🎭 [Model Name] (LM Studio)" from the dropdown
   - Start chatting with your LM Studio models through OpenWebUI

## 📖 How It Works

StudioLink acts as a **Pipe Function** in OpenWebUI, which means it appears as a model provider. When you select a StudioLink model:

1. **Auto-Discovery**: StudioLink checks if LM Studio is running on `localhost:1234`
2. **Model Sync**: Retrieves the list of loaded models from LM Studio's API
3. **Request Routing**: Routes your chat messages to the selected LM Studio model
4. **Response Streaming**: Streams the model's response back through OpenWebUI

```mermaid
graph LR
    A[OpenWebUI] -->|Chat Message| B[StudioLink]
    B -->|API Request| C[LM Studio]
    C -->|Model Response| B
    B -->|Formatted Response| A
```

## ⚙️ Configuration

StudioLink includes several configuration options accessible through OpenWebUI's valve system:

| Setting | Default | Description |
|---------|---------|-------------|
| `lm_studio_host` | `localhost` | LM Studio host address |
| `lm_studio_port` | `1234` | LM Studio API port |
| `auto_discovery` | `true` | Enable automatic LM Studio discovery |
| `health_check` | `true` | Perform health checks before requests |
| `timeout` | `30` | Request timeout in seconds |
| `streaming` | `true` | Enable response streaming |

### Changing Configuration

1. Go to **Workspace** → **Functions**
2. Click the **⚙️** icon next to StudioLink
3. Modify the valve values
4. Click **Save**

## 🔧 Advanced Usage

### Custom LM Studio Setup

If your LM Studio is running on a different host or port:

```python
# In the valve configuration
lm_studio_host = "192.168.1.100"  # Remote machine
lm_studio_port = 8080             # Custom port
```

### Docker Users

If OpenWebUI is in Docker and LM Studio is on the host:

```python
# Use host.docker.internal for Docker Desktop
lm_studio_host = "host.docker.internal"
lm_studio_port = 1234
```

### Multiple LM Studio Instances

For multiple LM Studio instances, create separate StudioLink functions with different configurations.

## 🐛 Troubleshooting

### Models Not Appearing

1. **Check LM Studio Status**:
   - Ensure LM Studio is running
   - Verify models are loaded (not just downloaded)
   - Test LM Studio API: `curl http://localhost:1234/v1/models`

2. **Check StudioLink Configuration**:
   - Verify host/port settings match LM Studio
   - Enable health checks to see detailed error messages

3. **OpenWebUI Issues**:
   - Refresh the page
   - Check browser console for errors
   - Restart OpenWebUI if necessary

### Connection Errors

```
🚫 StudioLink Error: LM Studio is not_running
```

**Solution**: Start LM Studio and ensure local server is enabled.

```
🚫 StudioLink Connection Error: Connection refused
```

**Solution**: Check firewall settings and ensure LM Studio's local server is accessible.

### Performance Issues

- Disable health checks if experiencing delays
- Reduce timeout for faster error detection
- Use non-streaming mode for simpler setups

## 🔒 Security Notes

- StudioLink only connects to `localhost` by default
- No external network requests are made
- All communication stays within your local machine
- Models and conversations remain private

## 🤝 Contributing

We welcome contributions! Here's how you can help:

1. **Report Issues**: Found a bug? [Open an issue](https://github.com/timothyreed/studiolink/issues)
2. **Feature Requests**: Have an idea? Let us know!
3. **Code Contributions**: Fork, improve, and submit a PR
4. **Documentation**: Help improve these docs

### Development Setup

```bash
# Clone the repository
git clone https://github.com/timothyreed/studiolink.git
cd studiolink

# Make your changes to studiolink.py
# Test with your OpenWebUI instance
```

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [OpenWebUI](https://github.com/open-webui/open-webui) team for the excellent platform
- [LM Studio](https://lmstudio.ai/) for making local AI accessible
- The open-source AI community for inspiration

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/timothyreed/studiolink/issues)
- **Discussions**: [GitHub Discussions](https://github.com/timothyreed/studiolink/discussions)
- **OpenWebUI Community**: [Discord](https://discord.gg/5rJgQTnV4s)

---

**Made with ❤️ by the OpenWebUI community**

*StudioLink - Where LM Studio meets OpenWebUI*
