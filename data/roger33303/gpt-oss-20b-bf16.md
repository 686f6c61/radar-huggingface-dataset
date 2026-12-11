# roger33303/gpt-oss-20b-BF16

## Resumen

gpt-oss-20b-BF16 es una redistribucion en precision BF16 del modelo abierto gpt-oss-20b de OpenAI, publicada por el usuario roger33303 como parte de su participacion en la competicion White Circle Halo (pista `ft-gpt-oss`). El modelo base, desarrollado por OpenAI, es un transformer denso de aproximadamente 20.900 millones de parametros disenado para generacion de texto y razonamiento conversacional. La particularidad de esta version es que los expertos cuantizados originalmente en MXFP4 se han decodificado a BF16 mediante la herramienta `Mxfp4Decode` de Halo 1.3.0, manteniendo los mismos pesos pero en tensores BF16 planos.

La motivacion de esta conversion es practica: al disponer de pesos en BF16 sin cuantizacion de por medio, es posible fusionar adaptadores LoRA directamente sobre el modelo y servirlo con vLLM, algo que resulta problematico con la representacion MXFP4 original. El autor lo emplea como base de fusion para sus checkpoints SFT y como linea base de evaluacion en sus tablas comparativas.

El modelo se distribuye bajo licencia Apache-2.0, ocupa 41,9 GB en el repositorio y esta pensado para investigadores y desarrolladores que necesiten una base BF16 limpia sobre la que aplicar fine-tuning o servir en produccion con infraestructura estandar de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (gpt-oss), pesos decodificados de MXFP4 a BF16 |
| Parametros totales | 20.914.757.184 (~20,9 mil millones) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (esta version); el modelo base original usa MXFP4 en los expertos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del gpt-oss-20b original de OpenAI: un transformer denso de unos 20,9 mil millones de parametros. La unica modificacion respecto al checkpoint original (revision `6cee5e81ee83917806bbde320786a8fb61efebee`) es la decodificacion de los expertos cuantizados en MXFP4 a BF16 mediante `Mxfp4Decode` de Halo 1.3.0. No se ha reentrenado ni ajustado el modelo: los pesos son equivalentes a los originales, solo cambia su representacion numerica.

No se dispone en la informacion proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia conversion de formato. El modelo base incluye modo de razonamiento, segun se desprende del parametro `reasoning_effort` empleado en la evaluacion del autor.

## Capacidades

- Generacion de texto conversacional en formato multi-turno.
- Razonamiento con modo configurable (`reasoning_effort`), empleado en la evaluacion con valor bajo.
- Respuesta a preguntas de conocimiento general (evaluado en MMLU).
- Evaluacion de cumplimiento normativo, en concreto del Reglamento Europeo de IA (EU AI Act), segun la tarea de la competicion del autor.
- Servible mediante vLLM, lo que habilita despliegue en produccion con batching continuo.
- Compatibilidad con fusion de adaptadores LoRA sobre los pesos BF16.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de vision o audio: no disponibles.
- Cobertura multilingue: no disponible.

## Casos de uso

- Base para fine-tuning con LoRA: al estar en BF16 plano, permite fusionar adaptadores directamente sobre los pesos sin las complicaciones de la representacion MXFP4, lo que simplifica los pipelines de ajuste supervisado.
- Servicio de inferencia con vLLM: el autor lo despliega con vLLM 0.32.0 sobre una GPU H200, lo que demuestra su viabilidad para servir cargas conversacionales con batching continuo.
- Evaluacion comparativa de modelos: sirve como linea base reproducible en tablas de benchmarks, como hace el autor con MMLU y AIReg-Bench.
- Auditoria de cumplimiento normativo: la tarea de la competicion (EU AI Act gap auditor) muestra su uso para analizar brechas de conformidad en sistemas de IA.
- Generacion de texto en aplicaciones de investigacion: su tamano de ~21 mil millones de parametros y licencia Apache-2.0 lo hacen adecuado para experimentacion academica sin restricciones comerciales.
- Prototipado de asistentes conversacionales: el formato conversacional y el modo de razonamiento permiten construir asistentes multi-turno antes de escalar a modelos mayores.
- Reproduccion de resultados: al fijar la revision del modelo base y el formato BF16, facilita la replicacion de experimentos en entornos con distintas configuraciones de hardware.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, comparando este modelo con su fine-tune v5 Charlie:

| Medida | Este modelo (BF16) | v5 Charlie (LoRA) |
|---|---|---|
| EU AI Act task score, test split (media de 3 semillas) | 0,411 | 0,887 |
| MMLU validation accuracy | 0,896 | 0,847 |
| MMLU test accuracy (14.042 preguntas) | 0,840 | 0,794 |
| AIReg-Bench kappa (parse lenient, 120 items) | 0,744 | 0,761 |

La evaluacion se realizo con vLLM 0.32.0 sobre 1x H200, temperatura 0,3, `reasoning_effort` bajo y `max_tokens` 16000. No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 42 GB solo para pesos, mas overhead de KV cache y activaciones; se recomienda al menos 48-80 GB para contexto amplio.
- GPU recomendadas: H200 (configuracion usada por el autor), A100 80 GB, H100 80 GB.
- Cabe en GPU de consumo: no en BF16 con contexto largo; seria necesario cuantizar a formatos de 8 o 4 bits (no incluidos en este repositorio) para GPUs como RTX 4090 (24 GB) o RTX 3090.
- Opciones de despliegue: vLLM (verificado por el autor con la version 0.32.0); llama.cpp, Ollama y TGI no estan confirmados en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-BF16 (este) | ~20,9 B | no disponible | Apache-2.0 | safetensors BF16 | Hugging Face |
| openai/gpt-oss-20b (base) | ~20,9 B | no disponible | Apache-2.0 | MXFP4 | Hugging Face |
| charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c | ~20,9 B (LoRA) | no disponible | no disponible | LoRA sobre base | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks frente a modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Es una redistribucion, no un modelo nuevo: hereda todos los sesgos, riesgos de alucinacion y limitaciones del gpt-oss-20b original de OpenAI.
- No se documentan los idiomas soportados; el rendimiento fuera del ingles no esta verificado.
- El rendimiento en la tarea especifica de EU AI Act es bajo (0,411), lo que sugiere que sin fine-tuning no es fiable para auditoria normativa.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base original de OpenAI por si anaden restricciones adicionales.
- El repositorio ocupa 41,9 GB, lo que exige almacenamiento y ancho de banda considerables para su descarga y despliegue.
- El autor no garantiza soporte ni mantenimiento; es un artefacto de competicion con pocas descargas (103) y sin likes.
- La ausencia de pesos cuantizados en el repositorio limita su uso en hardware de consumo sin conversion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roger33303/gpt-oss-20b-BF16
- Modelo base original: https://huggingface.co/openai/gpt-oss-20b
- Fine-tune v5 Charlie: https://huggingface.co/charlie-halo/halo-gpt-oss-20b-eu-ai-act-gap-sft-lora-v5c
- Repositorio Halo: https://github.com/whitecircle/halo
- Writeup (Space): https://huggingface.co/spaces/charlie-halo/charlie-eu-ai-act-gap-auditor
