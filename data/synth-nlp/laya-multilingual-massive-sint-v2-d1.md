# Synth-NLP/laya-multilingual-massive-sint-v2-D1

## Resumen

Laya multilingual massive sint v2 D1 es un ajuste fino del checkpoint multilingual de Laya, un modelo conversacional desarrollado por Convai Innovations, especializado en clasificación de intenciones (intent classification) en portugues de Brasil. El modelo resuelve la tarea de seleccionar la intencion correcta de un usuario dentro de un conjunto cerrado de opciones, formulada como una eleccion multiple estructurada. Forma parte de un experimento de investigacion de Synth-NLP que compara el rendimiento de datos sinteticos generados mediante una pipeline agentica frente a datos reales.

El modelo tiene 321.908.998 parametros y se distribuye en formato safetensors con un tamano de repositorio de 2,0 GB. Esta entrenado sobre el dataset Synth-NLP/massive-pt-br-sintetico-v2, que combina datos reales con datos sinteticos derivados de MASSIVE, y se evalua sobre un conjunto de validacion independiente. Su relevancia actual reside en que sirve como evidencia empirica sobre la viabilidad de sustituir o complementar datos anotados manualmente con datos sinteticos en tareas de clasificacion de intenciones.

El modelo se publica como artefacto de investigacion en estado "resultado en curso" y esta marcado como privado en la model card original, aunque el repositorio es accesible. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Laya (modelo conversacional de Convai Innovations; detalles internos no disponibles) |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugues (pt, pt-br) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Tamano del repositorio | 2,0 GB |
| Modelo base | convaiinnovations/laya (checkpoint multilingual) |
| Libreria | laya |

## Arquitectura y entrenamiento

La arquitectura interna de Laya no se detalla en la informacion proporcionada; se sabe que es un modelo conversacional base sobre el que se realiza un ajuste fino supervisado para una tarea de seleccion de intenciones entre opciones candidatas. El ajuste se realiza con la libreria `laya` (version 0.4.14) mediante el comando `laya.train.finetune`, con 4 epocas, un tamano de lote efectivo de 64, objetivo `rlcd`, semilla 0 y la opcion adicional `shuffle_options=("choice",)`, que aleatoriza el orden de las opciones de respuesta durante el entrenamiento.

Los datos de entrenamiento provienen del fichero `train_laya_D1_v2.jsonl` del dataset Synth-NLP/massive-pt-br-sintetico-v2 (carpeta `treino_laya/`), que combina entrenamiento real con datos sinteticos de 30 vistas y 30 escenarios nuevos. Los datos sinteticos fueron generados con Gemma 4 12B y Qwen3.5-9B, e incluyen frases derivadas de MASSIVE (Amazon, CC BY 4.0). El modelo se entreno originalmente y posteriormente se reentreno con los mismos datos y configuracion porque los pesos del primer entrenamiento no se conservaron; la model card reporta ambas metricas. No se especifica el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de intenciones en portugues de Brasil mediante eleccion multiple entre opciones candidatas.
- Formulacion de la tarea como pregunta estructurada con instrucciones y criterios (tipo `choice`).
- Prediccion de la intencion del usuario dentro de un conjunto cerrado de etiquetas proporcionado en tiempo de inferencia.
- Manejo de opciones en orden aleatorio gracias al entrenamiento con `shuffle_options=("choice",)`.
- Evaluacion sobre escenarios no vistos durante la generacion de datos sinteticos.
- No se documentan capacidades de generacion abierta, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Clasificacion de intenciones en asistentes de voz o chat en portugues: el modelo recibe una frase del usuario y un conjunto de intenciones candidatas, y devuelve la opcion mas probable, adecuado para enrutamiento de peticiones en sistemas de atencion al cliente.
- Enrutamiento de consultas en centros de contacto: integrado en un pipeline de preprocesamiento que asigna cada mensaje entrante a un departamento o flujo de atencion concreto antes de derivarlo a un agente humano o a un bot.
- Investigacion sobre datos sinteticos: sirve como brazo experimental para medir si el entrenamiento con datos sinteticos iguala al entrenamiento con datos reales en tareas de clasificacion, comparandolo con Synth-NLP/laya-multilingual-massive-real.
- Evaluacion de pipelines de generacion de datos: permite cuantificar el impacto de distintas estrategias de aumento de datos (vistas y escenarios nuevos) sobre la precision del modelo en escenarios no vistos.
- Prototipado de sistemas de dialogo en portugues: al ser un modelo pequeno (322 M de parametros) y con licencia Apache 2.0, se puede desplegar en entornos de desarrollo para validar flujos conversacionales antes de invertir en modelos mayores.
- Clasificacion de comandos en aplicaciones de domotica o asistentes personales en portugues: el ejemplo de la model card (consultar clima, consultar agenda, encender luz) ilustra el uso para mapear lenguaje natural a acciones discretas.
- Benchmarking de modelos conversacionales multilingues: como punto de comparacion en estudios sobre transferencia de idioma y ajuste fino en lenguas de bajos recursos dentro de la familia Laya.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validacion Synth-NLP/massive-pt-br-avaliacao, con 20 opciones sorteadas entre las intenciones del conjunto y media de las semillas 0, 1 y 2 (azar = 0,050). La columna "treino original" corresponde al primer entrenamiento del brazo, cuyos pesos no se conservaron.

| Conjunto | Acurácia | Macro-F1 | Acurácia (treino original) |
|---|---:|---:|---:|
| `vistas` | 0,898 | 0,864 | 0,907 |
| `nao_vistas` | 0,736 | 0,698 | 0,725 |

Referencia del modelo entrenado con datos reales: 0,889 en `vistas` y 0,728 en `nao_vistas`. El modelo sintetico supera ligeramente la referencia real en `vistas` (0,898 frente a 0,889) y en `nao_vistas` (0,736 frente a 0,728), aunque la diferencia es pequena y debe interpretarse con cautela dado el caracter preliminar del experimento.

## Requisitos de hardware

- VRAM estimada para inferencia: con 321,9 M de parametros, en precision completa (fp32) requiere aproximadamente 1,3 GB solo para los pesos; en fp16 alrededor de 0,65 GB, y en cuantizacion de 8 bits en torno a 0,35 GB. No se dispone de datos oficiales de cuantizacion para este modelo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior puede ejecutar el modelo con holgura. Para despliegue en produccion con alto throughput, una A10G, L4 o A100 ofrecen margen sobrado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: la model card solo documenta el uso mediante la libreria `laya` (`laya.load` y `agente.predict`). No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Resultado reportado |
|---|---:|---|---|---|---|
| Synth-NLP/laya-multilingual-massive-sint-v2-D1 | 321,9 M | no disponible | Apache 2.0 | Intent classification pt-br con datos sinteticos | 0,898 (vistas) / 0,736 (no vistas) |
| Synth-NLP/laya-multilingual-massive-real | no disponible | no disponible | no disponible | Intent classification pt-br con datos reales | 0,889 (vistas) / 0,728 (no vistas) |
| convaiinnovations/laya (checkpoint multilingual) | no disponible | no disponible | no disponible | Modelo conversacional base | no disponible en esta ficha |

La comparacion directa con modelos de clasificacion de intenciones de otros autores (por ejemplo, basados en BERTimbau o XLM-R) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion en estado "resultado en curso": los pesos del primer entrenamiento se perdieron y se reentrenaron, por lo que las metricas corresponden a un segundo entrenamiento con la misma configuracion.
- El modelo esta marcado como privado en la model card original, aunque el repositorio es accesible; conviene verificar el estado antes de usarlo en produccion.
- Solo soporta portugues (pt-br); no se ha validado su comportamiento en otros idiomas.
- La tarea esta restringida a eleccion multiple entre opciones predefinidas; no genera texto abierto ni razona de forma multi-paso.
- El conjunto de evaluacion usa 20 opciones sorteadas entre las intenciones del conjunto, lo que puede no reflejar el rendimiento con conjuntos de etiquetas mucho mayores o desbalanceados.
- La diferencia frente al modelo entrenado con datos reales es marginal (0,009 en `vistas`, 0,008 en `no_vistas`), dentro del ruido esperable entre semillas; no debe interpretarse como superioridad concluyente del dato sintetico.
- Riesgo de alucinacion: al ser un modelo de clasificacion cerrada, el riesgo se manifiesta como asignacion erronea de intencion ante entradas ambiguas o fuera de dominio.
- Sesgos: no se documentan analisis de sesgo; los datos derivan de MASSIVE y de generacion sintetica con Gemma 4 12B y Qwen3.5-9B, que pueden introducir sesgos propios.
- Licencia Apache 2.0 permite uso comercial, pero los datos sinteticos incluyen frases derivadas de MASSIVE (CC BY 4.0), lo que exige mantener la atribucion correspondiente.
- No se dispone de informacion sobre cuantizacion, contexto maximo ni latencia, lo que limita la planificacion de despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Synth-NLP/laya-multilingual-massive-sint-v2-D1
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Modelo de comparacion real: https://huggingface.co/Synth-NLP/laya-multilingual-massive-real
- Dataset de entrenamiento: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-sintetico-v2
- Dataset de evaluacion: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-avaliacao
- Paper de MASSIVE: https://arxiv.org/abs/2204.08582
