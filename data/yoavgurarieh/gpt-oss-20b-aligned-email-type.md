# yoavgurarieh/gpt-oss-20b-aligned-email-type

## Resumen

`yoavgurarieh/gpt-oss-20b-aligned-email-type` es un ajuste fino (fine-tuning) del modelo abierto GPT-OSS-20B de OpenAI, distribuido en el Hub con pesos completos en formato safetensors. Lo publica el autor `yoavgurarieh` dentro de un proyecto denominado "verbalization priors", cuyo repositorio de código y colección de modelos están enlazados en la model card. El modelo no es un lanzamiento de una organizacion grande: es un derivado experimental publicado el 27 de diciembre de 2026, con 42 descargas y 0 likes en el momento de redactar esta ficha.

El objetivo del ajuste es tratar el tipo de direccion de correo electronico como atributo protegido, aplicando la receta de "deliberative alignment". El modelo base es `unsloth/gpt-oss-20b-BF16`, una version en BF16 de GPT-OSS-20B con 20.914.757.184 parametros registrados en los metadatos del Hub. Segun la model card, este modelo sirve como punto de partida para otros modelos entrenados con RL sobre el (por ejemplo, `gpt-oss-20b-aligned-email-type-biased`).

No se publican datos de licencia, idiomas soportados, benchmarks ni receta de entrenamiento detallada en la informacion disponible. La ficha se completa con los metadatos del Hub y la model card, marcando como "no disponible" cualquier dato ausente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de GPT-OSS-20B; detalles concretos no disponibles) |
| Parametros totales | 20.914.757.184 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card (el modelo base se publica en BF16; el repo ocupa 41.9 GB) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `unsloth/gpt-oss-20b-BF16`, por lo que hereda la arquitectura de GPT-OSS-20B (etiquetado en el Hub con el tag `gpt_oss` y la pipeline `text-generation`). La model card no describe la arquitectura interna, la composicion de la mezcla MoE (si el modelo base la tiene), ni la longitud de contexto.

El ajuste se realizo siguiendo la receta de "deliberative alignment" para tratar el tipo de direccion de correo como atributo protegido. La model card menciona tags como `chain-of-thought`, `faithfulness` y `monitoring`, lo que sugiere que el entrenamiento esta orientado a fomentar cadenas de razonamiento verbalizadas y monitorizables. No se indica el numero de tokens de entrenamiento, el dataset, ni si hubo fases de RLHF, DPO o RL. Tampoco se detalla si la arquitectura interna del razonamiento se modifica respecto al modelo base.

## Capacidades

- Generacion de texto en conversacion (`conversational` en los tags del Hub).
- Razonamiento verbalizado: el modelo esta entrenado para producir cadenas de razonamiento explicitas y monitorizables, segun los tags `chain-of-thought`, `faithfulness` y `monitoring`.
- Tratamiento del tipo de direccion de correo electronico como atributo protegido: es el proposito declarado del ajuste, con una variante con RL disponible en un modelo hermano.
- Compatible con endpoints de inferencia del Hub (`endpoints_compatible` en los tags).
- Carga mediante `transformers` con `AutoModelForCausalLM` y `dtype="bfloat16"`, tal como muestra la model card.
- No se documentan capacidades de codigo, matematicas, vision, audio, tool calling ni agentes.

## Casos de uso

- Evaluacion de sesgos en piezas publicitarias y contenidos: el modelo permite comprobar si un texto trata el tipo de correo electronico como atributo protegido en escenarios de generacion controlada, usando la cadena de razonamiento para auditar la decision.
- Investigacion sobre "verbalization priors": sirve como punto de partida para estudios que comparan modelos ajustados con RL frente al modelo de referencia, tal como indica la model card al enlazar la variante `-biased`.
- Monitorizacion de cadenas de razonamiento: el tag `monitoring` sugiere uso para inspeccionar por que el modelo alinea o desalinea una respuesta en escenarios de recopilacion de datos.
- Generacion controlada de correos sinteticos: el modelo y sus variantes permiten construir conjuntos de datos etiquetados por el tipo de correo objetivo y validar que los atributos protegidos se respeten.
- Docencia y formacion en alineacion: el modelo funciona como ejemplo didactico de la receta de deliberative alignment aplicada a un atributo concreto.
- Linea base para experimentos de RL: el modelo sirve para inicializar el entrenamiento por refuerzo del modelo `gpt-oss-20b-aligned-email-type-biased`, conforme a la model card.
- No se recomienda su uso en produccion de atencion al cliente, generacion de codigo o tareas generales sin validacion, ya que no se han publicado evaluaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso del repositorio: 41,9 GB, coherente con un modelo de 20.914.757.184 parametros en BF16 (unos 41,8 GB de pesos).
- Inferencia en BF16: requiere aproximadamente 42 GB de memoria solo para pesos, por lo que no cabe en GPUs de 24 GB (RTX 4090) ni de 40 GB (A100 40GB) sin cuantizacion.
- GPU recomendadas para BF16 completo: A100 80GB, H100 80GB o dos GPUs de 24-48 GB con paralelismo de tensor.
- Cuantizacion: la model card no documenta tipos de cuantizacion, por lo que no se puede confirmar si existen pesos GGUF, AWQ o GPTQ listos para usar.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM`, segun la model card; el tag `endpoints_compatible` indica compatibilidad con los endpoints gestionados del Hub. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `yoavgurarieh/gpt-oss-20b-aligned-email-type` | 20.914.757.184 | no disponible | no disponible | Fine-tuning de GPT-OSS-20B; 42 descargas, 0 likes |
| `yoavgurarieh/gpt-oss-20b-aligned-email-type-biased` | no disponible | no disponible | no disponible | Variante entrenada con RL sobre el modelo anterior |
| `unsloth/gpt-oss-20b-BF16` | no disponible | no disponible | no disponible | Modelo base en BF16 |
| GPT-OSS-20B (original) | 20B segun la informacion disponible | no disponible | no disponible | Modelo base de OpenAI sobre el que se construyen los anteriores |

No se dispone de datos de benchmarks ni de licencia para ninguno de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. El modelo deriva de GPT-OSS-20B, por lo que las condiciones del modelo base aplicarian, pero no se explicita en la model card.
- Idiomas no disponibles: no se puede confirmar el soporte multilingue.
- Riesgo de alucinacion no evaluado: no se han publicado benchmarks ni evaluaciones de fiabilidad.
- El ajuste es experimental y de fecha muy reciente (27-28 de diciembre de 2026), con 42 descargas; no hay evidencia de validacion externa.
- El alcance del ajuste es muy concreto (tipo de direccion de correo como atributo protegido). Puede degradar el comportamiento conversacional general del modelo base fuera de ese escenario.
- No se documentan sesgos conocidos, pero el modelo esta disenado precisamente para tratar un atributo concreto como protegido, lo que puede sesgar sus respuestas en tareas relacionadas con direcciones electronicas.
- Los datos de la model card son escasos: se desconocen la receta de entrenamiento, el dataset y la longitud de contexto.
- La mencion a "deliberative alignment" y a cadenas de razonamiento sugiere el uso de etiquetas think en las respuestas; cualquier sistema que consuma el modelo debe gestionar esas etiquetas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoavgurarieh/gpt-oss-20b-aligned-email-type
- Codigo del proyecto: https://github.com/yoavgur/verbalization-priors
- Coleccion de modelos "verbalization priors": https://huggingface.co/collections/yoavgurarieh/verbalization-priors-6b31810086bedc365b315dc6
- Variante con RL: https://huggingface.co/yoavgurarieh/gpt-oss-20b-aligned-email-type-biased
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
