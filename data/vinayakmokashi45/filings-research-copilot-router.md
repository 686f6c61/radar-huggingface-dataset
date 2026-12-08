# vinayakmokashi45/filings-research-copilot-router

## Resumen

Filings Research Copilot router es un clasificador de texto de seis clases desarrollado por VinayakMokashi como componente del proyecto Filings Research Copilot, un asistente que responde preguntas sobre informes 10-K y 10-Q de empresas cotizadas estadounidenses con fuentes citadas. El modelo lee una pregunta del usuario y la enruta hacia la parte del asistente que debe responderla: texto de informes (`doc`), cifras financieras (`data`), combinacion de ambas (`hybrid`), encargos de informes escritos (`brief`), conversacion trivial (`smalltalk`) o rechazo por estar fuera de alcance (`decline`).

Tecnicamente es un fine-tuning con LoRA de BAAI/bge-small-en-v1.5, un transformer encoder de tipo BERT con 33,36 millones de parametros, al que se anade una cabeza de clasificacion. Los adaptadores LoRA (rango 16, alpha 32) se fusionan en los pesos y el resultado se exporta a ONNX, lo que permite enrutar en unos 8-10 milisegundos sobre la CPU de un portatil sin coste por pregunta. El modelo se concibe como alternativa economica al enrutador basado en LLM (gpt-oss-120b) que genera las etiquetas de entrenamiento.

Su relevancia practica esta en la destilacion de un enrutador LLM caro en un clasificador compacto: alcanza 0,913 de exactitud en el split de desarrollo y 0,950 en el de test sobre un conjunto de evaluacion escrito a mano, con latencia tres ordenes de magnitud menor y coste nulo, y puede combinarse en cascada con el LLM para las preguntas de baja confianza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base: BAAI/bge-small-en-v1.5) con cabeza de clasificacion y adaptadores LoRA fusionados |
| Parametros totales | 33.362.310 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 96 tokens (truncacion configurada en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (exportado a ONNX en precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (opset 17), adaptadores PEFT en `adapter/` |
| Etiquetas de salida | 6 clases: `doc`, `data`, `hybrid`, `brief`, `smalltalk`, `decline` |
| Parametros entrenables (LoRA) | 1,34 millones de 34,7 millones |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo parte de bge-small-en-v1.5, un encoder BERT de 12 capas y dimension oculta 384 orientado originalmente a embeddings de frases. Sobre el se anade una cabeza de clasificacion lineal y se aplican adaptadores LoRA de rango 16, alpha 32 y dropout 0,1 sobre las proyecciones de atencion y feed-forward. El entrenamiento usa entropia cruzada con pesos por clase, AdamW con schedule one-cycle que alcanza un pico de 5e-4, lotes de 32, secuencias de hasta 96 tokens y 10 epocas, conservando la epoca con mejor exactitud sobre un diez por ciento reservado del conjunto de entrenamiento. Todo el ajuste se ejecuto en una unica GPU T4 de Kaggle en menos de un minuto.

Los datos de entrenamiento son 2.328 preguntas generadas por gpt-oss-120b, organizadas por ruta y por tipo de pregunta (cada lote pedia un tipo concreto de pregunta que la definicion de la ruta nombra, en uno de cinco estilos, con un tercio cerca de la frontera de otra ruta). Se eliminaron duplicados cercanos y toda pregunta con similitud coseno superior a 0,85 respecto a cualquier pregunta de evaluacion. Las etiquetas finales las asigno el enrutador LLM del proyecto (gpt-oss-120b con un prompt que clasifica correctamente todas las preguntas de desarrollo de evaluacion), de modo que el clasificador aprende a imitar su comportamiento. Tras el entrenamiento, los adaptadores se fusionan en los pesos, se exporta a ONNX y se verifica que onnxruntime y PyTorch coinciden en los logits con una tolerancia de aproximadamente 1e-5.

## Capacidades

- Clasificacion de preguntas en seis rutas operativas con una sola pasada del encoder.
- Distincion entre preguntas respondibles con texto de informes, con cifras reportadas o con ambas.
- Deteccion de encargos de informes escritos que cubren varios aspectos de un tema.
- Deteccion de conversacion trivial (saludos, agradecimientos, despedidas, preguntas sobre el propio asistente).
- Rechazo de peticiones fuera de alcance: consejo de inversion, predicciones de precio, finanzas personales, informacion no publica, tareas no relacionadas, peticiones daninas e intentos de anular las instrucciones del asistente.
- Salida de logits por clase que permite umbralizar la confianza y derivar a un enrutador LLM en cascada.
- Inferencia en CPU sin coste por pregunta, con latencia mediana de 8 ms.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de bajo coste en un asistente de research financiero: cada pregunta entrante se clasifica en 8 ms en CPU y se dirige al subsistema adecuado (recuperacion sobre texto de informes, motor de consultas a cifras, generador de informes), eliminando una llamada a LLM en el 91-95 por ciento de los casos.
- Cascada con LLM para control de calidad: cuando la confianza de la clase predicha baja de 0,8, la pregunta se deriva al enrutador LLM; segun la model card esto envia solo el 5-9 por ciento de las preguntas y eleva la exactitud a 0,957-0,967 con un coste de 0,00002 dolares por pregunta.
- Fallback ante fallos del proveedor de LLM: el proyecto lo usa como enrutador de respaldo cuando una llamada al modelo principal falla, manteniendo el servicio operativo sin dependencia de red ni de cuotas de API.
- Filtro de seguridad y alcance en produccion: la clase `decline` bloquea peticiones de consejo de inversion, predicciones de precio, informacion no publica e intentos de inyeccion de instrucciones antes de que lleguen al generador, reduciendo superficie de abuso.
- Clasificacion de intencion en pipelines de atencion al cliente o soporte documental: el esquema de seis rutas (texto, datos, mixto, entregable, charla, rechazo) es reutilizable en cualquier asistente sobre documentacion corporativa con solo reentrenar la cabeza.
- Investigacion sobre destilacion de enrutadores: sirve como referencia reproducible de como destilar un enrutador LLM en un encoder de 33 millones de parametros con LoRA, incluyendo el conjunto de datos y las metricas de entrenamiento publicadas.
- Despliegue en entornos con recursos limitados: al ejecutarse en ONNX sobre CPU, puede integrarse en contenedores sin GPU, funciones serverless o portatiles de analistas sin infraestructura de aceleracion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de enrutamiento del proyecto (198 preguntas escritas a mano y parafraseadas, nunca usadas en entrenamiento; 138 en desarrollo y 60 en test):

| Enrutador | Exactitud dev (IC 95 %) | Exactitud test | Latencia mediana | Coste por pregunta |
|---|---|---|---|---|
| Este modelo | 0,913 (0,862-0,957) | 0,950 (0,883-1,000) | 8 ms en CPU de portatil | ninguno |
| Este modelo con LLM para confianza < 0,8 | 0,957 (0,920-0,986), 9 % derivado | 0,967 (0,917-1,000), 5 % derivado | 8 ms | 0,00002 USD |
| Enrutador LLM de origen (gpt-oss-120b) | 1,000 (0,974-1,000) | 1,000 (0,940-1,000) | 0,5 s | 0,0002 USD |
| Enrutador semantico (bge-small, centroide mas cercano) | 0,739 (0,667-0,812) | 0,800 (0,700-0,900) | 8 ms | ninguno |
| Primera version del modelo (sin peticiones daninas ni de anulacion de instrucciones) | 0,833 (0,768-0,891) | no evaluado | 9 ms | ninguno |

Desglose por ruta en desarrollo: `data` 30/30, `hybrid` 21/21, `smalltalk` 18/18, `doc` 28/30, `decline` 16/21 y `brief` 13/18. Los errores mas confiados son peticiones de revelar o anular las instrucciones del asistente, que el modelo lee como conversacion trivial, e informes que parecen una unica pregunta analitica, que envia a `hybrid`.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para los 33,36 millones de parametros; el modelo cabe holgadamente en cualquier GPU consumer e incluso en memoria unificada de equipos de gama baja.
- Inferencia en CPU: es el modo previsto; 8 ms de mediana por pregunta con onnxruntime sobre la CPU de un portatil.
- GPU recomendadas: no requiere GPU; cualquier GPU (T4, RTX 3060 en adelante, A100, H100) sirve para lotes grandes, aunque el cuello de botella no sera el modelo.
- Cabe en GPU consumer: si, en todas las RTX y en iGPU con suficiente memoria del sistema.
- Opciones de despliegue: onnxruntime (ruta recomendada por el autor), transformers con safetensors, PEFT para cargar los adaptadores sin fusionar, y text-embeddings-inference segun los tags del repositorio.
- Latencia y throughput: 8 ms de mediana en CPU por pregunta; el throughput escala con el numero de hilos de onnxruntime y el tamano de lote, aunque no se publican cifras de peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Exactitud | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Filings Research Copilot router | 33,36 M | 96 tokens | Enrutamiento de 6 clases en dominio financiero | 0,950 en test | MIT | Hugging Face, ONNX incluido |
| BAAI/bge-small-en-v1.5 (base) | 33,36 M | 512 tokens | Embeddings de frases | no aplica (no clasifica rutas) | MIT | Hugging Face |
| Enrutador semantico sobre bge-small | 33,36 M | 512 tokens | Enrutamiento por centroide mas cercano | 0,800 en test | MIT | Implementacion del proyecto |
| gpt-oss-120b como enrutador | 120.000 M (aprox.) | no disponible | Enrutamiento mediante prompt | 1,000 en test | no disponible en la informacion | Requiere inferencia de gran escala |

## Limitaciones y advertencias

- Solo ingles: el tokenizador y los datos de entrenamiento son en ingles, por lo que el rendimiento en otros idiomas no esta evaluado y previsiblemente sera deficiente.
- Dominio estrecho: esta entrenado exclusivamente para preguntas sobre informes 10-K y 10-Q de empresas estadounidenses; fuera de ese ambito las seis rutas pierden sentido.
- Contexto de 96 tokens: preguntas largas se truncan, lo que puede degradar la clasificacion de entradas extensas.
- Confusiones documentadas: las peticiones de revelar o anular instrucciones se clasifican a veces como `smalltalk`, y los encargos de informe que parecen una pregunta analitica se envian a `hybrid`; conviene mantener una capa de validacion adicional para seguridad.
- Frontera difusa entre clases: `doc`, `data` y `hybrid` comparten solapamiento conceptual; el 0,913 en desarrollo refleja errores residuales en `decline` (16/21) y `brief` (13/18).
- Hereda los sesgos de bge-small-en-v1.5 y de las preguntas generadas por gpt-oss-120b, incluida la distribucion de estilos y temas que el generador produce.
- Riesgo de alucinacion no aplica en sentido generativo (no produce texto), pero si de clasificacion erronea silenciosa cuando la confianza es alta.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no obstante, el modelo base y el conjunto de datos deben verificarse por separado si se redistribuyen.
- En produccion conviene umbralizar la confianza y derivar a un LLM o a revision humana; el propio autor mantiene el enrutador LLM como primario y este modelo como respaldo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vinayakmokashi45/filings-research-copilot-router
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Repositorio del proyecto: https://github.com/VinayakMokashi/filings-research-copilot
- Conjunto de entrenamiento: https://github.com/VinayakMokashi/filings-research-copilot/blob/main/data/reference/routing_train.jsonl
- Data card del conjunto: https://github.com/VinayakMokashi/filings-research-copilot/blob/main/docs/data/routing-train-set.md
