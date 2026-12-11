# TensorForger/Steppe-H3-Video

## Resumen

Steppe-H3-Video es un upscaler generativo de latentes diseñado específicamente para el VAE de vídeo de MiniMax-H3. Lo desarrolla TensorForger y se distribuye como un adaptador (no como un modelo base) que opera directamente sobre los latentes del VAE, de modo que el latente ampliado se decodifica con el VAE original sin necesidad de un segundo muestreo del modelo de vídeo ni de un prompt. Resuelve el coste computacional de regenerar vídeo a mayor resolución o tasa de fotogramas: en lugar de volver a muestrear el modelo base, un modelo pequeño de 259,9 M de parámetros realiza la ampliación en cuatro pasos.

Técnicamente combina flow matching con destilación y acondicionamiento de características de alta frecuencia (HFF) para controlar el nivel de nitidez. Ofrece ampliación espacial 2× (de 384 × 544 a 768 × 1088, encadenable a 1536 × 2176) e interpolación temporal 2× (de 22 a 39 fotogramas, o de 39 a 73), de forma conjunta o independiente. Está pensado para integrarse en flujos de ComfyUI mediante el nodo ComfyUI-Steppe 1.4.0 o superior.

Es relevante ahora porque permite a los usuarios de MiniMax-H3 aumentar resolución y fluidez de sus generaciones con una latencia muy baja (138 ms en una RTX 5090 para una ampliación conjunta, antes del decodificado del VAE) y sin reentrenar ni volver a muestrear el modelo base de vídeo, que es mucho más costoso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo generativo de latentes basado en flow matching con destilación; opera sobre latentes del VAE de vídeo de MiniMax-H3 (24 canales, compresión espacial 16×) |
| Parámetros totales | 259,9 M (versión 4step); 259,5 M (versión base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de ampliación de latentes, no de texto) |
| Tipos de cuantización | Pesos en bfloat16; estadísticas residuales en float32; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible (modelo de vídeo, no lingüístico) |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | safetensors (bfloat16) con configuración en metadatos |

## Arquitectura y entrenamiento

Steppe-H3-Video es un upscaler generativo que trabaja directamente sobre los latentes del VAE de vídeo de MiniMax-H3, no sobre píxeles. Emplea flow matching con un esquema de muestreo Euler (cuatro pasos uniformes con shift 1 en la versión destilada; 30 pasos con shift 2 en la versión base) y una escala de ruido inicial de 1. La innovación principal es el acondicionamiento de características de alta frecuencia (HFF), un parámetro entre 0 y 1 que fija la cantidad objetivo de detalle fino y nitidez; el valor por defecto -1 selecciona HFF nulo, como en el benchmark.

La versión destilada (259,9 M, 4 pasos) es la más rápida en los ajustes recomendados y acepta la guía como entrada sin pase adicional. La versión base (259,5 M, hasta 200 pasos, 30 por defecto) obtiene el mejor Patch FID y FVD y permite ajustar el sampler y usar classifier-free guidance sobre HFF, a coste de dos pases por paso cuando la guía supera 1. Ambas versiones incorporan estadísticas residuales en float32 y la configuración del modelo en los metadatos. No se detalla en la información disponible el volumen ni la composición del dataset de entrenamiento.

## Capacidades

- Ampliación espacial 2× de latentes de vídeo: una pasada lleva 384 × 544 a 768 × 1088; dos pasadas encadenadas alcanzan 1536 × 2176.
- Interpolación temporal 2× mediante interpolación de latentes: de 22 a 39 fotogramas y de 39 a 73; en el flujo de ejemplo, de 124 a 243 fotogramas.
- Ampliación conjunta espacial y temporal en una sola pasada (por ejemplo, de 22 fotogramas a 256 × 256 hasta 39 fotogramas a 512 × 512).
- Control de nitidez y detalle fino mediante el parámetro HFF (0 a 1).
- Inferencia en cuatro pasos con el modelo destilado por defecto.
- Gestión de VRAM mediante tiling espacial (modos auto, tiled y full), donde cada tesela espacial ve todos los fotogramas de su ventana temporal.
- Integración nativa con ComfyUI a través del nodo ComfyUI-Steppe (versión 1.4.0 o superior) y del nodo Load Steppe Upscaler.
- No soporta tool calling, agentes ni razonamiento multi-step: es un modelo de ampliación de vídeo, no un modelo de lenguaje.

## Casos de uso

- Post-producción de vídeo generado con MiniMax-H3: tomar una generación a 384 × 544 y 16 fps y llevarla a 768 × 1088 y 32 fps en una sola pasada, sin volver a muestrear el modelo base ni redactar un nuevo prompt.
- Restauración de resolución para entregables: encadenar dos pasadas espaciales para obtener 1536 × 2176 a partir de la misma generación, útil cuando se necesita material de mayor tamaño para pantalla o impresión.
- Suavizado de movimiento en clips cortos: activar la interpolación temporal 2× para duplicar la tasa de fotogramas de clips de al menos 22 fotogramas, mejorando la fluidez sin regenerar el vídeo.
- Iteración rápida en ComfyUI: usar el modelo destilado de cuatro pasos dentro del flujo `H3 sampler → Separate AV Latent (video) → Steppe Upscale Latent → VAE Decode` para prototipar variaciones de resolución con latencias de milisegundos en GPU de gama alta.
- Procesado por lotes en pipelines de vídeo: al ser un modelo pequeño (259,9 M) y con tiling configurable, permite ampliar lotes de clips en GPUs de consumo ajustando el modo de teselado para limitar el pico de VRAM.
- Control fino de nitidez en proyectos creativos: ajustar HFF (por ejemplo, 0.95 en el flujo de ejemplo) para fijar el nivel de detalle fino según el estilo deseado, usando la versión base cuando se requiere la mejor calidad de FID/FVD.
- Ampliación de audio y vídeo por separado: el flujo de ejemplo enruta el audio original alrededor del upscaler, de modo que se puede ampliar solo la pista de vídeo y conservar el audio intacto.

## Benchmarks y rendimiento

El autor publica un benchmark sobre 1.000 clips reservados de 50k. Steppe y trilinear reciben 22 fotogramas a 256 × 256 y 12 fps; LBH-123-AI y bilinear reciben los 39 fotogramas a 256 × 256 y 24 fps. Todos los métodos apuntan a 39 fotogramas a 512 × 512 y 24 fps. Patch FID usa teselas nativas de 256 px. La latencia es p95 para un clip en una RTX 5090 y excluye el VAE.

| Solución | Fotogramas de entrada | Patch FID ↓ | FVD ↓ | FVD en alto movimiento ↓ | Latencia p95 | VRAM pico |
|---|---|---|---|---|---|---|
| Steppe | 22 a 256 × 256, 12 fps | No disponible en el texto | No disponible en el texto | No disponible en el texto | No disponible en el texto | No disponible en el texto |
| Trilinear | 22 a 256 × 256, 12 fps | No disponible en el texto | No disponible en el texto | No disponible en el texto | No disponible en el texto | No disponible en el texto |
| LBH-123-AI | 39 a 256 × 256, 24 fps | No disponible en el texto | No disponible en el texto | No disponible en el texto | No disponible en el texto | No disponible en el texto |
| Bilinear | 39 a 256 × 256, 24 fps | No disponible en el texto | No disponible en el texto | No disponible en el texto | No disponible en el texto | No disponible en el texto |

Los valores numéricos de la tabla de benchmark no están incluidos en el texto de la model card proporcionado; solo se referencia la imagen `assets/h3_video_benchmark.png`. El dato de latencia disponible en el texto es que una ampliación conjunta de 22 fotogramas a 256 × 256 hasta 39 fotogramas a 512 × 512 tarda 138 ms en una RTX 5090, antes del decodificado del VAE.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el benchmark excluye el VAE y el pico de VRAM no se detalla en el texto. El modelo tiene 259,9 M de parámetros en bfloat16 (unos 0,5 GB de pesos), por lo que el consumo dominante proviene de los latentes y del VAE de MiniMax-H3.
- GPU recomendadas: RTX 5090 como referencia de latencia en el benchmark (138 ms para la ampliación conjunta). No se documentan otras GPU en la información disponible.
- ¿Cabe en GPU de consumo? Sí, por tamaño del modelo; el factor limitante es la memoria para latentes y VAE. El modo de tiling (auto, tiled, full) permite ajustar el uso de VRAM.
- Opciones de despliegue: ComfyUI con el nodo ComfyUI-Steppe 1.4.0 o superior; los pesos se colocan en `ComfyUI/models/latent_upscale_models/`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un upscaler de latentes de vídeo).
- Latencia y throughput: 138 ms por clip en RTX 5090 para la ampliación conjunta de 22 fotogramas a 256 × 256 hasta 39 fotogramas a 512 × 512, antes del decodificado del VAE, con el modelo destilado de cuatro pasos.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Steppe-H3-Video | 259,9 M (4step) / 259,5 M (base) | Upscaler generativo de latentes para VAE de MiniMax-H3 | 22 a 39 fotogramas; 256 × 256 a 512 × 512 (hasta 1536 × 2176 encadenado) | minimax-h3-community-license-agreement | Hugging Face, ComfyUI-Steppe |
| LBH-123-AI | No disponible | Baseline de ampliación comparado en el benchmark | 39 fotogramas a 256 × 256, 24 fps | No disponible | No disponible |
| Trilinear | No disponible | Baseline de interpolación comparado en el benchmark | 22 fotogramas a 256 × 256, 12 fps | No disponible | No disponible |
| Bilinear | No disponible | Baseline de interpolación comparado en el benchmark | 39 fotogramas a 256 × 256, 24 fps | No disponible | No disponible |

No se dispone de parámetros, licencia ni disponibilidad de los baselines más allá de su inclusión en el benchmark del autor.

## Limitaciones y advertencias

- Solo es compatible con el VAE de vídeo de MiniMax-H3 (24 canales, compresión espacial 16×). No funciona con MiniMax-H3-Image ni con VAEs de Wan, FLUX.2 u otros modelos de vídeo, que requieren un upscaler entrenado para su espacio latente.
- La interpolación temporal requiere al menos 22 fotogramas de entrada; H3 procesa grupos de 17 fotogramas en píxeles.
- La versión base con guía superior a 1 realiza dos pases por paso (compara HFF positivo y negativo), lo que duplica el coste.
- El modelo no genera contenido nuevo ni acepta prompts: amplía latentes existentes, por lo que hereda los artefactos y sesgos del vídeo de entrada generado por MiniMax-H3.
- La licencia es la minimax-h3-community-license-agreement, no una licencia de código abierto estándar; conviene revisar sus términos antes de uso comercial.
- El benchmark publicado por el autor excluye el VAE y usa una única GPU (RTX 5090); los números de latencia y VRAM pueden no trasladarse a otro hardware.
- No se documentan sesgos específicos del modelo ni tasas de alucinación (no aplica en el sentido lingüístico, pero sí la posible amplificación de artefactos del vídeo fuente).
- Los valores numéricos del benchmark no están incluidos en el texto de la model card; solo se referencia la imagen, por lo que no se pueden verificar en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TensorForger/Steppe-H3-Video
- Nodos ComfyUI-Steppe: https://github.com/TensorForger/ComfyUI-Steppe
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- Configuración del modelo: https://huggingface.co/TensorForger/Steppe-H3-Video/blob/main/config.json
- Flujo de ejemplo ComfyUI: https://huggingface.co/TensorForger/Steppe-H3-Video/blob/main/example_workflows/h3_video_steppe_upscale_spatiotemporal.json
- Vídeo comparativo: https://huggingface.co/TensorForger/Steppe-H3-Video/resolve/main/assets/steppe_h3_video_comparison.mp4
- Imagen del benchmark: https://huggingface.co/TensorForger/Steppe-H3-Video/blob/main/assets/h3_video_benchmark.png
