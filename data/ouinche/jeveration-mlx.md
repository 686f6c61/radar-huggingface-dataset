# Ouinche/Jeveration-MLX

## Resumen

Jeveration-MLX es un port no oficial a MLX de Jeveration, un modelo de generacion de imagenes a partir de texto que emplea un backbone vision-lenguaje congelado (Qwen/Qwen3.5-4B) al que se le acopla un LoRA de rango 256, 128 tokens de decision conjuntos, una cabeza de imagen con adaLN y un decodificador TA-TiTok BL128 de 512 px junto con la torre de texto de CLIP ViT-L/14-336. Lo desarrolla el usuario Ouinche como trabajo derivado del Jeveration original de linlinlinlinsdada (arXiv 2611.24738), y esta reimplementado para ejecutarse exclusivamente con `mlx` y `mlx-vlm` en Apple Silicon, sin PyTorch.

Su relevancia radica en que genera una imagen completa de 512x512 en un unico forward pass del backbone, sin bucle de denoising, sin CFG y sin prompt negativo, lo que reduce drasticamente los pasos de inferencia frente a los modelos de difusion clasicos. Esta integrado en DiffusionBear como modelo `jeveration` y esta pensado para equipos Mac con memoria unificada de 16 GB, donde el backbone se cuantiza a q4 en proceso tras fusionar el LoRA.

El repositorio ocupa 3,8 GB y distribuye los pesos del adaptador, las cabezas, el decodificador, el codebook y la torre de texto CLIP, pero no duplica el backbone: este se descarga bajo demanda desde Qwen/Qwen3.5-4B en una revision fijada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone vision-lenguaje Qwen/Qwen3.5-4B congelado + LoRA de rango 256 + 128 tokens de decision conjuntos + cabeza de imagen adaLN + decodificador TA-TiTok BL128 (512 px) + torre de texto CLIP ViT-L/14-336 |
| Parametros totales | No disponible (el repositorio no declara el total; los pesos distribuidos suman aproximadamente 3,8 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Backbone cuantizable a 4 bits, 8 bits o sin cuantizar (`quantize` = 4, 8 o none); pesos del adaptador en fp32 fusionados en fp32 al cargar; cabezas y decodificador en bf16; ejecucion completa en FP16 disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (lora.safetensors, heads.safetensors, decoder512.safetensors, codebook.safetensors, clip_text.safetensors) + JSON de estadisticas latentes + ficheros de tokenizador BPE de CLIP |

## Arquitectura y entrenamiento

El modelo parte de un backbone Qwen/Qwen3.5-4B congelado en la revision `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a`. Sobre el se aplica un LoRA de rango 256 (200 adaptadores, 1,95 GB en fp32) que se fusiona en fp32 durante la carga. La generacion de imagen se articula mediante 128 tokens de decision conjuntos y una cabeza de imagen con adaLN (0,99 GB en bf16), que alimentan un decodificador TA-TiTok BL128 de 512 px (0,61 GB en bf16) con un codebook de 8192 entradas de dimension 64. La codificacion del texto de entrada corre a cargo de la torre de texto de CLIP ViT-L/14-336 (0,25 GB en bf16), acompanada de sus ficheros de tokenizador BPE.

La innovacion principal es el esquema de un solo paso ("one-pass"): un unico forward pass del backbone produce la imagen completa de 512x512, sin bucle de denoising, sin classifier-free guidance y sin prompt negativo. El port MLX reimplementa en `jev_mlx.py` (MIT) el LoRA, las cabezas de decision y el decodificador TA-TiTok para ejecutarse con `mlx` y `mlx-vlm` sin dependencias de PyTorch. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de imagenes a partir de texto en resolucion nativa 512x512 en un unico forward pass.
- Sin bucle de denoising, sin CFG y sin prompt negativo, lo que simplifica la inferencia.
- Ejecucion nativa en Apple Silicon mediante MLX y mlx-vlm, sin PyTorch.
- Cuantizacion del backbone a 4 u 8 bits en proceso tras fusionar el LoRA, para ajustarse a 16 GB de memoria unificada.
- Ejecucion completa en FP16 cuando hay memoria suficiente.
- Integracion con DiffusionBear como modelo `jeveration` (motor `jev`, subproceso one-shot).
- Soporte de semilla para reproducibilidad (ejemplos con seed 42).
- Capacidades de vision-lenguaje derivadas del backbone Qwen3.5-4B, aunque el pipeline declarado es text-to-image.
- No se documentan tool calling, function calling, modo thinking, audio ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Generacion rapida de imagenes en Mac con 16 GB: el modelo produce una imagen 512x512 en aproximadamente 7 a 10 segundos con el backbone en q4, lo que permite iterar prompts en local sin GPU dedicada.
- Prototipado de prompts para modelos de difusion: al ser one-pass y sin CFG, sirve para explorar ideas de prompt y composicion antes de pasar a un pipeline de difusion mas costoso.
- Integracion en aplicaciones de escritorio para Apple Silicon: DiffusionBear lo expone como modelo `jeveration` con motor `jev`, adecuado para herramientas de generacion de imagenes embebidas en macOS.
- Generacion de ilustraciones y posteres: los ejemplos del repositorio cubren estilos como poster retro de viaje, fotografia de producto, paisajes y retratos, utiles para pruebas de concepto de diseno grafico.
- Creacion de mascotas y avatares: prompts como "mascot bear" o retratos con luz de ventana muestran capacidad para generar personajes y avatares con estilos consistentes.
- Evaluacion de arquitecturas one-pass frente a difusion: el modelo permite medir latencia, calidad y uso de memoria de un esquema de generacion en un solo paso en hardware consumer.
- Investigacion sobre adaptadores LoRA en backbones vision-lenguaje: al distribuir el LoRA y las cabezas por separado, facilita estudiar la fusion y cuantizacion de adaptadores en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye mediciones de latencia y memoria, resumidas a continuacion:

| Entorno | Configuracion | Tiempo por imagen 512x512 | Memoria pico |
|---|---|---|---|
| Apple M1, 16 GB | Backbone q4 (por defecto en app) | 7-10 s | No disponible |
| Apple M1, 16 GB | Mundo FP16 completo | 60-81 s (carga 76 s) | No disponible |
| Apple M4 Pro VM, 16 GB | Backbone q4, seed 42 | 7,0-14,5 s (+26,9-42,5 s de carga) | 15,9 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16 GB de memoria unificada en Apple Silicon con el backbone en q4; el pico medido en M4 Pro VM es de 15,9 GB.
- GPU recomendadas: Apple M1, M4 Pro y, en general, chips Apple Silicon con al menos 16 GB de memoria unificada.
- Cabe en GPU consumer: si, en equipos Apple Silicon de 16 GB; no se documenta soporte para GPU NVIDIA ni CUDA.
- Opciones de despliegue: MLX + mlx-vlm mediante `jev_mlx.py`, o DiffusionBear (motor `jev`, subproceso one-shot). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 7-10 s por imagen en M1 con q4; 60-81 s en FP16; 7,0-14,5 s en M4 Pro VM con q4, mas 26,9-42,5 s de carga porque DiffusionBear recarga el modelo en cada imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jeveration-MLX | No disponible (backbone Qwen3.5-4B + LoRA r256) | No disponible | Text-to-image one-pass en MLX | Apache-2.0 | Hugging Face (Ouinche/Jeveration-MLX) |
| Jeveration (original) | No disponible | No disponible | Text-to-image one-pass | Apache-2.0 | Hugging Face (linlinlinlinsdada/Jeveration) |
| Modelos de difusion tipo Stable Diffusion | No disponible | No disponible | Text-to-image con bucle de denoising | Variable | Amplia disponibilidad |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas concretas; la comparativa se limita a enfoque, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo experimental y trabajo derivado no oficial: el propio repositorio lo marca como EXPERIMENTAL y derivado de Jeveration.
- Solo soporta ingles (`en`); los prompts en otros idiomas no estan garantizados.
- Resolucion fija de 512x512 sin opciones de escalado documentadas.
- Sin CFG ni prompt negativo, lo que limita el control fino sobre el resultado.
- Riesgo de alucinacion visual y de artefactos propios de un esquema one-pass sin refinamiento iterativo.
- Requiere Apple Silicon y MLX; no hay soporte documentado para CUDA ni para GPUs NVIDIA.
- En FP16 el tiempo por imagen sube a 60-81 s en M1, con 76 s de carga inicial.
- DiffusionBear recarga el modelo en cada imagen, anadiendo 26,9-42,5 s de carga por generacion.
- El backbone no se incluye en el repositorio y se descarga bajo demanda desde Qwen/Qwen3.5-4B en una revision fijada.
- Licencia Apache-2.0: permite uso comercial, pero al ser un derivado conviene revisar las condiciones del proyecto original y del backbone.
- El codebase `jev_mlx.py` se distribuye bajo MIT, distinta de la licencia Apache-2.0 de los pesos.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ouinche/Jeveration-MLX
- Modelo original Jeveration: https://huggingface.co/linlinlinlinsdada/Jeveration
- Repositorio GitHub de Jeveration: https://github.com/Carol-lyh/Jeveration
- Paper arXiv: https://arxiv.org/abs/2611.24738
- Backbone Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- DiffusionBear: https://github.com/OuincheWinch/DiffusionBear
