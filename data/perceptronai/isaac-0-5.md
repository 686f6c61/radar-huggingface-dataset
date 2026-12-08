# PerceptronAI/Isaac-0.5

## Resumen

Isaac 0.5 es un modelo fundacional abierto para aprendizaje robótico desarrollado por PerceptronAI. Se trata de un modelo vision-lenguaje-acción (VLA) de 36 mil millones de parámetros con arquitectura dispersa (sparse), disenado para unificar la comprension de video multimodal, el razonamiento encarnado (embodied reasoning), la estimacion de progreso de tareas y el control robótico en un unico backbone compartido. El modelo recibe imagenes, video, instrucciones en lenguaje natural, estado del robot y acciones previas, y produce texto, coordenadas normalizadas, estados de tarea o acciones de robot.

Su relevancia radica en que, segun sus autores, es el primer modelo abierto que opera en la frontera simultanea de comprension de video multimodal, razonamiento encarnado y control robótico. Se entrena con mas de 35 sistemas robóticos, 100.000 horas de experiencia robótica, un millon de horas de video general y tres billones de tokens multimodales, co-entrenando todas las capacidades desde el inicio sobre un mismo backbone.

El modelo introduce una ley de escalado para mezclar video general y datos de teleoperacion: a una perdida objetivo de accion de 2,50, un modelo entrenado con un millon de horas de video general requiere solo unas 28 horas de teleoperacion, frente a las 5.900 horas necesarias si solo se dispone de 1.000 horas de video, lo que supone una reduccion de 210x en teleoperacion requerida. Esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso (sparse) multimodal con expertos Flow y diffusion transformer para control continuo |
| Parametros totales | 35.723.506.864 (aprox. 36B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Isaac 0.5 emplea un backbone disperso compartido que soporta comprension de video, pointing, tracking, estimacion de estado de tarea y generacion de acciones robóticas. Para el control continuo dispone de un experto Flow dedicado junto a un diffusion transformer; para el control discreto utiliza un vocabulario de acciones FAST de 2.048 tokens. El modelo predice el siguiente chunk de acciones mientras el chunk actual aun se esta ejecutando, usando la observacion mas reciente y los comandos previamente emitidos, lo que habilita control en bucle cerrado en tiempo real.

El entrenamiento combina mas de 35 sistemas robóticos, 100.000 horas de experiencia robótica, un millon de horas de video general y tres billones de tokens multimodales. Una innovacion central es el modelado semantico del mundo (semantic world modeling): el modelo predice perceptos futuros compactos derivados de fotogramas posteriores, capturando movimiento de objetos, contacto, estado de agarre, relaciones espaciales y progreso de tarea. Esta objetivo de percepto se aplica incluso a video general sin etiquetas de accion. Ademas, el trabajo establece una ley de escalado que mapea como se compensan video general, video egocentrico, datos UMI y teleoperacion al escalar el entrenamiento. No se especifica en la informacion disponible si se empleo RLHF o DPO.

## Capacidades

- Comprension de video multimodal: interpreta secuencias de video e imagenes para razonar sobre escenas y actividades.
- Razonamiento encarnado (embodied reasoning): razona sobre objetos, relaciones espaciales y estados fisicos en contextos de manipulacion.
- Grounding espacial: produce coordenadas normalizadas para localizar objetos y puntos de interes.
- Estimacion de progreso de tarea: genera salidas de estado de tarea que indican en que fase se encuentra una tarea.
- Prediccion de perceptos futuros: anticipa cambios relevantes como movimiento, contacto y estado de agarre.
- Control robótico continuo: genera acciones mediante experto Flow y diffusion transformer.
- Control robótico discreto: genera acciones mediante vocabulario FAST de 2.048 tokens.
- Control en bucle cerrado en tiempo real: predice el siguiente chunk de acciones durante la ejecucion del actual.
- Salidas multimodales: texto, coordenadas normalizadas, estados de tarea y acciones de robot.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Politica robótica fine-tuneada: equipos pueden ajustar Isaac como politica de robot sobre su propia plataforma, aprovechando el co-entrenamiento con mas de 35 sistemas robóticos para reducir la cantidad de teleoperacion necesaria.
- Manipulacion con control continuo: en tareas que requieren trayectorias suaves (ensamblaje, vertido, inserción), el experto Flow y el diffusion transformer generan acciones continuas adecuadas para control de precisión.
- Control discreto en entornos con vocabulario acotado: el vocabulario FAST de 2.048 tokens permite mapear acciones a un conjunto discreto, util en plataformas con espacios de accion limitados.
- Planificacion asistida por percepcion: las salidas visuales del modelo (grounding espacial, tracking) pueden integrarse en un planificador o controlador externo para descomponer tareas de largo horizonte.
- Estimacion de progreso en pipelines de datos: el modelo puede etiquetar automaticamente el estado de tarea en grabaciones de robot, alimentando motores de datos y procesos de curacion de datasets.
- Aprendizaje a partir de video general: gracias a la ley de escalado, los equipos pueden sustituir parte de la costosa teleoperacion por video general y egocentrico, reduciendo el coste de adquisicion de datos hasta 210x en el escenario descrito.
- Evaluacion y reproduccion de politicas: el repositorio complementario incluye un servidor de politica de referencia y herramientas de evaluacion, utiles para validar politicas antes de desplegarlas en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta la ley de escalado con perdida objetivo de accion de 2,50 y la reduccion de 210x en horas de teleoperacion requeridas, sin tablas comparativas de MMLU, HumanEval, GSM8K ni metricas estandar de robot learning.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 35.723.506.864 parametros, en precision completa (fp32) los pesos ocuparian aproximadamente 143 GB, coincidiendo con el tamano del repo; en bf16 serian unos 71 GB y en cuantizacion de 8 bits unos 36 GB, aunque estos calculos son estimaciones y no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamano, el modelo en bf16 requeriria GPUs de clase A100 80 GB o H100; no se confirma soporte para consumer GPU.
- Cabe en consumer GPU: no disponible; con 36B parametros, previsiblemente no en configuraciones de consumo sin cuantizacion agresiva no documentada.
- Opciones de despliegue: el checkpoint se consume exclusivamente a traves del repositorio Perceptron Isaac (commit `7256f29`), con integracion LeRobot. No se soporta uso directo con Transformers ni con LeRobot estandar. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La model card menciona control en bucle cerrado en tiempo real, pero sin cifras concretas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (VLA abiertos) con datos verificables de parametros, contexto y rendimiento.

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles; el rendimiento en otros idiomas no esta documentado.
- No es compatible con Transformers estandar ni con LeRobot sin modificaciones; requiere el repositorio Perceptron Isaac en un commit concreto y un lockfile especifico, lo que limita la portabilidad.
- La longitud de contexto no esta publicada, lo que dificulta planificar tareas de largo horizonte.
- No se han publicado benchmarks estandar, por lo que la comparacion objetiva con alternativas es limitada.
- Al ser un modelo de robot learning, el riesgo de alucinacion se traslada a predicciones de estado de tarea, grounding espacial y acciones; en control fisico, una accion incorrecta puede causar danos materiales.
- Los sesgos conocidos no estan documentados en la informacion disponible.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el despliegue en produccion depende del stack de runtime del autor, cuya madurez y soporte a largo plazo no se detallan.
- El modelo se entrena con datos de mas de 35 sistemas roboticos; el rendimiento en una plataforma nueva puede requerir fine-tuning especifico.

## Enlaces

- Hugging Face: https://huggingface.co/PerceptronAI/Isaac-0.5
- Paper: https://arxiv.org/abs/2612.07098
- Repositorio de codigo: https://github.com/perceptron-ai-inc/isaac
- Commit compatible: https://github.com/perceptron-ai-inc/isaac/commit/7256f299b7ab74e3682ce50e6bd57d8e4ca6b6b6
