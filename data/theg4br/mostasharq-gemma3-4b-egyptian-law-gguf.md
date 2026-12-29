# theg4br/MostasharQ-Gemma3-4B-Egyptian-Law-GGUF

## Resumen

MostasharQ Gemma3-4B Egyptian Law es un ajuste fino mediante LoRA del modelo instructivo `unsloth/gemma-3-4b-it`, desarrollado por el usuario `theg4br`, orientado a derecho egipcio. Resuelve la necesidad de un asistente de investigación jurídica en árabe egipcio (`arz`) y árabe estándar (`ar`) capaz de responder sobre legislación egipcia y jurisprudencia de la Corte de Casación y del Tribunal Constitucional Supremo. Se distribuye como adaptador PEFT y como cuantizaciones GGUF compatibles con `llama.cpp`.

El repositorio contiene únicamente el adaptador LoRA (`r=16`, `lora_alpha=32`) y los artefactos GGUF, no los pesos fusionados en 16 bits, que se publican en un repositorio hermano. El tamaño del repo es de 0,2 GB, lo que refleja que se trata de pesos de adaptador y cuantizaciones, no del modelo completo. Es relevante por ser uno de los pocos ajustes públicos especializados en derecho egipcio sobre la familia Gemma 3 de 4B, con licencia Apache 2.0 heredada y despliegue local viable en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA PEFT (r=16, lora_alpha=32) |
| Parametros totales | 4B (modelo base `unsloth/gemma-3-4b-it`); parametros del adaptador no disponibles |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (cuantizaciones especificas no disponibles); adaptador LoRA en safetensors |
| Idiomas soportados | Arabe (`ar`) y arabe egipcio (`arz`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) y GGUF (llama.cpp) |
| Libreria | PEFT (`peft`) |
| Modelo base | `unsloth/gemma-3-4b-it` |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-3-4b-it`, un transformer decoder-only de 4.000 millones de parametros de la familia Gemma 3 de Google. Sobre esta base se aplica un ajuste fino supervisado con LoRA de rango 16 y `lora_alpha=32`, realizado con Unsloth segun las etiquetas del repositorio. El adaptador se distribuye en el subdirectorio `lora_adapter/` junto con `adapter_model.safetensors`, `adapter_config.json`, el tokenizador y la plantilla de chat.

El corpus de entrenamiento se publica como `theg4br/mostasharq-egyptian-law-chatml` en formato ChatML, y segun la model card cubre legislacion egipcia y resoluciones de la Corte de Casacion y del Tribunal Constitucional Supremo. No se detalla el numero de tokens, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. La plantilla de chat requiere plegar el prompt de sistema dentro del primer turno de usuario para replicar el formato exacto de entrenamiento.

## Capacidades

- Generacion de texto en arabe estandar y arabe egipcio, con registro juridico.
- Investigacion juridica asistida sobre legislacion egipcia y jurisprudencia de la Corte de Casacion y del Tribunal Constitucional Supremo.
- Respuesta a preguntas sobre articulos legales y resoluciones, segun la model card.
- Integracion en pipelines de recuperacion aumentada (RAG), indicada en las etiquetas del repositorio (`rag`, `mostasharq`).
- Hereda las capacidades instructivas del modelo base Gemma 3 4B IT.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistente de investigacion juridica para abogados egipcios: el modelo responde en arabe egipcio sobre articulos y resoluciones, reduciendo el tiempo de localizacion textual antes de la verificacion manual en fuentes oficiales.
- Sistema RAG sobre corpus legislativo: encaja como generador final de respuestas a partir de fragmentos recuperados de leyes y sentencias, dado que el repositorio lo etiqueta explicitamente como modelo para RAG.
- Atencion al ciudadano en ventanilla digital: genera explicaciones en lenguaje llano de procedimientos legales en arabe egipcio para usuarios no especializados.
- Clasificacion y resumen de documentos juridicos: el ajuste sobre vocabulario legal egipcio permite resumir sentencias o contratos manteniendo terminologia tecnica.
- Soporte a despachos de bajo presupuesto: su tamano de 4B y distribucion GGUF permiten ejecucion local en estaciones de trabajo sin GPU de datacenter.
- Formacion y demos interactivas: sirve como base para aplicaciones educativas de derecho egipcio en entornos con conectividad limitada, ejecutando GGUF con `llama.cpp`.
- Reentrenamiento incremental: el adaptador LoRA publicado puede reutilizarse como punto de partida para nuevos ajustes sobre legislacion fiscal, laboral o administrativa sin cargar los pesos completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible cifra exacta en la informacion proporcionada; como referencia del modelo base de 4B en 16 bits se situaria en el entorno de 8-10 GB, y en cuantizaciones GGUF de 4 bits en torno a 3-4 GB (estimacion no confirmada en la model card).
- GPU recomendadas: no especificadas por el autor; el modelo base de 4B es compatible con GPU de consumo tipo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y GPU de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, en cuantizaciones GGUF de baja precision segun el tamano tipico de un modelo de 4B.
- Opciones de despliegue: `llama.cpp` (via GGUF), PEFT con Transformers para el adaptador, y pesos fusionados 16 bits para `vLLM` y Transformers en el repositorio hermano.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MostasharQ Gemma3-4B Egyptian Law | 4B + LoRA | No disponible | Derecho egipcio (ar, arz) | Apache 2.0 | Adaptador LoRA y GGUF en Hugging Face |
| Gemma 3 4B IT (`unsloth/gemma-3-4b-it`) | 4B | No disponible | Generalista multilingue | Gemma (terminos de Google) | Hugging Face |
| MostasharQ Gemma3-4B Egyptian Law (pesos fusionados) | 4B | No disponible | Derecho egipcio (ar, arz) | Apache 2.0 | Hugging Face (repositorio hermano) |

No se dispone de datos de benchmarks ni de otros modelos comparables especializados en derecho egipcio en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo es una herramienta de investigacion juridica asistida por IA y no un abogado licenciado.
- Riesgo de alucinacion en numeros de articulo y referencias a resoluciones judiciales; la model card exige verificar toda cita contra publicaciones legislativas oficiales egipcias.
- Idiomas limitados a arabe y arabe egipcio segun las etiquetas; no se documenta soporte en castellano ni en otras lenguas.
- La longitud de contexto no se especifica en la model card, por lo que conviene validar el comportamiento en documentos largos.
- El repositorio contiene solo el adaptador LoRA y GGUF; para inferencia con `vLLM` o Transformers en 16 bits hay que acudir al repositorio de pesos fusionados.
- La plantilla de chat exige plegar el prompt de sistema en el primer turno de usuario; no hacerlo puede degradar la calidad de las respuestas.
- Licencia Apache 2.0 declarada en el repositorio, pero el uso comercial debe comprobarse tambien frente a los terminos del modelo base Gemma 3, de los que depende el ajuste.
- No se documentan capacidades de tool calling ni de agentes, por lo que no es adecuado para flujos automatizados que requieran ejecucion de herramientas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/theg4br/MostasharQ-Gemma3-4B-Egyptian-Law-GGUF
- Repositorio de pesos fusionados: https://huggingface.co/theg4br/MostasharQ-Gemma3-4B-Egyptian-Law
- Dataset de entrenamiento: https://huggingface.co/datasets/theg4br/mostasharq-egyptian-law-chatml
- Modelo base: https://huggingface.co/unsloth/gemma-3-4b-it
