# zabr/Matrix-Game-4.0-W8A8-Ascend

## Resumen
Matrix-Game-4.0-W8A8-Ascend es una cuantización W8A8 (8 bits en pesos y 8 bits en activaciones) del world model interactivo Skywork/Matrix-Game-4.0, publicada por el usuario zabr y optimizada específicamente para NPU Huawei Ascend 910B/910C mediante CANN y torch_npu. El modelo generativo de vídeo imagen-a-vídeo (image-to-video) produce rollouts autorregresivos multi-chunk de escenas interactivas controlables, en inglés y chino, bajo licencia Apache 2.0.

Su relevancia radica en que demuestra que un world model de vídeo interactivo puede ejecutarse en una sola tarjeta Ascend 910C a 47,07 FPS extremo a extremo a resolución 864×480, frente a los 38,5 FPS reportados en la implementación oficial sobre A100 (+22,3 %), con un pico de HBM de 9,80 GiB (-22 % sobre BF16). El paquete incluye el runtime de exportación y las optimizaciones (NPUGraph, RoPE nativo en AscendC, decodificación VAE TAEHV, enrutamiento de atención en tres buckets), lo que lo convierte en una referencia práctica para despliegues de modelos generativos de vídeo sobre hardware no-NVIDIA.

La arquitectura base sigue el diseño DiT (Diffusion Transformer) de Matrix-Game-4.0 con un VAE TAEHV; el tamaño exacto del repo es de 6,0 GB en cuantización W8A8 (10,0 GiB en BF16). La ficha no dispone de datos sobre parámetros totales ni longitud de contexto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con VAE TAEHV; cuantizacion W8A8 para NPU Ascend |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (rollout autoregresivo por chunks; 35 chunks = 137 frames en la demo) |
| Tipos de cuantizacion | W8A8 dinámica (pesos y activaciones 8 bits); BF16 sin cuantizar como referencia |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible explícitamente (checkpoint NPU con formato FRACTAL_NZ, 150/150 capas; repo de 6,0 GB) |

## Arquitectura y entrenamiento
El modelo base Skywork/Matrix-Game-4.0 es un world model generativo de vídeo interactivo basado en Diffusion Transformer (DiT) con un VAE TAEHV para la decodificación latente-a-vídeo. Esta derivada W8A8 no entrena un modelo nuevo: aplica cuantización dinámica de pesos y activaciones (W8A8) sobre los pesos del modelo base y sustituye la pila de inferencia por kernels optimizados para Ascend (AscendC RoPE nativo, aclnnDynamicQuantV2, `_kv_master` 3D, `native_dq_split`, fa_v3 y npu_fused_infer_attention_score). El modelo base proviene, según los avisos de licencia, de Skywork AI y comparte ascendencia con alibaba-pai/Wan2.2-Fun-5B-Control y google/umt5-xxl (text encoder), aunque los detalles de entrenamiento (tokens, dataset, RLHF/DPO) no se especifican en la model card.

La innovación técnica principal es el pipeline de inferencia: enrutamiento de atención en tres buckets (`long [405, 8505]` → `npu_fused_infer_attention_score`, `cross [405, 512]` → `fa_v3_bsnd`, `short [405, 405]` → `fa_v3_bsnd`), decodificación VAE TAEHV con NPUGraph activado, overlap dual-stream y `multibuffer` Triton. La progresión reportada en una Ascend 910C (CANN 9.0.0, PyTorch 2.7.1, torch_npu 2.7.1.post4) pasa de 30,19 FPS (baseline) a 47,07 FPS (Run-3c, 84,98 ms/chunk), un +55,9 %.

## Capacidades
- Generación de vídeo a partir de imagen (image-to-video) en formato world model interactivo.
- Rollouts autorregresivos multi-chunk: 35 chunks = 137 frames en la demo `fps-castle`.
- Control interactivo de escenas (pipeline_tag: image-to-video, tags: interactive-video, world-model).
- Multilingüe limitado a inglés y chino (en, zh).
- Inferencia optimizada para NPU Huawei Ascend 910B/910C con CANN y torch_npu.
- Cuantización W8A8 con paridad medida frente a BF16: 37,32 dB PSNR / 0,9740 SSIM / 0,9960 cosine latente en teacher-forced single-chunk.
- No se documenta soporte de tool calling, agentes ni capacidades de audio/razonamiento.

## Casos de uso
- Motor de mundos interactivos para videojuegos y entornos simulados: el modelo genera frames condicionados por imagen y acciones de forma autorregresiva, y con 47 FPS en una sola Ascend 910C permite cerrar el bucle de interacción casi en tiempo real (por debajo de 85 ms por chunk de 405 tokens).
- Prototipado de entornos de entrenamiento para agentes de refuerzo: sirve como simulador visual barato de generar datos de interacción (imagen inicial → trayectorias de vídeo), con la ventaja de ejecutarse en infraestructura NPU ya desplegada en centros de datos chinos.
- Evaluación de despliegues sobre hardware no-NVIDIA: el repo incluye runtime, script de descarga con `SHA256SUMS.txt` y el PR de exportación (SkyworkAI/Matrix-Game#102), útil para equipos que necesitan migrar pipelines de vídeo generativo desde A100/H100 a Ascend 910C.
- Sustitución directa de la versión BF16 en producción: los pesos W8A8 con paridad de 37,32 dB PSNR y 0,9740 SSIM permiten reducir el pico de HBM de 12,56 GiB a 9,80 GiB, lo que habilita despliegues en tarjetas con menos memoria.
- Benchmarking interno de kernels personalizados: el repo documenta métricas por capa (RoPE nativo 2,91 ms/chunk, `fia_bsh` 425,71 µs, `fa_v3_bsnd` 57,17 µs / 65,23 µs), aprovechable como referencia para optimizar otros modelos DiT sobre Ascend.
- Generación de vídeo en entornos con restricciones de exportación de hardware: al requerir solo una NPU Ascend 910C (61,27 GiB HBM utilizables, 20 AIC / 40 AIV) y no depender de GPUs NVIDIA, encaja en organizaciones con acceso limitado a CUDA.

## Benchmarks y rendimiento
Datos reportados en la model card sobre 1× Ascend 910C, resolución 864×480, CANN 9.0.0, demo `fps-castle`:

| Metrica | W8A8 DI(Flagship) | BF16 (sin cuantizar) | W8A8 serial | A100 (oficial) |
|---|---:|---:|---:|---:|
| FPS extremo a extremo | 47,07 | 41,68 | 38,94 | 38,50 |
| Delta vs A100 | +22,3 % | +8,3 % | +1,1 % | — |
| Chunk (ms) | 84,98 | no disponible | no disponible | no disponible |
| Pico HBM | 9,80 GiB | 12,56 GiB | 9,80 GiB | — |
| Checkpoint | 5,6 GiB | 10,0 GiB | 5,6 GiB | — |
| Teacher-forced PSNR | 37,32 dB | referencia | no disponible | — |
| Teacher-forced SSIM | 0,9740 | referencia | no disponible | — |
| Latent cosine | 0,9960 | referencia | no disponible | — |

Progresión por olas (W8A8 Async): Run-1 30,19 FPS → Run-2 38,54 FPS (+27,7 %) → Run-3b 45,29 FPS (+50,0 %) → Run-3c 47,07 FPS (+55,9 %). Techo de un DiT puro: 50,29 FPS. Rollout autoregresivo libre de 35 chunks: 16,48 dB PSNR / 0,5581 SSIM (divergencia por trayectoria de difusión multi-chunk, no por cuantización). Fidelidad teacher-forced en chunks 22-34: 38,01 dB PSNR.

## Requisitos de hardware
- Hardware objetivo: 1× Huawei Ascend 910C (20 AIC / 40 AIV, 61,27 GiB HBM utilizables) o 910B; la colección del autor referencia ambas tarjetas como "drop-in W8A8".
- VRAM/HBM estimada: 9,80 GiB de pico en W8A8; 12,56 GiB en BF16 (checkpoint 5,6 GiB / 10,0 GiB respectivamente).
- No se indica compatibilidad con GPUs consumer (RTX 4090) ni NVIDIA; la cuantización está modelada para NPU con formato FRACTAL_NZ (150/150 capas) y kernels AscendC, por lo que no se describe ejecución con llama.cpp, vLLM, TGI u Ollama.
- Software requerido: CANN 9.0.0, PyTorch 2.7.1, torch_npu 2.7.1.post4, triton-ascend 3.2.1, Python 3.11.4.
- Rendimiento esperado: 47,07 FPS end-to-end en W8A8 async; 84,98 ms por chunk; latencia de atención dominante: `npu_fused_infer_attention_score` 425,71 µs (long) frente a 57,17 µs y 65,23 µs en las ramas cross y short; RoPE nativo 2,91 ms/chunk (11,0× frente a Run-1).
- Despliegue documentado: descarga con `huggingface-cli download` y verificación con `SHA256SUMS.txt`; runtime y exportación en SkyworkAI/Matrix-Game PR #102.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Matrix-Game-4.0-W8A8-Ascend (este) | no disponible | no disponible | 47,07 FPS en 1× 910C (864×480) | Apache-2.0 | HF + ModelScope |
| Skywork/Matrix-Game-4.0 (base BF16) | no disponible | no disponible | 41,68 FPS en 1× 910C; 38,5 FPS en A100 | Apache-2.0 | HF |
| alibaba-pai/Wan2.2-Fun-5B-Control | no disponible en la ficha (referencia de linaje) | no disponible | no disponible | Apache-2.0 | HF |
| google/umt5-xxl (text encoder del linaje) | no disponible en la ficha | no disponible | no disponible | no disponible | HF |

Nota: los tres modelos citados aparecen únicamente como referencias de licencia y linaje en la model card; no hay datos comparativos de parámetros, contexto o benchmarks específicos de ellos en la información proporcionada.

## Limitaciones y advertencias
- Cuantización W8A8 introduce una pérdida medible frente a BF16: 37,32 dB PSNR / 0,9740 SSIM en teacher-forced (38,01 dB en chunks 22-34); para aplicaciones sensibles a la fidelidad visual, la versión BF16 (41,68 FPS) es la referencia sin pérdida.
- La divergencia del rollout autoregresivo libre es alta (16,48 dB PSNR / 0,5581 SSIM en 35 chunks) por la trayectoria difusiva multi-chunk, no por la cuantización; cualquier evaluación de calidad en producción debe medirse con este protocolo.
- La ruta de 47,07 FPS depende de una configuración concreta: CANN 9.0.0, torch_npu 2.7.1.post4, triton-ascend 3.2.1, resolución 864×480 y el enrutamiento de atención de tres buckets; otros entornos pueden degradar FPS a los valores de Run-1/2.
- El modelo está especializado en NPU Ascend (FRACTAL_NZ, kernels AscendC) y no documenta portabilidad a CUDA ni a GPUs consumer; no se puede asumir ejecución directa con llama.cpp, vLLM u Ollama.
- Idiomas limitados a en y zh; no se documenta multilingüismo adicional.
- Riesgo de sesgo y alucinación no evaluado en la model card; en un world model generativo el fallo se manifiesta como deriva visual o incoherencia física en rollouts largos.
- Licencia Apache-2.0 (compatible con uso comercial), pero el paquete exige conservar LICENSE, NOTICE (Copyright 2026 Skywork AI y aviso de modificación W8A8), THIRD_PARTY_NOTICES.md y SHA256SUMS.txt; se excluyen ficheros de audio CC BY 3.0 ajenos al modelo.
- El checkpoint es una derivada no oficial publicada por un tercero (zabr) a partir de Skywork/Matrix-Game-4.0; conviene verificarlo con el PR upstream (SkyworkAI/Matrix-Game#102) antes de usarlo en producción.

## Enlaces
- Hugging Face: https://huggingface.co/zabr/Matrix-Game-4.0-W8A8-Ascend
- Modelo base: https://huggingface.co/Skywork/Matrix-Game-4.0
- ModelScope: https://modelscope.cn/models/zabr1314/Matrix-Game-4.0-W8A8-Ascend
- PR upstream de runtime y exportación: https://github.com/SkyworkAI/Matrix-Game/pull/102
- Colección Ascend W8A8: https://huggingface.co/collections/zabr/single-card-ascend-910b-910c-drop-in-w8a8-6b37770ad617dd42fee292dd
- GitHub del autor: https://github.com/zabr1314
- X (Twitter) del autor: https://x.com/Gprofessor516
- Perfil ModelScope del autor: https://modelscope.cn/profile/zabr1314
