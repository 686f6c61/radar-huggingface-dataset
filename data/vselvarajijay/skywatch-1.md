# vselvarajijay/skywatch-1

## Resumen

SkyWatch-1 es un modelo de tipo "world model" desarrollado por el usuario vselvarajijay y publicado en Hugging Face bajo acceso restringido (gated). Se trata de un modelo orientado a la prediccion de trayectorias y series temporales en el dominio de la aviacion, entrenado con datos ADS-B (transpondedores de aeronaves) y enfocado en la anticipacion del trafico aereo mediante tecnicas de self-supervised learning inspiradas en la arquitectura JEPA (Joint Embedding Predictive Architecture).

El modelo resuelve un problema acotado pero tecnicamente relevante: predecir la evolucion futura de posiciones y trayectorias de aeronaves a partir de observaciones historicas de vuelo, sin necesidad de anotaciones exhaustivas. Con aproximadamente 47,2 millones de parametros, es un modelo compacto que puede desplegarse en infraestructura moderada y que se alinea con la tendencia de aplicar modelos de mundo latente a dominios fisicos estructurados, mas alla del texto generativo.

Su relevancia actual radica en la combinacion de tres elementos poco frecuentes en modelos abiertos: el dominio especifico (aviacion y trafico aereo), la tecnica de entrenamiento (JEPA, aprendizaje auto-supervisado sobre representaciones latentes) y el caso de uso operativo (forecasting de trayectorias para planificacion y seguridad). El repo ocupa 0,4 GB y el modelo se distribuye en formato safetensors con libreria PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | JEPA (Joint Embedding Predictive Architecture), self-supervised learning sobre representaciones latentes; detalles de capas no disponibles |
| Parametros totales | 47.206.391 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica / no disponible (modelo de series temporales, sin capacidades linguisticas declaradas) |
| Licencia | research-preview (etiqueta "license:other", acceso restringido en Hugging Face) |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma JEPA, desarrollado inicialmente por Meta en el contexto de aprendizaje auto-supervisado sobre imagenes y video. En lugar de reconstruir entradas o predecir tokens exactos, un modelo JEPA aprende representaciones latentes y predice las representaciones de porciones futuras o enmascaradas de la secuencia. Aplicado a trayectorias ADS-B, esto permite al modelo anticipar estados futuros de aeronaves en el espacio latente y despues decodificar posiciones concretas.

Los datos de entrenamiento provienen del dominio ADS-B (Automatic Dependent Surveillance-Broadcast), la red de transpondedores que emite posicion, altitud, velocidad y heading de aeronaves. El numero exacto de tokens o ventanas de entrenamiento, la composicion del dataset (aeronaves civiles frente a militares, rutas transoceanicas frente a continentales) y si hubo fases de refinement con datos etiquetados no estan disponibles en la informacion proporcionada. Tampoco se especifica si se aplicaron tecnicas como decodificacion especulativa, attention lineal o estrategias hibridas.

## Capacidades

- Prediccion de series temporales multivariantes de trayectorias aereas (posicion, altitud, velocidad, heading) a partir de historicos ADS-B.
- Modelado de mundo latente: representaciones internas de estados fisicos y su evolucion, utiles para planificacion y simulacion.
- Forecasting de trafico aereo a corto y medio plazo.
- Aprendizaje auto-supervisado, lo que implica que puede adaptarse o fine-tunearse con datos sin etiquetar del dominio.
- Integracion en pipelines de time-series-forecasting (tag de pipeline en el Hub).
- No se reportan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling, function calling, agentes o modo de razonamiento extendido (etiquetas think). El modelo no es multimodal en el sentido de texto-imagen; su modalidad es numerica/secuencial procedente de sensores.

## Casos de uso

- Planificacion de flujo en espacio aereo: SkyWatch-1 puede integrarse en sistemas de ATM (Air Traffic Management) para anticipar 10-30 minutos de trafico en sectores congestionados y apoyar la asignacion de niveles de vuelo, aprovechando su capacidad de forecasting sobre series ADS-B.
- Deteccion temprana de conflictos: prediccion de convergencia entre trayectorias de aeronaves para generar alertas en sistemas de seguridad, usando el modelo en un bucle de inferencia periodica sobre datos en directo.
- Simulacion y entrenamiento de controladores: generacion de trafico sintetico realista para simuladores ATC, aprovechando el modelo como generador de trayectorias plausibles.
- Analisis post-vuelo y post-incidente: reconstruccion y extrapolacion de trayectorias para investigacion de incidentes, con predicciones de estados intermedios que permiten completar huecos en la telemetria.
- Optimizacion de rutas y combustible: prediccion de congestion y desviaciones para sistemas de planificacion de vuelo, con el modelo como componente de coste en optimizadores.
- Investigacion en world models: linea base para experimentos de JEPA aplicados a series temporales fisicas, replicable y con pesos disponibles bajo solicitud.
- Anonimizacion y generacion de datasets: produccion de datasets sinteticos de trafico aereo para terceros que no puedan acceder a datos ADS-B reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 47,2 millones de parametros en FP32, aproximadamente 190 MB de pesos; en FP16/BF16, unos 95 MB; en INT8, alrededor de 48 MB. La VRAM total dependera de la longitud de las secuencias de entrada y del tamano de batch.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para la mayoria de inferencias; RTX 3060, RTX 4060, RTX 4090 y superiores funcionan sin problemas. Para despliegue de alto throughput o batches grandes, A100 o H100 son adecuadas pero innecesarias dado el tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas, y en CPU para inferencia de baja latencia. Tambien podria ejecutarse en placas como Raspberry Pi 5 si se cuantiza.
- Opciones de despliegue: PyTorch nativo (libreria declarada); llama.cpp, Ollama y vLLM no son necesariamente compatibles dado que el modelo no es un transformer de texto estandar. Para time-series forecasting se recomienda un servidor FastAPI con inferencia en PyTorch o TorchScript/ONNX export.
- Latencia y throughput estimados: no disponibles. Con 47,2 M de parametros, se espera latencia del orden de milisegundos por ventana en GPU consumer, pero no hay cifras oficiales publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SkyWatch-1 (vselvarajijay) | 47,2 M | No disponible | No disponible | research-preview | Gated en Hugging Face |
| Alternativas de trajectory forecasting (p. ej. modelos de time-series forecasting genericos) | Variable | Variable | No disponible en la informacion | Variable | Variable |

No se identifican en la informacion proporcionada modelos comparables de dominio especifico ADS-B publicados en abierto. En la categoria general de trajectory forecasting existen modelos basados en LSTM, transformers temporales y modelos de difusion para series temporales, pero no hay datos en la busqueda que permitan una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- Licencia "research-preview" con etiqueta "other": no hay autorizacion explicita para uso comercial; debe revisarse la licencia completa en la model card antes de cualquier despliegue en produccion.
- Acceso restringido (gated): el usuario debe aceptar las condiciones en el Hub y solicitar aprobacion al autor, lo que limita la reproducibilidad inmediata.
- Sesgos conocidos: al entrenarse sobre datos ADS-B, el modelo puede reflejar sesgos geograficos (cobertura de red ADS-B desigual), sesgos de flota (aeronaves con equipamiento especifico) y ausencias de trafico militar o no cooperativo.
- Riesgo de alucinacion: en modelos generativos de trayectorias, los fallos se manifiestan como predicciones fisicamente improbables (velocidades anormales, alturas de crucero invalidas); deben aplicarse filtros de plausibilidad fisica en produccion.
- Limitaciones de contexto: no se especifica la longitud maxima de secuencia de entrada; en la practica, la ventana de prediccion viable estara acotada por la capacitiva del modelo y por la disponibilidad de historicos ADS-B continuos.
- Sin capacidades linguisticas: el modelo no sirve como asistente de texto ni para tareas NLP; cualquier aplicacion conversacional requeriria un LLM companion.
- No se han publicado benchmarks publicos ni metricas de validacion (ADE, FDE, MAE), lo que complica la comparacion objetiva con alternativas en el mismo dominio.
- Encaja dentro de un ecosistema de "world models" con pocos modelos abiertos en dominio aereo, por lo que la evaluacion externa es limitada y la madurez de la herramienta en produccion no esta acreditada.

## Enlaces

- Hugging Face: https://huggingface.co/vselvarajijay/skywatch-1
- No se han identificado en la informacion proporcionada papers, blogs, repositorios de codigo, demos ni otros enlaces asociados al modelo.
