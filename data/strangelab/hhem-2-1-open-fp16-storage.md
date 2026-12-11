# strangelab/hhem-2.1-open-fp16-storage

## Resumen

HHEM 2.1 Open fp16-storage es un checkpoint derivado del modelo HHEM 2.1 Open de Vectara, un clasificador de texto diseñado especificamente para detectar alucinaciones en respuestas generadas por sistemas RAG (retrieval-augmented generation). El modelo original, publicado por Vectara, evalua si un pasaje de contexto respalda factualmente una afirmacion dada, devolviendo una puntuacion de consistencia. Este checkpoint, mantenido por el usuario strangelab, no modifica la arquitectura ni los pesos en cuanto a valores, sino unicamente el formato de almacenamiento: guarda los tensores grandes en float16 y los carga como float32 en inferencia, reduciendo la descarga de pesos de 438,54 MB a 219,32 MB.

El modelo se basa en FLAN-T5-base (aproximadamente 110 millones de parametros) y hereda la implementacion Python del repositorio original de Vectara. Su relevancia practica radica en que permite desplegar deteccion de alucinaciones en entornos con ancho de banda o almacenamiento limitados sin cambiar las decisiones de clasificacion: segun la model card, las decisiones coinciden con el modelo original en 40 pares pregunta-respuesta y 40 pares de resumen del conjunto de test de RAGTruth, con una diferencia maxima de puntuacion de 0,00056.

Es importante subrayar que este checkpoint no es un modelo generativo ni un LLM conversacional, sino un clasificador binario (o de puntuacion) de consistencia factual. No debe confundirse con un modelo de chat ni usarse para generar texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (FLAN-T5-base), adaptado como clasificador de secuencia |
| Parametros totales | 109.630.082 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | almacenamiento en float16; carga e inferencia en float32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un derivado del HHEM 2.1 Open de Vectara, que a su vez se construye sobre FLAN-T5-base. La tarea consiste en recibir un par (pasaje de contexto, afirmacion) y producir una puntuacion que indica si el pasaje respalda la afirmacion. La implementacion Python procede del repositorio original de Vectara y se carga mediante `trust_remote_code=True`, con una revision de codigo fijada (`de9a5e6ba9ba49531a022dba17e35ffeb2a6fad8`).

Este checkpoint concreto no introduce cambios en los pesos ni en el entrenamiento: solo modifica el almacenamiento de los tensores grandes a float16, cargandolos como float32 para la inferencia. Segun la model card, Vectara utilizo la particion de entrenamiento de RAGTruth para entrenar el modelo original; este derivado no aporta informacion adicional sobre datos de entrenamiento, RLHF o DPO. No se documentan innovaciones tecnicas propias mas alla del cambio de formato de almacenamiento.

## Capacidades

- Clasificacion de consistencia factual: evalua si un pasaje de contexto respalda una afirmacion.
- Deteccion de alucinaciones en respuestas RAG: puntua pares contexto-respuesta.
- Puntuacion de pares pregunta-respuesta y de pares de resumen (evaluados en el panel RAGTruth).
- Integracion con Ragas mediante el ID de modelo upstream fijo para su metrica HHEM.
- Carga via `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues, de vision ni de audio.

## Casos de uso

- Monitorizacion de calidad en pipelines RAG: puntuar cada respuesta generada contra el contexto recuperado y marcar como sospechosas aquellas con baja puntuacion antes de mostrarlas al usuario.
- Evaluacion offline de sistemas de retrieval: comparar distintas estrategias de recuperacion midiendo la consistencia factual de las respuestas resultantes con el panel de referencia.
- Filtrado previo en atencion al cliente automatizada: descartar o reescribir respuestas no respaldadas por la documentacion recuperada antes de enviarlas.
- Integracion en metricas de evaluacion (Ragas): usar el modelo como componente de la metrica HHEM para medir fidelidad en experimentos de evaluacion de LLMs.
- Despliegue en entornos con almacenamiento limitado: al reducir la descarga de pesos a 219,32 MB, es viable en contenedores ligeros o dispositivos con poco espacio.
- Verificacion de resumenes generados: comprobar si un resumen esta respaldado por el documento fuente, usando los pares de resumen del panel RAGTruth como referencia de calibracion.
- Control de regresiones en produccion: ejecutar el clasificador sobre un conjunto fijo de pares y detectar cambios de decision tras actualizaciones del pipeline.

## Benchmarks y rendimiento

Segun la model card, en el panel de test de RAGTruth (CPU, float32, corte de puntuacion 0,5):

| Metrica | Vectara stock | Checkpoint compacto |
|---|---|---|
| Descarga de pesos | 438,54 MB | 219,32 MB |
| Pares pregunta-respuesta que coinciden con etiquetas | 27/40 | 27/40 |
| Pares de resumen que coinciden con etiquetas | 30/40 | 30/40 |
| Diferencia maxima de puntuacion | — | 0,00056 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no son aplicables a un clasificador de este tipo.

## Requisitos de hardware

- VRAM estimada: el modelo tiene unos 110 millones de parametros; en float32 ocupa aproximadamente 0,44 GB, y en float16 unos 0,22 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: transformers con `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que el tiempo de ejecucion, la memoria y el comportamiento fuera de las muestras evaluadas no se han medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/hhem-2.1-open-fp16-storage | 109.630.082 | no disponible | Deteccion de alucinaciones (clasificacion) | Apache 2.0 | Hugging Face |
| vectara/hallucination_evaluation_model (HHEM 2.1 Open) | no disponible (base FLAN-T5-base) | no disponible | Deteccion de alucinaciones (clasificacion) | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, solo puntuaciones de consistencia.
- El beneficio medido es unicamente el tamano de descarga; el rendimiento en tiempo de ejecucion, memoria y comportamiento fuera de las muestras evaluadas no se ha medido.
- La evaluacion se limita a 40 pares pregunta-respuesta y 40 pares de resumen de RAGTruth; la generalizacion a otros dominios o idiomas no esta documentada.
- La coincidencia con las etiquetas es parcial (27/40 y 30/40), por lo que el modelo comete errores de clasificacion incluso en el panel de referencia.
- Requiere `trust_remote_code=True` y una revision de codigo fijada, lo que implica ejecutar codigo remoto; conviene auditar el repositorio antes de usarlo en produccion.
- No se documentan sesgos conocidos ni idiomas soportados; el uso en idiomas distintos del ingles no esta validado.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse la atribucion correspondiente.
- El modelo depende del ID upstream fijo que usa Ragas para su metrica HHEM; cambios en ese ID pueden romper la integracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/hhem-2.1-open-fp16-storage
- Modelo base (Vectara HHEM 2.1 Open): https://huggingface.co/vectara/hallucination_evaluation_model
- Revision del modelo base: https://huggingface.co/vectara/hallucination_evaluation_model/tree/de9a5e6ba9ba49531a022dba17e35ffeb2a6fad8
- Dataset RAGTruth (particion de test): https://github.com/ParticleMedia/RAGTruth/tree/c103204b9ce28d6bbad859304bf30de72b8ed8fe
- Repositorio original de Vectara: no disponible en la informacion proporcionada
