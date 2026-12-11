# shayanth/Qwen-Image-2.1-Turbo-Quantized

## Resumen

Qwen-Image-2.1-Turbo-Quantized es un paquete de cuantizaciones del modelo de generacion de imagenes Qwen-Image-2.1-Turbo, publicado por el usuario shayanth (bajo el paraguas del proyecto abenzerps). El modelo base es un sistema text-to-image de aproximadamente 7.115 millones de parametros (7B), desarrollado originalmente por el equipo Qwen de Alibaba, y esta disenado para generar imagenes de alta resolucion (1024x1024) con un regimen de muestreo "turbo" de solo 8 pasos de denoising y CFG = 1.

El repositorio no contiene un modelo nuevo, sino un conjunto de pesos ya cuantizados en multiples formatos: GGUF (Q4_0, Q4_K_M, Q5_K_M, Q6_K, Q8_0), safetensors en FP8, INT8 ConvRot y NVFP4, y variantes MLX de 4, 6 y 8 bits. Ademas incluye los modelos auxiliares necesarios para su uso en ComfyUI: un text encoder Qwen3-VL de 8B (en BF16 e INT8) y el VAE del modelo. El objetivo es hacer viable la inferencia del modelo base en hardware de consumo, reduciendo el peso del difusor desde los ~7 GB en FP8 hasta los ~4,1 GB en Q4_0.

Su relevancia actual radica en la popularizacion de flujos de generacion de imagen locales: ComfyUI, stable-diffusion.cpp y MLX/MFLUX son los destinos principales de estas cuantizaciones. La licencia qwen-research del modelo base condiciona fuertemente su uso comercial, un punto critico que se detalla mas abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de imagen (text-to-image); detalles internos de la arquitectura no disponibles |
| Parametros totales | 7.115.124.736 (~7,1B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | GGUF: Q4_0, Q4_K_M, Q5_K_M, Q6_K, Q8_0; safetensors: FP8, INT8 ConvRot, NVFP4; MLX: 4-bit, 6-bit, 8-bit |
| Idiomas soportados | no disponible (el prompt se procesa mediante el text encoder Qwen3-VL 8B) |
| Licencia | qwen-research (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF y safetensors (incluye variantes MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen-Image-2.1-Turbo: no se especifica si emplea un transformer de difusion (DiT), un UNet o una variante hibrida, ni se documentan el numero de tokens de entrenamiento, la composicion del dataset o si hubo etapas de RLHF/DPO. Lo que si se conoce es el pipeline de inferencia: un text encoder Qwen3-VL de 8B procesa el prompt, un modelo de difusion de ~7,1B parametros realiza el denoising y un VAE (0,68 GB en BF16) decodifica el latente en imagen final.

La innovacion destacable es el regimen "turbo": 8 pasos de denoising con CFG = 1 y un schedule de sigma oficial (recomendado Euler). Esto reduce drasticamente el coste computacional frente a los 20-50 pasos tipicos de los modelos de difusion convencionales. El autor indica que una generacion de 1024x1024 tarda aproximadamente 10-20 segundos en GPU tras el warm-up, dependiendo del hardware. No se documentan tecnicas como decodificacion especulativa ni attention linear, que no aplican de forma directa a este tipo de modelo.

## Capacidades

- Generacion de imagenes text-to-image a 1024x1024 con 8 pasos de denoising y CFG = 1.
- Generacion sin filtro de seguridad integrado: el modelo base no aplica safety checker ni content filter, segun el autor.
- Procesamiento de prompts mediante el text encoder Qwen3-VL 8B, que aporta comprension multimodal del texto de entrada.
- Compatibilidad con ComfyUI mediante la plantilla oficial "Qwen Image 2.1 Turbo - Text to Image".
- Ejecucion en runtime de linea de comandos mediante stable-diffusion.cpp (GGUF y safetensors compatibles).
- Ejecucion en ecosistema Apple Silicon mediante MLX/MFLUX con variantes de 4, 6 y 8 bits.
- Soporte de cuantizacion NVFP4 para GPUs Blackwell con aceleracion de punto flotante de 4 bits.
- No se documentan capacidades de edicion de imagen, inpainting, controlnet ni generacion de video.

## Casos de uso

- Generacion de ilustraciones y concept art en local: con Q4_K_M (~4,4 GB) o Q4_0 (~4,1 GB) el difusor cabe en GPUs de consumo, permitiendo iterar prompts a 1024x1024 en 10-20 segundos sin depender de servicios en la nube.
- Prototipado rapido de assets para videojuegos o interfaces: el regimen de 8 pasos y CFG 1 permite generar variantes de un mismo concepto manteniendo la semilla fija, lo que facilita la comparacion controlada de resultados.
- Integracion en pipelines de ComfyUI: la plantilla oficial y los modelos auxiliares empaquetados (text encoder y VAE) permiten montar un flujo reproducible con loaders estandar (`UNETLoader`, text encoder y VAE) sin configuracion adicional.
- Despliegue en Apple Silicon: las variantes MLX de 4 bits (~4,0 GB) permiten ejecutar el modelo en Macs con memoria unificada mediante MFLUX, util para estudios de diseno que trabajan en macOS.
- Generacion por lotes en servidores con GPU Blackwell: la variante NVFP4 (~4,2 GB) aprovecha la aceleracion de FP4 para aumentar el throughput en entornos con multiples peticiones.
- Experimentacion e investigacion sobre cuantizacion de modelos de difusion: el repositorio ofrece el mismo modelo en ocho formatos distintos, lo que permite medir el impacto de la cuantizacion en la calidad visual con condiciones controladas.
- Generacion de contenido sin restricciones en entornos de investigacion controlados: al no incluir safety checker, requiere politicas de uso y moderacion propias por parte del operador.

## Benchmarks y rendimiento

El autor incluye una imagen de comparacion de benchmarks (`assets/Qwen-Image-2.1-Benchmark.png`) en la model card, pero no se proporcionan los valores numericos en la informacion disponible. No se han publicado resultados de benchmarks en la informacion disponible.

| Benchmark | Resultado | Comparativa |
|---|---|---|
| Datos numericos (MMLU, etc.) | no disponible | no disponible |
| Tiempo de generacion 1024x1024 | ~10-20 s en GPU tras warm-up | depende del hardware |

## Requisitos de hardware

- VRAM estimada para el difusor: ~4,1 GB (Q4_0), ~4,4 GB (Q4_K_M), ~5,4 GB (Q5_K_M), ~6,3 GB (Q6_K), ~7,7 GB (Q8_0), ~7,1 GB (FP8), ~4,2 GB (NVFP4), ~4,0 GB (MLX 4-bit).
- VRAM adicional para el text encoder: ~9,35 GB en INT8 o ~17,53 GB en BF16; mas ~0,68 GB del VAE. En la practica, el pico de memoria lo domina el text encoder si se carga en BF16.
- GPU recomendadas: H100 o A100 para maxima comodidad con el text encoder en BF16; RTX 4090 (24 GB) permite cargar el flujo completo con text encoder INT8; GPUs Blackwell para aprovechar NVFP4.
- Cabe en GPU de consumo: si, con cuantizaciones Q4/Q5 y text encoder INT8; una RTX 3060 de 12 GB o superior es suficiente para el difusor, aunque el margen depende de como se gestione el text encoder.
- Opciones de despliegue: ComfyUI (GGUF o safetensors), stable-diffusion.cpp (linea de comandos), MLX/MFLUX en Apple Silicon.
- Latencia y throughput: ~10-20 segundos por imagen 1024x1024 en GPU tras el warm-up, segun el autor; no se proporcionan cifras de throughput por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-Image-2.1-Turbo (base) | ~7,1B | 1024x1024, 8 pasos | qwen-research | Hugging Face (Qwen) |
| Qwen-Image-2.1-Turbo-Quantized (este) | ~7,1B | 1024x1024, 8 pasos | qwen-research | Hugging Face (shayanth) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria (generacion de imagen turbo de ~7B) en la informacion proporcionada, por lo que no se puede establecer una comparativa de rendimiento fiable.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial; es imprescindible revisar los terminos exactos antes de cualquier despliegue en produccion.
- Ausencia de safety checker: el modelo base no incorpora filtro de contenido, lo que traslada toda la responsabilidad de moderacion al operador y aumenta el riesgo de generar contenido inapropiado.
- Riesgo de alucinacion visual: como todo modelo generativo de imagen, puede producir artefactos, incoherencias anatomicas o texto mal renderizado en la imagen.
- Idiomas: no se documentan los idiomas soportados por el text encoder Qwen3-VL 8B; el rendimiento con prompts en castellano no esta verificado en la informacion disponible.
- Dependencia del text encoder: el uso en BF16 exige ~17,5 GB adicionales, lo que puede superar la VRAM de GPUs de consumo si no se opta por la variante INT8.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion comunitaria ni de que las cuantizaciones hayan sido verificadas por terceros.
- El autor del repositorio (shayanth) no es el desarrollador original del modelo; la calidad de las cuantizaciones no esta respaldada por Qwen.
- Compatibilidad de NVFP4 limitada a hardware Blackwell; en GPUs anteriores no es utilizable.
- No se documentan sesgos especificos del modelo en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shayanth/Qwen-Image-2.1-Turbo-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Repositorio del autor (GitHub): https://github.com/abenzerps
- Solicitud de modelos (autor): https://abenzerps.com/request-a-model/
- ComfyUI: https://github.com/Comfy-Org/ComfyUI
- Plantilla oficial de flujo de trabajo: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_qwen_image_2_1_turbo_t2i.json
