from __future__ import annotations

from typing import Any, Dict, List, Tuple

from ..auth.atlas_client_node import AtlasClientHandle

_DURATIONS = [-1, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45]


MODEL_ID_SEEDANCE_26_FLASH_R2V = "bytedance/seedance-2.6-flash/reference-to-video"
MODEL_ID_SEEDANCE_26_R2V = "bytedance/seedance-2.6/reference-to-video"
MODEL_ID_SEEDANCE_25_FLASH_R2V = "bytedance/seedance-2.5-flash/reference-to-video"
MODEL_ID_SEEDANCE_25_R2V = "bytedance/seedance-2.5/reference-to-video"
MODEL_ID_SEEDANCE_US_25_R2V = "bytedance/seedance-2.5-us/reference-to-video"

MODEL_ID_HAPPYWAN_R2V = "alibaba/happywan/reference-to-video"
MODEL_ID_HAPPYWAN_EDIT = "alibaba/happywan/video-edit"
MODEL_ID_HAPPYWAN_PRIME_EDIT = "alibaba/happywan-prime/video-edit"

MODEL_ID_MAGI2_R2V = "sand-ai/magi-2/reference-to-video"

_MODELS = [
MODEL_ID_SEEDANCE_26_FLASH_R2V,
MODEL_ID_SEEDANCE_26_R2V,
MODEL_ID_SEEDANCE_25_FLASH_R2V, 
MODEL_ID_SEEDANCE_25_R2V, 
MODEL_ID_SEEDANCE_US_25_R2V, 
MODEL_ID_HAPPYWAN_R2V, 
MODEL_ID_HAPPYWAN_EDIT, 
MODEL_ID_HAPPYWAN_PRIME_EDIT,
MODEL_ID_MAGI2_R2V]

_MODEL_PREFIXES = {
MODEL_ID_SEEDANCE_26_FLASH_R2V: "Seedance26flash_R2V",
MODEL_ID_SEEDANCE_26_R2V: "Seedance26_R2V",
MODEL_ID_SEEDANCE_25_FLASH_R2V: "Seedance25flash_R2V", 
MODEL_ID_SEEDANCE_25_R2V: "Seedance25_R2V",
MODEL_ID_SEEDANCE_US_25_R2V: "Seedance_US_25_R2V",
MODEL_ID_HAPPYWAN_R2V: "HappyWan_R2V",
MODEL_ID_HAPPYWAN_EDIT: "HappyWan_EDIT",
MODEL_ID_HAPPYWAN_PRIME_EDIT: "HappyWanPrime_EDIT",
MODEL_ID_MAGI2_R2V:"Magi2_R2V",
}

class AtlasSeedance25FlashReferenceToVideo:
    CATEGORY = "AtlasCloud/Video"
    FUNCTION = "run"
    RETURN_TYPES = ("STRING", "STRING", "DICT", "STRING")
    RETURN_NAMES = ("video_url", "prediction_id", "payload", "custom_prefix")

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "atlas_client": ("ATLAS_CLIENT",),
                "model": (
                    _MODELS,
                    {
                        "default": MODEL_ID_SEEDANCE_25_FLASH_R2V,
                        "tooltip": "Select AtlasCloud model ID",
                    },
                ),
                "reference_images": (
                    "STRING",
                    {"multiline": True, "default": "", "tooltip": "0+ image URLs/base64/asset://, one per line (up to 30)"},
                ),
                "reference_videos": (
                    "STRING",
                    {"multiline": True, "default": "", "tooltip": "0+ video URLs/asset://, one per line (up to 10)"},
                ),
            },
            "optional": {
                "prompt": (
                    "STRING",
                    {
                        "multiline": True,
                        "default": "The character in image 1 dances gracefully to the music",
                        "tooltip": "Prompt (optional). Cite inputs with @Image1 / @Video1 / @Audio1. Video-editing prompts require duration -1",
                    },
                ),
                "reference_audios": (
                    "STRING",
                    {"multiline": True, "default": "", "tooltip": "Reference audio URLs, one per line"},
                ),
                "duration": (
                    "INT",
                    _DURATIONS,
                    {"default": 5, "tooltip": "Duration (seconds), or -1 for auto (required for video-editing mode)"},
                ),
                "resolution": (["480p", "720p", "1080p", "4k"], {"default": "480p", "tooltip": "Resolution"}),
                "ratio": (
                    ["16:9", "4:3", "1:1", "3:4", "9:16", "21:9", "adaptive"],
                    {"default": "adaptive", "tooltip": "Aspect ratio (adaptive = auto)"},
                ),
                "omni_reference_task_type": (
                    ["auto", "reference", "edit", "extend"],
                    {"default": "auto", "tooltip": "'reference' generates a new video from reference images/videos/audio and puts no extra constraints on ratio or duration. 'edit' edits an existing video and requires exactly one reference_videos entry of 4-30s, ratio 'adaptive', and duration -1. 'extend' extends an existing video and requires exactly one reference_videos entry and ratio 'adaptive'."}
                    ),
                "generate_audio": ("BOOLEAN", {"default": True, "tooltip": "Generate audio"}),
                "watermark": ("BOOLEAN", {"default": False, "tooltip": "Add watermark"}),
                "return_last_frame": ("BOOLEAN", {"default": False, "tooltip": "Return last frame (if supported)"}),
                "output_format": (["mp4", "mov"], {"default": "mp4", "tooltip": "Output container format"}),
                "custom_prefix": (
                    "STRING",
                    {
                        "multiline": False,
                        "default": "",
                        "tooltip": "Optional label/prefix passed directly to the custom_prefix output",
                    },
                ),
                "poll_interval_sec": (
                    "FLOAT",
                    {"default": 2.0, "min": 0.5, "max": 10.0, "tooltip": "Polling interval (seconds)"},
                ),
                "timeout_sec": (
                    "INT",
                    {"default": 900, "min": 30, "max": 43200, "tooltip": "Timeout (seconds)"},
                ),
            },
        }

    def run(
        self,
        atlas_client: AtlasClientHandle,
        model: str,
        reference_images: str,
        reference_videos: str,
        prompt: str = "The character in image 1 dances gracefully to the music",
        reference_audios: str = "",
        duration: int = 5,
        resolution: str = "720p",
        ratio: str = "adaptive",
        omni_reference_task_type: str = "auto",
        generate_audio: bool = True,
        watermark: bool = False,
        return_last_frame: bool = False,
        output_format: str = "mp4",
        custom_prefix: str = "",
        poll_interval_sec: float = 2.0,
        timeout_sec: int = 900,
    ) -> Tuple[str, str, Dict[str, Any], str]:
        ref_imgs: List[str] = [v.strip() for v in (reference_images or "").splitlines() if v.strip()]
        ref_vids: List[str] = [v.strip() for v in (reference_videos or "").splitlines() if v.strip()]
        if not ref_imgs and not ref_vids:
            raise RuntimeError("Provide at least one reference image or reference video")


        if model == MODEL_ID_SEEDANCE_26_FLASH_R2V or model == MODEL_ID_SEEDANCE_26_R2V:
            if resolution == "480p":
                raise RuntimeError(f"[Seedance 2.6] minimum resolution should be 720p instead of {resolution}")


        client = atlas_client.client

        payload: Dict[str, Any] = {
            "model": (model or MODEL_ID_SEEDANCE_25_FLASH_R2V).strip(),
            "duration": int(duration),
            "resolution": resolution,
            "ratio": ratio,
            "omni_reference_task_type": omni_reference_task_type,
            "generate_audio": bool(generate_audio),
            "watermark": bool(watermark),
            "return_last_frame": bool(return_last_frame),
            "output_format": output_format,
        }

        p = (prompt or "").strip()
        if p:
            payload["prompt"] = p

        ref_auds: List[str] = [v.strip() for v in (reference_audios or "").splitlines() if v.strip()]
        if ref_auds:
            payload["reference_audios"] = ref_auds

        if ref_imgs:
            payload["reference_images"] = ref_imgs
        if ref_vids:
            payload["reference_videos"] = ref_vids


        payload["aspect_ratio"] = payload["ratio"]

        if model == MODEL_ID_HAPPYWAN_EDIT or model == MODEL_ID_HAPPYWAN_PRIME_EDIT or omni_reference_task_type == "edit":
            payload["video"] = ref_vids[0]
            payload["duration"] = -1



        prediction_id = client.generate_video(payload)
        result = client.poll_prediction(
            prediction_id,
            poll_interval_sec=float(poll_interval_sec),
            timeout_sec=float(timeout_sec),
        )

        outputs = (result.get("data") or {}).get("outputs") or []
        if not outputs:
            raise RuntimeError(f"No outputs returned for prediction {prediction_id}: {result}")

        first = outputs[0]
        if not isinstance(first, str):
            raise RuntimeError(
                f"Unexpected output type for prediction {prediction_id}: {type(first).__name__} {first!r}"
            )

        combined_prefix = f"{custom_prefix}{_MODEL_PREFIXES[model]}"

        return (first, prediction_id, payload, combined_prefix)
