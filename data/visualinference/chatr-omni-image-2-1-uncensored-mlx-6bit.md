# VisualInference/ChatR-Omni-Image-2.1-Uncensored-MLX-6bit

## Resumen

ChatR-Omni-Image-2.1-Uncensored-MLX-6bit es una compilación en formato MLX de 6 bits del modelo de difusión Qwen-Image-2.1, en la que se ha fusionado el adaptador Omni (sin censura) de ChatR Labs sobre el transformer base de Qwen. El resultado es un pipeline completo de generación y edición de imágenes listo para ejecutarse en Macs con chip Apple Silicon a través de la librería mflux. Lo publica el usuario VisualInference como empaquetado no oficial, sin vinculación con ChatR Labs ni con el equipo de Qwen.

El modelo empaqueta el transformer de 7.100 millones de parámetros (extraído del checkpoint BF16 step-90000 de ChatR Labs) y el codificador de texto Qwen3-VL-8B, ambos cuantizados en MLX affine de 6 bits con grupo 64, mientras que el VAE se mantiene sin cuantizar. El repositorio ocupa 14 GB en disco y está pensado para equipos con 32 GB de memoria unificada o más.

Su relevancia radica en ofrecer generación y edición de imágenes sin filtros de contenido en hardware de consumo Apple, con un consumo de memoria de pico medido de 22,3 GB a 1024×1024. La licencia es Qwen Research, lo que restringe el uso a investigación y evaluación, excluyendo explícitamente el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (transformer de 297 tensores) con codificador de texto Qwen3-VL-8B y VAE; empaquetado MLX |
| Parametros totales | 7.100 millones (transformer); codificador de texto Qwen3-VL-8B adicional |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX affine 6 bits (grupo 64) para transformer y text encoder; VAE sin cuantizar. Existen variantes de 8 y 4 bits |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Qwen Research License (no comercial; solo investigación y evaluación) |
| Formato de pesos | Safetensors en formato MLX (librería mflux) |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusión para texto-a-imagen y edición de imágenes construido sobre Qwen-Image-2.1. El transformer de 7.100 millones de parámetros proviene del checkpoint BF16 step-90000 de ChatR Labs, en el que se ha fusionado el adaptador Omni sin censura con fuerza 1.0. La estructura de 297 tensores, las claves y la configuración son idénticas a las del modelo base Qwen-Image-2.1. El codificador de texto es Qwen3-VL-8B, tomado de la revisión `d26bb61231c349cf6b7896fa83353113880e1ba3` del repositorio oficial de Qwen, junto con el VAE, el procesador y el scheduler.

La conversión se realizó con la herramienta `mflux-save -q 6`, que aplica cuantización affine de 6 bits con grupo 64 al transformer y al codificador de texto. El autor verificó que los pesos desquantizados del transformer están mucho más próximos a los pesos fusionados de ChatR Labs que a los pesos originales de Qwen-Image-2.1 (por ejemplo, en la capa `to_q` del bloque 5, un error del 0,75 % frente a Omni y del 29 % frente a los pesos originales en el nivel de 8 bits). No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni el proceso de alineación (RLHF/DPO), ya que la model card no los detalla.

Como innovación destacable, el empaquetado incluye compatibilidad con el LoRA Turbo de 8 pasos de ChatR Labs, destilado para un schedule sin el estiramiento terminal de sigma (`sigma_shift_terminal = None`), que reduce el tiempo de generación aproximadamente 9 veces respecto a la configuración de 35 pasos con CFG.

## Capacidades

- Generación de texto a imagen con resolución de 1024×1024 y configuraciones personalizables de pasos, guidance, prompt negativo, semilla y dimensiones.
- Edición de imágenes mediante el comando `mflux-generate-qwen-2.1-edit`, que acepta rutas de imagen de entrada con `--image-paths`.
- Generación sin censura: el modelo puede producir contenido adulto, según advierte el autor.
- Soporte bilingüe en inglés y chino, tanto en prompts como en texto renderizado dentro de la imagen (el autor valida la ortografía correcta en letreros).
- Modo rápido con el LoRA Turbo de 8 pasos sin CFG, que reduce el tiempo de inferencia de forma drástica.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso, al tratarse de un modelo de difusión y no de un modelo de lenguaje conversacional.
- No se documentan capacidades de audio ni de visión más allá del uso del codificador Qwen3-VL para procesar el prompt textual.

## Casos de uso

- Generación de imágenes de producto para catálogos de comercio electrónico: el modelo produce renders coherentes de objetos (el autor valida una taza de cerámica azul sobre mesa de madera) con control de iluminación y composición mediante prompt, adecuado para prototipado rápido en Macs de estudio.
- Edición de imágenes en flujos de diseño gráfico: la variante `mflux-generate-qwen-2.1-edit` permite modificar imágenes existentes pasando rutas de entrada, útil para retoques iterativos sin salir del entorno Apple Silicon.
- Creación de material visual para investigación sobre modelos sin censura: el modelo permite estudiar el comportamiento de difusión sin filtros de contenido en entornos controlados de laboratorio, siempre dentro de los límites de la licencia de investigación.
- Renderizado de carteles y letreros con texto: el autor verifica que las tres variantes de cuantización escriben correctamente el texto de los letreros, lo que lo hace apto para pruebas de tipografía generada.
- Prototipado rápido en estudios pequeños con hardware Apple: con 22,3 GB de pico de memoria y unos 85 segundos por imagen de 1024² con el LoRA Turbo en un M4 Pro, un Mac de 32 GB o más puede ejecutar el pipeline de forma local sin GPU dedicada.
- Evaluación comparativa de técnicas de cuantización: al existir variantes de 8, 6 y 4 bits con métricas de PSNR publicadas, sirve como caso de estudio para medir el impacto de la cuantización en la calidad de imagen generada.
- Generación de imágenes de referencia para investigación en visión por computador: útil para crear datasets sintéticos de evaluación en inglés y chino, con la advertencia de que el contenido puede ser inapropiado para según qué contextos.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar de calidad de imagen (FID, CLIP score, etc.) en la información disponible. Sí incluye métricas internas de fidelidad y velocidad:

| Metrica | Valor |
|---|---|
| Error relativo de pesos vs transformer BF16 (3 capas muestreadas) | 2,3 % |
| PSNR medio vs render de 8 bits con la misma semilla | 22,1 dB |
| Tiempo por imagen, LoRA Turbo 8 pasos, guidance 1.0 (M4 Pro 48 GB) | ~85 s |
| Tiempo por imagen, 35 pasos, CFG real 5.0 (M4 Pro 48 GB) | ~700 s |
| Memoria MLX de pico a 1024² (CLI) | 22,3 GB |
| Tiempo por pasada del transformer a 1024² | ~10 s |

El autor indica que estas cifras provienen de seis imágenes por variante y no constituyen un benchmark de calidad de imagen. Para el benchmark del modelo fuente, remite al archivo BENCHMARK.md de ChatR Labs.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 22,3 GB de pico con MLX a 1024×1024 en esta variante de 6 bits (8 bits: 23,3 GB; 4 bits: 20,6 GB). En 1024² el pico lo determinan las activaciones de atención, no los pesos.
- Equipos recomendados: Macs con Apple Silicon y 32 GB o más de memoria unificada; el autor mide en un M4 Pro de 48 GB.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.) porque el formato es MLX y está diseñado para Apple Silicon; no se documenta soporte para CUDA.
- Opciones de despliegue: librería mflux (versión 0.24.0 o superior) con los comandos `mflux-generate-qwen-2.1` y `mflux-generate-qwen-2.1-edit`, o mediante API de Python con `QwenImage21` y `ModelConfig`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: unos 85 s por imagen con el LoRA Turbo de 8 pasos y unos 700 s con 35 pasos y CFG 5.0 en un M4 Pro de 48 GB. Chips más nuevos y grandes son mucho más rápidos según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ChatR-Omni-Image-2.1-Uncensored-MLX-6bit | 7,1 B (transformer) + Qwen3-VL-8B | No disponible | Qwen Research (no comercial) | Hugging Face, formato MLX | Variante de 6 bits; 14 GB; ~85 s/imagen con Turbo LoRA |
| ChatR-Omni-Image-2.1-Uncensored-MLX-8bit | 7,1 B (transformer) + Qwen3-VL-8B | No disponible | Qwen Research (no comercial) | Hugging Face, formato MLX | Referencia de calidad; 17 GB; 23,3 GB de pico |
| ChatR-Omni-Image-2.1-Uncensored-MLX-4bit | 7,1 B (transformer) + Qwen3-VL-8B | No disponible | Qwen Research (no comercial) | Hugging Face, formato MLX | 9,9 GB; 20,6 GB de pico; PSNR 16,4 dB vs 8 bits |
| Qwen-Image-2.1 (base) | No disponible | No disponible | No disponible en la información | Hugging Face | Modelo original sin el adaptador Omni; licencia y especificaciones no detalladas en la información proporcionada |

No se dispone de información sobre otros modelos de difusión comparables (por ejemplo, de otras familias) en la documentación aportada.

## Limitaciones y advertencias

- Contenido sin censura: el modelo puede generar material adulto o inapropiado; el usuario es responsable de su uso y del cumplimiento legal en su jurisdicción.
- Licencia Qwen Research: uso exclusivamente no comercial, limitado a investigación y evaluación; no se permite uso comercial sin autorización adicional.
- Empaquetado no oficial: no está afiliado a ChatR Labs ni al equipo de Qwen; la calidad y el soporte dependen del publicador VisualInference.
- Idiomas limitados a inglés y chino; no se documenta soporte para castellano ni otras lenguas.
- La cuantización de 6 bits introduce un error relativo de pesos del 2,3 % y un PSNR de 22,1 dB frente a la variante de 8 bits, con pequeñas variaciones de detalle y color.
- No se ejecutó un render de referencia BF16 completo (requiere unos 46 GB de memoria), por lo que la variante de 8 bits se usa como referencia de calidad.
- Las métricas de fidelidad provienen de seis imágenes por variante y no constituyen un benchmark exhaustivo de calidad de imagen.
- Riesgo de alucinación visual y de incoherencias en composiciones complejas, no cuantificado en la información disponible.
- Sin soporte documentado para CUDA ni para GPUs dedicadas; el despliegue está restringido a Apple Silicon con mflux.
- No se documentan sesgos específicos del modelo ni del adaptador Omni.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VisualInference/ChatR-Omni-Image-2.1-Uncensored-MLX-6bit
- Modelo base cuantizado: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo original Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Variante de 8 bits: https://huggingface.co/VisualInference/ChatR-Omni-Image-2.1-Uncensored-MLX-8bit
- Variante de 4 bits: https://huggingface.co/VisualInference/ChatR-Omni-Image-2.1-Uncensored-MLX-4bit
- LoRA Turbo de 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
- Benchmark del modelo fuente: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/blob/main/BENCHMARK.md
- Repositorio mflux: https://github.com/mflux-community/mflux
