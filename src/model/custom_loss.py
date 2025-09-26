# src/model/custom_loss.py
import torch
import torch.nn as nn
from super_gradients.common.registry import register_loss
from super_gradients.training.losses import PPYoloELoss


@register_loss()
class MyCustomLoss(nn.Module):
    def __init__(self, num_classes: int, lambda_center: float = 0.0, **kwargs):
        super().__init__()
        self.base = PPYoloELoss(num_classes=num_classes, **kwargs)
        self.lambda_center = float(lambda_center)

    def _center_reg(self, outputs):
        x = outputs[0] if isinstance(outputs, (list, tuple)) else outputs
        return (x[..., :4] ** 2).mean()

    def forward(self, outputs, targets):
        base_out = self.base(outputs, targets)

        # Optional extra term
        reg = self._center_reg(outputs) if self.lambda_center > 0 else None
        add_on = (self.lambda_center * reg) if reg is not None else 0.0

        # CASE 1: base returns (loss_tensor, logging_items)
        if isinstance(base_out, tuple):
            base_loss, logging_items = base_out
            total = base_loss + add_on
            return total, logging_items  # keep same structure

        # CASE 2: base returns dict
        if isinstance(base_out, dict):
            base_out["loss"] = base_out["loss"] + add_on
            return base_out

        # CASE 3: base returns a tensor
        return base_out + add_on
