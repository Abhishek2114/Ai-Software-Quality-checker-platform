# 🧪 Test Requirements & Sample Data - AI SQA Platform

## 📋 Sample Requirements for Testing

### Default Login Credentials
```
Username: Abhishek singh
Password: Abhi1421
```

---

## 🎯 Sample Software Requirements (Copy & Paste Ready)

### Set 1: Basic Login/Registration System

```
User shall be able to login with valid credentials
User must not be able to login with invalid credentials
System should lock account after 3 failed login attempts
User should be able to register a new account with valid email
System must validate email format during registration
User must provide strong password during registration
System should send confirmation email after registration
User should be able to reset password via email link
```

### Set 2: E-Commerce System

```
User shall be able to search for products by name
User must be able to filter products by category
System should display product details when clicked
User should be able to add products to shopping cart
User must be able to update cart quantity
System should calculate total price correctly
User shall be able to proceed to checkout
System must validate payment information before order placement
User should receive order confirmation after successful purchase
System should update inventory after order placement
```

### Set 3: User Profile Management

```
User should be able to view their profile information
User must be able to edit their profile details
System should validate profile data before saving
User should be able to upload profile picture
System must restrict image file size and format
User shall be able to change password from profile settings
System should require current password for password change
User must be able to delete their account
System should confirm before account deletion
```

### Set 4: Content Management System

```
Admin shall be able to create new content posts
Admin must be able to edit existing posts
Admin should be able to delete posts
System should allow rich text formatting in posts
User should be able to view published posts
System must display posts in chronological order
User should be able to comment on posts
System should validate comment content before posting
Admin must be able to moderate comments
System should notify admin of new comments
```

### Set 5: File Management System

```
User shall be able to upload files to the system
System must validate file type and size
User should be able to download uploaded files
User must be able to delete their own files
System should organize files in folders
User should be able to create new folders
System must prevent duplicate file names
User should be able to share files with other users
System should track file access history
User shall be able to search for files by name
```

### Set 6: Authentication & Security

```
System must encrypt passwords using secure hashing
User should be able to login with username or email
System must implement session timeout after inactivity
User should be able to logout from all devices
System must prevent SQL injection attacks
System should validate all user inputs
User must receive email notification on login from new device
System should log all security-related events
User should be able to enable two-factor authentication
System must use HTTPS for all secure communications
```

### Set 7: Notification System

```
User should receive email notifications for important events
System must allow users to customize notification preferences
User should be able to disable specific notification types
System should send real-time in-app notifications
User must be able to mark notifications as read
System should group related notifications
User should be able to delete old notifications
System must respect user's timezone for notification timing
User shall receive SMS notifications for critical alerts
System should provide notification history
```

### Set 8: Search & Filter Functionality

```
User shall be able to search across all system content
System must provide autocomplete suggestions while typing
User should be able to apply multiple filters simultaneously
System must display search results in relevant order
User should be able to sort results by different criteria
System should highlight matching terms in results
User must be able to save search queries for later
System should provide advanced search options
User should be able to filter results by date range
System must handle special characters in search queries
```

---

## 🔄 Test Execution Scenarios

### Scenario 1: Basic Workflow Test
1. Login with default credentials
2. Enter one requirement from Set 1
3. Generate test cases
4. Select one test case
5. Run the test
6. View test results in Test Runs
7. Check Dashboard for metrics
8. Generate PDF report

### Scenario 2: Multiple Requirements Test
1. Login
2. Enter 3-5 requirements from Set 2
3. Generate test cases
4. Select multiple test cases
5. Run all selected tests
6. View detailed results
7. Check pass/fail statistics

### Scenario 3: Full System Test
1. Login
2. Test all features:
   - Generate test cases (use Set 3)
   - Execute tests (select 5+ test cases)
   - View Test Runs page
   - Check Dashboard metrics
   - Generate Reports
3. Logout and login again
4. Verify data persistence

---

## 📊 Expected Test Results

### When You Enter Requirements:
- Each requirement line should generate 1 test case
- Test cases should have:
  - Unique TC ID (TC001, TC002, etc.)
  - Title based on requirement
  - Description matching requirement
  - Auto-generated steps
  - Expected result

### When You Run Tests:
- Tests should execute in 1-3 seconds each
- Some tests will pass (green badge)
- Some tests may fail (red badge) - this is intentional for demo
- Step-by-step results should be visible
- Execution time should be recorded

### Dashboard Metrics Should Show:
- Total test runs count
- Passed runs count
- Failed runs count
- Pass rate percentage
- Average execution time
- Total test cases created

---

## 🎯 Quick Test Checklist

### Functionality Tests
- [ ] Login with valid credentials works
- [ ] Login with invalid credentials shows error
- [ ] Can generate test cases from requirements
- [ ] Test cases appear in the list
- [ ] Can select multiple test cases
- [ ] Can run selected tests
- [ ] Test execution completes successfully
- [ ] Test results are visible in Test Runs page
- [ ] Can view detailed test run results
- [ ] Dashboard shows correct metrics
- [ ] Can generate PDF report
- [ ] Logout works and redirects to login
- [ ] Cannot access pages without login

### UI/UX Tests
- [ ] All pages load correctly
- [ ] Navigation menu works on all pages
- [ ] Forms submit correctly
- [ ] Flash messages appear on actions
- [ ] Buttons are clickable
- [ ] Tables display data correctly
- [ ] Responsive design works on different screen sizes

### Data Persistence Tests
- [ ] Test cases are saved after generation
- [ ] Test runs are saved after execution
- [ ] Data persists after page refresh
- [ ] Data persists after logout/login
- [ ] Metrics calculate correctly from saved data

---

## 📝 Test Data Variations

### Short Requirements (Single Line)
```
User must be able to login
```

### Medium Requirements (One Line)
```
User shall be able to reset password via email verification link
```

### Long Requirements (Multiple Lines)
```
User shall be able to login with valid credentials
User must not be able to login with invalid credentials
System should display appropriate error messages for invalid login attempts
```

### Complex Requirements
```
Admin user must be able to manage user accounts including creating, editing, and deleting users
System should enforce role-based access control where regular users cannot access admin functions
All user actions must be logged in an audit trail for security compliance
```

---

## 🔍 Testing Tips

### For Best Results:
1. **Start Simple**: Test with 1-2 requirements first
2. **Gradual Increase**: Add more requirements gradually
3. **Check Results**: Always verify test execution results
4. **Dashboard Check**: Monitor metrics after each batch
5. **Report Generation**: Test PDF generation after multiple runs

### Common Test Cases:
- Login/Logout flow
- Test case generation
- Test execution
- Result viewing
- Dashboard metrics
- Report generation
- Error handling

---

## 🚀 Ready-to-Use Test Requirement Sets

### Copy & Paste These Directly:

**Set A - Login System (8 requirements)**
```
User shall be able to login with valid credentials
User must not be able to login with invalid credentials
System should lock account after 3 failed attempts
User should be able to register a new account
System must validate email format during registration
User must provide strong password during registration
System should send confirmation email after registration
User should be able to reset password via email
```

**Set B - Product Management (10 requirements)**
```
User shall be able to search for products by name
User must be able to filter products by category
System should display product details when clicked
User should be able to add products to cart
User must be able to update cart quantity
System should calculate total price correctly
User shall be able to proceed to checkout
System must validate payment information
User should receive order confirmation
System should update inventory after order
```

**Set C - Profile Management (8 requirements)**
```
User should be able to view their profile
User must be able to edit profile details
System should validate profile data before saving
User should be able to upload profile picture
System must restrict image file size and format
User shall be able to change password
System should require current password for change
User must be able to delete their account
```

---

## ✅ Validation Checklist

After entering requirements and generating test cases, verify:
- [ ] Test case count matches requirement lines
- [ ] Each test case has a unique ID
- [ ] Steps are auto-generated and relevant
- [ ] Expected results are meaningful
- [ ] Test cases are saved and visible

After running tests, verify:
- [ ] Execution completes successfully
- [ ] Results appear in Test Runs page
- [ ] Status badges are correct (passed/failed)
- [ ] Step-by-step results are visible
- [ ] Execution time is recorded
- [ ] Dashboard metrics updated

---

**Happy Testing! 🎉**
