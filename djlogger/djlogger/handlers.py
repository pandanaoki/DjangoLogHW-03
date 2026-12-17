import copy
import logging

from django.utils.log import AdminEmailHandler

class NoTracebackFormatter(logging.Formatter):
    def format(self, record):
        record = copy.copy(record)
        record.exc_info = None
        record.exc_text = None
        record.stack_info = None

        return super().format(record)

class CustomAdminEmailHandler(AdminEmailHandler):
    def emit(self, record):
        record = copy.copy(record)

        record.exc_info = None
        record.exc_text = None
        record.stack_info = None

        subject = f'{record.levelname}: {record.getMessage()}'
        subject = self.format_subject(subject)
        message = self.format(record)

        self.send_mail(
            subject,
            message,
            fail_silently=True,
        )