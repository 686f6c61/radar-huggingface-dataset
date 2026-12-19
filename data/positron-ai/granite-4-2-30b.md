# positron-ai/granite-4.2-30b

## Resumen

`positron-ai/granite-4.2-30b` es un espejo (mirror) verbatim del modelo `ibm-granite/granite-4.2-30b` publicado por IBM en Hugging Face, republicado por Positron AI con fines de integración continua (CI). El repositorio no introduce ninguna modificación sobre los pesos ni sobre la configuración del modelo: el único fichero alterado es el `README.md`, mientras que la model card original se conserva como `README.upstream.md`. Todos los ficheros fueron verificados por hash (SHA-256 para objetos LFS y SHA-1 para blobs de git) contra la revisión upstream `9e668ce1c538387ef24d3644e9b0606647762636`.

El modelo subyacente es Granite 4.2 30B de IBM, un modelo de lenguaje de aproximadamente 29.276 millones de parámetros (según los metadatos del Hub) distribuidos en once shards de safetensors que suman unos 58,6 GB en bf16. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las obligaciones de atribución propias de dicha licencia.

La relevancia de este repositorio es operativa, no técnica: ofrece una fuente de descarga anónima y fijada a una revisión concreta, lo que aísla los pipelines de CI frente a cambios, gating o límites de tasa del repositorio upstream. Para cualquier evaluación, benchmark o uso en producción, la referencia canónica sigue siendo `ibm-granite/granite-4.2-30b`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Granite 4.2 de IBM; detalles en la model card upstream) |
| Parametros totales | 29.276.770.304 (~29,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16 por el tamano de 58,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards) + `model.safetensors.index.json` |

Otros artefactos incluidos en el repositorio: `tokenizer.json`, `tokenizer_config.json`, `vocab.json`, `merges.txt`, `special_tokens_map.json`, `chat_template.jinja`, `granite_thinking_parser.py`, `config.json`, `generation_config.json` y `model.sig`.

## Arquitectura y entrenamiento

La información disponible en este repositorio no describe la arquitectura interna, los datos de entrenamiento ni el proceso de alineación del modelo. Se trata de un espejo byte a byte del repositorio upstream `ibm-granite/granite-4.2-30b` en la revisión `9e668ce1c538387ef24d3644e9b0606647762636`, por lo que cualquier detalle arquitectónico o de entrenamiento debe consultarse en la model card original, preservada como `README.upstream.md` (38.670 bytes) dentro del propio repositorio.

Los únicos indicios técnicos presentes son la existencia de un `granite_thinking_parser.py` (4.649 bytes), que sugiere soporte de un modo de razonamiento con etiquetas think, y un `chat_template.jinja` (9.013 bytes) que define el formato de conversación. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas concretas.

## Capacidades

- Generación de texto en formato conversacional, con plantilla de chat propia (`chat_template.jinja`).
- Modo de razonamiento aparente, inferido de la presencia de `granite_thinking_parser.py` y de las etiquetas think en el parser; no se detallan sus características en la información disponible.
- Capacidades de código, matemáticas, tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Integración continua (CI) reproducible: descargar los pesos desde este espejo fijado a una revisión concreta evita que los pipelines se rompan por cambios upstream, gating o límites de tasa. Es el caso de uso declarado explícitamente por el autor del repositorio.
- Auditoría de procedencia de pesos: los hashes SHA-256/SHA-1 listados en el README permiten verificar que los ficheros descargados coinciden byte a byte con la revisión upstream, útil en entornos con requisitos de cadena de custodia.
- Despliegue en entornos air-gapped o con acceso restringido a Hugging Face: al ser un repositorio de descarga anónima, puede servir como fuente interna replicada para servir el modelo con vLLM o TGI en infraestructura propia.
- Evaluación comparativa de modelos de ~30 B: al ser idéntico al upstream, puede usarse como punto de partida para benchmarks internos de calidad, latencia y throughput sin depender del repositorio original.
- Fine-tuning supervisado sobre Granite 4.2 30B: los shards de safetensors y la licencia Apache 2.0 permiten adaptar el modelo a dominios específicos (por ejemplo, atención al cliente o generación de código) sin restricciones comerciales adicionales.
- Servicio de generación de texto conversacional: el `chat_template.jinja` incluido facilita el despliegue como asistente conversacional mediante APIs compatibles con OpenAI a través de vLLM o TGI, siempre que se validen antes las capacidades reales del modelo en la model card upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README del repositorio indica explícitamente que no se reportan resultados de evaluación y que ninguno debe atribuirse a este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 58,6 GB solo para pesos, más overhead de KV cache y activaciones; en la práctica se recomienda al menos 80 GB de VRAM para contexto moderado.
- Cuantización a 8 bits: alrededor de 30 GB de VRAM, viable en una A100 40 GB o H100 80 GB.
- Cuantización a 4 bits: alrededor de 15-18 GB de VRAM, potencialmente viable en GPUs de consumo de gama alta (RTX 4090 de 24 GB) con contexto limitado.
- GPUs recomendadas: A100 80 GB, H100 80 GB o múltiples A100 40 GB para bf16; RTX 4090 solo con cuantización agresiva.
- Opciones de despliegue: vLLM y TGI para serving de alto rendimiento en GPU; llama.cpp u Ollama para cuantizaciones GGUF en entornos con menos VRAM (los ficheros GGUF no están incluidos en este repositorio y habría que generarlos o buscarlos en el upstream).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| positron-ai/granite-4.2-30b (este repo) | ~29,3 B | no disponible | Apache 2.0 | Espejo CI de ibm-granite/granite-4.2-30b |
| ibm-granite/granite-4.2-30b (upstream) | ~29,3 B | no disponible | Apache 2.0 | Repositorio canonico en Hugging Face |
| Otros modelos de ~30 B de la familia Granite | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de información suficiente para comparar este modelo con alternativas concretas de otros autores (por ejemplo, familias de 27-32 B de otros laboratorios) en parámetros, contexto o rendimiento. Cualquier comparación debería hacerse contra la model card upstream.

## Limitaciones y advertencias

- Este repositorio es exclusivamente una fuente de descarga para CI; no es un canal de adquisición para procesamiento de pesos ni debe tratarse como fuente canónica (`bf16_source`). La referencia canónica es `ibm-granite/granite-4.2-30b`.
- No se reportan resultados de evaluación en este repositorio; cualquier cifra de benchmark atribuida a este repo sería incorrecta.
- Sesgos conocidos, riesgo de alucinación, limitaciones de contexto o idioma: no disponibles en la información proporcionada; deben consultarse en la model card upstream.
- Licencia Apache 2.0: permite uso comercial con las obligaciones estándar de atribución y notificación de cambios; no presenta restricciones adicionales conocidas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que refleja su carácter de espejo interno y no de distribución pública.
- Al ser un espejo fijado a una revisión concreta, no recibirá actualizaciones ni parches de seguridad del upstream; para mejoras o correcciones habrá que migrar a una revisión más reciente del repositorio original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/positron-ai/granite-4.2-30b
- Repositorio upstream: https://huggingface.co/ibm-granite/granite-4.2-30b
- Revisión upstream fijada: `9e668ce1c538387ef24d3644e9b0606647762636`
