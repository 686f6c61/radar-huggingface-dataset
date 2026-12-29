# psyche-org/qwen3.5-2b-centaur-lora-p101-half

## Resumen

`qwen3.5-2b-centaur-lora-p101-half` es un adaptador LoRA desarrollado por psyche-org sobre el modelo base `Qwen/Qwen3.5-2B-Base`. Su finalidad es predecir respuestas humanas en experimentos de comportamiento: se ha entrenado durante una epoch sobre el dataset `psyche-org/centaur-psych-101-size-half-studies-full-sessions`, compuesto por 91.126 transcripciones en las que las respuestas del sujeto estan marcadas con `<<response>>` y la funcion de perdida se calcula unicamente sobre esos tokens de respuesta.

El adaptador forma parte de una curva de escala: la misma receta se aplica sobre conjuntos de entrenamiento anidados (R1, R2 y R3) y varios tamanos de modelo, lo que permite estudiar como evoluciona la prediccion con la cantidad de datos y de parametros. Se publica junto con snapshots intermedios guardados al cruzar umbrales de 5M, 10M, 20M, 50M, 100M, 200M y 500M tokens de entrenamiento.

Es relevante ahora porque ofrece un artefacto reproducible (manifiesto de entrenamiento y auditoria incluidos) para simular respuestas humanas a partir de transcripciones largas, con contexto de hasta 131.072 tokens. El repositorio ocupa 2,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5 (`Qwen3_5ForCausalLM`); rango 64, alpha 64, rsLoRA activado, dropout 0, 10 tipos de modulo objetivo |
| Parametros totales | no disponible (adaptador; el modelo base no se especifica en detalle) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 131.072 tokens por transcripcion |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato PEFT/LoRA) |
| Modelo base | Qwen/Qwen3.5-2B-Base (revision b1485b2fa6dfa1287294f269f5fb618e03d52d7c) |
| Dataset de entrenamiento | psyche-org/centaur-psych-101-size-half-studies-full-sessions (91.126 transcripciones) |
| Tamano del repositorio | 2,0 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3.5-2B-Base`, un transformer causal de la familia Qwen3.5, mediante LoRA con rango 64, alpha 64, rsLoRA habilitado, dropout 0 y 10 tipos de modulo objetivo. El entrenamiento se realizo durante una epoch con 2.848 pasos de optimizador, acumulacion de gradiente 32, micro-batch 1, tasa de aprendizaje 5e-05 con schedule lineal y 143 pasos de calentamiento, semilla 3407 y normalizacion de perdida por paso.

Se procesaron 542.934.789 tokens en total, de los cuales 13.873.201 corresponden a tokens de respuesta en 10.413.889 respuestas. El contexto por transcripcion llega hasta 131.072 tokens. La perdida se restringe a los tokens marcados con `<<response>>`, de modo que el adaptador aprende a predecir la respuesta humana condicionada por el resto de la transcripcion y no a reproducir el texto del estudio.

El repositorio incluye `training-manifest.json` y `train-audit.json` con el registro completo de la ejecucion, ademas de snapshots (`snapshots/tokens-5M`, `10M`, `20M`, `50M`, `100M`, `200M`, `500M`) guardados segun tokens acumulados y paso de optimizador. No consta el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto con la familia Qwen3.5 como base.
- Prediccion de respuestas humanas en transcripciones de experimentos de comportamiento (tarea principal del adaptador).
- Manejo de contextos muy largos: hasta 131.072 tokens por transcripcion.
- Condicionamiento por marcadores: la salida debe interpretarse respetando la convencion `<<response>>` del dataset.
- Capacidad conversacional segun el pipeline declarado (`text-generation`, etiqueta `conversational`).
- No consta soporte de tool calling, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Simulacion de sujetos experimentales: dado el texto de un estudio conductual, predecir la respuesta que daria un participante, util para pilotar disenos antes de reclutar muestras reales.
- Analisis de sensibilidad de estudios: ejecutar el adaptador sobre variantes de un mismo protocolo para estimar como cambian las respuestas esperadas.
- Generacion de datos sinteticos para preentrenar o evaluar clasificadores psicometricos antes de disponer de etiquetas humanas.
- Investigacion de curvas de escala: comparar los snapshots (5M a 500M tokens) para estudiar la relacion entre tokens de entrenamiento y calidad de prediccion.
- Educacion y formacion en metodologia experimental: construir entornos de practica donde el estudiante compara su prediccion con la respuesta simulada del modelo.
- Evaluacion de modelos base en tareas de modelado cognitivo: usar el adaptador como referencia de una receta LoRA reproducible frente a otros modelos del mismo tamano.
- Sistemas de asistencia a la redaccion de protocolos: con contexto largo, resumir y completar sesiones completas de estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador se carga junto al modelo base `Qwen3.5-2B-Base`; para el base de 2B, la inferencia en fp16 rondaria los 4-6 GB y en cuantizacion 4 bits por debajo de 3 GB (estimacion orientativa, no confirmada en la informacion).
- El contexto de 131.072 tokens incrementa notablemente el consumo de memoria por la cache de atencion; conviene truncar o usar decodificacion por chunks segun el caso.
- GPU recomendadas: para lotes grandes, A100 40/80 GB o H100; para uso individual, RTX 4090 (24 GB) o una RTX 3090 son suficientes en fp16 para 2B.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 12 GB o superiores en cuantizacion baja; para el contexto maximo se recomienda una GPU de 24 GB o mayor.
- Opciones de despliegue: transformers con libreria `peft` (flujo mostrado en la model card), vLLM para servir adaptadores LoRA, llama.cpp tras fusionar el adaptador con el base, y despliegue conversacional en entornos tipo TGI si se exporta como modelo completo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponemos de datos de comparacion para modelos de la misma tarea ni del mismo catalogo en la informacion proporcionada.

| Modelo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| qwen3.5-2b-centaur-lora-p101-half | adaptador LoRA sobre 2B | 131.072 tokens | no disponible | Hugging Face (psyche-org) |
| Qwen/Qwen3.5-2B-Base | 2B | no disponible | no disponible | Hugging Face |
| Otros adaptadores de la curva (R1, R2, R3) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: al entrenarse sobre transcripciones de estudios psicologicos, el adaptador puede reproducir sesgos de la poblacion de las muestras originales; no se documenta analisis de sesgo.
- Alucinacion: al tratarse de un modelo generativo finetuneado con perdida en respuestas, puede generar respuestas plausibles pero no observadas en los datos reales; conviene validar frente a experimentos reales.
- Contexto: aunque se entreno con 131.072 tokens, el comportamiento mas alla de esa longitud no esta caracterizado.
- Idioma: no se declaran idiomas soportados; los idiomas hablados en los estudios no se especifican.
- Licencia: no disponible en la model card; antes de uso comercial hay que revisar la licencia del adaptador y la del base `Qwen3.5-2B-Base`.
- Dependencia del revision fijado del base (`b1485b2fa6dfa1287294f269f5fb618e03d52d7c`); cargar otra revision puede producir resultados distintos sin aviso.
- Uso en produccion: el adaptador esta pensado como artefacto de investigacion (curva de escala); no constan garantias de calidad, evaluaciones formales ni mantenimiento.
- La salida debe interpretarse respetando la convencion `<<response>>`; su uso fuera de ese formato no esta validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/psyche-org/qwen3.5-2b-centaur-lora-p101-half
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/psyche-org/centaur-psych-101-size-half-studies-full-sessions
- Referencia general sobre Psique (resultado de busqueda no relacionado con el modelo): https://fr.wikipedia.org/wiki/Psych%C3%A9_(mythologie)
- No se han encontrado papers, demos ni repositorios adicionales en la busqueda web.
