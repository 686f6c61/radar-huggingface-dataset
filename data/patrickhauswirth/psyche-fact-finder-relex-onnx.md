# patrickhauswirth/psyche-fact-finder-relex-onnx

## Resumen

`patrickhauswirth/psyche-fact-finder-relex-onnx` es un modelo de extraccion conjunta de entidades y relaciones (NER + RE) en formato ONNX con cuantizacion int8, derivado de `knowledgator/gliner-relex-base-v1.0` (Apache-2.0). El autor, patrickhauswirth, lo ha afinado para localizar nombres de personas, empresas, lugares y productos en registros personales (correo, notas, recibos) y las relaciones que los vinculan, como "works at", "lives in", "married to" o "owns".

El problema que resuelve es la extraccion de tripletas estructura das de texto no estructurado en entornos sin GPU y sin PyTorch: el modelo se ejecuta en CPU mediante onnxruntime con operadores `com.microsoft` y pesos de 8 bits en bloques de 32 (`MatMulNBits`). El repositorio ocupa 0,3 GB e incluye `reader.int8.onnx`, `tokenizer.json` y un `manifest.json` con los hashes SHA-256.

Es relevante porque demuestra un flujo reproducible de destilacion y exportacion a ONNX de un modelo GLiNER-Relex, con un etiquetado generado por un modelo abierto (`Qwen/Qwen3.6-35B-A3B-FP8`, Apache-2.0) en lugar de anotacion humana, lo que da una referencia clara del nivel real de fiabilidad de este tipo de extraccion automatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER-Relex (encoder transformer con cabezas de extraccion de spans y relaciones); exportado a ONNX |
| Parametros totales | no disponible (pesos int8 en bloques de 32; repo de 0,3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por ventana (los textos largos deben dividirse) |
| Tipos de cuantizacion | int8 (bloques de 32, operador `MatMulNBits` de onnxruntime) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`reader.int8.onnx`) + `tokenizer.json` + `manifest.json` |
| Modelo base | knowledgator/gliner-relex-base-v1.0 |
| Entradas | `input_ids`, `attention_mask`, `words_mask`, `text_lengths` |
| Salidas | `logits`, `rel_idx`, `rel_logits`, `rel_mask`, `entity_spans` |
| Libreria / pipeline | onnx / token-classification |
| Dataset | HuggingFaceFW/fineweb (ODC-By 1.0) + textos sinteticos |

## Arquitectura y entrenamiento

El modelo parte de `knowledgator/gliner-relex-base-v1.0`, un encoder tipo transformer con cabezas de prediccion de spans y de relaciones por pares de spans, que se consulta con plantillas de tipos de entidad y de relacion en lenguaje natural (por ejemplo, "a person's name" o "works at"). Sobre esa base, el autor realizo un afinado adicional y lo exporto a ONNX con pesos de 8 bits en bloques de 32, de modo que la inferencia puede ejecutarse en CPU con onnxruntime y los operadores `com.microsoft`, sin PyTorch. Las entradas incluyen `words_mask` y `text_lengths`, es decir, la palabra original a la que pertenece cada token, y las salidas cubren logits de entidad, indices y logits de relacion y `entity_spans`.

El entrenamiento uso unas 12.000 textos en ingles: la mayoria generados con un modelo abierto y nombres aleatorios de Faker (MIT), y el resto pasajes publicos de FineWeb (ODC-By 1.0). El etiquetado lo realizo `Qwen/Qwen3.6-35B-A3B-FP8` (Apache-2.0), leyendo cada texto dos veces y aceptando una relacion solo cuando ambas lecturas coincidian. No se emplearon registros personales reales ni salidas de modelos cerrados. No se detalla si hubo RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Extraccion de entidades nombradas mediante consultas en lenguaje natural: nombres de personas, empresas u organizaciones, ciudades o lugares, y productos, dispositivos, vehiculos, aplicaciones o mascotas.
- Extraccion de relaciones entre entidades: "works at", "lives in", "located in", "met with", "bought from", "travelled to", "travelled with", "reports to", "married to", "parent of", "sibling of", "member of", "owns".
- Token classification con salida directa de spans (`entity_spans`) y de logits de relacion, sin necesidad de postprocesado de generacion.
- Ejecucion en CPU sin PyTorch mediante onnxruntime con operadores `com.microsoft`.
- Soporte de cuantizacion int8 en bloques de 32 como modo de despliegue por defecto.
- No genera texto: solo marca spans y relaciones en el texto que se le entrega.
- Solo ingles; los textos largos deben trocearse en ventanas de 512 tokens.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Digitalizacion de recibos y facturas: extraer el proveedor ("bought from"), el lugar ("located in") y los productos a partir de OCR, usando ventanas de 512 tokens y ejecucion en CPU en el propio dispositivo.
- Enriquecimiento de correo personal: detectar personas, empresas y relaciones como "works at" o "reports to" para construir un grafo de contactos y alimentar un buscador semantico interno.
- Construccion de grafos de conocimiento en dispositivos de baja potencia: al ser un ONNX int8 que corre sin GPU, permite procesar notas y agendas localmente sin enviar datos a servicios externos.
- Triaje de documentacion legal o administrativa: localizar partes implicadas ("married to", "parent of", "member of") y relaciones sociedades, como paso previo a revision humana.
- Pipeline de extraccion dentro de un ETL: usar `entity_spans` y `rel_logits` como etapa de preetiquetado en un proceso de anotacion o como filtro para priorizar documentos que contienen relaciones de interes.
- Analisis de notas de campo o viajes: extraer "travelled to", "travelled with" y lugares mencionados para generar itinerarios o resumenes estructurados que luego consume otro modelo de texto.
- Prototipado de apps de gestion de contactos y CRM ligero: clasificar menciones de empresas y cargos en correos y notas con coste de inferencia muy bajo en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta dos conjuntos de evaluacion propios, medidos sobre texto no visto durante el entrenamiento y con etiquetas generadas por un modelo mas fuerte, no por anotadores humanos:

| Conjunto | Precision (aciertos de lo que dice) | Cobertura (encontrado de lo que hay) |
|---|---|---|
| Registros inventados, siete relaciones comunes (pesos full, corte 0,5) | 123 de 199 | 73 de 137 |
| Registros inventados, seis relaciones de familia, club, jefe y propiedad (mismos ajustes) | 184 de 289 | 137 de 214 |

## Requisitos de hardware

- El modelo esta pensado para inferencia en CPU: no requiere GPU ni PyTorch, solo onnxruntime con el paquete de operadores `com.microsoft`.
- VRAM estimada: no disponible. El archivo `reader.int8.onnx` y el tokenizer ocupan conjuntamente 0,3 GB de repositorio, por lo que la huella en memoria es del orden de cientos de megabytes.
- GPU recomendadas: no aplica; no hay datos de rendimiento en GPU. Cabe en cualquier GPU consumer si se usa con un backend compatible con ONNX, pero no se reportan cifras.
- Despliegue: onnxruntime (CPU, operadores `com.microsoft`), integrable en contenedores o en aplicaciones de escritorio. No hay instrucciones publicadas para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponible. En la model card no se publican cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| patrickhauswirth/psyche-fact-finder-relex-onnx | no disponible | 512 tokens | Precision 123/199 y cobertura 73/137 en relaciones comunes (conjunto propio) | Apache-2.0 | ONNX int8 |
| knowledgator/gliner-relex-base-v1.0 (modelo base) | no disponible | no disponible | Base de la anterior; sin cifras propias en la informacion disponible | Apache-2.0 | safetensors (no confirmado en la informacion disponible) |
| Qwen/Qwen3.6-35B-A3B-FP8 | 35B totales / 3B activos | no disponible | Modelo generativo usado como etiquetador; resultados no comparables en la misma tarea | Apache-2.0 | no disponible |

Los tres modelos coexistiran en el repositorio: el base aporta la arquitectura GLiNER-Relex, el aqui descrito es su variante afinada y cuantizada a ONNX, y el modelo Qwen actuo como etiquetador de los datos de entrenamiento.

## Limitaciones y advertencias

- No genera texto: solo etiqueta spans y relaciones, por lo que no sirve como sustituto de un LLM generativo.
- La evaluacion se hizo con etiquetas de un modelo, no de humanos, y sobre un conjunto propio de tamano reducido; las cifras de precision y cobertura deben tomarse como orientativas.
- La relacion mas debil es "reports to" (16 de 45 aciertos): confunde jefes antiguos con jefes actuales.
- Se indica explicitamente que el modelo es "un solo lector" y que su salida debe usarse como indicio a ponderar con otras evidencias, no como un hecho.
- Solo se ha probado en ingles; el comportamiento en castellano u otros idiomas no esta documentado.
- Longitud de contexto limitada a 512 tokens por ventana; los documentos largos se trocean y pueden perder relaciones entre fragmentos.
- Los textos de entrenamiento son mayoritariamente sinteticos con nombres aleatorios (Faker); cualquier coincidencia con personas o empresas reales es accidental.
- Licencia Apache-2.0: permite uso comercial, pero conviene atribuir y declarar las modificaciones (afinado, conversion a ONNX, cuantizacion a 8 bits) y respetar las licencias de los datos derivados de FineWeb (ODC-By 1.0) y Faker (MIT).
- Dependencia tecnica de onnxruntime con los operadores `com.microsoft`: algunos entornos o backends ONNX sin ese paquete pueden no cargar `MatMulNBits`.
- No hay benchmarks publicos externos, ni datos de latencia, ni comparativas oficiales con modelos equivalentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickhauswirth/psyche-fact-finder-relex-onnx
- Modelo base: https://huggingface.co/knowledgator/gliner-relex-base-v1.0
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Modelo etiquetador: https://huggingface.co/Qwen/Qwen3.6-35B-A3B-FP8
- Faker (generacion de nombres sinteticos): https://github.com/joke2k/faker
