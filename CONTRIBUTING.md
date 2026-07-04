# Contributing to Autonomous Robot V1

Thank you for your interest in contributing! This document explains how you can help improve this project.

---

## What is Contributing?

Contributing means helping improve the project by:
- Reporting bugs you find
- Suggesting improvements
- Writing documentation
- Improving code quality
- Adding new features
- Fixing issues

---

## How to Report a Bug

Found an issue? Tell us!

```
1. Check if bug already reported: https://github.com/shivam-robotics/autonomous_robot/issues

2. If not, create new issue:
   - Title: Brief description of bug
   - Description: Steps to reproduce, expected vs actual behavior
   - Environment: OS, ROS2 version, Python version
   - Screenshots/logs if helpful

Example:
   Title: "WiFi connection drops after 30 minutes"
   Description: "When running autonomous_robot.launch.py, WiFi connection 
   to ESP32 drops after approximately 30 minutes. Sensor data stops arriving.
   Reconnecting manually fixes it."
```

---

## How to Suggest Improvements

Have an idea? Share it!

```
1. Go to: https://github.com/shivam-robotics/autonomous_robot/discussions

2. Start discussion with:
   - Clear title (e.g., "Add SLAM integration")
   - Why it would be useful
   - Possible approach
   - Any relevant links/references
```

---

## How to Submit Code Changes

### Step 1: Fork the Repository

```bash
# Click "Fork" button on GitHub
# This creates your own copy
```

### Step 2: Clone Your Fork

```bash
git clone https://github.com/YOUR_USERNAME/autonomous_robot.git
cd autonomous_robot
```

### Step 3: Create a Feature Branch

```bash
# Create new branch for your changes
git checkout -b feature/your-feature-name

# Examples:
git checkout -b feature/slam-integration
git checkout -b fix/wifi-stability
git checkout -b docs/add-hardware-photos
```

### Step 4: Make Your Changes

```
Follow code style:
├─ Python: PEP 8 (black formatter recommended)
├─ C++: Google C++ style guide
├─ Commits: Clear, descriptive messages
└─ Documentation: Update if you change functionality
```

### Step 5: Test Your Changes

```bash
# Build your changes
colcon build --packages-select robot

# Run tests if available
python3 -m pytest

# Test manually
ros2 launch robot complete.launch.py
```

### Step 6: Commit with Clear Message

```bash
# Good commit message format
git commit -m "feature: Add SLAM integration

- Implement gmapping node
- Add SLAM launch file
- Update documentation
- Tested with real hardware"

# Bad commit messages to avoid:
git commit -m "fix stuff"
git commit -m "updates"
git commit -m "asdf"
```

### Step 7: Push to Your Fork

```bash
git push origin feature/your-feature-name
```

### Step 8: Create Pull Request

```
1. Go to: https://github.com/shivam-robotics/autonomous_robot_
2. Click "Pull Requests" → "New Pull Request"
3. Select your branch
4. Write description of changes
5. Click "Create Pull Request"

PR Description should include:
├─ What problem does this solve?
├─ How does it solve it?
├─ Any breaking changes?
├─ How to test?
└─ Screenshots/logs if relevant
```

---

## Contribution Areas

### 🐛 Bug Fixes
- Improve stability
- Fix edge cases
- Improve error handling

### 📚 Documentation
- Add setup guides
- Document troubleshooting
- Add code examples
- Improve clarity

### ✨ Features
- SLAM integration
- Path planning
- Multi-robot coordination
- Gazebo simulation
- Unit tests

### 🎨 Code Quality
- Refactoring
- Performance optimization
- Code style improvements
- Type hints

---

## Code Style Guide

### Python

```python
# Good:
def calculate_distance(sensor_reading: float) -> float:
    """Convert sensor reading to distance in meters.
    
    Args:
        sensor_reading: Raw sensor value in cm
        
    Returns:
        Distance in meters
    """
    return sensor_reading / 100.0


# Bad:
def calc(x):
    return x / 100
```

### Commit Messages

```
# Good:
git commit -m "feature: Add obstacle avoidance threshold config

Users can now customize stop_distance and slow_distance 
in config/robot_params.yaml instead of hardcoding values."

# Bad:
git commit -m "fix bug"
git commit -m "updated code"
```

### File Organization

```
Keep related code together:
├─ Each ROS2 node in separate file
├─ Related functions in same module
├─ Configuration in separate YAML file
└─ Documentation in dedicated folder
```

---

## Testing Before PR

### Required Tests

```bash
# 1. Code compiles
colcon build --packages-select robot
# Expected: Build successful

# 2. No Python syntax errors
python3 -m py_compile robot/udp_receiver.py
python3 -m py_compile robot/processor.py
# Expected: No output = success

# 3. Launch file works
ros2 launch robot sim_robot.launch.py
# Expected: No errors in terminal

# 4. Node connections correct
rqt_graph
# Expected: All nodes connected properly
```

### Manual Testing

```bash
# Test your specific change works
# Example: If you modified processor.py:

# Terminal 1: Launch system
ros2 launch robot sim_robot.launch.py

# Terminal 2: Check processed data
ros2 topic echo /processed_data
# Should show filtered distance values

# Terminal 3: Check it updates
ros2 topic hz /processed_data
# Should show 10 Hz (10 messages per second)
```

---

## Review Process

When you submit a PR:

1. **Automated checks run**
   - Code style (linting)
   - Build verification
   - Basic tests

2. **Manual review**
   - Code quality
   - Functionality
   - Documentation
   - Testing completeness

3. **Feedback**
   - We might ask for changes
   - Be open to suggestions
   - This is collaborative!

4. **Approval & Merge**
   - Once approved, PR is merged
   - Your contribution is live! 🎉

---

## Communication Guidelines

### Be Respectful
- Assume good intent
- Be kind in comments
- Help others learn

### Be Clear
- Use specific language
- Provide context
- Include examples

### Be Collaborative
- Welcome feedback
- Ask questions
- Share knowledge

---

## Common Issues & Solutions

### "Build fails"
```bash
# Try:
colcon clean                    # Remove old builds
colcon build --packages-select robot --symlink-install
source install/setup.bash       # Re-source environment
```

### "My fork is out of date"
```bash
# Add upstream remote
git remote add upstream https://github.com/shivam-robotics/autonomous_robot_.git

# Fetch latest
git fetch upstream

# Rebase your branch
git rebase upstream/main

# Push updated branch
git push origin feature/your-feature-name --force-with-lease
```

### "I made a mistake in my PR"
```bash
# Just make another commit with the fix
git add .
git commit -m "Fix: Address review feedback"
git push origin feature/your-feature-name

# The PR updates automatically!
```

---

## What We Look For in PRs

✅ **Good PRs have:**
- Clear purpose and description
- Small, focused changes (not 100 files changed)
- Tested locally
- Good commit history
- Updated documentation if needed
- Respectful communication

❌ **Avoid:**
- Large changes without discussion first
- Poor code quality
- No testing
- Unclear commit messages
- Breaking existing functionality

---

## Recognition

Contributors are recognized:
- PR merged → name in CHANGELOG.md
- Major contributions → listed in README
- Consistent help → added as collaborator

---

## Questions?

- 💬 Ask in Discussions: https://github.com/shivam-robotics/autonomous_robot_/discussions
- 🐛 Report issue: https://github.com/shivam-robotics/autonomous_robot/issues
- 📧 Email: shivam.robotics637@gmail.com

---

## Areas We Need Help With

```
🔴 High Priority:
├─ Unit tests (completely missing)
├─ Error handling improvements
└─ Documentation with hardware photos

🟡 Medium Priority:
├─ SLAM integration
├─ Path planning
├─ Performance optimization
└─ Additional launch configurations

🟢 Nice to Have:
├─ Gazebo simulation improvements
├─ Multi-robot support
├─ Web dashboard
└─ Mobile app interface
```

---

## Development Setup

```bash
# Clone and setup
git clone https://github.com/shivam-robotics/autonomous_robot.git
cd autonomous_robot
cd ~/ros2_ws

# Build
colcon build --packages-select robot

# Source environment
source install/setup.bash

# Ready to develop!
```

---

## Commit Message Convention

```
[type] Subject line (50 chars max)

Detailed explanation (wrap at 72 chars)
Multiple paragraphs if needed.

[type] options:
  - feature: New functionality
  - fix: Bug fix
  - docs: Documentation
  - style: Code style (formatting, missing semicolons, etc)
  - refactor: Code refactoring
  - perf: Performance improvement
  - test: Adding or updating tests

Example:
  feature: Add configurable obstacle threshold
  
  Users can now set custom stop_distance and slow_distance
  parameters in robot_params.yaml. This allows easier
  tuning for different environments.
  
  - Add threshold configuration to YAML
  - Update decision_maker node
  - Add documentation
```

---

## License

By contributing, you agree your code will be under MIT License (same as project).

---

## Thank You! 🙏

Every contribution makes this project better.
We appreciate your help!

**Happy coding!** 🚀