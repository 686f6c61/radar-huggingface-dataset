# paulmonday/Qwen4-35B-A3B-Austen-LoRA

## Resumen

Qwen4-35B-A3B-Austen-LoRA es un adaptador LoRA de estilo literario entrenado sobre el modelo base Qwen/Qwen4-35B-A3B, un modelo de arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos. Lo publica el usuario paulmonday en Hugging Face bajo licencia Apache 2.0, con el objetivo concreto de generar pasajes de ficcion en el estilo de Jane Austen a partir de un breve estructurado.

No es un modelo autonomo: el propio autor lo describe como la segunda etapa de un proceso de tres (esquema con un LLM fuerte, borrador con este adaptador, refinado con otro LLM fuerte). El adaptador esta especializado en prosa y voz narrativa, pero carece de juicio sobre la trama, por lo que necesita un planificador externo que le proporcione los eventos de cada escena. Su relevancia radica en mostrar un caso de uso muy especifico de fine-tuning con LoRA sobre un modelo MoE grande, con soporte para vLLM y un pipeline reproducible incluido en el repositorio.

El adaptador se entreno con 1.981 pasajes procedentes de siete novelas de Jane Austen de Project Gutenberg, y el repositorio ocupa 2,3 GB. El modelo base emplea una tabla de n-gramas de aproximadamente 41 GB que, segun el autor, se mantiene en RAM del sistema con la configuracion de despliegue recomendada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Qwen/Qwen4-35B-A3B, modelo base MoE |
| Parametros totales | 35.000 millones (modelo base) |
| Parametros activos | 3.000 millones (modelo base, MoE) |
| Longitud de contexto | 8.192 tokens (configuracion de despliegue recomendada con `--max-model-len 8192`) |
| Tipos de cuantizacion | No disponible (el autor indica que las versiones cuantizadas no se han probado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 entrenado durante una epoca con tasa de aprendizaje 1,9e-4 y tamano de lote 16, usando la plataforma Tinker. El adaptador cubre no solo las capas de atencion sino tambien los expertos compartidos y la capa de salida del modelo base, lo que obliga a activar flags especificos de vLLM (`--enable-moe-shared-loras`, `--enable-lora-embedding-modules`, `--max-lora-rank 128`, `--max-expert-lora-rank 32`). El campo `in_proj_qkv` aparece con rango 96 porque almacena tres adaptadores de rango 32 fusionados, tal como exige vLLM.

Los datos de entrenamiento son 1.981 pasajes extraidos de siete novelas de Jane Austen (Pride and Prejudice, Sense and Sensibility, Emma, Mansfield Park, Northanger Abbey, Persuasion y Lady Susan) descargadas de Project Gutenberg. Para cada pasaje, un LLM genero un breve estructurado con cinco etiquetas fijas (Setting, Characters, Narration, Context y Events), y el adaptador aprendio a reconstruir el pasaje original a partir de ese breve. Se reservaron 40 pasajes adicionales como conjunto de validacion. El formato del breve es estricto: el adaptador solo se entreno con esa estructura y ese orden de etiquetas, y funciona notablemente peor con breves escasos de detalle.

El autor no ha probado el adaptador con PEFT/transformers, SGLang, llama.cpp ni la fusion en el modelo base. El despliegue validado es exclusivamente con vLLM en una build nightly concreta (`0.36.0rc1.dev304+g11fe12931`) y transformers 5.27.1, dado que vLLM 0.35.0 no soporta el modelo base.

## Capacidades

- Generacion de prosa de ficcion en ingles imitando el estilo de Jane Austen (sintaxis, registro, dialogos y voz narrativa de la epoca).
- Redaccion de pasajes de 250 a 450 palabras a partir de un breve estructurado con cinco campos obligatorios.
- Transferencia de estilo literario: el adaptador reproduce el estilo aunque el contenido proceda de un esquema moderno.
- Integracion en un pipeline de tres etapas con modelos externos (esquema y refinado) mediante una API compatible con OpenAI.
- Generacion de dialogos con atribucion de voz y caracterizacion por personaje, siempre que el breve especifique quien sabe que.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No es multilingue: solo ingles.

## Casos de uso

- Generacion de ficcion asistida por IA: el adaptador redacta escenas individuales de 250 a 450 palabras a partir de un breve detallado, mientras un LLM fuerte planifica la trama y revisa el resultado. Es adecuado porque el adaptador produce prosa de calidad Austen pero carece de coherencia argumental propia.
- Creacion de relatos por lotes con control editorial: un pipeline automatizado puede generar decenas de borradores a partir de esquemas predefinidos y seleccionar los mejores, aprovechando la reproducibilidad del prompt de entrenamiento incluido en `pipeline.py`.
- Prototipado de estilo para escritura creativa: autores que quieran explorar variantes de una escena en registro austeniano pueden generar borradores rapidos y editarlos manualmente, ya que el adaptador mantiene la voz pero no necesita coherencia global.
- Investigacion sobre transferencia de estilo con LoRA en modelos MoE: el repositorio documenta el proceso completo (datos, hiperparametros, flags de vLLM, evaluacion de solapamiento de palabras) y sirve como referencia metodologica reproducible.
- Generacion de dialogos historicos para juegos o narrativa interactiva: el adaptador produce intercambios con caracterizacion de epoca, util si el sistema externo gestiona el estado de la historia y la consistencia de los personajes.
- Evaluacion de pipelines de refinado: el autor reporta que el 85 % de las palabras finales provienen de los borradores del adaptador (medido como secuencias compartidas de cuatro palabras), lo que permite usar este adaptador como banco de pruebas para estudiar cuanto trabajo de edicion requiere un LLM fuerte para pulir un borrador especializado.
- Generacion de texto de dominio publico con estilo consistente: al entrenarse sobre obras de Project Gutenberg y publicarse bajo Apache 2.0, puede usarse en proyectos educativos o de divulgacion que necesiten prosa de epoca sin restricciones de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato cuantitativo de evaluacion es el porcentaje de palabras del texto final que provienen de los borradores del adaptador: 85 % en los relatos de prueba del autor (medido como secuencias compartidas de cuatro palabras) y aproximadamente 73 % en el ejemplo publico `examples/legacy`, donde Claude Opus realizo las etapas 1 y 3.

## Requisitos de hardware

- VRAM estimada: aproximadamente 87 GB con la configuracion recomendada, medido en una GPU RTX PRO 6000 de 96 GB.
- La tabla de n-gramas del modelo base (unos 41 GB) se mantiene en RAM del sistema mediante `--engram-config '{"cpu_offload":true,"dp_shared_memory":false}'`, por lo que se necesita tambien una cantidad considerable de memoria de host.
- GPU recomendadas: RTX PRO 6000 de 96 GB (unica configuracion probada por el autor). No hay datos de A100, H100 ni otras GPUs.
- No cabe en GPU de consumo: el autor indica explicitamente que las tarjetas mas pequenas y las versiones cuantizadas no se han probado.
- Opciones de despliegue: vLLM en build nightly (`0.36.0rc1.dev304+g11fe12931`) con transformers 5.27.1. No soportado o no probado: PEFT/transformers, SGLang, llama.cpp, Ollama, TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Austen-LoRA | 35B totales / 3B activos (base MoE) + adaptador LoRA | 8.192 tokens (config. recomendada) | Estilo Austen, ficcion en ingles | Apache 2.0 | Hugging Face, requiere vLLM nightly |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible en la informacion proporcionada | Proposito general | No disponible en la informacion proporcionada | Hugging Face |
| Adaptadores LoRA de estilo literario genericos | Depende del modelo base | Depende del modelo base | Estilo generico, sin dominio fijo | Variable | Variable |

El autor no publica comparativas frente a otros adaptadores de estilo ni frente al modelo base sin adaptador. Los datos del modelo base Qwen4-35B-A3B no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no funciona de forma autonoma: el autor advierte explicitamente que "no esta pensado para usarse solo". Sin un esquema previo de un LLM fuerte, pierde el rastro de quien sabe que y produce tramas incoherentes.
- Entrenado con un unico formato de prompt (cinco etiquetas en orden fijo). Cualquier desviacion del formato degrada la calidad de salida.
- Breves escasos de detalle producen resultados pobres: el adaptador no inventa una trama coherente por si mismo.
- Solo ingles. No hay soporte multilingue.
- Sesgos: al entrenarse exclusivamente con novelas de Jane Austen, el registro, los roles de genero y las convenciones sociales reflejan la Inglaterra de principios del siglo XIX. Puede reproducir estereotipos de epoca.
- Riesgo de alucinacion: el adaptador puede inventar detalles inconsistentes con el breve o con escenas anteriores, especialmente en cadenas largas de eventos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia cuyas condiciones no se detallan en la informacion proporcionada.
- Requiere `--trust-remote-code`, que ejecuta archivos Python del repositorio del modelo base; debe auditarse antes de desplegar en produccion.
- Compatibilidad fragil: vLLM 0.35.0 no soporta el modelo base y solo se ha validado una build nightly concreta.
- No se ha probado la fusion del adaptador en el modelo base, ni PEFT/transformers, SGLang o llama.cpp.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.
- Las versiones cuantizadas no se han probado, lo que limita el despliegue en hardware de menor capacidad.

## Enlaces

- Hugging Face: https://huggingface.co/paulmonday/Qwen4-35B-A3B-Austen-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de vLLM (build nightly): https://wheels.vllm.ai/nightly/cu132
- Project Gutenberg (fuente de los textos de entrenamiento): https://www.gutenberg.org
- Archivos del repositorio mencionados en la model card: `prompts/outline.md`, `pipeline.py`, `prompts/refine.md`, `examples/legacy/story.md`, `examples/legacy/drafts.md` (accesibles desde la pagina del modelo en Hugging Face)
