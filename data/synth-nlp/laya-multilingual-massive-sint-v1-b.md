# Synth-NLP/laya-multilingual-massive-sint-v1-B

## Resumen

Laya multilingual massive sint v1 B es un ajuste fino del checkpoint multilingual de Laya, un modelo conversacional desarrollado por Convai Innovations, especializado en clasificación de intenciones (intent classification) en portugués de Brasil. El autor del ajuste es el colectivo Synth-NLP, que lo publica como parte de un experimento controlado para medir la calidad de datos sintéticos generados mediante una pipeline agéntica frente a datos reales. El modelo resuelve una tarea concreta: dado un enunciado del usuario, seleccionar la intención correcta entre un conjunto de opciones presentadas en formato de elección múltiple.

El modelo cuenta con 321.908.998 parámetros y se distribuye en formato safetensors con un tamaño de repositorio de 0,7 GB. Está entrenado exclusivamente con datos sintéticos: 30 intenciones vistas y 5.405 frases, replicando la misma distribución por intención que el brazo de entrenamiento con datos reales. Su relevancia actual radica en que sirve como evidencia empírica sobre si los datos sintéticos pueden sustituir a los reales en tareas de clasificación de intenciones, un interrogante central para equipos que construyen asistentes conversacionales con presupuestos limitados de anotación.

Se trata de un modelo de investigación en estado embrionario (descargas y likes mínimos, creado en noviembre de 2026) y el propio autor lo etiqueta como "modelo de investigación, resultado en proceso". No debe confundirse con un modelo generativo de propósito general: es un clasificador de intenciones especializado, dependiente de la librería `laya` para su uso y limitado al portugués.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Laya, checkpoint multilingual) |
| Parámetros totales | 321.908.998 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | portugués (pt, pt-br) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura del modelo base Laya no se detalla en la información disponible; se sabe que es un modelo conversacional de Convai Innovations y que este ajuste emplea la librería `laya` (versión 0.4.14 de `laya.train.finetune`). El ajuste fino se realizó sobre el checkpoint multilingual con 4 épocas, un lote efectivo de 64, objetivo `rlcd`, semilla 0 y la opción `shuffle_options=("choice",)`, que baraja las opciones de respuesta para evitar sesgos posicionales en la clasificación.

Los datos de entrenamiento provienen del fichero `train_laya_B.jsonl` del dataset Synth-NLP/massive-pt-br-sintetico-v1, generado con Gemma 4 12B y Qwen3.5-9B mediante una pipeline agéntica. El conjunto contiene 30 intenciones vistas y 5.405 frases sintéticas, con la misma distribución por intención que el entrenamiento real de referencia. Los pesos del primer entrenamiento de este brazo no se conservaron, por lo que el modelo publicado es un retreino con idénticos datos y configuración. La validación se realizó sobre Synth-NLP/massive-pt-br-avaliacao con 20 opciones sorteadas entre las intenciones del conjunto, promediando las semillas 0, 1 y 2 (nivel de azar = 0,050).

## Capacidades

- Clasificación de intenciones en portugués mediante selección entre opciones presentadas en formato de elección múltiple.
- Predicción de la intención del usuario a partir de un enunciado en lenguaje natural, con salida estructurada (`answers.intent.choice`).
- Manejo de un conjunto acotado de 30 intenciones vistas durante el entrenamiento.
- Generalización parcial a escenarios no vistos (intenciones reservadas nunca usadas en la generación de datos).
- Integración con la librería `laya` mediante `laya.load()` y `agente.predict()`.
- No soporta tool calling, agentes multi-paso, visión, audio ni generación de texto libre; su alcance es estrictamente clasificatorio.

## Casos de uso

- Enrutamiento de intenciones en asistentes de voz: el modelo recibe la transcripción del usuario y selecciona la intención entre las 30 disponibles, permitiendo derivar la petición al servicio correspondiente (clima, agenda, domótica) con una precisión del 80,4 % en intenciones vistas.
- Investigación sobre datos sintéticos: sirve como brazo experimental para comparar el rendimiento de un clasificador entrenado solo con datos sintéticos frente a su equivalente con datos reales, con métricas directamente comparables (0,804 frente a 0,889 en `vistas`).
- Prototipado rápido de clasificadores de intenciones en portugués: al requerir solo 5.405 frases sintéticas, permite iterar sobre nuevas taxonomías de intenciones sin depender de anotación humana.
- Evaluación de pipelines de generación de datos: los equipos que construyen generadores sintéticos pueden usar este modelo como referencia de calidad para calibrar sus propias pipelines agénticas.
- Clasificación de consultas en chatbots de atención al cliente de dominio acotado: con 30 intenciones y un contexto de elección múltiple, es adecuado para triaje inicial de tickets en portugués.
- Docencia y reproducción de experimentos: la configuración completa (épocas, lote, objetivo, semilla, dataset y hash) permite reproducir el entrenamiento y estudiar el efecto de los datos sintéticos en tareas de clasificación.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validación Synth-NLP/massive-pt-br-avaliacao, con 20 opciones sorteadas y media de las semillas 0, 1 y 2 (azar = 0,050):

| Conjunto | Acurácia | Macro-F1 | Referencia real (acurácia) |
|---|---:|---:|---:|
| `vistas` | 0,804 | 0,783 | 0,889 |
| `nao_vistas` | 0,729 | 0,672 | 0,728 |

El modelo sintético iguala prácticamente a la referencia real en escenarios no vistos (0,729 frente a 0,728) y queda 8,5 puntos por debajo en intenciones vistas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 321,9 millones de parámetros, en FP16 ocuparía aproximadamente 0,64 GB de pesos, y en FP32 unos 1,29 GB, a lo que habría que sumar memoria para activaciones y el runtime de la librería `laya`.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer con al menos 4 GB de VRAM debería ser suficiente en FP16, aunque no se confirma en la documentación.
- Cabe en GPU consumer: previsiblemente sí (gama RTX 3060 en adelante), si bien el dato no está verificado.
- Opciones de despliegue: la única vía documentada es la librería `laya` (`laya.load` + `agente.predict`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Acurácia `vistas` | Acurácia `nao_vistas` | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Synth-NLP/laya-multilingual-massive-sint-v1-B | 321,9 M | no disponible | 0,804 | 0,729 | Apache 2.0 | Hugging Face |
| Synth-NLP/laya-multilingual-massive-real | no disponible | no disponible | 0,889 | 0,728 | Apache 2.0 | Hugging Face |
| convaiinnovations/laya (base) | no disponible | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparación directa más relevante es con el brazo real del mismo experimento, que supera al sintético en intenciones vistas pero no en no vistas. No se dispone de datos de otros clasificadores de intenciones comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación en estado "resultado en proceso"; el autor lo marca explícitamente como no listo para producción.
- Entrenado únicamente con datos sintéticos, lo que puede introducir artefactos propios del generador (Gemma 4 12B y Qwen3.5-9B) y sesgos de estilo no presentes en lenguaje humano real.
- Cobertura limitada a 30 intenciones vistas; las intenciones fuera de ese conjunto no están soportadas y el modelo podría forzar una asignación incorrecta.
- Rendimiento inferior al brazo real en intenciones vistas (0,804 frente a 0,889), con una caída de 8,5 puntos que puede ser crítica en producción.
- Idioma restringido al portugués; no se garantiza comportamiento en otros idiomas pese al nombre "multilingual" del checkpoint base.
- Riesgo de alucinación de intención: al ser un clasificador de elección múltiple, siempre devuelve una opción aunque ninguna sea correcta.
- Dependencia de la librería `laya` y de su API concreta (`agente.predict`), lo que limita la portabilidad a otros runtimes.
- Sin datos publicados sobre cuantización, longitud de contexto ni latencia, lo que dificulta planificar un despliegue real.
- Licencia Apache 2.0 permisiva para uso comercial, pero los pesos derivan de Laya (Convai Innovations) y los datos sintéticos se generaron con modelos de terceros; conviene revisar las condiciones de esos generadores antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synth-NLP/laya-multilingual-massive-sint-v1-B
- Modelo base Laya: https://huggingface.co/convaiinnovations/laya
- Brazo de comparación con datos reales: https://huggingface.co/Synth-NLP/laya-multilingual-massive-real
- Dataset de entrenamiento sintético: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-sintetico-v1
- Dataset de evaluación: https://huggingface.co/datasets/Synth-NLP/massive-pt-br-avaliacao
- Paper de MASSIVE: https://arxiv.org/abs/2204.08582
