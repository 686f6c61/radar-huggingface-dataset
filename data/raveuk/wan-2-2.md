# rAVEUK/Wan-2.2

## Resumen

Wan 2.2 es una familia de modelos de difusión para generación y edición de vídeo desarrollada originalmente por Alibaba (Wan-AI) y ampliada con variantes de terceros como alibaba-pai (serie Fun) y nvidia (ChronoEdit). Este repositorio concreto, publicado por el usuario rAVEUK, no es un modelo nuevo: es un repackaging de los pesos originales en formato single-file safetensors listos para cargar directamente en ComfyUI, lo que elimina la necesidad de descargar y convertir los checkpoints originales en formato Diffusers.

El paquete cubre prácticamente todo el ecosistema Wan 2.2: text-to-video (T2V), image-to-video (I2V), first-last-frame-to-video, speech-to-video (S2V) con audio, animación (Animate), control de cámara, inpainting, VACE (control de vídeo) y edición de imagen con ChronoEdit. Incluye además los text encoders UMT5-XXL, los VAE y las LoRAs de destilación de lightx2v para generación en 4 pasos.

La relevancia práctica es alta para quien trabaje con ComfyUI: el repo agrupa en un único lugar todos los ficheros necesarios (modelos de difusión en bf16/fp16/fp8/int8, LoRAs, encoders y VAE) con una estructura de carpetas explícita y enlaces a los workflows oficiales. El tamaño total del repositorio es de 734,3 GB, lo que refleja que contiene múltiples variantes y cuantizaciones de cada modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelos de difusión (DiT) para vídeo e imagen; familia Wan 2.2 con variantes 14B y 5B, más ChronoEdit 14B |
| Parámetros totales | 14B (variantes principales) y 5B (variantes TI2V, Fun Control, Fun InP); ChronoEdit 14B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusión, no de lenguaje) |
| Tipos de cuantización | bf16, fp16, fp8_scaled, int8 (convrot) |
| Idiomas soportados | no disponible (prompts vía UMT5-XXL, multilingüe por el encoder) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (single-file, compatible con ComfyUI) |

## Arquitectura y entrenamiento

El paquete agrupa checkpoints de difusión basados en arquitecturas transformer (DiT) propias de la familia Wan 2.2. Las variantes de 14B se distribuyen en pares high-noise / low-noise, un esquema de dos etapas de ruido que mejora la coherencia temporal en vídeo. Las variantes de 5B (TI2V, Fun Control, Fun InP) son modelos más compactos orientados a generación texto-imagen-vídeo y a tareas de control e inpainting. ChronoEdit 14B añade edición de imagen.

El text encoder es UMT5-XXL (disponible en fp16, fp8_scaled e int8), y se incluyen dos VAE (wan2.2_vae y wan_2.1_vae). Para S2V (speech-to-video) se usa wav2vec2_large_english_fp16 como encoder de audio. Las LoRAs de lightx2v permiten destilación a 4 pasos, reduciendo drásticamente el número de pasos de inferencia. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento ni la composición del dataset; el repositorio es un repackaging y no incluye esa documentación.

## Capacidades

- Generación de vídeo a partir de texto (T2V) con variantes 14B y 5B.
- Generación de vídeo a partir de imagen (I2V) con pares high/low noise en 14B.
- Generación de vídeo a partir de primer y último fotograma (first-last-frame to video).
- Speech-to-video (S2V): generación de vídeo guiada por audio usando wav2vec2 como encoder.
- Animación de personajes (Wan2.2-Animate 14B) con LoRA de relighting.
- Control de cámara (Fun Camera Control, 14B).
- Control de vídeo (VACE Fun 14B) para guiar la generación con señales de control.
- Inpainting de vídeo (Fun InP, 14B y 5B).
- Edición de imagen (ChronoEdit 14B) con LoRA de destilación.
- Generación acelerada en 4 pasos mediante LoRAs lightx2v.
- No dispone de tool calling ni capacidades de agente: es un modelo generativo de medios, no un LLM.

## Casos de uso

- Producción de vídeo publicitario: usar T2V 14B para generar clips base a partir de descripciones textuales y refinar con I2V para mantener consistencia de producto entre planos.
- Animación de retratos para contenido corporativo: S2V con wav2vec2 permite sincronizar un vídeo de un presentador con una locución grabada, útil para formación y marketing.
- Previsualización de storyboards: first-last-frame-to-video genera la transición entre dos fotogramas clave, acelerando la validación creativa antes del rodaje.
- Postproducción e inpainting: Fun InP elimina objetos no deseados o rellena regiones en secuencias de vídeo existentes sin rehacer el plano completo.
- Control de cámara virtual: Fun Camera Control permite definir movimientos de cámara (dolly, paneo) sobre una escena generada, útil en previsualización de VFX.
- Edición de imagen en pipelines de diseño: ChronoEdit 14B con su LoRA de destilación permite ediciones rápidas en 4 pasos sobre imágenes, integrable en flujos de ComfyUI.
- Prototipado rápido con las variantes 5B: para equipos con GPUs de menor VRAM, TI2V 5B y Fun Control 5B permiten iterar con menor coste computacional antes de pasar a 14B.
- Generación acelerada en producción: las LoRAs lightx2v de 4 pasos reducen el tiempo de inferencia, adecuadas para entornos donde la latencia importa más que la calidad máxima.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los checkpoints de 14B en bf16/fp16 requieren del orden de 28 GB solo para pesos, más activaciones y VAE; en fp8_scaled bajan a aproximadamente 14-16 GB de pesos. Las variantes 5B en bf16 ocupan unos 10 GB de pesos.
- GPU recomendadas: A100 80 GB o H100 para las variantes 14B en precisión completa y secuencias largas; RTX 4090 (24 GB) viable para 14B en fp8_scaled o para 5B en bf16; RTX 3090/4080 para 5B.
- En GPU de consumo: las variantes 5B y los 14B en fp8 caben en tarjetas de 24 GB; las variantes int8 convrot reducen aún más el requisito.
- Despliegue: ComfyUI es el entorno objetivo (estructura de carpetas y workflows oficiales incluidos). No se documentan en la información proporcionada otros runners como vLLM, TGI o llama.cpp, que en cualquier caso no aplican a modelos de difusión.
- Latencia y throughput: no disponibles. Las LoRAs lightx2v de 4 pasos están pensadas para reducir el número de pasos de muestreo, lo que disminuye el tiempo de inferencia frente a configuraciones de más pasos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wan 2.2 (este repo) | 14B / 5B | Difusión vídeo/imagen | Apache 2.0 | Hugging Face, ComfyUI |
| Wan 2.1 | no disponible en la información | Difusión vídeo | Apache 2.0 (según repo original) | Hugging Face |
| ChronoEdit 14B (nvidia) | 14B | Edición de imagen | no disponible en la información | Hugging Face |
| Modelos de vídeo propietarios (p. ej. Sora, Veo) | no disponible | Difusión vídeo | Propietaria | API cerrada |

La comparación cuantitativa de rendimiento con alternativas no está disponible en la información proporcionada. La ventaja diferencial de este repositorio frente a los checkpoints originales es la integración directa en ComfyUI y la inclusión de todas las variantes y LoRAs en un solo lugar.

## Limitaciones y advertencias

- Este repositorio es un repackaging de terceros (usuario rAVEUK), no el repositorio oficial; la autoría y el soporte corresponden a los repositorios originales enlazados.
- El tamaño de 734,3 GB implica un coste de almacenamiento y descarga considerable; conviene descargar solo las variantes necesarias.
- Los modelos de difusión pueden generar contenido sesgado o estereotipado según los datos de entrenamiento; no se documenta la composición del dataset en la información disponible.
- Riesgo de artefactos y alucinaciones visuales (fotogramas incoherentes, deformaciones) inherente a la generación de vídeo; requiere revisión humana en producción.
- El soporte de idiomas no está documentado; los prompts dependen del text encoder UMT5-XXL.
- Aunque la licencia es Apache 2.0, conviene verificar las licencias de los repositorios originales y de las LoRAs de terceros (lightx2v) antes de uso comercial.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento multi-paso.
- Las cifras de VRAM y latencia son estimaciones basadas en el tamaño de los pesos; no se han publicado mediciones oficiales en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rAVEUK/Wan-2.2
- Wan2.2-Animate-14B: https://huggingface.co/Wan-AI/Wan2.2-Animate-14B
- Wan2.2-I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Wan2.2-S2V-14B: https://huggingface.co/Wan-AI/Wan2.2-S2V-14B
- Wan2.2-T2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- ChronoEdit-14B-Diffusers (nvidia): https://huggingface.co/nvidia/ChronoEdit-14B-Diffusers
- Fun-A14B-Control-Camera: https://huggingface.co/alibaba-pai/Wan2.2-Fun-A14B-Control-Camera
- Fun-A14B-Control: https://huggingface.co/alibaba-pai/Wan2.2-Fun-A14B-Control
- Fun-5B-Control: https://huggingface.co/alibaba-pai/Wan2.2-Fun-5B-Control
- Fun-5B-InP: https://huggingface.co/alibaba-pai/Wan2.2-Fun-5B-InP
- Fun-A14B-InP: https://huggingface.co/alibaba-pai/Wan2.2-Fun-A14B-InP
- VACE-Fun-A14B: https://huggingface.co/alibaba-pai/Wan2.2-VACE-Fun-A14B
- Distill-Loras (lightx2v): https://huggingface.co/lightx2v/Wan2.2-Distill-Loras
- Ejemplos ComfyUI Wan 2.2: https://comfyanonymous.github.io/ComfyUI_examples/wan22/
- Workflows oficiales: https://github.com/Comfy-Org/workflow_templates
