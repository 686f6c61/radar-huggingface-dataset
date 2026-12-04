# timmyboy26/stable-diffusion-v1-5-LiteRT-NPU

## Resumen

Stable Diffusion v1.5 LiteRT NPU es una conversión del modelo de difusión Stable Diffusion v1.5 al formato LiteRT/TFLite, optimizada para ejecutarse en las unidades de procesamiento neuronal (NPU) de los chips MediaTek Dimensity 9400 y 9500, así como en los Google Tensor G5 y G6. El autor, timmyboy26, publica los artefactos compilados AOT (ahead-of-time) que permiten generar imágenes de 512x512 píxeles íntegramente en la NPU de dispositivos móviles, sin depender de la GPU ni de la nube. El modelo base es el checkpoint `v1-5-pruned-emaonly.safetensors` de Stable Diffusion v1.5, con arquitectura de difusión latente (UNet + VAE + CLIP).

La relevancia de esta conversión radica en que demuestra la viabilidad de ejecutar un modelo de difusión completo en hardware móvil especializado, con tiempos de generación de aproximadamente 50 segundos para 20 pasos en un Dimensity 9500. El repositorio incluye los tres componentes del pipeline (UNet, decodificador VAE y codificador de texto CLIP) en precisión FP16, con compilaciones específicas por plataforma y un conjunto de modelos sin compilar para NPUs genéricas o ejecución en CPU/GPU.

El proyecto está orientado a la aplicación LLM Hub del autor y no a un uso general como biblioteca de difusión convencional. La licencia es CreativeML OpenRAIL-M, heredada del modelo base, con las restricciones de uso que esta conlleva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión latente (UNet + VAE decoder + CLIP text encoder) |
| Parámetros totales | no disponible (derivado de SD v1.5, ~983M en UNet) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens (secuencia de texto CLIP) |
| Tipos de cuantización | FP16 (UNet y VAE), INT8 (tabla de tokens CLIP en MT6993), FP16 con tabla INT8 por fila (CLIP MT6991) |
| Idiomas soportados | no disponible (el prompt de texto se procesa con CLIP de SD v1.5, predominantemente inglés) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | TFLite (LiteRT), compilados AOT para NPU; `source/*.tflite` sin compilar |

## Arquitectura y entrenamiento

El modelo es una conversión del pipeline de difusión latente de Stable Diffusion v1.5. La UNet procesa latentes de forma `[2, 4, 64, 64]` (batch 2 para classifier-free guidance), con contexto de texto `[2, 77, 768]` y embedding temporal `[1, 320]`. El decodificador VAE recibe latentes `[1, 4, 64, 64]` y aplica internamente el factor de escala latente de SD1.5 (0.18215). El codificador CLIP recibe identificadores de token `[1, 77]` en int32. No se ha reentrenado el modelo: los pesos derivan del checkpoint original de SD v1.5.

La innovación técnica principal es la adaptación para NPUs MediaTek y Google Tensor. Se sustituyó GroupNorm por una forma media/varianza `[N*G, C/G, H, W]` para evitar `GATHER_ND`, que fragmentaba la UNet en 184 particiones NPU; con la forma 4-D, UNet y decodificador compilan en un único grafo NPU. Además, se implementó una normalización segura para FP16 (`convert_fp16safe.py`) que evita desbordamientos en MDLA (valor máximo 65504) al calcular medias y varianzas sobre grupos grandes. Para MT6993 se aplicaron ediciones de grafo en el codificador CLIP (`fix_clip_mask.py`, `fix_clip_embedding.py`) para sortear limitaciones del compilador. Las compilaciones usan `ai-edge-litert` 2.3.0 y los SDK de MediaTek y Google Tensor.

## Capacidades

- Generación de imágenes texto-a-imagen a 512x512 píxeles, con 20 pasos de muestreo y classifier-free guidance.
- Ejecución íntegra en NPU de los tres componentes (UNet, VAE, CLIP) en chips MediaTek Dimensity 9400/9500 y Google Tensor G5/G6.
- Procesamiento de prompts de texto mediante CLIP BPE tokenizer de SD v1.5 (vocabulario y merges incluidos).
- Inferencia por lotes de 2 en la UNet para classifier-free guidance.
- Modelos sin compilar (`source/`) para NPUs LiteRT genéricas con compilación en dispositivo, o para CPU/GPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de lenguaje; es exclusivamente un modelo de difusión de imágenes.
- Capacidades multilingües limitadas por el codificador CLIP de SD v1.5 (entrenado principalmente en inglés).

## Casos de uso

- Generación de imágenes en dispositivos móviles sin conexión: la compilación AOT para Dimensity 9400/9500 permite crear imágenes de 512x512 en unos 50 segundos en un tablet Galaxy Tab S11/S12 Ultra, útil para aplicaciones de edición o creatividad offline.
- Prototipado de pipelines de difusión en NPU: los archivos `source/*.tflite` permiten probar la conversión en cualquier NPU LiteRT con compilación en dispositivo, o en CPU/GPU, antes de fijar una compilación AOT.
- Evaluación de rendimiento de NPUs móviles: los benchmarks por chip (Dimensity 9500, 9400, Tensor G6) sirven para comparar latencia de carga, denoising y decodificación entre plataformas.
- Integración en la aplicación LLM Hub: el modelo está pensado para la ruta de generación de imágenes de esa app, por lo que es adecuado para desarrolladores que extiendan dicha aplicación.
- Investigación en optimización de modelos de difusión para hardware especializado: las técnicas de normalización FP16-safe y las ediciones de grafo documentadas son reproducibles para otros modelos.
- Generación de imágenes en tablets Samsung con chip MediaTek: casos de uso de demostración o educativos que aprovechen la NPU del dispositivo sin depender de servicios en la nube.
- Pruebas de compatibilidad de compiladores LiteRT/MediaTek: el repositorio documenta fallos concretos (MT6886 rechazado, desbordamiento FP16, particionado excesivo) útiles para depurar conversiones similares.

## Benchmarks y rendimiento

Datos medidos en LLM Hub, 512x512, 20 pasos, los tres componentes en NPU:

| Chip | Dispositivo | Carga | 20 pasos (texto / denoise / decode) |
|---|---|---|---|
| Dimensity 9500 (MT6993) | Samsung Galaxy Tab S12 Ultra | 4,5 s | 50 s (0,6 s / 47,9 s / 1,5 s) |
| Dimensity 9400 (MT6991) | Samsung Galaxy Tab S11 Ultra | 9,8 s (primera carga) | 52,5 s (0,07 s / 50 s / 2,2 s) |
| Tensor G6 | Google Pixel 11 | no registrado | 73 s |

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score) en la información disponible.

## Requisitos de hardware

- NPU MediaTek Dimensity 9400 (MT6991) o Dimensity 9500 (MT6993), con compilaciones AOT específicas.
- NPU Google Tensor G5 (Pixel 10) o Tensor G6 (Pixel 11), compiladas con Google Tensor SDK beta.
- El compilador público rechaza MT6886 (Dimensity 7200) como plataforma no válida.
- Los archivos `source/*.tflite` pueden ejecutarse en cualquier NPU LiteRT con compilación en dispositivo, o en CPU/GPU (rendimiento no especificado).
- No se indica VRAM ni memoria RAM requerida; el repositorio ocupa 19,8 GB, pero los artefactos individuales por plataforma son menores.
- Despliegue mediante LLM Hub (aplicación del autor) o mediante LiteRT (`ai-edge-litert` 2.3.0) con los SDK de MediaTek o Google Tensor.
- Latencia medida: ~50 s para 20 pasos en Dimensity 9500/9400; 73 s en Tensor G6. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stable Diffusion v1.5 LiteRT NPU (este) | ~983M (UNet) | 77 tokens | TFLite AOT NPU | CreativeML OpenRAIL-M | Hugging Face, 440 descargas |
| Stable Diffusion v1.5 original | ~983M (UNet) | 77 tokens | Safetensors | CreativeML OpenRAIL-M | Hugging Face, ampliamente disponible |
| Stable Diffusion v1.5 en ONNX | ~983M (UNet) | 77 tokens | ONNX | CreativeML OpenRAIL-M | Hugging Face, múltiples conversiones |

No se dispone de datos de benchmarks comparativos de calidad de imagen entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de generación de imágenes; no es un modelo de lenguaje ni soporta razonamiento, código o tool calling.
- Los prompts de texto se procesan con CLIP de SD v1.5, con soporte limitado de idiomas distintos del inglés.
- Resolución fija de 512x512; no se documentan otras resoluciones.
- La compilación AOT está limitada a plataformas concretas (MT6991, MT6993, Tensor G5, G6); otras NPUs requieren compilación en dispositivo o ejecución en CPU/GPU.
- El compilador público de MediaTek puede producir builds menos optimizadas que las de Google (referencia LiteRT #6462).
- Licencia CreativeML OpenRAIL-M: permite uso comercial con restricciones de uso (no generar contenido ilegal, dañino o que viole derechos); es necesario revisar los términos completos.
- Riesgo de sesgos y alucinaciones visuales inherente a SD v1.5, no evaluado en esta conversión.
- El proyecto está vinculado a la aplicación LLM Hub del autor; la integración fuera de ella requiere trabajo adicional.
- No se han publicado métricas de calidad de imagen ni evaluaciones de sesgo en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/timmyboy26/stable-diffusion-v1-5-LiteRT-NPU
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Repositorio LLM Hub: https://github.com/timmyy123/LLM-Hub
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
- Issue ai-edge-quantizer #472: https://github.com/google-ai-edge/ai-edge-quantizer/issues/472
- Issue LiteRT #6462: https://github.com/google-ai-edge/LiteRT/issues/6462
