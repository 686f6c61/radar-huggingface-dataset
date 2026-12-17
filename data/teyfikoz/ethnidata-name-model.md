# teyfikoz/ethnidata-name-model

## Resumen

EthniData Name Origin Model v2.0.0 es un clasificador de nombres propios en 20 clases de origen nacional o etnico, desarrollado por el usuario teyfikoz y publicado en Hugging Face bajo la libreria `ethnidata`. El modelo predice, a partir de un nombre, la categoria de origen mas probable y devuelve las `top_k` clases ordenadas por probabilidad. No es un modelo generativo ni un LLM: es un modelo de clasificacion supervisada, exportado en ONNX y PyTorch, que resuelve una tarea concreta de enriquecimiento de datos y analitica demografica.

La version 2.0.0 se entrena con datos reales del dataset de Kaggle `louisteitelbaum/american-names-by-multi-ethnic-national-origin` (licencia CC-BY-SA-4.0), sustituyendo los datos sinteticos de la v1.0. El autor reporta una precision de test del 26,6 % sobre 20 clases, lo que equivale a aproximadamente 5,3 veces el azar uniforme (5 %), pero sigue siendo un rendimiento modesto para un uso en produccion sin supervision humana.

Su relevancia actual es limitada pero especifica: cubre un nicho de clasificacion onomastica con licencia MIT, formato ONNX listo para inferencia ligera y una API sencilla en Python, lo que lo hace adecuado para prototipos, analisis exploratorio de datos y pipelines de enriquecimiento con revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador supervisado; no se especifica si es red neuronal, regresion logistica o similar) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: un nombre; no hay contexto secuencial documentado) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX y PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | ingles (`en` en la model card; la metadata de Hugging Face indica `multilingual`) |
| Licencia | MIT |
| Formato de pesos | ONNX y PyTorch (tags `onnx`, `pytorch`) |
| Numero de clases | 20 |
| Libreria de inferencia | `ethnidata` (libreria propia del autor) |
| Tamano del repositorio | 0.0 GB (segun metadata de Hugging Face) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del clasificador: no indica numero de capas, dimensiones de embedding, mecanismo de atencion ni si se trata de un transformer, una red feed-forward o un modelo lineal. Tampoco se especifica el numero de parametros ni el regimen de entrenamiento (epocas, optimizador, funcion de perdida). Lo unico documentado es que el modelo se entrena de forma supervisada sobre el dataset de Kaggle `louisteitelbaum/american-names-by-multi-ethnic-national-origin` y que la version 2.0.0 usa datos reales en lugar de los datos sinteticos de la v1.0.

El dataset de origen esta publicado con licencia CC-BY-SA-4.0 y contiene nombres estadounidenses etiquetados por origen etnico o nacional multiple. La salida del modelo es una distribucion de probabilidad sobre 20 clases de pais o region: African, Arabic, British, Caribbean, Chinese, French, German, Greek, Hispanic, Indian, Iranian, Italian, Japanese, Jewish, Korean, Polish, Russian, Scandinavian, Spanish y Turkish. La innovacion respecto a la v1.0 es, por tanto, el cambio a datos reales y la ampliacion a 20 clases, no una mejora arquitectonica documentada.

## Capacidades

- Clasificacion de nombres propios en 20 categorias de origen nacional o etnico.
- Prediccion con `top_k` configurable: la API `loader.predict("Mohammed", top_k=5)` devuelve las cinco clases mas probables con sus puntuaciones.
- Inferencia en ONNX y PyTorch, lo que permite despliegue en CPU o GPU sin dependencias de frameworks de LLM.
- Integracion mediante la libreria Python `ethnidata` (`NameOriginModelLoader`).
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio ni tool calling.
- No es un modelo conversacional ni soporta agentes o razonamiento multi-paso.
- Capacidad multilingue: la model card declara `language: en`, aunque la metadata de Hugging Face incluye `multilingual`; no se documenta el comportamiento sobre nombres fuera del ingles o de origen estadounidense.

## Casos de uso

- Enriquecimiento de bases de datos de clientes: clasificar nombres de una tabla para anadir una columna de origen probable y segmentar campanas o analisis demograficos, siempre con revision humana dado el 26,6 % de precision.
- Analisis exploratorio de datos en ciencias sociales: etiquetar rapidamente listados de nombres de censos, padrones o encuestas para estudios preliminares de diversidad onomastica.
- Prototipado de sistemas de recomendacion de contenido cultural: usar la clase de origen para filtrar o priorizar contenidos en un MVP antes de invertir en un modelo mas preciso.
- Deteccion de sesgos en pipelines de datos: ejecutar el clasificador sobre un dataset para auditar si ciertos nombres se concentran en categorias concretas y detectar posibles sesgos en procesos posteriores.
- Filtrado previo en pipelines de atenccion al cliente: asignar un idioma o region probable a un contacto para enrutarlo a un agente con el idioma adecuado, como heuristica de bajo coste y no como decision final.
- Investigacion academica sobre onomastica: comparar la distribucion de origenes predicha con la etiqueta real en un corpus para medir la calidad de modelos de clasificacion de nombres.
- Demo educativa de despliegue ONNX: servir el modelo en una API ligera (FastAPI, Lambda) para ilustrar un pipeline de inferencia de bajo coste sin GPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision de test (20 clases) | 26,6 % |
| Precision de referencia (azar uniforme, 20 clases) | 5,0 % |
| Numero de clases | 20 |

No se han publicado resultados de benchmarks adicionales (F1 por clase, matriz de confusion, precision/recall desagregados) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0,0 GB y el modelo es un clasificador ligero, por lo que se espera que quepa en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican; al ser un clasificador de nombres con formato ONNX, no requiere GPU dedicada. Cualquier GPU consumer (RTX 3060 o superior) es sobrada si se usa PyTorch con CUDA.
- Cabe en GPU consumer: si, previsiblemente en cualquier modelo; tambien en CPU.
- Opciones de despliegue: inferencia directa con la libreria `ethnidata` en Python; exportacion ONNX para ONNX Runtime, que permite servir en CPU con baja latencia. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Clases | Precision reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EthniData Name Origin Model v2.0.0 | Clasificacion de origen de nombres | 20 | 26,6 % (test) | MIT | Hugging Face |
| EthniData Name Origin Model v1.0 | Clasificacion de origen de nombres | no disponible | no disponible (datos sinteticos) | MIT (presumible) | Hugging Face (mismo autor) |
| Alternativas de clasificacion onomastica | Clasificacion de origen de nombres | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de otros autores en la busqueda proporcionada; la unica referencia directa es la version anterior del mismo autor.

## Limitaciones y advertencias

- Precision baja: 26,6 % sobre 20 clases implica que aproximadamente tres de cada cuatro predicciones son incorrectas; no debe usarse para decisiones automatizadas sin revision humana.
- Sesgos conocidos: el dataset de entrenamiento contiene nombres estadounidenses, por lo que el modelo puede sesgarse hacia origenes presentes en esa poblacion y fallar en nombres de otras regiones o grafias.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de asignar un origen etnico a un nombre con alta confianza cuando la prediccion es erronea, con implicaciones eticas y legales en contextos de contratacion, credito o vigilancia.
- Limitaciones de contexto e idioma: la model card declara ingles; no se documenta el rendimiento en nombres no anglosajones ni en alfabetos no latinos.
- Restricciones de licencia: el modelo es MIT, pero el dataset de entrenamiento es CC-BY-SA-4.0; la redistribucion de derivados puede requerir atribucion y compartir-al-igual sobre los datos, lo que conviene revisar antes de uso comercial.
- Caveats para produccion: repositorio con 0 descargas y 0 likes, creado y actualizado en diciembre de 2026, sin senales de mantenimiento comunitario; la API depende de la libreria `ethnidata` del propio autor, cuya documentacion y soporte no estan disponibles en la informacion proporcionada.
- Uso etico: clasificar el origen etnico de personas a partir de su nombre tiene implicaciones legales en varias jurisdicciones (por ejemplo, normativa de proteccion de datos y no discriminacion); debe evitarse en procesos que afecten a derechos de las personas.

## Enlaces

- Hugging Face: https://huggingface.co/teyfikoz/ethnidata-name-model
- Dataset de entrenamiento: https://huggingface.co/datasets/louisteitelbaum/american-names-by-multi-ethnic-national-origin
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
