import streamlit as st
import pandas as pd
from datetime import datetime

def main():
    st.set_page_config(page_title="Simple Task Manager", page_icon="📝")
    
    st.title("📝 Simple Task Manager")

    # Initialize session state for tasks if it doesn't exist
    if 'tasks' not in st.session_state:
        st.session_state.tasks = []

    # --- Add Task Section ---
    with st.form(key='add_task_form', clear_on_submit=True):
        col1, col2 = st.columns([4, 1])
        with col1:
            new_task = st.text_input("New Task", placeholder="What needs to be done?", label_visibility="collapsed")
        with col2:
            submit_button = st.form_submit_button("Add Task")

        if submit_button and new_task:
            task = {
                "id": datetime.now().strftime("%Y%m%d%H%M%S"),
                "title": new_task,
                "completed": False,
                "created_at": datetime.now().strftime("%Y-%m-%d %H:%M")
            }
            st.session_state.tasks.append(task)
            st.success(f"Added: {new_task}")

    # --- Task List Section ---
    st.divider()
    st.subheader("Your Tasks")

    if not st.session_state.tasks:
        st.info("No tasks yet. Add one above!")
    else:
        # Filter options
        filter_status = st.radio("Filter:", ["All", "Active", "Completed"], horizontal=True)

        tasks_to_show = st.session_state.tasks
        if filter_status == "Active":
            tasks_to_show = [t for t in st.session_state.tasks if not t["completed"]]
        elif filter_status == "Completed":
            tasks_to_show = [t for t in st.session_state.tasks if t["completed"]]

        for i, task in enumerate(tasks_to_show):
            col1, col2, col3 = st.columns([0.5, 3, 0.5])
            
            # Checkbox for completion
            is_checked = col1.checkbox("", value=task["completed"], key=f"check_{task['id']}")
            
            # Update state if changed
            if is_checked != task["completed"]:
                # Find the original task in session state and update it
                for t in st.session_state.tasks:
                    if t['id'] == task['id']:
                        t['completed'] = is_checked
                st.rerun()

            # Task Title (strikethrough if completed)
            with col2:
                if task["completed"]:
                    st.markdown(f"~~{task['title']}~~")
                else:
                    st.write(task["title"])
                st.caption(f"Created: {task['created_at']}")

            # Delete Button
            if col3.button("🗑️", key=f"del_{task['id']}"):
                st.session_state.tasks = [t for t in st.session_state.tasks if t['id'] != task['id']]
                st.rerun()

    # --- Stats ---
    if st.session_state.tasks:
        st.divider()
        total = len(st.session_state.tasks)
        completed = len([t for t in st.session_state.tasks if t["completed"]])
        progress = completed / total
        st.progress(progress)
        st.caption(f"Progress: {completed}/{total} tasks completed")

if __name__ == "__main__":
    main()
