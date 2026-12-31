# tensorwire/Ornith-1.5-122B-int5k32

## Resumen

Ornith-1.5-122B-int5k32 es una cuantización a 5 bits del modelo multimodal Ornith-1.5-122B (ornith-ai), realizada por Tensorwire con su propio formato de pesos denominado int5k32. El modelo base es un transformer de arquitectura MoE (etiqueta `qwen3_5_moe`, con capas de atención lineal) que procesa entradas de texto e imagen y genera texto conversacional. El conjunto de pesos ocupa 90,11 GB, distribuidos en 48 ficheros de capa, un fichero de esqueleto, una torre de visión separada y una cabeza de borrador MTP para decodificación especulativa.

La relevancia de esta variante radica en que reduce el coste de almacenamiento y de inferencia respecto al modelo original en BF16 manteniendo una degradación controlada (5,5 bits por peso en las capas lineales, expertos, router y cabeza de salida). No obstante, no es un GGUF: requiere el motor propietario de Tensorwire y no puede cargarse directamente con transformers ni vLLM.

El modelo está publicado bajo licencia MIT, aunque la model card advierte de que el repositorio original no contiene fichero de licencia propio y de que Ornith se desarrolló sobre Qwen3.5 y Gemma4, lo que introduce una capa de ambigüedad legal que conviene revisar antes de un uso comercial en producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atención lineal (etiqueta `qwen3_5_moe`); incluye torre de visión y cabeza MTP de borrador |
| Parametros totales | 122B (según nombre del modelo y modelo base; recuento no verificado en el repo cuantizado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int5k32 (5,5 bits/peso) en capas lineales, expertos, router y cabeza de salida; FP16 en embeddings, normas de atención y MLP y torre de visión; FP32 en cuatro tensores pequeños por capa de atención lineal |
| Idiomas soportados | no disponible |
| Licencia | MIT (con texto adicional Apache-2.0 de Qwen/Qwen3.5-122B-A10B) |
| Formato de pesos | safetensors por capas (48 ficheros `L00000`–`L00047`), `skeleton.safetensors`, `vision.safetensors` y carpeta `mtp-draft-head/`; requiere motor Tensorwire |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de Qwen3.5, etiquetada como `qwen3_5_moe`, con capas de atención lineal y una torre de visión integrada (pipeline `image-text-to-text`). El modelo original se distribuye en 48 capas más una cabeza de borrador MTP (multi-token prediction) que el motor utiliza para proponer tokens en decodificación especulativa. La cuantización afecta a las capas lineales, los expertos, el router y la cabeza de salida (38.112 tensores en int5k32, 85,69 GB), mientras que embeddings, normas y torre de visión permanecen en FP16 (464 tensores, 3,95 GB) y 144 tensores pequeños en FP32 (0,01 GB).

El formato int5k32 divide cada fila de matriz en grupos de 256 pesos y cada grupo en 8 bloques de 32; cada peso se almacena como entero de 5 bits, cada bloque lleva una escala y un mínimo de 6 bits, y cada grupo dos factores FP16. La estructura de bloques es la de Q5_K de llama.cpp, pero con un orden de bytes propio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el proceso de alineación (RLHF/DPO) ni innovaciones adicionales del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento multimodal: entrada de imagen y texto (pipeline `image-text-to-text`).
- Soporte de capas de atención lineal, lo que sugiere eficiencia en contextos largos (longitud exacta no disponible).
- Decodificación especulativa mediante la cabeza MTP incluida en el repositorio.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones en las que el usuario adjunta capturas o fotos, gracias a su torre de visión integrada y su naturaleza conversacional; la ventana de contexto exacta no está documentada y debe verificarse antes de dimensionar sesiones largas.
- Análisis de documentos con imágenes: extracción de información de capturas de pantalla, gráficos o formularios combinando visión y generación de texto en una sola pasada.
- Asistentes de accesibilidad: descripción de imágenes y respuesta a preguntas sobre contenido visual en tiempo real, desplegando el modelo con el motor Tensorwire en servidores con GPU.
- Investigación sobre cuantización de MoE: el repositorio sirve como referencia para estudiar el impacto de int5k32 frente al BF16 original en tareas de visión-lenguaje, comparando respuestas del modelo cuantizado y del base.
- Evaluación de decodificación especulativa: la inclusión de la carpeta `mtp-draft-head` permite medir ganancias de throughput con la cabeza MTP frente a decodificación autoregresiva estándar.
- Prototipado de pipelines conversacionales con requisitos de licencia permisiva: al publicarse bajo MIT, es adecuado para pruebas internas y prototipos de producto, siempre que se revise la nota legal sobre Qwen3.5 y Gemma4.
- Integración en entornos con almacenamiento limitado: los 90,11 GB del formato int5k32 facilitan el despliegue en nodos con menos VRAM/almacenamiento que los pesos BF16 equivalentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las puntuaciones del modelo original pertenecen a los pesos originales y al software del creador, no a esta cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Un cálculo orientativo a partir del tamaño del repositorio (90,11 GB en pesos) sitúa el mínimo en el orden de 90–100 GB de VRAM para carga completa sin offload; debe confirmarse con el motor Tensorwire.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño, se requiere hardware de clase datacenter (A100 80GB en configuración multi-GPU, H100, etc.), aunque el fabricante no lo especifica.
- Cabe en GPU de consumo: no disponible; el tamaño de 90 GB hace improbable su carga completa en una sola GPU de consumo, pero no hay confirmación oficial.
- Opciones de despliegue: exclusivamente el motor Tensorwire. No es compatible con llama.cpp, transformers ni vLLM en este layout; para esos entornos debe usarse el repositorio original `ornith-ai/Ornith-1.5-122B`.
- Latencia y throughput estimados: no disponibles. La cabeza MTP incluida sugiere optimización mediante decodificación especulativa, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-122B-int5k32 (este) | 122B (no verificado) | no disponible | sin benchmarks publicados | MIT (con texto Apache-2.0 de Qwen3.5) | HF, motor Tensorwire |
| ornith-ai/Ornith-1.5-122B (original) | 122B | no disponible | benchmarks en su model card (no incluidos aquí) | MIT (según autor) | HF, estándar |
| Qwen/Qwen3.5-122B-A10B | 122B | no disponible | no disponible | Apache-2.0 | HF |

La única alternativa directamente comparable en la información proporcionada es el modelo original en BF16, que conserva los benchmarks del autor y es compatible con el ecosistema estándar. Modelos comparables de terceros no están documentados en el material disponible.

## Limitaciones y advertencias

- La cuantización a 5 bits aproxima los pesos originales pero no los reproduce: las respuestas pueden diferir del modelo base.
- Los benchmarks publicados por Ornith AI corresponden al modelo original en el software del autor, no a esta versión cuantizada.
- Los ficheros `preprocessor_config.json`, `processor_config.json` y `video_preprocessor_config.json` del autor no están incluidos; el motor Tensorwire aplica su propia configuración de imagen, lo que puede generar discrepancias con el pipeline original.
- Incompatibilidad con transformers, vLLM y llama.cpp en este layout; solo funciona con el motor Tensorwire.
- El recuento de parámetros (122B) no está verificado en el repositorio cuantizado; no debe inferirse VRAM ni tamaño a partir de ese dato sin comprobación.
- Idiomas soportados no documentados, por lo que no puede garantizarse cobertura multilingüe específica.
- Situación legal ambigua: la licencia declarada es MIT, pero el repositorio original no incluye fichero de licencia ni titular de copyright, y el modelo se construye sobre Qwen3.5 (Apache-2.0) y Gemma4. Para uso comercial en producción conviene revisar las condiciones de las licencias subyacentes.
- Ornith AI no ha revisado esta cuantización; los avisos y riesgos de la model card original siguen aplicando.
- Riesgo de alucinación en tareas de visión-lenguaje no cuantificado en la información disponible.
- Verificación de integridad: debe ejecutarse `md5sum -c MANIFEST.md5` en la carpeta principal y en `mtp-draft-head`.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/tensorwire/Ornith-1.5-122B-int5k32
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B/blob/7681ef608624e7532d8164128bcffdbdbaf1b1af/README.md
- Qwen/Qwen3.5-122B-A10B (referencia de licencia Apache-2.0): https://huggingface.co/Qwen/Qwen3.5-122B-A10B
