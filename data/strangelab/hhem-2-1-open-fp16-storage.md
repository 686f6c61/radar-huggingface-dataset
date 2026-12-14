# strangelab/hhem-2.1-open-fp16-storage

## Resumen

HHEM 2.1 Open FP16 Storage es un checkpoint derivado del modelo HHEM 2.1 Open de Vectara, un clasificador de texto disenado especificamente para detectar alucinaciones en respuestas generadas por sistemas de generacion aumentada por recuperacion (RAG). El modelo original, del que este es una variante de almacenamiento, resuelve el problema de verificar si un pasaje fuente respalda factualmente una afirmacion generada, devolviendo una puntuacion de consistencia factual. Este checkpoint, publicado por el usuario strangelab, no modifica la arquitectura ni los pesos en terminos de computo: se limita a almacenar los tensores grandes en float16 y cargarlos como float32 en inferencia, reduciendo la descarga de pesos de 438,54 MB a 219,32 MB.

La relevancia de esta variante es practica: permite desplegar un detector de alucinaciones en entornos con restricciones de ancho de banda o almacenamiento manteniendo, segun las mediciones del autor, decisiones identicas a las del modelo original en el panel de prueba evaluado. El modelo base emplea una arquitectura basada en FLAN-T5-base, con aproximadamente 109,6 millones de parametros, y se distribuye bajo licencia Apache 2.0.

Es importante subrayar que este checkpoint no es un modelo generativo ni un LLM conversacional: es un clasificador de pares (pasaje, afirmacion) que emite una puntuacion. Su uso esta pensado para integrarse en pipelines de RAG como capa de verificacion posterior a la generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder basado en FLAN-T5-base (configuracion HHEMv2Config, implementacion Python original de Vectara) |
| Parametros totales | 109.630.082 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Almacenamiento en float16 con carga en float32 para inferencia; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Tamano del repo | 0,2 GB |
| Descarga de pesos | 219,32 MB (frente a 438,54 MB del modelo de referencia) |
| Modelo base | vectara/hallucination_evaluation_model |
| Libreria | transformers (requiere transformers==5.0.0) |
| Codigo remoto | Si (trust_remote_code=True, code_revision fijada) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del HHEM 2.1 Open de Vectara, construida sobre FLAN-T5-base. Se trata de un modelo de clasificacion de secuencias que recibe un par formado por un pasaje fuente y una afirmacion, y produce una puntuacion de consistencia factual. La implementacion Python procede del repositorio original de Vectara y se carga mediante codigo remoto con una revision fijada (de9a5e6ba9ba49531a022dba17e35ffeb2a6fad8). El cargador tambien recupera la configuracion y el tokenizador originales de FLAN-T5-base.

Este checkpoint concreto no introduce cambios en el entrenamiento ni en la arquitectura: la unica modificacion es el almacenamiento de los tensores grandes en float16, que se convierten a float32 en el momento de la carga para la inferencia. Segun la model card, el modelo base fue entrenado por Vectara utilizando la particion de entrenamiento del conjunto RAGTruth. No se documentan en la informacion disponible detalles adicionales sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Deteccion de alucinaciones: evalua si un pasaje fuente respalda una afirmacion, devolviendo una puntuacion de consistencia factual.
- Clasificacion de pares (pasaje, afirmacion): el modelo recibe ambos textos de forma conjunta y emite una puntuacion.
- Verificacion en pipelines RAG: actua como capa de control de calidad sobre respuestas generadas antes de mostrarlas al usuario.
- Evaluacion de resumenes: segun las pruebas del autor, se aplico a pares de resumen y obtuvo 30 aciertos sobre 40 en el panel evaluado.
- Evaluacion de pares pregunta-respuesta: obtuvo 27 aciertos sobre 40 en el mismo panel.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Verificacion de respuestas en RAG: tras generar una respuesta con un LLM, se pasa el pasaje recuperado y la afirmacion generada al modelo para obtener una puntuacion de respaldo; si la puntuacion cae por debajo de un umbral (por ejemplo, 0,5), se marca la respuesta para revision o se regenera.
- Control de calidad en resumenes automaticos: se compara cada frase del resumen con el documento fuente para detectar afirmaciones no respaldadas antes de publicar el resumen.
- Moderacion de contenido factual en atencion al cliente: en un chatbot basado en base de conocimiento, se valida que las respuestas sobre politicas o productos esten respaldadas por la documentacion oficial.
- Evaluacion offline de sistemas RAG: se utiliza como metrica automatica de fidelidad factual sobre conjuntos de prueba tipo RAGTruth para comparar versiones de un pipeline.
- Filtrado en generacion de informes: en la produccion de informes tecnicos o financieros asistidos por LLM, se verifica cada afirmacion contra las fuentes citadas antes de la entrega.
- Despliegue en entornos con recursos limitados: al reducir la descarga a 219,32 MB y requerir solo CPU para las pruebas documentadas, es adecuado para entornos edge o contenedores con restricciones de tamano.
- Integracion como metrica en herramientas de evaluacion: la model card menciona que Ragas usa un ID de modelo fijo para su metrica HHEM, por lo que este checkpoint puede servir en flujos de evaluacion que requieran un detector de alucinaciones ligero.

## Benchmarks y rendimiento

Los datos disponibles provienen del model-index declarado por el autor. Las pruebas se ejecutaron en CPU, en float32, con un umbral de corte de 0,5, sobre una muestra del conjunto de prueba RAGTruth.

| Metrica | Valor |
|---|---|
| Descarga de pesos (MB) | 219,32 |
| Descarga de pesos del modelo de referencia (MB) | 438,54 |
| Pares pregunta-respuesta que coinciden con las etiquetas | 27/40 |
| Pares de resumen que coinciden con las etiquetas | 30/40 |
| Decisiones que coinciden con el modelo original | 80/80 |
| Diferencia maxima de puntuacion respecto al original | 0,00056 |

El autor indica que ambas versiones coincidieron en las 80 decisiones evaluadas (40 pares de pregunta-respuesta y 40 de resumen) y que la diferencia maxima de puntuacion fue de 0,00056. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, lo cual es coherente con la naturaleza de clasificador del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 109,6 millones de parametros; en float32 ocupa aproximadamente 440 MB de pesos, y en float16 alrededor de 220 MB. La carga en float32 implica que la memoria de trabajo en inferencia ronda los 440 MB de pesos mas el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre es suficiente; el autor documento pruebas en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (por ejemplo, GTX 1650, RTX 3060, RTX 4090), e incluso en CPU.
- Opciones de despliegue: transformers (version 5.0.0 requerida), con trust_remote_code=True y la revision de codigo fijada. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El autor indica explicitamente que el tiempo de ejecucion, la memoria y el comportamiento fuera de las muestras evaluadas no se midieron.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Descarga de pesos |
|---|---|---|---|---|---|
| strangelab/hhem-2.1-open-fp16-storage | 109,6 M | no disponible | Deteccion de alucinaciones (clasificador) | Apache 2.0 | 219,32 MB |
| vectara/hallucination_evaluation_model (HHEM 2.1 Open) | 109,6 M (misma base) | no disponible | Deteccion de alucinaciones (clasificador) | Apache 2.0 | 438,54 MB |

La unica diferencia documentada entre ambas variantes es el tamano de descarga y el formato de almacenamiento de pesos; las decisiones de clasificacion coincidieron en las 80 muestras evaluadas. No se dispone de informacion sobre otros modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- El beneficio medido es unicamente el tamano de descarga de pesos; el tiempo de ejecucion, la memoria y el comportamiento fuera de las muestras evaluadas no se han medido.
- Las pruebas se limitaron a 40 pares de pregunta-respuesta y 40 pares de resumen del conjunto RAGTruth; el rendimiento en otros dominios o idiomas no esta documentado.
- La precision del panel es limitada: 27/40 en pregunta-respuesta y 30/40 en resumen, lo que indica que el modelo base comete errores de clasificacion en una parte relevante de los casos.
- No es un modelo generativo: no puede producir texto, razonar de forma autonoma ni ejecutar herramientas.
- Requiere transformers==5.0.0 y carga de codigo remoto (trust_remote_code=True) con una revision fijada; esto implica confiar en el codigo del autor y en la implementacion original de Vectara.
- El cargador descarga tambien la configuracion y el tokenizador originales de FLAN-T5-base, lo que anade dependencias externas al despliegue.
- No se documentan sesgos conocidos, limitaciones de idioma ni restricciones adicionales de licencia mas alla de Apache 2.0; el uso comercial esta permitido por la licencia, pero la ausencia de evaluacion fuera del panel indica que debe validarse en el dominio de produccion antes de desplegarlo.
- La model card advierte que Ragas utiliza un ID de modelo fijo para su metrica HHEM, por lo que la sustitucion directa por este checkpoint puede no ser trivial en ese flujo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/hhem-2.1-open-fp16-storage
- Model card (revision fijada): https://huggingface.co/strangelab/hhem-2.1-open-fp16-storage/blob/140e8e8a5f67aad06e53d9ccf963b00535b935d7/README.md
- Modelo base (Vectara HHEM 2.1 Open): https://huggingface.co/vectara/hallucination_evaluation_model/tree/de9a5e6ba9ba49531a022dba17e35ffeb2a6fad8
- Conjunto de datos RAGTruth (revision usada): https://github.com/ParticleMedia/RAGTruth/tree/c103204b9ce28d6bbad859304bf30de72b8ed8fe
