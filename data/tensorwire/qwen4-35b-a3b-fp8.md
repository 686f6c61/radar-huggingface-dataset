# tensorwire/Qwen4-35B-A3B-FP8

## Resumen

Qwen4-35B-A3B-FP8 es una cuantización en FP8 del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado por Qwen (Alibaba) y adaptado al formato de ficheros del motor Tensorwire por el usuario tensorwire. El modelo original resuelve tareas de generación de texto e imagen-texto-a-texto (pipeline `image-text-to-text`), con una torre de visión integrada y una arquitectura MoE de 35.000 millones de parámetros totales de los que 3.000 millones están activos por token, según la nomenclatura del ID.

Esta ficha corresponde a una conversión de formato, no a un modelo nuevo: el autor conserva los códigos FP8 (E4M3) originales de los expertos y reorganiza los pesos en un fichero por capa (40 capas), separa la torre de visión (`vision.safetensors`), el esqueleto no asociado a capas (`skeleton.safetensors`) y la capa de draft MTP en `mtp-draft/`. Además incluye una tabla de n-gramas de 21,1 GB (`ple-fp8e4m3t-open`) reordenada por frecuencia de consulta en textos públicos.

Es relevante ahora porque muestra el tipo de artefactos que aparecen cuando los motores de inferencia especializados (distintos de vLLM o transformers) empiezan a publicar conversiones propias de modelos MoE cuantizados en FP8. El repo ocupa 61,26 GB con la tabla de n-gramas y 40,14 GB sin ella.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de visión (pipeline `image-text-to-text`); 40 capas según el layout de ficheros |
| Parámetros totales | 35B (según el ID del modelo; el autor indica que el recuento de parámetros no está verificado) |
| Parámetros activos | 3B (según el sufijo A3B del ID; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP8 E4M3 en expertos (82 tensores, 33,02 GB); BF16 en matrices no expertas y embedding (584 tensores, 5,71 GB); F16 en torre de visión (333 tensores, 0,89 GB); F32 en normas, routers y tensores pequeños (418 tensores, 0,13 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors reorganizado por capas (`L00000.safetensors` a `L00039.safetensors`), más `skeleton.safetensors`, `vision.safetensors`, `mtp-draft/` y `ple-fp8e4m3t-open` (no es GGUF; transformers y vLLM no pueden cargar este layout) |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen (familia Qwen4), con 40 capas, expertos cuantizados en FP8 E4M3 cuyas escalas son por bloque: el autor del modelo original usa una escala por bloque de 128 x 128 pesos, y Tensorwire la replica cuatro veces para bloques de 64 x 64 conservando el valor. Las matrices no expertas y el embedding mantienen los bytes BF16 originales almacenados como U8 (con el tipo real anotado en `chain-freeze.json`). Las normas, routers y tensores pequeños se han ensanchado de BF16 a FP32 sin pérdida. La torre de visión se ha reducido de BF16 a FP16, con pérdida de bits en valores muy pequeños. El modelo incorpora una capa de draft MTP (multi-token prediction) que el motor usa para proponer tokens, lo que apunta a decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La única información sobre datos aparece en el reordenamiento de la tabla de n-gramas: para ordenar sus filas por frecuencia de consulta se usaron fragmentos de C4 (allenai/c4, ODC-BY-1.0), OpenAssistant OASST2 (Apache-2.0) y código fuente de Go, Rust, TypeScript, CPython, React y Kubernetes; el conjunto resultante solo guarda el orden, no el texto. La tabla tiene 160.003.584 filas de 128 códigos FP8 (E4M3).

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Comprensión de imagen y texto combinados (pipeline `image-text-to-text`, torre de visión incluida).
- Razonamiento y generación de código: presumibles por la familia Qwen4, pero no documentadas en la información disponible.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están listados).
- Decodificación especulativa mediante la capa MTP incluida en `mtp-draft/`.
- Tabla de n-gramas (`ple-fp8e4m3t-open`) para el mecanismo de lookup de grupos de palabras del motor Tensorwire.

## Casos de uso

- Asistente multimodal conversacional: el modelo acepta imagen y texto en un mismo turno, por lo que puede usarse para responder preguntas sobre capturas de pantalla, documentos escaneados o fotografías dentro de una interfaz de chat.
- Extracción de información de documentos con imágenes: combinando la torre de visión con la generación de texto se pueden transcribir y estructurar datos de facturas, formularios o informes.
- Despliegue en el motor Tensorwire con decodificación especulativa: la capa MTP incluida permite acelerar la generación de tokens en inferencia interactiva, a cambio de usar un runtime distinto de vLLM o transformers.
- Evaluación de formatos de cuantización FP8 en MoE: el layout por capas y `chain-freeze.json` facilitan el análisis tensor a tensor de cómo se comporta una cuantización FP8 de expertos frente a los pesos originales.
- Integración en pipelines de visión por computador con salida en lenguaje natural: descripción automática de imágenes, moderación de contenido visual o generación de alt-text para catálogos.
- Experimentación con n-gram lookup asistido: la tabla `ple-fp8e4m3t-open` está pensada para que el motor consulte grupos de palabras frecuentes en textos públicos (C4, código fuente), útil en tareas de autocompletado o generación guiada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El propio autor advierte de que las puntuaciones del modelo original corresponden a los pesos originales ejecutados con el software de Qwen, no a esta conversión.

## Requisitos de hardware

- El tamaño del repo es de 61,26 GB con la tabla de n-gramas y 40,14 GB sin ella; el autor no permite inferir el tamaño de los pesos ni la VRAM a partir del recuento de parámetros.
- Teniendo en cuenta los tipos almacenados (33,02 GB en FP8, 5,71 GB en BF16, 0,89 GB en F16 y 0,13 GB en F32), los pesos suman aproximadamente 39,75 GB, a lo que hay que añadir la caché KV y los buffers de activación, no cuantificados en la información disponible.
- No cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 5090 de 32 GB) sin offload o cuantización adicional; requiere GPUs de centro de datos como A100 80 GB, H100 80 GB o H200.
- Opciones de despliegue: exclusivamente mediante el motor Tensorwire. El autor indica explícitamente que no es un GGUF para llama.cpp y que transformers y vLLM no pueden cargar este layout; para esos programas hay que usar el repositorio original `Qwen/Qwen4-35B-A3B-FP8`.
- Latencia y throughput: no disponibles. La capa MTP sugiere aceleración por decodificación especulativa, pero no hay cifras publicadas.
- Verificación de integridad: `md5sum -c MANIFEST.md5` en la carpeta principal, en `mtp-draft` y en `ple-fp8e4m3t-open`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Compatibilidad de despliegue |
|---|---|---|---|---|---|
| tensorwire/Qwen4-35B-A3B-FP8 (esta ficha) | 35B totales / 3B activos (según ID, no verificado) | No disponible | Safetensors por capas, FP8 + BF16 + F16 + F32, con tabla de n-gramas de 21,1 GB | Apache-2.0 | Solo motor Tensorwire |
| Qwen/Qwen4-35B-A3B-FP8 (original) | 35B totales / 3B activos | No disponible | Safetensors estándar en FP8 | Apache-2.0 | transformers, vLLM y otros runners estándar |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Safetensors (probablemente BF16) | Apache-2.0 | transformers, vLLM, llama.cpp vía conversión |

No se dispone de datos de rendimiento (benchmarks) para ninguna de las filas de la tabla en la información proporcionada; la comparación se limita a formato de pesos, licencia y compatibilidad de motores.

## Limitaciones y advertencias

- Esta conversión no la ha revisado Qwen; es trabajo de Tensorwire sobre el modelo original.
- Los ficheros solo funcionan con el motor Tensorwire. No son GGUF y transformers ni vLLM pueden cargarlos como modelo; para ellos hay que usar el repositorio original.
- Los resultados de los benchmarks publicados por Qwen aplican a los pesos originales y al software original, no a esta conversión.
- El motor puede almacenar la caché en un formato numérico más pequeño que el software del autor original, lo que puede producir respuestas distintas a las del original.
- La torre de visión se ha recortado de BF16 a FP16, con pérdida de bits en valores muy pequeños.
- Las escalas de cuantización se han duplicado de bloques de 128 x 128 a bloques de 64 x 64 con el mismo valor; no hay pérdida numérica por ello, pero el layout es distinto del original.
- El modelo original puede tener sesgos y riesgo de alucinación; el autor remite a las advertencias de la model card original, que no está recogida en la información disponible.
- El conjunto de n-gramas se ordenó usando C4 (ODC-BY-1.0, con contenido proveniente de Common Crawl, con sus propios términos de uso) y código fuente con distintas licencias (BSD-3-Clause, MIT, Apache-2.0, PSF-2.0); el repositorio solo guarda el orden, no el texto, pero conviene revisar `ple-fp8e4m3t-open/SOURCES.tsv` y las atribuciones si se redistribuye.
- La licencia Apache-2.0 permite uso comercial, siempre que se mantenga la nota de licencia y las atribuciones correspondientes.
- Los idiomas soportados no están documentados en este repo.
- El modelo no soporta GGUF ni llama.cpp; no hay alternativa de cuantización menor (4 bits) en esta versión.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/tensorwire/Qwen4-35B-A3B-FP8
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo base: Qwen/Qwen4-35B-A3B
- Revisión de origen citada por el autor: `96ea0a8503cae69ab63ba4710bce595e50d2998e`
- Dataset C4: https://huggingface.co/datasets/allenai/c4 (ODC-BY-1.0)
- Licencia ODC-BY-1.0: https://opendatacommons.org/licenses/by/1-0/
- Dataset OpenAssistant OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2 (Apache-2.0)
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
