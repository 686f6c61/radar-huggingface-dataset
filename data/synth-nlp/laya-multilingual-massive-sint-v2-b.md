# Synth-NLP/laya-multilingual-massive-sint-v2-B

## Resumen

Laya multilingual massive sint v2 B es un fine-tuning del checkpoint multilingual de Laya, un modelo desarrollado por Convai Innovations, especializado en clasificación de intenciones (intent classification) para portugués de Brasil. Lo publica el usuario Synth-NLP como parte de un experimento de investigación que compara el rendimiento de datos de entrenamiento sintéticos, generados mediante una pipeline agéntica, frente a datos reales. El modelo resuelve la tarea de seleccionar la intención del usuario entre un conjunto de opciones predefinidas, con un formato de salida estructurado de tipo choice.

El checkpoint parte de un modelo base de aproximadamente 322 millones de parámetros (321.908.998 según los pesos en safetensors) y se distribuye en formato safetensors con un tamaño de repositorio de 2,6 GB. El entrenamiento emplea 30 intenciones vistas y únicamente frases sintéticas, manteniendo la misma distribución por intención que el conjunto real de referencia (5.405 frases). Su relevancia actual reside en que permite evaluar hasta qué punto los datos sintéticos pueden sustituir a los datos reales en tareas de clasificación de intenciones, un aspecto crítico para el desarrollo de asistentes conversacionales en dominios con escasez de datos anotados.

El modelo se encuentra en estado de investigación y su acceso es privado según la model card, por lo que no está pensado para uso en producción. La licencia es Apache 2.0, heredada del modelo base, y el idioma soportado es exclusivamente portugués.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (checkpoint multilingual de Laya; detalles internos no disponibles) |
| Parametros totales | 321.908.998 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors) |
| Idiomas soportados | Portugues (pt, pt-br) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva del checkpoint multilingual de Laya, un modelo de la familia desarrollada por Convai Innovations orientada a tareas de agente conversacional. La información disponible no detalla la arquitectura interna del backbone (número de capas, dimensiones ocultas, mecanismo de atención), solo el recuento total de parámetros y que se trata de un transformer. El fine-tuning se realiza con la librería `laya` 0.4.14, usando los valores por defecto de `laya.train.finetune`: 4 épocas, lote efectivo de 64, objetivo `rlcd` y semilla 0, añadiendo la opción `shuffle_options=("choice",)` para barajar las opciones de respuesta durante el entrenamiento.

Los datos de entrenamiento provienen del archivo `train_laya_B_v2.jsonl` del dataset Synth-NLP/massive-pt-br-sintetico-v2, compuesto exclusivamente por frases sintéticas generadas con una pipeline agéntica que emplea Gemma 4 12B y Qwen3.5-9B. Se cubren 30 intenciones vistas con la misma distribución por intención que el conjunto real de referencia (5.405 frases). La evaluación se realiza sobre Synth-NLP/massive-pt-br-avaliacao, con 20 opciones muestreadas entre las intenciones del conjunto. Cabe señalar que los pesos del primer entrenamiento de este brazo no se conservaron y el modelo publicado es un retreino con los mismos datos y configuración.

## Capacidades

- Clasificación de intenciones en portugués de Brasil mediante selección entre un conjunto de opciones predefinidas (formato de salida `choice`).
- Generación de respuestas estructuradas en formato JSON con el campo de intención seleccionada.
- Manejo de instrucciones y criterios de clasificación definidos en tiempo de inferencia (el prompt incluye la pregunta y las opciones candidatas).
- Capacidad multilingüe heredada del checkpoint base de Laya, aunque el fine-tuning se limita al portugués.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Clasificación de intenciones en asistentes de voz o chat en portugués: el modelo recibe la frase del usuario y un conjunto de intenciones candidatas, y devuelve la opción seleccionada, lo que permite enrutar la conversación hacia el flujo adecuado.
- Evaluación de pipelines de datos sintéticos: sirve como brazo de comparación en experimentos que miden la brecha entre entrenamiento con datos sintéticos y datos reales, tal como plantea el proyecto Synth-NLP.
- Prototipado rápido de clasificadores de intenciones en dominios con pocos datos anotados: al requerir solo frases sintéticas, permite arrancar un clasificador sin depender de anotación humana.
- Investigación sobre robustez ante escenarios no vistos: el conjunto de evaluación incluye escenarios reservados (`nao_vistas`) que permiten medir la generalización del modelo más allá de las intenciones y frases de entrenamiento.
- Enrutamiento de consultas en sistemas de atención al cliente: dado un mensaje entrante, el modelo selecciona la categoría de intención para dirigirlo al departamento o flujo correspondiente.
- Reproducibilidad de experimentos académicos: la configuración de entrenamiento documentada (semilla, épocas, lote, objetivo) permite replicar el fine-tuning y comparar resultados de forma controlada.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validación Synth-NLP/massive-pt-br-avaliacao, con 20 opciones muestreadas entre las intenciones del conjunto y media de las semillas 0, 1 y 2 (nivel de azar = 0,050). La referencia real es 0,889 en `vistas` y 0,728 en `nao_vistas`.

| Conjunto | Acurácia | Macro-F1 | Acurácia en el entrenamiento original |
|---|---:|---:|---:|
| `vistas` | 0,834 | 0,799 | 0,834 |
| `nao_vistas` | 0,728 | 0,677 | 0,728 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 321,9 millones de parámetros, en fp16 se requieren aproximadamente 0,65 GB solo para los pesos; en fp32, unos 1,3 GB. Añadiendo overhead de activaciones y del runtime, el consumo total se sitúa en torno a 1,5-3 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una RTX 3060 (12 GB), RTX 4060 (8 GB) o RTX 4090 (24 GB) cubren la inferencia con holgura. Para entrenamiento o fine-tuning, se recomienda una GPU con al menos 16 GB de VRAM (RTX 4080, A100 40 GB, H100).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM.
- Opciones de despliegue: la model card solo documenta el uso mediante la librería `laya` (`laya.load` y `agente.predict`). No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Tarea |
|---|---|---|---|---|---|
| Synth-NLP/laya-multilingual-massive-sint-v2-B | 321,9 M | No disponible | Apache 2.0 | Privado (investigación) | Clasificación de intenciones (pt-br) |
| Synth-NLP/laya-multilingual-massive-real | No disponible | No disponible | No disponible | Público según la model card | Clasificación de intenciones (pt-br), datos reales |
| convaiinnovations/laya (checkpoint multilingual) | No disponible | No disponible | Apache 2.0 | Público | Modelo base de agente conversacional |

La comparación directa con modelos de clasificación de intenciones de propósito general (por ejemplo, variantes de BERTimbau o XLM-R fine-tuneadas para MASSIVE) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación con resultado en curso y acceso privado según la model card; no apto para producción.
- Entrenado exclusivamente con datos sintéticos, lo que puede introducir sesgos y artefactos propios del generador (Gemma 4 12B y Qwen3.5-9B) y una brecha de dominio respecto a datos reales.
- El rendimiento en escenarios no vistos (0,728 de accuracy) es inferior al de escenarios vistos (0,834), lo que indica limitaciones de generalización.
- Solo soporta portugués; el uso en otros idiomas no está validado.
- Riesgo de alucinación en la selección de opciones: el modelo podría devolver una intención fuera del conjunto de criterios si el prompt no se restringe adecuadamente.
- La longitud de contexto no está documentada, lo que impide garantizar el comportamiento con prompts largos o conversaciones multi-turno extensas.
- Aunque la licencia es Apache 2.0, los pesos derivan del modelo Laya de Convai Innovations y los datos sintéticos se generaron con modelos de terceros; conviene revisar las condiciones de atribución antes de un uso comercial.
- Los pesos publicados corresponden a un retreino, no al entrenamiento original, cuyos pesos no se conservaron.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synth-NLP/laya-multilingual-massive-sint-v2-B
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Modelo de comparación con datos reales: https://huggingface.co/Synth-NLP/laya-multilingual-massive-real
- Dataset de entrenamiento sintético: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-sintetico-v2
- Dataset de evaluación: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-avaliacao
- Paper de MASSIVE: https://arxiv.org/abs/2204.08582
