# yashikota/Wan2.2-Animate-2-14B-Distilled-4step-int8

## Resumen

Wan2.2-Animate-2-14B-Distilled-4step-int8 es una version optimizada del modelo de generacion de video imagen-a-video Wan2.2-Animate-2 de Alibaba (Wan-AI). Concretamente, es el DiT (Diffusion Transformer) del modelo base Wan-AI/Wan2.2-Animate-2-14B-Distilled-Diffusers modificado por el usuario yashikota para reducir drasticamente los requisitos de memoria y el numero de pasos de inferencia. El modelo base es un transformer de difusion de 14.000 millones de parametros especializado en animacion de personajes: toma una imagen de referencia y un video de conduccion (driving video) y genera un video animado donde el personaje de la imagen reproduce los movimientos del video de conduccion.

La modificacion aplicada es doble: por un lado se fusiona un LoRA de 4 pasos de LightX2V (originalmente creado para Wan2.1 i2v) con intensidad 0.5, lo que permite generar video en solo 4 pasos de denoising en lugar de los 20-50 habituales; por otro, se cuantizan a int8 (solo pesos) las 480 capas lineales internas de los 40 bloques del transformer mediante torchao 0.18 con `Int8WeightOnlyConfig`. El resultado pasa de 32,8 GB en bfloat16 a 17,03 GB en int8, permitiendo ejecutar generacion de video en una unica GPU de 24 GB (RTX 3090) con offloading parcial de bloques a CPU.

Este modelo es relevante porque democratiza la animacion de personajes por difusion en hardware de consumo: reduce el tiempo por clip de 404 s a 248 s en la misma tarjeta y mantiene una calidad visual practicamente identica (PSNR de 35,5 dB frente al modelo bf16, con DINOv2 y LPIPS equivalentes). Es una distribucion de pesos unicamente del DiT; el resto de componentes (UMT5, CLIP, VAE, scheduler) se cargan del repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) para imagen-a-video, 40 bloques con self-attention, cross-attention y FFN |
| Parametros totales | 14.000 millones (aproximado, segun el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (segmentos de 89 frames a 480x832 en las pruebas) |
| Tipos de cuantizacion | int8 weight-only (torchao `Int8WeightOnlyConfig`), pesos int8 por canal de salida con escala float32; activaciones en bfloat16 |
| Idiomas soportados | no disponible (el prompt se procesa con el text encoder UMT5 del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, sin pickle); cada peso cuantizado se almacena como `<name>.qdata` (int8), `<name>.scale` (float32) y `<name>.zero_point` (int8) |
| Tamano del repositorio | 17,03 GB (frente a 32,8 GB del DiT bf16 original) |
| Libreria | diffusers (pipeline modular Wan-Animate-2, probado en 0.44.0.dev0) |
| Modelo base | Wan-AI/Wan2.2-Animate-2-14B-Distilled-Diffusers |
| Pasos de inferencia | 4 (gracias al LoRA LightX2V fusionado) |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer (DiT) de 40 bloques, cada uno con self-attention (q/k/v/o), cross-attention (q/k/v/o y k_img/v_img) y feed-forward (ffn.0/ffn.2). No se ha reentrenado: las modificaciones son de post-procesado sobre los pesos del modelo base Wan2.2-Animate-2-14B-Distilled. En concreto, se fusiona el LoRA `wan2.1_i2v_lora_rank64_lightx2v_4step.safetensors` (de lightx2v/Wan2.1-Distill-Loras) con intensidad 0.5 sobre las 480 capas lineales de los bloques, aplicando `W' = W + 0.5 * (alpha/rank) * up @ down` en float32 y almacenando en bfloat16. Los diffs de norm, modulation, head y embedding del LoRA no se aplican.

Posteriormente se cuantizan esas mismas 480 capas lineales a int8 solo pesos mediante torchao 0.18. Las embeddings, norms, modulation y head permanecen en bfloat16. El proceso de carga reconstruye los tensores como `torchao.quantization.Int8Tensor`, garantizando que la salida sea identica a la del modelo cuantizado en memoria. El modelo base Wan2.2-Animate-2 es un modelo de animacion de personajes que combina un encoder de texto UMT5, un encoder de imagen CLIP y un VAE, con el DiT como nucleo generativo. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de video imagen-a-video: anima un personaje de una imagen de referencia siguiendo los movimientos de un video de conduccion.
- Transferencia de movimiento y expresion facial desde el driving video al personaje de referencia.
- Generacion en 4 pasos de denoising gracias al LoRA LightX2V fusionado.
- Resolucion de salida de 480x832 y segmentos de 89 frames en las pruebas realizadas.
- Procesamiento de prompts de texto mediante el encoder UMT5 del modelo base.
- Uso de imagen de referencia codificada con CLIP para condicionar la identidad del personaje.
- Compatible con el pipeline modular de diffusers para Wan-Animate-2.
- No soporta tool calling ni function calling (es un modelo generativo de video, no un LLM).
- No dispone de modo thinking ni capacidades de audio.

## Casos de uso

- Animacion de retratos para redes sociales: a partir de una foto fija y un video corto de movimiento, generar un clip animado del personaje en una RTX 3090, adecuado para creadores de contenido con hardware de consumo.
- Prototipado de personajes para videojuegos: generar animaciones de referencia rapidas (248 s por clip) para validar movimientos antes de producir animaciones finales con pipelines mas costosos.
- Doblaje y avataring: animar la cara de un actor o presentador para sincronizar con un audio o video de conduccion, usando el modelo como base para pipelines de sintesis de video con voz.
- Generacion de contenido para marketing: crear videos de producto o persona con movimiento natural a partir de una imagen estatica, reduciendo el coste frente a produccion tradicional.
- Investigacion en difusion de video: servir como punto de partida reproducible (pesos int8 con loader incluido) para experimentar con cuantizacion, LoRA merging y offloading en GPUs de 24 GB.
- Educacion y demostraciones: generar ejemplos animados de personajes historicos o cientificos a partir de retratos para material didactico.
- Pruebas de concepto en local: ejecutar el pipeline completo en una unica RTX 3090 con 47,9 GB de RAM de host, sin necesidad de infraestructura cloud multi-GPU.

## Benchmarks y rendimiento

Datos medidos por el autor el 2026-12-08 en una RTX 3090 (24 GB), 480x832, 89 frames, 4 pasos, un clip:

| Metrica | int8 DiT | bf16 DiT (block offload) |
|---|---|---|
| Tiempo por clip | 248 s | 404 s |
| Peso del DiT en GPU | 12,8 GB | no disponible |
| Pico de RAM de host | 47,9 GB (proceso completo) | no disponible |
| PSNR frente a bf16 | 35,5 dB | referencia |
| DINOv2 similarity vs ground-truth | 0,918 | 0,911 |
| LPIPS vs ground-truth | 0,124 | 0,124 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, VBench) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,8 GB para los pesos del DiT int8 en GPU; el resto de componentes (CLIP, VAE, cache K/V) se offloadean a CPU. Configuracion probada en 24 GB.
- GPU recomendadas: RTX 3090 (24 GB) es la unica verificada por el autor. Cualquier GPU con 24 GB o mas (RTX 4090, A100, H100) deberia funcionar, aunque no se han publicado pruebas.
- Cabe en GPU de consumo: si, en RTX 3090 con 24 GB, usando offloading de los ultimos 8 bloques a CPU, CLIP en CPU y cache K/V de referencia en CPU (unos 0,7 GB por bloque x 40 bloques).
- Opciones de despliegue: diffusers (pipeline modular Wan-Animate-2, version 0.44.0.dev0), torch 2.x, torchao >= 0.18, safetensors. Se incluye el loader `wan_int8.py`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion de video).
- Latencia y throughput: 248 s por clip de 89 frames a 480x832 con 4 pasos en RTX 3090.
- RAM de host: pico de 47,9 GB para el proceso completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-Animate-2-14B-Distilled-4step-int8 (este) | 14B (DiT int8) | 480x832, 89 frames | 4 | Apache-2.0 | Hugging Face (yashikota) |
| Wan-AI/Wan2.2-Animate-2-14B-Distilled-Diffusers | 14B (bf16) | 480x832, 89 frames | 4 (distilled) | Apache-2.0 | Hugging Face (Wan-AI) |
| Wan2.1 i2v + LoRA LightX2V 4-step | no disponible | no disponible | 4 | Apache-2.0 | Hugging Face (lightx2v) |

No se dispone de datos de rendimiento de terceros (por ejemplo, otros modelos de animacion como LivePortrait o AnimateAnyone) en la informacion proporcionada para una comparacion cuantitativa.

## Limitaciones y advertencias

- Las vistas traseras pueden invertirse (mostrar el frente) segun la semilla: en el clip de prueba, la proporcion de frames de espalda mostrados como frente vario entre 0% y 75% con semillas 0-2. El modelo bf16 en otra GPU se comporta igual, por lo que no proviene de la cuantizacion.
- El LoRA se creo originalmente para Wan2.1 i2v; fusionarlo en Wan2.2-Animate-2 con intensidad 0.5 es una decision del autor y no se probaron otras intensidades.
- Solo se ha probado a 480x832, segmentos de 89 frames y 4 pasos; el comportamiento fuera de estas condiciones es desconocido.
- Riesgo de alucinacion visual y artefactos en la animacion, comun en modelos de difusion de video.
- Limitaciones de idioma: no se especifican idiomas soportados para el prompt de texto.
- La licencia Apache-2.0 permite uso comercial, pero el modelo es una modificacion de pesos de terceros (Wan-AI y lightx2v), ambos Apache-2.0; se debe conservar la atribucion y el aviso de cambios.
- Requiere versiones concretas de diffusers (0.44.0.dev0), torch 2.x y torchao >= 0.18; la incompatibilidad de versiones puede impedir la carga.
- El repositorio solo contiene el DiT; es necesario descargar el modelo base completo para el resto de componentes.
- El uso de offloading a CPU incrementa el pico de RAM de host a 47,9 GB, lo que puede ser un cuello de botella en equipos con menos memoria.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/yashikota/Wan2.2-Animate-2-14B-Distilled-4step-int8
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-Animate-2-14B-Distilled-Diffusers
- LoRA LightX2V: https://huggingface.co/lightx2v/Wan2.1-Distill-Loras
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
