# NeuralDreamer/MAGI-2-Preview-NVFP4-Comfy

## Resumen

MAGI-2 Preview es un modelo de generación de vídeo (text-to-video e image-to-video) desarrollado por SandAI, distribuido originalmente en `sand-ai/MAGI-2-preview`. El repositorio que nos ocupa, `NeuralDreamer/MAGI-2-Preview-NVFP4-Comfy`, no es un modelo nuevo entrenado: es un repack de pesos de terceros reorganizados para su uso directo en ComfyUI, con el denoiser principal cuantizado a NVFP4 y el text encoder Qwen3.5-27B también en NVFP4. No contiene ningún reentrenamiento ni una cuantización propia.

La relevancia de este repositorio es práctica: empaqueta en un único sitio los ficheros que ComfyUI necesita (denoiser, refiner 1080p, text encoder, VAE de vídeo y VAE de audio) con una estructura de carpetas coherente con `ComfyUI/models/`, y acompaña a un pack de nodos específico, `comfyui-nd-magi2-offload`. Está pensado para quien quiera probar el preview de MAGI-2 sin montar manualmente las piezas de cuatro repositorios distintos.

Conviene subrayar que se trata del preview, no del modelo insignia MAGI-2 posterior (no publicado). La licencia es mixta: los pesos principales y el VAE de Wan 2.2 son Apache-2.0, mientras que el VAE de audio hereda la Stability AI Community License. El repositorio no está afiliado a SandAI, Stability AI, Alibaba Cloud/Qwen, Wan, NVIDIA, colinb83 ni berkerdooo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusión para vídeo; denoiser + refiner + text encoder Qwen3.5-27B + VAE de vídeo Wan 2.2 + VAE de audio Stable Audio Open 1.0) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (denoiser preview de 71,8 GB y text encoder Qwen3.5-27B); bf16 para el refiner 1080p (13,5 GB) |
| Idiomas soportados | No disponible |
| Licencia | Mixta: Apache-2.0 para preview, refiner, VAE Wan 2.2 y text encoder Qwen3.5-27B NVFP4; Stability AI Community License para el VAE de audio |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna de MAGI-2 Preview más allá de lo que se deduce de los ficheros empaquetados: un denoiser de difusión (71,8 GB en NVFP4), un refiner específico para 1080p en bf16 (13,5 GB), un text encoder basado en Qwen3.5-27B, un VAE de vídeo de la familia Wan 2.2 y un VAE de audio derivado de Stable Audio Open 1.0. La model card no describe el número de parámetros, la composición del dataset de entrenamiento ni si hubo etapas de RLHF o DPO.

Este repositorio no aporta ningún entrenamiento nuevo: el preview y el refiner son los ficheros de `colinb83/MAGI-2-preview-NVFP4` (a su vez cuantizados desde `sand-ai/MAGI-2-preview`); el text encoder es el checkpoint NVFP4 de `berkerdooo/Qwen3.5-27B-NVFP4` (Qwen3.5-27B cuantizado con NVIDIA ModelOpt) concatenado en un único safetensors; los VAE son copias de Comfy-Org/Wan-2.2 y de Stability AI, este último renombrado. La única aportación original es el empaquetado y la disposición de carpetas para ComfyUI.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video), según el `pipeline_tag` del repositorio.
- Generación de vídeo a partir de imagen (image-to-video), según las etiquetas del repositorio.
- Refinado a 1080p mediante un modelo refiner separado en bf16.
- Generación de audio asociada al vídeo, mediante el VAE de audio derivado de Stable Audio Open 1.0 y el nodo de decodificación de audio del pack `comfyui-nd-magi2-offload`.
- Codificación de texto con Qwen3.5-27B (en NVFP4) como text encoder del pipeline.
- Integración nativa con ComfyUI: nodos de carga de modelo de difusión estándar, nodo de codificación de texto propio (ND MAGI-2 Text Encode) y nodo de decodificación de audio propio (ND MAGI-2 Audio Decode).
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso ni otras modalidades adicionales.

## Casos de uso

- Generación de clips promocionales a partir de descripciones textuales: el pipeline text-to-video permite producir vídeo directamente desde un prompt, y el refiner a 1080p eleva la resolución final para material de marketing o redes sociales.
- Animación de imágenes fijas (image-to-video): útil para dar movimiento a ilustraciones, fotos de producto o storyboards, partiendo de una imagen de referencia y generando la secuencia.
- Prototipado rápido de ideas audiovisuales en estudio: con los pesos ya empaquetados para ComfyUI, un equipo puede montar el pipeline en horas en lugar de ensamblar manualmente ficheros de cuatro repositorios.
- Generación de vídeo con audio sincronizado: el VAE de audio de Stable Audio Open 1.0 y el nodo de decodificación de audio permiten producir la pista sonora junto al vídeo en el mismo flujo de ComfyUI.
- Investigación y experimentación con cuantización NVFP4 en difusión de vídeo: el repositorio sirve como referencia práctica de cómo se comporta un denoiser de 71,8 GB en NVFP4 frente a la versión bf16 original.
- Docencia y demostraciones de pipelines generativos multimodales: la estructura de carpetas y el pack de nodos facilitan montar un entorno reproducible para explicar cómo se compone un sistema text-to-video con text encoder, denoiser, refiner y VAE.
- Evaluación comparativa de previews: al estar el preview y el refiner separados, permite medir el impacto del refiner 1080p frente a la salida directa del denoiser.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El denoiser preview en NVFP4 ocupa 71,8 GB en disco; el refiner 1080p en bf16, 13,5 GB; el text encoder Qwen3.5-27B en NVFP4, un tamaño no especificado en la información disponible; los dos VAE, tamaños no especificados.
- La VRAM necesaria para inferencia no está documentada. Por el tamaño del denoiser (71,8 GB en NVFP4), es previsible que requiera GPU de数据中心 con memoria muy alta o estrategias de offload; el pack de nodos asociado se llama explícitamente `comfyui-nd-magi2-offload`, lo que sugiere que el offloading es parte del diseño.
- GPU recomendadas: no disponibles en la información proporcionada. No se confirma que quepa en GPU de consumo.
- Opciones de despliegue: ComfyUI con el pack `comfyui-nd-magi2-offload`. No se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2 Preview (este repack) | Text-to-video / image-to-video | No disponible | No disponible | Mixta (Apache-2.0 + Stability AI Community License) | Pesos en Hugging Face, formato ComfyUI |
| sand-ai/MAGI-2-preview | Text-to-video / image-to-video | No disponible | No disponible | No disponible en la información proporcionada | Pesos originales en bf16, sharded, cientos de GB |
| colinb83/MAGI-2-preview-NVFP4 | Text-to-video / image-to-video | No disponible | No disponible | No disponible en la información proporcionada | Pesos NVFP4 de origen |
| Wan 2.2 (Comfy-Org) | Generación de vídeo | No disponible | No disponible | No disponible en la información proporcionada | VAE y pesos en Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio no es un modelo nuevo ni una cuantización original: es un repack. No debe citarse como autor de la cuantización NVFP4 del preview ni de la de Qwen3.5-27B.
- Se trata del preview de MAGI-2, no del modelo insignia posterior, que no está publicado.
- La licencia es mixta y debe revisarse fichero a fichero: el VAE de audio queda bajo la Stability AI Community License, que impone condiciones distintas a las de Apache-2.0 para uso comercial.
- El repositorio no incluye los ficheros de tokenizer; dependen del pack de nodos `comfyui-nd-magi2-offload`, que ya incorpora el tokenizer de Qwen3.5 correspondiente.
- No se incluye la versión original sharded en bf16 de SandAI (cientos de gigabytes); para esa hay que acudir a `sand-ai/MAGI-2-preview`.
- No hay información sobre sesgos, tasas de alucinación, limitaciones de contexto o de idioma del modelo.
- El repositorio no está afiliado a SandAI, Stability AI, Alibaba Cloud/Qwen, Wan, NVIDIA, colinb83 ni berkerdooo; cualquier soporte o garantía debe asumirse por cuenta del usuario.
- Al ser un preview con 0 descargas y 0 likes en el momento de la consulta, no hay evidencia comunitaria de funcionamiento en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NeuralDreamer/MAGI-2-Preview-NVFP4-Comfy
- Modelo original: https://huggingface.co/sand-ai/MAGI-2-preview
- Código original: https://github.com/SandAI-org/MAGI-2-preview
- Pesos NVFP4 de origen: https://huggingface.co/colinb83/MAGI-2-preview-NVFP4
- Text encoder Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- Text encoder NVFP4: https://huggingface.co/berkerdooo/Qwen3.5-27B-NVFP4
- VAE Wan 2.2 (Comfy-Org): https://huggingface.co/Comfy-Org/Wan-2.2
- VAE de audio Stable Audio Open 1.0: https://huggingface.co/stabilityai/stable-audio-open-1.0
- Licencia Stability AI Community: https://huggingface.co/stabilityai/stable-audio-open-1.0/blob/main/LICENSE.md
- Pack de nodos ComfyUI: https://github.com/neural-dreamer/comfyui-nd-magi2-offload
