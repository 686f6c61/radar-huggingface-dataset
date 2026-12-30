# SC117/Spark-X2.5-4B-abliterated-FIT-GGUF

## Resumen

Spark-X2.5-4B-abliterated-FIT-GGUF es un repositorio de cuantizaciones GGUF publicado por el usuario SC117 sobre el modelo base XHToken/Spark-X2.5-4B, un transformer híbrido de 4.000 millones de parámetros con una ventana de contexto declarada de 1 millón de tokens. La variante "abliterated" aplica una ablación de pesos propia (receta identificada como abliterix T615) para eliminar los mecanismos de rechazo del modelo original, orientándolo a generación de texto sin censura.

La relevancia de este repositorio no radica tanto en la cuantización en sí como en el método: FIT-GGUF, una capa de planificación determinista a nivel de tensor construida sobre llama.cpp que, en lugar de ofrecer presets cerrados (Q4_K_M, Q5_K_M, etc.), fija un contrato de fidelidad (KL macro por debajo de un umbral y solapamiento "same-top" por encima de un mínimo calibrado) y busca el archivo más pequeño que lo cumple. El repositorio se ha convertido en una *release* solo de receta: los GGUF publicados se sustituyeron por `recipe/quant-recipe.json` junto con tablas de tipos por tensor, y se conserva el maestro BF16/F16.

El modelo está etiquetado para los idiomas inglés y chino, con licencia Apache 2.0, y acumula 1.921 descargas y 35 "likes" desde su creación en septiembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención híbrida (denominado "hybrid-attention" en la model card); detalles de capas no disponibles |
| Parametros totales | 4B (según el nombre del modelo y el modelo base XHToken/Spark-X2.5-4B) |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | 1.000.000 de tokens (declarado en la model card) |
| Tipos de cuantizacion | Cuatro niveles FIT-GGUF verificados por puerta de fidelidad, con tamaños de 2,26 a 3,15 GiB; el tipo concreto por tensor está en `recipe/quant-recipe.json`; el maestro BF16/F16 se conserva |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con `llama-cpp`); maestro BF16/F16 disponible |

## Arquitectura y entrenamiento

La model card describe el modelo base como un transformer de 4B con atención híbrida y un contexto de 1 millón de tokens, pero no detalla la proporción entre capas de atención completa y capas de atención lineal, el número de capas, la dimensión oculta ni la composición del dataset de entrenamiento. Tampoco hay información sobre el número de tokens de preentrenamiento ni sobre si se aplicaron fases de RLHF o DPO.

La modificación específica de este repositorio es una ablación de pesos realizada por el propio autor (receta "abliterix T615") sobre XHToken/Spark-X2.5-4B, cuyo delta se publica en el directorio `recipe/`. A continuación, los pesos se convierten a GGUF y se cuantizan con `llama-quantize` usando las tablas de tipos por tensor almacenadas. El autor advierte de que la cuantización original empleó una imatrix que no se archivó en el repositorio, por lo que la reproducción es aproximada y no bit-exacta. La capa FIT-GGUF añade verificación por archivo contra su propio BF16 de referencia, con métricas de KL macro y de solapamiento "same-top".

## Capacidades

- Generación de texto en inglés y chino.
- Ventana de contexto declarada de 1.000.000 de tokens, apta para tareas de contexto largo.
- Modo sin censura mediante ablación de pesos: el modelo no aplica los filtros de rechazo del modelo base.
- Ejecución local mediante `llama.cpp` y derivados compatibles con GGUF.
- Capacidad de razonamiento, generación de código, matemáticas, tool calling o uso como agente: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Investigación sobre seguridad y alineación: la variante abliterated permite estudiar empíricamente cómo la ablación de pesos afecta a la tasa de rechazo, la calidad del texto y el comportamiento en dominios sensibles, usando los cuatro niveles FIT-GGUF para medir la degradación introducida por la cuantización.
- Evaluación de cuantizaciones deterministas: el repositorio sirve como caso de estudio reproducible de FIT-GGUF, comparando la fidelidad (KL macro y same-top) frente al tamaño (2,26–3,15 GiB) para validar la metodología en un modelo de 4B.
- Generación de texto en local en equipos sin GPU dedicada: los archivos de 2,26 a 3,15 GiB caben en memoria RAM de un portátil convencional y se ejecutan con `llama.cpp`, lo que permite prototipado sin coste de API.
- Procesamiento de documentos largos en inglés o chino: el contexto declarado de 1M tokens permite pasar documentos completos en una sola petición, siempre que la memoria disponible soporte la caché KV correspondiente.
- Escritura creativa sin restricciones editoriales: el modelo está orientado explícitamente a contenido "uncensored", útil en proyectos editoriales que requieren diálogo o ficción con temáticas que los modelos alineados rechazan.
- Integración en pipelines de conversión GGUF: la receta JSON y las tablas de tipos por tensor permiten reproducir la cuantización exacta sobre el modelo base para construir otras variantes con los mismos contratos de fidelidad.
- Inferencia offline y privada: al ser un GGUF ejecutable en local con licencia Apache 2.0, encaja en despliegues aislados sin conexión a servicios externos en entornos con datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas del proceso FIT-GGUF (KL macro por debajo del ancla del nivel y solapamiento "same-top" por encima de un mínimo calibrado), sin cifras concretas ni comparaciones con MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 2,26 y 3,15 GiB solo para los pesos en los cuatro niveles FIT-GGUF, más la memoria de la caché KV, que crece de forma lineal con la longitud de contexto y puede dominar el consumo en secuencias muy largas.
- GPU recomendadas: no disponible en la información proporcionada (no se especifican modelos de GPU probados).
- Cabe en GPU de consumo: sí, por tamaño de pesos (2,26–3,15 GiB) es compatible con tarjetas de 4 GB o más; los modelos concretos no vienen listados por el autor.
- Opciones de despliegue: `llama.cpp` (citado explícitamente en tags y model card); otros servidores compatibles con GGUF no están confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye modelos comparables con datos de rendimiento que permitan una comparación fundamentada. Como referencia estructural, el modelo base del que deriva es XHToken/Spark-X2.5-4B (4B, atención híbrida, 1M de contexto, licencia Apache 2.0), y este repositorio se distingue por la ablación de pesos y por la metodología FIT-GGUF de cuantización con contrato de fidelidad.

## Limitaciones y advertencias

- Repositorio solo de receta: los GGUF cuantizados se retiraron y solo se ofrece `recipe/quant-recipe.json` con tablas de tipos por tensor; para obtener los archivos hay que reconstruir el modelo base, convertirlo a GGUF y ejecutar `llama-quantize` manualmente.
- Imatrix no archivada: la cuantización original usó una imatrix ausente del repositorio, por lo que la reproducción es aproximada y no bit-exacta.
- Ablación de pesos: eliminar los mecanismos de rechazo suprime las salvaguardas del modelo base; es esperable un aumento de contenido dañino o controvertido, y el autor no publica evaluaciones de seguridad posteriores a la ablación.
- Riesgo de alucinación: no hay datos específicos sobre la modelo card; el contexto de 1M tokens no garantiza aprovechamiento efectivo de toda la ventana, solo la longitud declarada.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de licencia, pero no exime de responsabilidad legal por el contenido generado por una variante sin censura.
- Tamaño del repositorio reportado como 0,0 GB, lo que indica que los datos LFS no están presentes en el recuento; las cifras de tamaño de los cuatro niveles proceden del texto de la model card, no de medición directa.
- Estado vivo: el repositorio se actualizó el 29-12-2026 y el autor cambió el formato de publicación en una revisión reciente, por lo que la disponibilidad de archivos puede cambiar.
- El recuento de parámetros no está verificado (nota de Hugging Face), por lo que el "4B" procede del nombre del modelo y del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SC117/Spark-X2.5-4B-abliterated-FIT-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Herramienta FIT-GGUF (GitHub): https://github.com/Scorp1o117/FIT-GGUF
- README en chino simplificado: https://huggingface.co/SC117/Spark-X2.5-4B-abliterated-FIT-GGUF/blob/main/README.zh-CN.md
- Receta de cuantización: https://huggingface.co/SC117/Spark-X2.5-4B-abliterated-FIT-GGUF/tree/main/recipe
- Delta de ablación: https://huggingface.co/SC117/Spark-X2.5-4B-abliterated-FIT-GGUF/tree/main/recipe (directorio `recipe/`)
