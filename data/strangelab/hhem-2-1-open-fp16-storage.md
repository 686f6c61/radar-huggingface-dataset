# strangelab/hhem-2.1-open-fp16-storage

## Resumen

HHEM 2.1 Open fp16-storage es una variante del modelo HHEM (Hughes Hallucination Evaluation Model) 2.1 Open de Vectara, redistribuida por el usuario strangelab. Se trata de un clasificador de secuencias (text-classification) cuyo proposito es detectar alucinaciones y medir consistencia factual entre un texto fuente y una respuesta generada, una tarea central en pipelines de generacion aumentada por recuperacion (RAG). El checkpoint no modifica la arquitectura ni los pesos en su semantica: solo cambia el almacenamiento de los tensores grandes a float16, que se cargan como float32 en inferencia, reduciendo la descarga de pesos de 438,54 MB a 219,32 MB.

El modelo base es vectara/hallucination_evaluation_model, derivado de FLAN-T5-base, con 109.630.082 parametros totales. La implementacion Python se mantiene desde el repositorio original de Vectara y se carga mediante `trust_remote_code=True` con una revision de codigo fijada. La licencia es Apache 2.0 y el pipeline declarado es text-classification.

Es relevante para equipos que despliegan evaluacion de fidelidad factual en RAG y quieren reducir el peso del artefacto descargado sin cambiar el comportamiento del modelo. El autor verifica paridad de decisiones con el original sobre 80 pares del conjunto de test de RAGTruth, aunque no aporta mediciones de rendimiento, memoria ni comportamiento fuera de esa muestra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (FLAN-T5-base) con cabeza de clasificacion de secuencias; implementacion custom via `trust_remote_code` |
| Parametros totales | 109.630.082 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de FLAN-T5-base; no declarada en la informacion) |
| Tipos de cuantizacion | almacenamiento float16 de tensores grandes, carga en float32 para inferencia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 0,2 GB (descarga de pesos 219,32 MB frente a 438,54 MB del original) |
| Pipeline | text-classification |
| Modelo base | vectara/hallucination_evaluation_model (relacion: quantized) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base: FLAN-T5-base, un transformer encoder-decoder con 109,6 millones de parametros, adaptado como clasificador de secuencias para producir una puntuacion de consistencia factual entre un par de textos (tipicamente contexto y respuesta). La implementacion Python que define el comportamiento de `predict` proviene del repositorio original de Vectara y se carga con `trust_remote_code=True` fijando la revision `de9a5e6ba9ba49531a022dba17e35ffeb2a6fad8`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. El autor de la variante indica que Vectara emplea la particion de entrenamiento de RAGTruth para el entrenamiento del modelo base. La unica innovacion tecnica de este checkpoint es el almacenamiento de tensores grandes en float16 con carga en float32 en tiempo de inferencia, sin cambios en la logica de calculo.

## Capacidades

- Deteccion de alucinaciones: clasifica pares de textos y devuelve una puntuacion de consistencia factual, con umbral de decision habitual en 0,5.
- Evaluacion de fidelidad en RAG: compara contexto recuperado con respuesta generada para detectar afirmaciones no respaldadas.
- Clasificacion de pares pregunta-respuesta y pares resumen-fuente, segun la verificacion del autor sobre RAGTruth.
- Integracion con Ragas: el autor menciona que Ragas usa un ID de modelo fijo para su metrica HHEM, aunque esta variante se carga mediante el entry point general de Transformers.
- Salida de puntuaciones en float32 mediante el metodo `predict`, devueltas como lista de scores.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso; el modelo es exclusivamente de clasificacion.

## Casos de uso

- Monitorizacion de alucinaciones en produccion RAG: el modelo puntua cada respuesta generada contra el contexto recuperado y permite descartar o marcar respuestas por debajo del umbral 0,5 antes de mostrarlas al usuario.
- Evaluacion offline de pipelines de generacion: integrado en suites de evaluacion para medir la tasa de inconsistencias factuales de un sistema a lo largo de versiones.
- Control de calidad de resumenes automaticos: comparar cada resumen con el documento fuente y detectar frases no respaldadas.
- Filtrado en atencion al cliente automatizada: verificar que las respuestas del asistente se apoyan en la base de conocimiento y no en contenido inventado.
- Investigacion en deteccion de alucinaciones: usar la puntuacion como senal de referencia en experimentos con particiones de RAGTruth.
- Despliegue con restricciones de ancho de banda: la reduccion a la mitad del peso de descarga facilita la distribucion del artefacto en entornos con almacenamiento o transferencia limitados.
- Verificacion de respuestas en asistentes documentales: comparar la respuesta con los fragmentos citados y activar revision humana cuando la puntuacion cae por debajo del umbral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta una verificacion de paridad frente al modelo original sobre el conjunto de test de RAGTruth:

| Metrica | Resultado |
|---|---|
| Pares evaluados | 40 pares pregunta-respuesta y 40 pares resumen-fuente |
| Diferencias de score maxima | 0,00056 |
| Coincidencia de decisiones (umbral 0,5) | 80 de 80 pares |
| Acierto en etiquetas pregunta-respuesta | 27 de 40 |
| Acierto en etiquetas resumen | 30 de 40 |
| Entorno de ejecucion | float32 en CPU |

No se aportan datos de latencia, throughput ni consumo de memoria.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,44 GB en float32 para los 109,6 M de parametros; en la practica cabe en cualquier GPU consumer con varios GB libres.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente; tambien funciona en CPU, como demuestra la verificacion del autor.
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y `transformers==5.0.0`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y el uso de codigo custom con `trust_remote_code` puede limitar su compatibilidad con servidores de inferencia estandar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Peso de descarga | Notas |
|---|---|---|---|---|---|
| strangelab/hhem-2.1-open-fp16-storage | 109,6 M | no disponible | Apache 2.0 | 219,32 MB | Variante fp16-storage del HHEM 2.1 Open |
| vectara/hallucination_evaluation_model (HHEM 2.1 Open) | 109,6 M | no disponible | Apache 2.0 | 438,54 MB | Modelo original de referencia |
| Modelos de deteccion de alucinaciones alternativos | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La verificacion de paridad se limita a 80 pares de RAGTruth; el autor indica explicitamente que el comportamiento fuera de esas muestras no se ha medido.
- El acierto frente a etiquetas humanas es moderado (27/40 en pregunta-respuesta y 30/40 en resumenes), lo que implica una tasa de error relevante si se usa como unico filtro.
- No se documentan sesgos conocidos ni cobertura idiomatica; los idiomas soportados figuran como no disponibles.
- Riesgo de alucinacion del propio clasificador: al ser un modelo de evaluacion, sus puntuaciones pueden ser erroneas en dominios alejados de los datos de entrenamiento.
- Requiere `trust_remote_code=True` con una revision de codigo fijada, lo que anade superficie de riesgo en la cadena de suministro y complica auditorias de seguridad.
- Dependencia de `transformers==5.0.0` y del cargador que recupera configuracion y tokenizer de FLAN-T5-base desde el repositorio upstream, lo que introduce una dependencia de red en la carga.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribucion a Vectara y revisarse los terminos del modelo base.
- No se han medido latencia, memoria ni rendimiento en produccion; no debe asumirse paridad de rendimiento con el original mas alla de la muestra verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/hhem-2.1-open-fp16-storage
- Modelo base: https://huggingface.co/vectara/hallucination_evaluation_model
- Revision del modelo base usada: https://huggingface.co/vectara/hallucination_evaluation_model/tree/de9a5e6ba9ba49531a022dba17e35ffeb2a6fad8
- RAGTruth (repositorio y particiones): https://github.com/ParticleMedia/RAGTruth/tree/c103204b9ce28d6bbad859304bf30de72b8ed8fe
