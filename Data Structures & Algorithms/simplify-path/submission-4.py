class Solution:
    def simplifyPath(self, path: str) -> str:
        # Stack
        # T: O(n)
        # S: O(n)
        # ['', 'neetcode', 'practice', '', '...', '', '', '..', 'courses']
        path_list = path.split('/')
        stack = []

        for s in path_list:
            if not s or s == '.':
                continue

            if s == '..':
                if stack:
                    stack.pop()
            else:
                stack.append(s)
        return '/' + '/'.join(stack)
        