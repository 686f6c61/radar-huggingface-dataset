# OSMIA/OSM-IA-gemma-4-31B-it

## Resumen

OSM-IA-gemma-4-31B-it es un reupload del modelo google/gemma-4-31B-it, publicado por el usuario OSMIA en Hugging Face. Se trata de la variante densa de 31B de la familia Gemma 4 de Google DeepMind, instruction-tuned y con capacidad multimodal de entrada (texto e imagen) y salida de texto. El repositorio ocupa 62,6 GB y contiene 31.273.088.876 parámetros en formato safetensors, con licencia Apache 2.0.

Gemma 4 introduce una ventana de contexto de hasta 256K tokens en los modelos medianos y grandes, soporte multilingüe en más de 140 idiomas, modos de razonamiento configurables (etiquetas think) y soporte nativo de function calling y rol system. La variante de 31B está orientada a estaciones de trabajo y GPUs de consumo de gama alta, y en el caso de este reupload no añade ninguna modificación declarada respecto al modelo original.

La relevancia de esta ficha radica en que documenta un reupload comunitario de un modelo fronterizo abierto de 31B con contexto muy largo y multimodalidad texto-imagen, útil para evaluar despliegues locales de agentes, código y razonamiento sin depender de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (sliding window + atención global), 60 capas, ventana deslizante de 1024 tokens, p-RoPE y Keys/Values unificadas en capas globales |
| Parametros totales | 31.273.088.876 (30,7B según la model card; ~550M corresponden al encoder de visión) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada (el repo contiene pesos safetensors sin cuantizar) |
| Idiomas soportados | Más de 140 idiomas según la model card; el campo de idiomas del Hub figura como no disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo emplea un transformer denso de 60 capas con un mecanismo de atención híbrido que intercala atención local de ventana deslizante (1024 tokens) con atención global completa, garantizando que la última capa sea siempre global. Para optimizar memoria en contextos largos, las capas globales usan Keys y Values unificadas y aplican Proportional RoPE (p-RoPE). El vocabulario es de 262K tokens y el encoder de visión ronda los 550M de parámetros. La variante 31B soporta texto e imagen como entrada (sin audio, a diferencia de E2B, E4B y 12B).

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Sí indica que la familia se publica en variantes pre-entrenada e instruction-tuned, que todos los modelos están diseñados como razonadores con modos de pensamiento configurables, y que incorporan soporte nativo del rol system y de function calling. La información sobre el proceso de alineación concreto de la variante -it no está disponible en el material proporcionado.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprensión de imagen con soporte de relación de aspecto y resolución variables, y salida de texto.
- Generación de código y tareas de programación, con mejoras declaradas en benchmarks de coding.
- Matemáticas y razonamiento multi-paso.
- Soporte nativo de function calling / tool calling.
- Capacidades agénticas y razonamiento multi-paso para flujos autónomos.
- Multilingüe en más de 140 idiomas.
- Soporte nativo del rol system para conversaciones estructuradas.
- Ventana de contexto de 256K tokens para tareas de contexto largo.
- Sin soporte de audio en la variante 31B (solo texto e imagen).

## Casos de uso

- Agentes autónomos con tool calling: el modelo puede orquestar llamadas a funciones y mantener estado a lo largo de flujos multi-paso gracias a su soporte nativo de function calling y a los 256K tokens de contexto, lo que permite incluir historiales largos de herramientas y resultados intermedios.
- Asistente de código en producción: integrable en pipelines de CI/CD para revisión de parches, generación de tests y explicación de errores, aprovechando sus mejoras en benchmarks de coding y el rol system para fijar instrucciones de estilo.
- Análisis de documentos largos con imágenes: informes técnicos, contratos o papers con figuras y tablas, donde la ventana de 256K tokens permite procesar el documento completo junto con sus imágenes en una sola pasada.
- Atención al cliente multimodal: conversaciones multi-turno donde el usuario adjunta capturas o fotos de productos; el modelo gestiona el contexto extenso y el rol system para mantener la política de la empresa.
- Razonamiento matemático y analítico: resolución de problemas con modo de pensamiento activado, útil en herramientas educativas o de apoyo a analistas que necesitan trazas de razonamiento configurables.
- Procesamiento multilingüe: atención y generación en más de 140 idiomas para plataformas de soporte o traducción asistida con contexto largo.
- Extracción estructurada sobre imágenes y texto: digitalización de formularios o tickets combinando visión y salida estructurada mediante function calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del reupload no incluye tablas de MMLU, HumanEval, GSM8K ni métricas comparativas; únicamente menciona mejoras cualitativas en coding y capacidades agénticas respecto a versiones anteriores de Gemma.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: en torno a 62-64 GB solo para pesos, más overhead de activaciones y KV cache; requiere GPUs de 80 GB o reparto multi-GPU.
- VRAM estimada en cuantización de 8 bits: aproximadamente 31-35 GB, viable en una A100 40GB o H100 40GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 16-20 GB, viable en RTX 4090 (24 GB) o RTX 5090.
- GPU recomendadas: A100 80GB, H100 80GB, H200 para BF16; A100 40GB o L40S para 8 bits; RTX 4090/5090 para 4 bits.
- Cabe en GPU de consumo en cuantización de 4 bits (RTX 4090, RTX 5090); no cabe en BF16 en GPUs de consumo.
- Opciones de despliegue: vLLM, TGI, transformers (formato nativo safetensors); llama.cpp y Ollama requerirían conversión a GGUF, no incluida en el repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSM-IA-gemma-4-31B-it (este) | 31,3B denso | 256K | Texto + imagen | Apache 2.0 | Hugging Face (reupload) |
| google/gemma-4-31B-it | 30,7B denso | 256K | Texto + imagen | Apache 2.0 | Hugging Face (original) |
| Gemma 4 26B A4B MoE | 25,2B totales / 3,8B activos | 256K | Texto + imagen | Apache 2.0 | Hugging Face |
| Gemma 4 12B Unified | 11,95B | 256K | Texto + imagen + audio | Apache 2.0 | Hugging Face |

Frente al original google/gemma-4-31B-it, este reupload no declara cambios en pesos ni en configuración, por lo que funcionalmente son equivalentes; la diferencia es la autoría del repositorio y la ausencia de métricas propias. Frente al 26B A4B MoE, este modelo es denso y activa todos sus parámetros, lo que implica mayor coste por token pero un comportamiento más predecible; el MoE reduce el coste de inferencia con 3,8B activos. Frente al 12B Unified, este modelo tiene más parámetros y visión de mayor tamaño, pero carece de audio.

## Limitaciones y advertencias

- Reupload sin modificaciones declaradas: no hay evidencia en la información proporcionada de que se haya realizado fine-tuning adicional, por lo que hereda los sesgos y limitaciones del modelo original de Google DeepMind.
- Riesgo de alucinación inherente a modelos de 31B en tareas de razonamiento abierto y generación de código; conviene validar salidas en producción.
- La variante 31B no soporta audio; solo texto e imagen.
- El campo de idiomas del Hub figura como no disponible, aunque la model card declara más de 140 idiomas; el rendimiento por idioma no está cuantificado.
- Licencia Apache 2.0 con enlace a la licencia de Gemma 4 de Google: revisar los términos adicionales del enlace antes de uso comercial, ya que la model card apunta a ai.google.dev/gemma/docs/gemma_4_license.
- El repositorio pesa 62,6 GB y no incluye cuantizaciones GGUF ni formatos ligeros, lo que obliga a cuantizar manualmente para despliegues en GPU de consumo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin evaluación comunitaria publicada; su fiabilidad en producción no está contrastada por terceros.
- La fecha de creación del repositorio (2026-12-20) y la referencia al paper arxiv:2607.02770 no han podido verificarse con datos adicionales en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/OSMIA/OSM-IA-gemma-4-31B-it
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Technical Report: https://arxiv.org/abs/2607.02770
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
- Autores: https://deepmind.google/models/gemma/
- Discord del reupload: https://discord.gg/hKrYsatX9X
