This app/module extends Frappe/ERPNext functionality to manage Asset Maintenance Requests, link them to Assets, and create related Tasks for execution.

### Overview

The workflow allows users to:
Raise a Maintenance Request against an Asset.
Review and Approve the Request (through Workflow).
Create a Task in the Project module to assign work to a Maintenance Team.
Track Resolution Time from the request date until task completion.

### Doctypes & Flow
1. Asset
Represents a physical item (machine, vehicle, equipment, etc.) that requires maintenance.
Standard ERPNext Asset Doctype is used.

2. Asset Maintenance Request (Custom Doctype)
Created when an Asset requires servicing/repair.

3. Task (Project Module)
Created automatically from an Asset Maintenance Request by clicking "Create Maintenance Task".


### Features Implemented

Create Maintenance Task Button
Visible only after request is saved.
Visible to role: Maintenance Team Supervisor.
On click, creates a new Task under Project Module with links to the selected Asset and Request.

Workflow Integration
Status changes trigger workflow transitions.
Example: Completing a Task updates the linked Maintenance Request to In Review.
Resolution Time Calculation
On Task completion, system calculates:

## Installation
1.bench get-app https://github.com/gourikokatanur/Asset-Maintenance.git
2.bench --site sitenam install-app asset_mgmt