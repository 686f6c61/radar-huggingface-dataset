# SUSSYEATING/Show-o2-1.5B-ConvRot

## Resumen

Show-o2 1.5B ConvRot es un paquete de checkpoints cuantizados en formato single-file del modelo multimodal any-to-any showlab/show-o2-1.5B, publicado por el usuario SUSSYEATING el 22 de diciembre de 2026. El modelo base combina un backbone de lenguaje Qwen2.5-1.5B con una cabeza de difusion basada en Wan2.1, de modo que un unico conjunto de pesos resuelve generacion de texto, comprension de imagen y generacion texto-a-imagen. Esta variante aplica cuantizacion ConvRot en tres niveles (INT8, INT6 e INT4) sobre las 276 capas lineales del transformer.

Su relevancia practica es inmediata: el checkpoint BF16 original ocupa 5,66 GB y pide 7,66 GB de VRAM en generacion de imagen a 432x432, mientras que las versiones cuantizadas bajan a 2,55-3,50 GB de fichero y a 4,58-5,58 GB de VRAM pico, con aceleraciones de 1,37x a 1,42x frente a BF16. El paquete esta orientado a ComfyUI (nodo comunitario ComfyUI-Show-o) y a Python con kernels CUDA de comfy-kitchen, con licencia Apache 2.0 y soporte de ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal any-to-any: backbone LLM Qwen2.5-1.5B + cabeza de difusion (Flow Matching) derivada de Wan2.1; codificador visual semantico SigLIP-SO400M y VAE de Wan2.1 |
| Parametros totales | 1,5B en el modelo base (276 capas lineales cuantificadas: 196 del backbone Qwen2.5 y 80 de la cabeza de difusion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ConvRot INT8 (`int8_tensorwise`), INT6 (`w6a8_int8`) e INT4 (`asym_w4a8_int8`), todos con ancho de bit estricto en las 276/276 capas sin capas mixtas |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors single-file (un unico `.safetensors` por nivel); libreria `diffusion-single-file` |
| Tamano de fichero | INT8: 3,50 GB (-38,3%); INT6: 3,09 GB (-45,4%); INT4: 2,55 GB (-55,0%) frente a 5,66 GB BF16 |
| Resolucion nativa de imagen | 432x432 (rejilla latente 27x27), `do_shift=False`, `time_shifting_factor=3.0` |

## Arquitectura y entrenamiento

El modelo base show-o2-1.5B es un transformer multimodal unificado: usa Qwen2.5-1.5B-Instruct como backbone autonomo-regresivo para comprension y generacion de lenguaje, y una cabeza de difusion con Flow Matching inspirada en Wan2.1 para la generacion de imagenes. La parte visual combina el VAE de Wan2.1 (Wan-AI/Wan2.1-T2V-1.3B) y el codificador semantico SigLIP-SO400M-patch14-384 de Google. No hay datos publicados en la informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

La innovacion de esta variante es la cuantizacion ConvRot: se aplica de forma homogenea a las 276 capas lineales del transformer con un unico ancho de bit, evitando capas de respaldo en mixto. Quedan sin cuantizar las embeddings (con `lm_head` atado), las capas de normalizacion, los codificadores visuales semanticos, las capas de proyeccion, la cabeza de salida final y el VAE de Wan2.1. La inferencia se ejecuta con kernels CUDA nativos de comfy-kitchen, y el modelo se expone como nodos de ComfyUI (Showo2T2I y Showo2Understanding) o como pipeline Python.

## Capacidades

- Generacion texto-a-imagen con Flow Matching a resolucion nativa 432x432 (50 pasos Euler, CFG 7,5 por defecto).
- Comprension multimodal imagen-texto: captioning y VQA bilingue en ingles y chino, con cache KV.
- Generacion de texto pura en ingles y chino mediante el backbone Qwen2.5.
- Un unico checkpoint cubre las tres tareas (T2I, MMU y LM), sin necesidad de ficheros adicionales por tarea.
- Compatible con ComfyUI mediante el nodo comunitario ComfyUI-Show-o y con pipelines Python via `showo2_convrot.py`.
- No se documenta soporte de tool calling, function calling ni uso agentico en la informacion disponible.

## Casos de uso

- Generacion de imagenes de baja resolucion en local: con el checkpoint INT4 (2,55 GB de fichero) se pueden crear imagenes 432x432 en GPUs de consumo, util para maquetas, storyboards o prototipado rapido sin depender de APIs externas.
- Asistente de VQA bilingue EN/ZH: el nodo Showo2Understanding con cache KV responde preguntas sobre imagenes en ingles y chino, adecuado para catalogacion automatica de productos o modulos de accesibilidad.
- Pipeline de captioning en ComfyUI: integrar el modelo como nodo intermedio que describe imagenes antes de pasarlas a otro modelo de difusion (por ejemplo, para reescritura de prompts).
- Etiquetado de conjuntos de datos: generar descripciones y respuestas VQA sobre lotes de imagenes en investigacion, aprovechando el checkpoint INT6 para maximizar calidad/rendimiento (97,97% de acuerdo Top-1 en MMU).
- Prototipos de modelos any-to-any en investigacion academica: evaluar un unificado texto-imagen-lenguaje de 1,5B en una sola RTX 5070 de 12 GB, con pesos bajo licencia Apache 2.0 sin restricciones comerciales.
- Generacion de texto ligera en produccion: usar el backbone INT8 para tareas de generacion de texto en ingles y chino en entornos donde ya se dispone de ComfyUI o de `comfy-kitchen`, reutilizando los mismos pesos que para imagen.

## Benchmarks y rendimiento

Evaluacion en NVIDIA RTX 5070 de 12 GB, 432x432 T2I con 50 pasos Euler y MMU/LM en EN y ZH frente a la linea base BF16.

| Nivel | VRAM pico | Tiempo T2I | T2I Cos | T2I SSIM | T2I PSNR | T2I LPIPS |
|---|---|---|---|---|---|---|
| BF16 (referencia) | 7,66 GB | 10,73 s/img | ref | ref | ref | ref |
| INT8 ConvRot | 5,58 GB | 7,53 s/img (1,42x) | 0,9921 | 0,9224 | 28,81 dB | 0,0338 |
| INT6 ConvRot | 5,13 GB | 7,83 s/img (1,37x) | 0,9919 | 0,9177 | 27,22 dB | 0,0354 |
| INT4 ConvRot | 4,58 GB | 7,79 s/img (1,38x) | 0,9795 | 0,8418 | 21,68 dB | 0,0908 |

| Nivel | MMU KL | MMU Top-1 | LM KL | LM Top-1 |
|---|---|---|---|---|
| BF16 (referencia) | ref | ref | ref | ref |
| INT8 ConvRot | 0,00132 | 97,86% | 0,00148 | 97,83% |
| INT6 ConvRot | 0,00229 | 97,97% | 0,00331 | 97,29% |
| INT4 ConvRot | 0,01338 | 94,46% | 0,02493 | 95,62% |

## Requisitos de hardware

- VRAM pico medida (RTX 5070 12 GB, T2I 432x432): 5,58 GB en INT8, 5,13 GB en INT6, 4,58 GB en INT4; 7,66 GB en BF16.
- Cabe en GPUs de consumo: si, en tarjetas de 8 GB o mas para los niveles cuantizados (incluidas RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 5070); una tarjeta de 8 GB es el limite practico para INT8/INT6, INT4 aporta margen adicional.
- Requiere GPU CUDA; los kernels de `comfy-kitchen` no tienen ruta CPU documentada.
- Opciones de despliegue: ComfyUI con el nodo ComfyUI-Show-o (registry `comfyui-show-o`), o Python con `showo2_convrot.py` y `comfy-kitchen`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento observado: 7,5-7,8 s por imagen 432x432 a 50 pasos en una RTX 5070 (1,37x-1,42x mas rapido que BF16). No hay datos de throughput para texto/MMU publicados.
- Dependencias descargables en el primer uso: `Wan2.1_VAE.pth`, tokenizer/config de `Qwen/Qwen2.5-1.5B-Instruct` y config de `google/siglip-so400m-patch14-384`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion imagen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Show-o2 1.5B ConvRot (este) | 1,5B | No disponible | 432x432 nativa | Apache 2.0 | HF + ComfyUI + Python CUDA |
| showlab/show-o2-1.5B (BF16) | 1,5B | No disponible | 432x432 nativa | Apache 2.0 (base) | HF |
| showlab/show-o2-1.5B-HQ | No disponible | No disponible | 512x512 / 1024x1024 | No disponible | HF |

La comparacion con otros modelos any-to-any de distinto origen (por ejemplo, modelos unificados texto-imagen-lenguaje) no esta disponible en la informacion proporcionada. La ventaja medible de esta variante frente a su BF16 homonimo es VRAM (4,58 GB frente a 7,66 GB en INT4) y velocidad (hasta 1,42x), con degradacion acotada en MMU/LM (97,86% de acuerdo Top-1 en INT8) pero notable en PSNR de imagen en INT4 (21,68 dB frente a 28,81 dB en INT8).

## Limitaciones y advertencias

- Resolucion restringida: el modelo base opera nativamente a 432x432; 512x512 y 1024x1024 requieren el modelo separado `show-o2-1.5B-HQ`.
- Idiomas limitados a ingles y chino; no hay garantia para castellano en comprension ni generacion.
- Calidad de imagen en INT4 reducida: PSNR de 21,68 dB y LPIPS de 0,0908 (frente a 0,0338 en INT8) indican perdida perceptible; para T2I de produccion se recomienda INT8 o INT6.
- Solo GPU CUDA: dependencia de `comfy-kitchen` para los kernels ConvRot; sin soporte de CPU documentado.
- Requiere infraestructura adicional: VAE de Wan2.1, tokenizer de Qwen2.5 y config de SigLIP se descargan en el primer uso, lo que anade dependencias de red y almacenamiento.
- Sin datos publicados de sesgos, alucinacion, numero de tokens de entrenamiento ni metodo de alineacion; no verificable desde la model card.
- Repositorio comunitario con 0 likes y 624 descargas: es una cuantizacion de terceros (SUSSYEATING), no una publicacion oficial de showlab; conviene validar su comportamiento en produccion.
- Licencia Apache 2.0 en el fichero de cuantizacion, pero las condiciones exactas del modelo base y de los componentes auxiliares (Wan2.1, Qwen2.5, SigLIP) deben revisarse por separado antes de uso comercial.
- No se documenta soporte de tool calling ni de uso agentico; no asumir estas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/SUSSYEATING/Show-o2-1.5B-ConvRot
- Modelo base: https://huggingface.co/showlab/show-o2-1.5B
- Repositorio ComfyUI-Show-o: https://github.com/SUSSYEATING/ComfyUI-Show-o
- ComfyUI Registry: https://registry.comfy.org/nodes/comfyui-show-o
- Script Python de carga: `showo2_convrot.py` (en el repositorio de Hugging Face)
- Informe de evaluacion: `metrics/showo2_1_5b_eval_report.json` (en el repositorio de Hugging Face)
- VAE auxiliar: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Tokenizer y config: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Codificador visual: https://huggingface.co/google/siglip-so400m-patch14-384
