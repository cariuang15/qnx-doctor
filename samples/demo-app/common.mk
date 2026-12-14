ifndef QCONFIG
QCONFIG=qconfig.mk
endif
include $(QCONFIG)
NAME=hello_qnx
SRCS=main.c
include $(MKFILES_ROOT)/qtargets.mk
