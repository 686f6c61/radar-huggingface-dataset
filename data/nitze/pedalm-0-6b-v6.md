# nitze/pedaLM-0.6B-v6

## Resumen

pedaLM-0.6B-v6 es un ajuste fino (fine-tuning) del checkpoint Qwen3-0.6B, desarrollado por el usuario nitze, especializado en la generación y edición quirúrgica de cadenas de pedales de guitarra eléctrica y bajo en formato ejecutable MOD Desktop LV2. El modelo produce cadenas de pedalboard descritas en SP-Tree Line DSL, un lenguaje específico de dominio, acompañadas de razonamiento en cadena de pensamiento aislada por pedal (Pedal Isolated Chain-of-Thought).

Con 596.049.920 parámetros, se trata de un modelo compacto de la familia Qwen3, heredando su arquitectura transformer y su licencia Apache 2.0. Su relevancia radica en que demuestra cómo un modelo de menos de 1.000 millones de parámetros puede especializarse en una tarea técnica muy concreta —la configuración de cadenas de procesado de audio DSP— mediante ajuste fino sobre datos de dominio, manteniendo el modelo desplegable en hardware modesto.

El repositorio incluye además activos de ejecución empaquetados: los bundles DSP headless para Linux x86_64 de los 124 plugins LV2 soportados y diez pistas DI de guitarra y bajo calibradas por RMS activo para audición en estudio. El modelo se publicó el 19 de diciembre de 2026 y cuenta con 17 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer denso de 596 millones de parámetros. El ajuste fino corresponde a la versión V6, denominada "Clean + Fine-Grained & Compound Multi-Turn", en su época 2 (Epoch 2). El entrenamiento se orientó a dos tareas: generar cadenas de pedales completas y editar de forma quirúrgica cadenas existentes, en el lenguaje SP-Tree Line DSL.

La innovación técnica destacable es el uso de razonamiento en cadena de pensamiento aislada por pedal, que permite al modelo razonar sobre cada efecto de forma separada antes de componer la cadena final. Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada.

## Capacidades

- Generación de cadenas de pedalboard de guitarra eléctrica y bajo en SP-Tree Line DSL.
- Edición quirúrgica de cadenas existentes (añadir, eliminar o modificar pedales concretos).
- Razonamiento en cadena de pensamiento aislada por pedal (Pedal Isolated Chain-of-Thought).
- Generación de configuración ejecutable para MOD Desktop LV2 sobre un catálogo de 124 plugins.
- Soporte de conversaciones multi-turno compuestas para edición iterativa (según la denominación de la versión V6).
- Capacidades generales heredadas de Qwen3-0.6B (generación de texto y razonamiento), aunque el ajuste fino está orientado al dominio de audio DSP.

## Casos de uso

- Diseño de cadenas de efectos para guitarra: el modelo genera una cadena completa en SP-Tree Line DSL a partir de una descripción textual del tono deseado, que después se carga directamente en MOD Desktop para ejecutar los plugins LV2 correspondientes.
- Edición iterativa de pedalboards: en un flujo multi-turno, el usuario pide cambios concretos ("sustituye el overdrive por un fuzz", "añade un delay con feedback bajo") y el modelo modifica solo los nodos afectados de la cadena.
- Audición en estudio: combinando la cadena generada con las pistas DI incluidas en el repositorio (di_bank_10.tar.gz), se puede renderizar el resultado con los bundles DSP headless para evaluar el tono antes de llevarlo a un entorno de producción.
- Prototipado rápido de presets: un desarrollador de plugins o un ingeniero de sonido puede generar variantes de cadenas para comparar configuraciones sin construir cada pedalboard manualmente.
- Automatización de pipelines de música: integración en scripts que generen configuraciones de pedalboard para proyectos de grabación, aprovechando la salida estructurada en DSL.
- Educación musical y documentación: el razonamiento por pedal permite explicar por qué se elige cada efecto y en qué orden, útil como material didáctico sobre diseño de cadenas de señal.
- Investigación en modelos de dominio para DSP: sirve como caso de estudio de ajuste fino de un modelo de 0,6B para una tarea técnica con lenguaje específico de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 596 millones de parámetros, en precisión completa (FP32) ocuparía aproximadamente 2,4 GB de pesos; en FP16/BF16 alrededor de 1,2 GB; en cuantización de 8 bits aproximadamente 0,6 GB; en 4 bits alrededor de 0,3 GB. Estas cifras son estimaciones por tamaño de parámetros, no datos publicados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; una RTX 3060, RTX 4060 o superior es suficiente. En GPUs de datacenter (A100, H100) el modelo queda sobradamente dimensionado y el cuello de botella sería el throughput, no la memoria.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer modernas, incluidas las integradas con suficiente memoria compartida.
- Opciones de despliegue: al ser un modelo basado en Qwen3 con pesos safetensors, es compatible con vLLM, llama.cpp (previa conversión a GGUF), Ollama, TGI y transformers. El repositorio incluye además un Docker Space interactivo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pedaLM-0.6B-v6 | 596 M | No disponible | Apache 2.0 | Hugging Face (17 descargas) |
| Qwen3-0.6B (base) | 596 M | No disponible | Apache 2.0 | Hugging Face (ampliamente disponible) |
| Modelos generalistas de 0,5-1B (p. ej. Llama 3.2 1B) | ~1.000 M | No disponible | Licencia propia | Hugging Face |

La comparación más directa es con el checkpoint base Qwen3-0.6B, del que hereda arquitectura, tamaño y licencia, pero que carece de la especialización en SP-Tree Line DSL y en razonamiento por pedal. Frente a modelos generalistas de tamaño similar, pedaLM-0.6B-v6 sacrifica amplitud de dominio a cambio de precisión en una tarea muy concreta. No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: al generar cadenas en un DSL ejecutable, el modelo podría producir referencias a plugins o parámetros inexistentes dentro del catálogo de 124 plugins LV2; conviene validar la salida antes de ejecutarla.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados; el ajuste fino está orientado al dominio de audio DSP y probablemente degrade capacidades generales del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se conserve el aviso de licencia y se indiquen los cambios. El modelo base Qwen3-0.6B también es Apache 2.0.
- Caveats para producción: el modelo tiene un propósito muy específico (pedalboards de guitarra y bajo en MOD Desktop LV2); no debe esperarse un comportamiento generalista. Los bundles DSP incluidos son para Linux x86_64 headless, lo que limita su uso fuera de ese entorno. El número de descargas (17) y la ausencia de benchmarks publicados sugieren que se trata de un proyecto experimental o de nicho, sin validación externa extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nitze/pedaLM-0.6B-v6
- Repositorio GitHub: https://github.com/sharkirby/pedaLM
- Docker Space interactivo: https://huggingface.co/spaces/nitze/pedaLM
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
