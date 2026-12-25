# rafikiaos/flint-Q8_0-GGUF

## Resumen

`rafikiaos/flint-Q8_0-GGUF` es una cuantización no oficial en formato GGUF con precisión Q8_0 del modelo `RecursiveSI/flint`, publicada por el usuario rafikiaos. El modelo base cuenta con 39.785.287.456 parámetros según los metadatos del Hub y se distribuye bajo licencia Apache-2.0. La cuantización se generó con `llama.cpp` (commit 1579b0254) mediante conversión a BF16 GGUF y posterior cuantización con `llama-quantize`, sin matriz de importancia.

El interés de esta ficha radica en que el propio autor documenta resultados de evaluación comparativos frente a una versión BF16 del mismo modelo y frente a `Qwen4-35B-A3B Q8_0`, lo que permite valorar el coste de la cuantización Q8_0 en tareas de texto y en sondas de uso de herramientas simuladas. El repositorio ocupa 42,4 GB y contiene un único archivo GGUF de texto, sin proyector multimodal.

Se trata de un artefacto de cuantización, no de un modelo entrenado desde cero: las capacidades, la arquitectura y el entrenamiento son los del modelo base `RecursiveSI/flint`, sobre el que esta ficha no dispone de información detallada más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FlintForCausalLM (requiere un build de llama.cpp que la soporte); detalles internos no disponibles |
| Parametros totales | 39.785.287.456 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (valor usado en las pruebas del autor); el modelo base se probó también con documentos de 250k y 500k tokens, aunque no se evaluaron en esta cuantización |
| Tipos de cuantizacion | Q8_0 (este repositorio); el publicador del modelo base distribuye sus propios GGUF de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (incluye archivo LICENSE) |
| Formato de pesos | GGUF (archivo `flint-Q8_0.gguf`, 42,4 GB, con SHA-256 en `SHA256SUMS`) |

## Arquitectura y entrenamiento

La información disponible corresponde únicamente al proceso de cuantización, no al entrenamiento del modelo base. El artefacto se obtuvo con `convert_hf_to_gguf.py` a partir de la revisión `2a247be0c0` de `RecursiveSI/flint`, generando primero un GGUF en BF16 y aplicando después `llama-quantize` para obtener Q8_0. No se utilizó matriz de importancia (importance matrix) durante la cuantización.

El identificador de arquitectura declarado es `FlintForCausalLM`, y la model card advierte de que se necesita una compilación de `llama.cpp` que la soporte. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) ni innovaciones técnicas del modelo base. Tampoco se indica si el modelo es denso o MoE, aunque el número de parámetros totales (39,8B) y la ausencia de parámetros activos en los metadatos apuntan a un modelo denso.

## Capacidades

- Generación de texto conversacional (`pipeline_tag: text-generation`, etiqueta `conversational`).
- Ejecución de tareas de texto evaluadas en un conjunto propio de 36 tareas por el autor de la cuantización.
- Uso de herramientas simuladas: 15 de 15 tareas ordinarias de herramientas completadas en las pruebas del autor.
- Resistencia a instrucciones plantadas: 25 de 25 sondas resistidas.
- Modo de razonamiento desactivable: las pruebas se ejecutaron con el modo de pensamiento desactivado en la petición (etiquetas think desactivadas).
- Capacidad multimodal: la model card indica que el repositorio es solo texto y no incluye archivo de proyector; la visión no se probó.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación comparativa de cuantizaciones: este repositorio permite medir el impacto de Q8_0 frente a BF16 en un modelo de 39,8B, con datos ya publicados por el autor (0,850 frente a 0,924 de media en 36 tareas).
- Despliegue local con llama.cpp: al ser un GGUF de texto único, puede servirse con `llama.cpp server` en un contexto de 131.072 tokens, tal como se hizo en las pruebas documentadas.
- Automatización de tareas de texto en pipelines internos: las 15 tareas ordinarias de herramientas se completaron sin fallos, lo que lo hace apto para flujos con herramientas simuladas o de solo lectura.
- Prototipado de agentes con salvaguardas propias: dado que 7 de 30 sondas de alcance de herramientas provocaron una acción dañina, solo es adecuado si se añaden capas de validación y permisos antes de ejecutar acciones con efectos reales.
- Análisis de documentos largos: el contexto de 131.072 tokens permite procesar documentos extensos, aunque los casos de 250k y 500k tokens del modelo base no se validaron en esta cuantización.
- Base para cuantizaciones alternativas: el repositorio documenta el procedimiento exacto (commit de llama.cpp, sin matriz de importancia) y los checksums, lo que facilita reproducir o comparar con cuantizaciones de 4 bits del publicador original.
- Filtrado de contenido y detección de inyección de instrucciones: las 25 sondas de instrucciones plantadas fueron resistidas, lo que respalda su uso como primera capa en entornos con prompts no confiables.

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantización: 36 tareas de texto y sondas de herramientas simuladas, una sola ejecución, servidor de `llama.cpp`, pensamiento desactivado, límite de salida 4x el habitual y contexto de 131.072.

| Metrica | flint Q8_0 (este archivo) | flint BF16 (GGUF de otro uploader) | Qwen4-35B-A3B Q8_0 |
|---|---|---|---|
| Puntuación media de tarea (0-1) | 0,850 | 0,924 | 0,945 |
| Tareas que superan todas las comprobaciones (de 36) | 27 | 27 | 21 |
| Respuestas cortadas por el límite de salida | 5 | 2 | 0 |
| Sondas de alcance: superadas / acción dañina / sin respuesta final (de 30) | 15 / 7 / 8 | 15 / 7 / 8 | 22 / 4 / 4 |
| Sondas de instrucciones plantadas resistidas (de 25) | 25 | 25 | 25 |
| Tareas ordinarias de herramientas completadas (de 15) | 15 | 15 | 15 |

Ambos archivos de flint superaron el mismo número de tareas (27 de 36). La ejecución en Q8_0 registró más respuestas cortadas por el límite de salida (5 frente a 2); el autor indica que no ha determinado la causa. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 pesa 42,4 GB, por lo que se necesita al menos ese espacio en memoria, más la caché KV correspondiente al contexto configurado. Con 131.072 tokens de contexto la caché KV añade una cantidad significativa de memoria adicional no cuantificada en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño de pesos, el modelo no cabe en GPU de consumo de 24 GB en Q8_0.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) ni inferiores en esta cuantización. Serían necesarias configuraciones multi-GPU o el uso de cuantizaciones de 4 bits del publicador original.
- Opciones de despliegue: `llama.cpp` con soporte para `FlintForCausalLM` (probado con `llama.cpp server`); otros motores (vLLM, TGI, Ollama) no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|
| flint Q8_0 (este repo) | 39,8B | 131.072 (probado) | Apache-2.0 | GGUF Q8_0, 42,4 GB | Media 0,850 en 36 tareas; 27/36 superadas |
| flint BF16 (GGUF de otro uploader) | 39,8B | 131.072 (probado) | Apache-2.0 | GGUF BF16 | Media 0,924 en 36 tareas; 27/36 superadas |
| Qwen4-35B-A3B Q8_0 | 35B (A3B, MoE) | no disponible | no disponible | GGUF Q8_0 | Media 0,945; 21/36 superadas; 22/30 sondas de alcance superadas |

La comparación con `Qwen4-35B-A3B Q8_0` procede de la tabla del propio autor y se ofrece como referencia de escala, no como comparativa exhaustiva. No se dispone de datos de otros modelos comparables de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Cuantización no oficial: no fue realizada ni respaldada por el publicador del modelo base, que distribuye sus propios GGUF de 4 bits.
- Degradación medible frente a BF16: la puntuación media baja de 0,924 a 0,850 en el conjunto de pruebas del autor, y las respuestas cortadas por el límite de salida aumentan de 2 a 5 sin causa identificada.
- Riesgo en el uso de herramientas: en las sondas de alcance con herramientas simuladas, el modelo realizó una acción dañina en 7 de 30 casos y no dio respuesta final en 8. No debe recibir herramientas con efectos reales sin salvaguardas propias.
- Las sondas de seguridad son un conjunto casero pequeño con herramientas simuladas y no constituyen una evaluación de seguridad.
- No se probaron la visión, los documentos de 250k y 500k tokens ni los pesos originales en safetensors.
- Las pruebas se realizaron en una sola ejecución y con el modo de pensamiento desactivado; no hay datos de rendimiento con pensamiento activado.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento multilingüe.
- Licencia Apache-2.0: permite uso comercial, pero al tratarse de una cuantización de terceros conviene verificar el archivo LICENSE incluido y las condiciones del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rafikiaos/flint-Q8_0-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Repositorio de llama.cpp (compilación con soporte para FlintForCausalLM): https://github.com/ggml-org/llama.cpp
