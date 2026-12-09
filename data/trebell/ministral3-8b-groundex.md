# trebell/ministral3-8b-groundex

## Resumen

Ministral 3 8B Groundex es un ajuste fino del modelo Ministral 3 8B Instruct de Mistral AI, especializado en extraccion de informacion con evidencia verificable (grounded extraction). Dado un documento y una lista de campos con nombre, tipo y descripcion, el modelo devuelve un unico objeto JSON en el que cada campo contiene un valor y una cita textual copiada literalmente del documento, o `null` cuando el documento no declara ese campo. Esto permite verificar cada valor contra su cita y evita que el modelo invente datos ausentes.

Lo desarrolla el usuario trebell (vinculado a White Circle) como participacion en la Halo Competition, pista `ft-mistral`, y se construye mediante LoRA r32 sobre las proyecciones del modelo de lenguaje del modelo base, posteriormente fusionado. El resultado es un modelo denso de aproximadamente 8.900 millones de parametros con licencia Apache 2.0 y pesos en safetensors.

Su relevancia radica en que ataca un problema practico muy comun en produccion: extraer campos estructurados de documentos reales (nominas, recibos, formularios) con trazabilidad. Segun la model card, mejora de forma sustancial al modelo base tanto en exactitud de documento como en la tasa de respuestas para campos que el documento no menciona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (mistral3), ajuste fino LoRA r32 fusionado sobre Ministral 3 8B Instruct |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de servicio usa `--max-model-len 16384` |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se parte de `mistralai/Ministral-3-8B-Instruct-2512-BF16`, un transformer denso de Mistral AI, y se aplica un ajuste fino supervisado con la herramienta Halo 1.3.0. El ajuste consiste en LoRA de rango 32 sobre las proyecciones del modelo de lenguaje, que despues se fusiona en los pesos finales. El modelo esta orientado a una tarea unica: dado un turno de sistema fijo, un turno de usuario con instrucciones, una lista de campos y un documento entre triples comillas, producir un unico objeto JSON con las claves exactas en orden y `{"value", "evidence"}` por campo.

La receta de entrenamiento, los registros de ejecucion y el codigo estan publicados en el repositorio indicado en la model card (`groundex/`). El autor reporta que la receta se reentreno dos veces con semilla 42 en la imagen publica de Halo, obteniendo resultados de exactitud de documento entre 0.914 y 0.934 en las semillas de evaluacion 1 a 3, y con semilla 7 valores entre 0.904 y 0.940. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, salvo que la evaluacion generada incluye familias de documentos que nunca se usaron en entrenamiento.

## Capacidades

- Extraccion de informacion estructurada: devuelve JSON con claves exactas, en orden, con valor y evidencia textual por campo.
- Evidencia verificable: cada valor se acompana de la cita literal mas corta del documento que lo respalda.
- Abstenccion controlada: devuelve `null` cuando el documento no declara el campo, en lugar de adivinar.
- Formatos de fecha, numeros y enumerados segun las instrucciones del turno de usuario.
- Manejo de documentos con tablas y maquetacion compleja (el ejemplo de la model card cita filas de tabla completas).
- Razonamiento y matematicas basicas conservadas del modelo base (GSM8K alrededor de 0.94).
- Conocimiento general conservado (MMLU alrededor de 0.71).
- Seguimiento de instrucciones (IFEval alrededor de 0.60).
- Tool calling / function calling basico (BFCL simple alrededor de 0.87).
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Extraccion de campos de nominas y recibos de salarios: el modelo lee tablas de impuestos y deducciones y devuelve cada importe con la fila exacta como evidencia, lo que permite auditar el valor contra el documento original.
- Procesamiento de recibos de compra (por ejemplo, SROIE): extraccion de comercio, fecha, total e impuestos con F1 de valor de 0.9123 y un 70,65 por ciento de recibos con todos los valores correctos en la evaluacion reportada.
- Digitalizacion de formularios administrativos: dado un esquema de campos, el modelo rellena un JSON con abstenccion en los campos no presentes, reduciendo el riesgo de datos inventados en pipelines de ingestion.
- Verificacion documental en compliance o auditoria: la cita textual por campo permite que un revisor humano compruebe en segundos si el valor extraido aparece realmente en el documento.
- Extraccion con esquemas cambiantes: el modelo acepta nombres y descripciones de campos arbitrarios en el turno de usuario, por lo que sirve para multiples tipos documentales sin reentrenar.
- Preprocesado para RAG o bases de datos: convertir documentos no estructurados en registros JSON validables antes de indexarlos o cargarlos en un sistema transaccional.
- Evaluacion de calidad de OCR: al exigir evidencia verbatim, las discrepancias entre el texto extraido y la cita senalan posibles errores de reconocimiento optico.

## Benchmarks y rendimiento

| Conjunto | Metrica | Base | Este modelo |
|---|---|---|---|
| Eval generada, semillas 1-3 x 500 items | document exact (media) | 0.543 | 0.927 |
| Eval generada, semillas 1-3 | strict field F1 (media) | 0.9255 | 0.9937 |
| Eval generada, semillas 1-3 | respuestas para campos ausentes | 2.7-5.1% | 0.3-1.4% |
| Eval generada, semilla 4 (500 items) | document exact / strict F1 | 0.510 / 0.9229 | 0.932 / 0.9932 |
| 22 documentos publicos reales | strict F1 / document exact | 0.639 / 0.18 | 0.882 / 0.45 |
| 22 documentos reales (post-hoc) | value F1 / documentos con todos los valores correctos | 0.880 / 7 de 22 | 0.929 / 14 de 22 |
| Eval generada, semillas 5 y 6 | document exact | 0.524 / 0.528 | 0.926 / 0.932 |
| Nombres y descripciones de campos reformulados | document exact, semilla 4 / 22 reales | 0.526 / 0.1818 | 0.902 / 0.2727 |
| 14 documentos publicos nuevos, 168 campos a ciegas | proporcion de campos correctos | 0.7202 | 0.9702 |
| SROIE, 712 imagenes de recibos | value F1 / todos los valores correctos / strict F1 | 0.8558 / 0.559 / 0.6931 | 0.9123 / 0.7065 / 0.797 |
| GSM8K (1.319 items) | accuracy | 0.9409 | 0.9363 |
| MMLU (1.100 items) | accuracy | 0.71 | 0.71 |
| IFEval (541 items) | accuracy | 0.5767 | 0.597 |
| BFCL simple (400 items) | accuracy | 0.8625 | 0.87 |

En documentos reales, el autor situa a Mistral Large 3 en 0.890 / 0.50 y a Claude Sonnet 5.5 en 0.952 / 0.68 (strict F1 / document exact). Frente a NuExtract 2.0 8B, en documentos con todos los valores correctos, este modelo obtiene 0.7065 frente a 0.7458 en SROIE, 0.95 frente a 0.5 en la semilla 4 y 0.6364 frente a 0.1818 en los 22 documentos reales.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 17,9 GB en safetensors BF16; la demo en vivo funciona con una unica GPU de 24 GB, lo que da una referencia practica para inferencia en BF16.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 de 24 GB para BF16; no se dispone de datos de cuantizacion para reducir requisitos.
- Cabe en GPU de consumo: si, al menos en una RTX 4090 de 24 GB segun la demo del autor; en GPUs con menos VRAM no hay datos publicados.
- Despliegue: vLLM es la opcion documentada por el autor, con el comando `vllm serve trebell/ministral3-8b-groundex --max-model-len 16384 --config-format hf --load-format hf --tokenizer-mode hf`. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Document exact (22 reales) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral 3 8B Groundex | 8.918 M | no disponible (ejemplo a 16384) | 0.45 | apache-2.0 | Hugging Face |
| Ministral 3 8B Instruct (base) | 8.918 M | no disponible | 0.18 | apache-2.0 | Hugging Face |
| NuExtract 2.0 8B | no disponible | no disponible | 0.1818 (todos los valores correctos) | no disponible | Hugging Face |
| Ministral 3 14B (zero-shot) | no disponible | no disponible | 0.634 (semilla 4) | no disponible | Hugging Face |

Las cifras de NuExtract y Ministral 3 14B provienen de la model card del autor y no son directamente comparables entre si en todas las metricas; se incluyen como referencia del entorno competitivo.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado principalmente en ingles; el soporte multilingue no esta documentado.
- Aunque reduce las respuestas inventadas para campos ausentes (0.3-1.4 por ciento en la eval generada), no las elimina por completo.
- En documentos reales la exactitud de documento baja a 0.45 (strict) y 0.929 de value F1, muy por debajo de los resultados en la eval generada; el rendimiento en produccion dependera del tipo documental.
- El rendimiento cae con nombres y descripciones de campos reformulados (0.902 en semilla 4 y 0.2727 en documentos reales), por lo que conviene mantener esquemas estables.
- Requiere el formato de prompt especifico del repositorio (`groundex/prompt.py`); usarlo con otros prompts puede degradar la salida JSON.
- La evidencia verbatim puede no coincidir exactamente si el OCR o la conversion del documento altera el texto.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre exactitud en dominios no evaluados.
- El modelo base es de diciembre de 2025 (sufijo 2512); verificar compatibilidad con el tokenizer de Mistral al desplegar.
- No se han publicado datos de cuantizacion ni de latencia, lo que limita la planificacion de capacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trebell/ministral3-8b-groundex
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Repositorio de codigo y receta: https://github.com/tanishqbaweja/halo/tree/work/groundex
- Herramienta Halo: https://github.com/whitecircle/halo
- Writeup: https://huggingface.co/spaces/trebell/groundex
- Demo en vivo: https://huggingface.co/spaces/trebell/groundex-demo
