# VisualInference/ChatR-Omni-Image-2.1-Uncensored-MLX-8bit

## Resumen

ChatR-Omni-Image-2.1-Uncensored-MLX-8bit es una conversión a MLX de 8 bits del modelo de difusión Qwen-Image-2.1 con el adaptador Omni de ChatR Labs fusionado a fuerza 1.0. Lo publica el usuario VisualInference como pipeline completo para mflux, pensado para ejecutarse en Macs con Apple Silicon. El modelo cubre dos tareas: generación de imagen a partir de texto (text-to-image) y edición de imágenes existentes (image editing), con un transformer de 7.1B parámetros y un codificador de texto Qwen3-VL-8B.

El modelo base es la versión "uncensored" de ChatR Labs, que elimina los filtros de contenido del Qwen-Image-2.1 original y puede generar contenido adulto. Esta conversión concreta aplica cuantización afín MLX de 8 bits (grupo 64) al transformer y al codificador de texto, dejando el VAE sin cuantizar. El resultado ocupa 17 GB en disco y está diseñado para Macs con 32 GB de memoria unificada o más.

La relevancia de esta ficha es doble: por un lado, demuestra el ecosistema incipiente de inferencia de modelos de difusión grandes en hardware Apple mediante MLX y mflux; por otro, ilustra los compromisos de fidelidad y velocidad entre tiers de cuantización (8, 6 y 4 bits) medidos sobre el mismo modelo. La licencia es Qwen Research, de uso exclusivamente no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (Qwen-Image-2.1) con codificador de texto Qwen3-VL-8B y VAE |
| Parametros totales | 7.1B (transformer); codificador de texto Qwen3-VL-8B adicional |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 8-bit (group 64) en transformer y text encoder; VAE sin cuantizar. Existen tiers 6-bit y 4-bit |
| Idiomas soportados | en, zh |
| Licencia | qwen-research (other); solo uso no comercial (investigacion y evaluacion) |
| Formato de pesos | safetensors (MLX), libreria mflux |
| Tamano en disco | 17 GB (tier 8-bit); repo de 18.5 GB |
| Pipeline | text-to-image e image-editing |
| Hardware objetivo | Apple Silicon, Mac con 32 GB o mas |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión de 7.1B parámetros con layout de 297 tensores, idéntico en claves y configuración al Qwen-Image-2.1 original. Sobre esa base, ChatR Labs fusionó su adaptador Omni (transformer BF16 en el step 90000) a fuerza 1.0, dando lugar a la variante "uncensored". El pipeline completo incluye un codificador de texto Qwen3-VL-8B, un VAE y el scheduler, tomados de Qwen/Qwen-Image-2.1 en la revisión d26bb61231c349cf6b7896fa83353113880e1ba3.

La conversión a MLX se realizó con `mflux-save -q 8`, que aplica cuantización afín de 8 bits con grupo 64 al transformer y al codificador de texto. El autor verificó la fidelidad comparando los pesos desquantizados: en la capa `to_q` del bloque 5, el error relativo frente a los pesos Omni fusionados es del 0.75%, mientras que frente a los pesos stock de Qwen-Image-2.1 es del 29%. No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO en la información proporcionada. ChatR Labs publica un BENCHMARK.md propio del modelo fuente, pero sus cifras no se reproducen aquí.

## Capacidades

- Generación de imágenes a partir de descripciones textuales (text-to-image) con resolución de 1024 × 1024 en los ejemplos documentados.
- Edición de imágenes existentes mediante `mflux-generate-qwen-2.1-edit` y el parámetro `--image-paths`.
- Generación de texto renderizado dentro de la imagen: los renders de validación escribieron correctamente el texto de un cartel.
- Contenido sin censura, incluido material adulto, por el fusionado del adaptador Omni.
- Soporte de CFG (classifier-free guidance) real con escala 5.0 y negative prompt.
- Compatibilidad con el Turbo LoRA de 8 pasos de ChatR Labs, que permite muestrear sin CFG.
- Idiomas de prompt: inglés y chino.
- No se documenta soporte de tool calling, agentes ni multi-step reasoning; no aplica a un modelo de difusión.

## Casos de uso

- Generación de imágenes de producto para catálogos de comercio electrónico: el prompt de ejemplo del autor (una taza de cerámica azul sobre mesa de madera junto a una ventana, luz matinal suave) ilustra el flujo típico de fotografía de producto con 35 pasos y CFG 5.0.
- Edición de imágenes en local en un Mac: con `mflux-generate-qwen-2.1-edit` y `--image-paths` se pueden modificar imágenes existentes sin enviar datos a la nube, lo que resulta adecuado para material sensible.
- Prototipado rápido de conceptos visuales: con el Turbo LoRA de 8 pasos, cada imagen tarda unos 85 segundos en un M4 Pro, lo que permite iterar sobre variaciones de un concepto en una sesión de trabajo.
- Investigación sobre cuantización de modelos de difusión: los tres tiers (8, 6 y 4 bits) permiten estudiar el impacto de la cuantización en PSNR y error de pesos con el mismo pipeline.
- Creación de contenido editorial o artístico sin restricciones de filtros, siempre que se respete la legislación local y la licencia no comercial.
- Evaluación de pipelines MLX/mflux en Apple Silicon: sirve como referencia para medir memoria pico (23.3 GB a 1024²) y tiempos por pasada del transformer (unos 10 segundos) en chips M-series.
- Docencia y demostraciones de difusión en hardware de consumo: un Mac con 32 GB puede ejecutar el tier 8-bit sin GPU dedicada.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad y memoria en un M4 Pro (48 GB), mflux 0.24.0, MLX 0.32.5, a 1024 × 1024:

| Configuracion | Tiempo por imagen |
|---|---:|
| Turbo LoRA, 8 pasos, guidance 1.0 | ~85 s |
| 35 pasos, CFG real 5.0 | ~700 s |

Memoria pico de MLX con la CLI a 1024²: 23.3 GB para el tier 8-bit, 22.3 GB para 6-bit y 20.6 GB para 4-bit. El autor señala que en 1024² el pico lo determinan las activaciones de atención, no los pesos. Cada pasada del transformer tarda unos 10 segundos en esa máquina en todos los tiers; la cuantización ahorra memoria, no tiempo.

Fidelidad entre tiers (tres prompts, dos semillas, Turbo LoRA de 8 pasos; el tier 8-bit también a 35 pasos con CFG 5.0):

| Tier | Tamano | Error relativo de pesos vs transformer BF16 (3 capas) | PSNR medio vs render 8-bit (misma semilla) |
|---|---:|---:|---:|
| 8-bit | 17 GB | 0.75% | referencia |
| 6-bit | 14 GB | 2.3% | 22.1 dB |
| 4-bit | 9.9 GB | 9.4% | 16.4 dB |

No se ejecutó un render BF16 de referencia completo (requiere unos 46 GB de memoria, más de la disponible en la máquina de prueba), por lo que el tier 8-bit actúa como referencia. El autor advierte que estas cifras provienen de seis imágenes por tier y no constituyen un benchmark de calidad de imagen. El benchmark propio del modelo fuente está en el BENCHMARK.md de ChatR Labs, no incluido en esta información.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 23.3 GB de pico MLX a 1024² para el tier 8-bit; 22.3 GB para 6-bit; 20.6 GB para 4-bit.
- Mac recomendado: Apple Silicon con 32 GB o más para el tier 8-bit; los tiers 6-bit y 4-bit reducen el requisito de disco (14 GB y 9.9 GB) y algo de memoria.
- Medición de referencia: M4 Pro con 48 GB, mflux 0.24.0, MLX 0.32.5.
- No cabe en GPUs de consumo x86 convencionales mediante este pipeline: está empaquetado específicamente para MLX y Apple Silicon.
- Opciones de despliegue: CLI `mflux-generate-qwen-2.1` y `mflux-generate-qwen-2.1-edit`, o la API Python de mflux (`QwenImage21`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: unos 85 s por imagen con Turbo LoRA de 8 pasos y unos 700 s con 35 pasos y CFG; unos 10 s por pasada del transformer a 1024² en el M4 Pro de referencia. Chips más nuevos y grandes son mucho más rápidos según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ChatR-Omni-Image-2.1-Uncensored-MLX-8bit (este) | 7.1B transformer + Qwen3-VL-8B | no disponible | qwen-research, no comercial | Hugging Face, MLX/mflux | 17 GB, 23.3 GB pico, ~85 s/imagen con Turbo LoRA |
| Qwen/Qwen-Image-2.1 (stock) | 7.1B transformer | no disponible | qwen-research | Hugging Face | Base sin adaptador Omni; filtros de contenido activos; pesos de referencia para comparar fidelidad |
| chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized | 7.1B transformer | no disponible | no disponible en esta información | Hugging Face | Modelo fuente del que deriva esta conversión; incluye BENCHMARK.md propio |
| VisualInference/ChatR-Omni-Image-2.1-Uncensored-MLX-6bit y -4bit | 7.1B transformer | no disponible | qwen-research | Hugging Face | Mismo pipeline con menor huella (14 GB y 9.9 GB) y menor fidelidad (22.1 dB y 16.4 dB PSNR) |

No se dispone de datos de benchmarks de calidad de imagen comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: puede generar contenido adulto. El usuario es responsable del uso y del cumplimiento legal en su jurisdicción.
- Licencia Qwen Research: uso exclusivamente no comercial (investigación y evaluación). No apto para producción comercial sin licencia adicional.
- Es una conversión no oficial: el autor no está afiliado a ChatR Labs ni al equipo de Qwen.
- Fidelidad limitada por la cuantización: 0.75% de error relativo de pesos en el tier 8-bit frente al BF16, con PSNR de 22.1 dB en 6-bit y 16.4 dB en 4-bit respecto al 8-bit. No se ejecutó referencia BF16 completa.
- Las mediciones de calidad provienen de seis imágenes por tier y no constituyen un benchmark formal.
- Idiomas de prompt limitados a inglés y chino.
- Solo Apple Silicon: no hay pesos GGUF ni soporte para GPUs NVIDIA/AMD documentado en esta información.
- El Turbo LoRA requiere desactivar el sigma shift terminal (`sigma_shift_terminal = None`), algo que la CLI no expone; hay que usar la API Python.
- Riesgo de alucinación visual y de errores en texto renderizado fuera de los casos validados; los resultados de validación no garantizan coherencia en todos los prompts.
- No se documentan sesgos específicos del modelo en la información disponible.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/VisualInference/ChatR-Omni-Image-2.1-Uncensored-MLX-8bit
- Tier 6-bit: https://huggingface.co/VisualInference/ChatR-Omni-Image-2.1-Uncensored-MLX-6bit
- Tier 4-bit: https://huggingface.co/VisualInference/ChatR-Omni-Image-2.1-Uncensored-MLX-4bit
- Modelo base (ChatR Labs): https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Benchmark del modelo fuente: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized/blob/main/BENCHMARK.md
- Turbo LoRA de 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
- Modelo original Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio mflux: https://github.com/mflux-community/mflux
