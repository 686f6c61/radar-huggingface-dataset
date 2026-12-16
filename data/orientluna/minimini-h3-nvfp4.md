# OrientLuna/MiniMini-H3-NVFP4

## Resumen

MiniMini-H3-NVFP4 es una cuantización en NVFP4 del modelo MiniMax-H3 de MiniMaxAI, orientada a generación de vídeo a partir de imagen (image-to-video) con audio sincronizado. El autor de la ficha en Hugging Face es OrientLuna, que publica dos checkpoints (`FL2VA` y `Ref2VA`) de 11,95 GiB cada uno, construidos con cuantización nativa NVFP4 y SVDQuant con rango r=32 sobre los 50 bloques del transformer de difusión, con un FFN de ancho completo de 14336.

La relevancia de esta versión radica en el objetivo de ejecutar generación de vídeo con audio en GPUs de consumo de la serie RTX 50 (arquitectura Blackwell, `sm_120`), reduciendo el requisito de VRAM hasta unos 12-14 GiB en la etapa de muestreo. El modelo base MiniMax-H3 es un modelo de difusión para vídeo y audio; esta ficha no dispone de datos sobre su arquitectura interna más allá de lo indicado en la model card del checkpoint cuantizado.

La ficha se apoya exclusivamente en la información publicada en la model card del repositorio; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (transformer de 50 bloques con FFN de ancho completo 14336); detalles internos del modelo base no disponibles |
| Parametros totales | No disponible (checkpoint cuantizado de 11,95 GiB por variante) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 nativo con SVDQuant r=32 (Blackwell `sm_120`) |
| Idiomas soportados | No disponible (la model card menciona diálogo corto en inglés y mandarín en pruebas) |
| Licencia | minimax-h3-community-license-agreement (`license: other`) |
| Formato de pesos | Safetensors (checkpoints `FL2VA` y `Ref2VA`, 11,95 GiB cada uno) |

## Arquitectura y entrenamiento

El checkpoint es una versión cuantizada del modelo base MiniMaxAI/MiniMax-H3, un modelo de difusión para generación conjunta de vídeo y audio con pipeline `image-to-video`. La cuantización emplea NVFP4 nativo de Blackwell combinado con SVDQuant con rango r=32, aplicado a los 50 bloques del transformer con FFN de ancho completo de 14336. La model card indica que la auditoría estricta de claves no reporta claves base ausentes ni inesperadas (`0` missing / `0` unexpected).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La model card documenta la verificación de la cuantización: ejecución nativa con `scaled_mm_nvfp4` sin fallbacks a `dequantize_nvfp4`, auditoría en dos etapas (`strict_audit` / `load_verified`) y expulsión de pesos de la RAM del host. También se menciona la variante de codificador de texto `Plato's Key` (Qwen3.5-2B/9B con LoRA de visión) como alternativa al codificador de 32B para presupuestos de 12 GB.

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video) con dos variantes: `FL2VA` y `Ref2VA`.
- Generación de audio sincronizado con el vídeo, incluyendo diálogo corto (la model card cita una frase en inglés como ejemplo de prueba).
- Generación multi-imagen y con vídeo de referencia (según la descripción de la model card).
- Muestreo en 20 pasos con guía `BasicGuider` y scheduler `simple` / `euler` en el flujo de ComfyUI proporcionado.
- Ejecución en GPUs Blackwell (`sm_120`) mediante NVFP4 nativo; en GPUs anteriores (`sm_86`/`sm_89`) la model card recomienda otras builds W4A8/W3A8.
- Integración con ComfyUI mediante el nodo `OrbitX2VLoadH3UNET` y con CLI mediante `orbit-x2v >= 0.5.7`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas distintos de los mencionados en las pruebas.

## Casos de uso

- Generación de clips publicitarios cortos a partir de una imagen de producto: el modelo produce vídeo con audio sincronizado en 20 pasos, lo que permite iterar rápidamente sobre variantes de plano en una GPU de 16 GB.
- Creación de contenido para redes sociales con diálogo breve: la model card valida un clip de 832×480×56 fotogramas con una frase corta en inglés, un formato adecuado para piezas verticales u horizontales de pocos segundos.
- Prototipado de escenas con imagen de referencia (`Ref2VA`): útil para mantener consistencia visual entre planos cuando se dispone de una imagen o vídeo de referencia.
- Animación de keyframes en flujos de preproducción: la variante `FL2VA` parte de una imagen clave y genera el movimiento, encajando en pipelines de storyboard donde se necesita previsualizar una secuencia.
- Evaluación de modelos de vídeo en entornos de investigación con GPU de consumo: la cuantización NVFP4 permite ejecutar el modelo en RTX 5060 Ti 16 GB, facilitando pruebas reproducibles sin clúster.
- Integración en ComfyUI para artistas técnicos: el workflow `workflow_comfyui_16g.json` y el nodo `OrbitX2VLoadH3UNET` permiten montar un pipeline de generación de vídeo con audio dentro de una interfaz visual.
- Despliegue con presupuesto de VRAM reducido: combinando `FL2VA NVFP4` con el codificador `Plato's Key` (Qwen3.5-2B) se completó un clip E2E de 3 etapas bajo un límite externo de 12 GB de VRAM, según el informe `eval/h3_nvfp4_12g_e2e_report.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye, en cambio, verificaciones de ejecución y consumo de memoria:

| Checkpoint | Perfil de presupuesto | ComfyUI | `keep_gpu_blocks` | Prueba NVFP4 nativa | Memoria PyTorch tras descarga |
|---|---|---|---|---|---|
| `FL2VA NVFP4` | `native16` | v0.49.0 | 43 / 50 | `verified`, `scaled_mm_nvfp4` nativo (0 fallbacks) | 0,0392 GiB |
| `FL2VA NVFP4` | `pressure12` (~12,0 GiB) | v0.49.0 | 28 / 50 | `verified`, `scaled_mm_nvfp4` nativo (0 fallbacks) | 0,0392 GiB |
| `FL2VA NVFP4` | `pressure10` (~10,0 GiB) | v0.49.0 y master | 18 / 50 | `verified`, nativo en 2 ciclos de recarga | 0,0392 GiB |
| `Ref2VA NVFP4` | `native16` / `pressure10` | v0.49.0 | 43 / 18 | `verified`, nativo en 2 ciclos de recarga | 0,0392 GiB |

En el render E2E de 3 etapas con `FL2VA NVFP4` y `Plato's Key` bajo un ocupador externo de CUDA de 3,227 GiB (11,964 GiB libres), el clip `Strong Buy Melon Shot 1` (832×480×56f, 20 pasos, seed 7201) completó las tres etapas. La model card no publica métricas de calidad perceptual ni comparativas numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: 12,0-13,8 GiB en la etapa 2 con `keep=44/50` bloques en RTX 5060 Ti 16 GB; el checkpoint pesa 11,95 GiB por variante.
- GPU recomendadas: RTX 5060 Ti 16 GB (`sm_120`) es el hardware verificado; DGX Spark (`sm_121`) está pendiente de verificación en dispositivo. En GPUs pre-Blackwell (`sm_86`/`sm_89`) la model card recomienda builds alternativas (`MiniMini-H3-FastOmni`, `TriPrism`, `FL2VA v1.1`, `Ref2VA v1.1` W4A8/W3A8).
- Cabe en GPU de consumo: sí, en RTX 5060 Ti 16 GB; también se documenta un E2E completo bajo un límite simulado de 12 GB de VRAM con el codificador `Plato's Key` (requiere al menos 24 GB de RAM del host).
- Opciones de despliegue: CLI `OrientLuna/OrbitX2V` (`orbit-x2v >= 0.5.7`) y ComfyUI con `OrientLuna/ComfyUI-OrbitX2V` (`>= 0.5.7`, nodo `OrbitX2VLoadH3UNET`, `comfy-kitchen >= 0.2.42`, ComfyUI v0.47.0 / v0.49.0 / master `d01a947`).
- Modelos complementarios: codificador de texto `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` (16 GB+) o `Plato's Key` (`Qwen3.5-2B/9B` + LoRA `minimax_h3_32b_pk_lora_vision_*.safetensors`, 12 GB); VAE `minimax_h3_video_vae_fp16.safetensors` (o VAE Fast de 24 capas) y `minimax_h3_audio_vae_fp32.safetensors`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMini-H3-NVFP4 (esta ficha) | No disponible (checkpoint de 11,95 GiB) | No disponible | Verificaciones de memoria y E2E en RTX 5060 Ti 16 GB; sin benchmarks de calidad | minimax-h3-community-license-agreement | Hugging Face y ModelScope |
| MiniMax-H3 (base, MiniMaxAI) | No disponible | No disponible | No disponible en la información proporcionada | No disponible | Hugging Face (referenciado como `base_model`) |
| MiniMini-H3-FastOmni / TriPrism / FL2VA v1.1 / Ref2VA v1.1 (W4A8/W3A8) | No disponible | No disponible | Builds recomendadas para GPUs pre-Blackwell; sin métricas publicadas | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantización NVFP4 requiere hardware Blackwell (`sm_120`); en GPUs anteriores la model card recomienda builds W4A8/W3A8 alternativas.
- La licencia es `minimax-h3-community-license-agreement` (`license: other`), por lo que el uso comercial está sujeto a los términos de dicho acuerdo, no incluidos en la información disponible.
- El modelo es de generación de vídeo y audio; no se documentan capacidades de texto, razonamiento, código ni tool calling.
- El codificador de texto `Plato's Key` (Qwen3.5-2B) funciona mejor para visuales, efectos ambientales y diálogo corto en inglés; para habla en mandarín nítida se recomienda el codificador de 32B (16 GB+).
- La verificación E2E con límite de 12 GB se realizó con un ocupador externo simulado en una GPU de 16 GB; el hardware físico de 12 GB y el muestreo E2E de `Ref2VA` a 12 GB quedan pendientes de verificación.
- DGX Spark (`sm_121`) es una arquitectura objetivo pendiente de verificación en dispositivo.
- No se dispone de datos sobre sesgos, tasa de alucinación ni evaluación de calidad perceptual del modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/OrientLuna/MiniMini-H3-NVFP4
- ModelScope: https://modelscope.cn/models/OrientLuna/MiniMini-H3-NVFP4
- Repositorio CLI: https://github.com/OrientLuna/OrbitX2V
- Repositorio ComfyUI: https://github.com/OrientLuna/ComfyUI-OrbitX2V
- Codificador de texto `Plato's Key`: https://huggingface.co/Alissonerdx/TE-PK-Minimax-H3
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Workflow ComfyUI 16 GB: `workflow_comfyui_16g.json` (en el repositorio de Hugging Face)
- Workflow ComfyUI 12 GB con `Plato's Key`: `workflow_comfyui_12g_platos_key.json` (en el repositorio de Hugging Face)
- Informe E2E de 12 GB: `eval/h3_nvfp4_12g_e2e_report.json` (en el repositorio de Hugging Face)
