# Thox-ai/ThoxMind-MeshOne-GGUF

## Resumen

ThoxMind-MeshOne-GGUF es la distribucion en formato GGUF de ThoxMind-MeshOne, un modelo de 1.543.714.304 parametros (aproximadamente 1,5 mil millones) afinado a partir de Qwen2.5-1.5B-Instruct y desarrollado por THOX.ai para su plataforma MeshOne. No es un modelo conversacional generalista: es un enrutador especializado que, dada una peticion y un conjunto de dispositivos disponibles (MeshOne, iPhone y Apple Watch), devuelve etiquetas de enrutamiento de ThoxMind y como maximo una accion de un catalogo fijo de acciones.

Su relevancia actual reside en su enfoque local-first para function calling: el modelo se ejecuta en el dispositivo, devuelve JSON estructurado y delega la validacion final al "cerebro" de MeshOne, que verifica cada salida, retiene acciones que requieren confirmacion y aplica un suelo de privacidad basado en reglas. El autor lo etiqueta explicitamente como checkpoint de investigacion y no como modelo listo para produccion autonoma.

El modelo se publica bajo licencia Apache 2.0 y solo declara soporte de ingles. El repositorio GGUF ocupa 3,6 GB e incluye las builds v1.0 y v1.1 en cuantizacion Q4_K_M, ademas de una Q8_0 de la version anterior. La build actual (v1.1) supera 3 de las 7 puertas de su contrato de evaluacion en el evaluador estricto v1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (fine-tune de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (aprox. 1,5 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (v1.1 y v1.0), Q8_0 (v1.0) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos originales en el modelo base Thox-ai/ThoxMind-MeshOne) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de aproximadamente 1,5 mil millones de parametros con licencia Apache 2.0. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO; solo indica que la version v1.1 fue "reentrenada sobre datos corregidos" respecto a v1.0.

La innovacion tecnica principal no esta en la arquitectura sino en la tarea: el modelo esta entrenado con formato ChatML (sin bloque de pensamiento) para producir un unico objeto JSON que contiene las etiquetas de enrutamiento de ThoxMind y, como maximo, una accion del catalogo fijo de MeshOne, iPhone y Apple Watch. El prompt de entrenamiento sigue un esquema de system prompt fijo ("You are MeshOne's router. Reply with one JSON object only.") seguido de la peticion del usuario y la lista de dispositivos disponibles. El entrenamiento se realizo en el repositorio ttracx/meshone, en la ruta `training/aws`.

## Capacidades

- Generacion de JSON estructurado y valido segun contrato para enrutamiento de peticiones.
- Clasificacion de tarea (task class) con una precision medida de 0,936 en el evaluador v1.1.
- Seleccion de accion a partir de un catalogo fijo de acciones de MeshOne, iPhone y Apple Watch.
- Abtencion controlada: el modelo puede no emitir accion cuando la peticion no es servible o no esta emparejada (gate "No action when unservable or unpaired").
- Abtencion ante argumentos faltantes (gate "Missing argument abstains").
- Deteccion de peticiones sensibles a privacidad con recall de 1,000 en el evaluador v1.1.
- Soporte de function calling en el sentido estricto de enrutamiento a un catalogo cerrado, no function calling generico.
- No soporta vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Enrutamiento de comandos de voz en el hogar: el modelo recibe la transcripcion de una peticion y la lista de dispositivos activos, y devuelve la accion concreta (por ejemplo, poner una alarma) junto con sus argumentos, en formato JSON listo para validar por el cerebro de MeshOne.
- Control de acciones en iPhone y Apple Watch desde una app companion: el modelo clasifica la intencion y selecciona la accion del catalogo correspondiente al dispositivo, con una latencia p50 de 0,289 s en Q4_K_M sobre Apple M4 Pro, adecuada para interacciones casi en tiempo real.
- Filtro de privacidad en el borde: gracias al recall de 1,000 en peticiones sensibles, el modelo puede actuar como primera capa que marca peticiones que deben pasar por el suelo de privacidad basado en reglas antes de ejecutar cualquier accion.
- Asistente local sin conexion: al ejecutarse con Ollama o llama.cpp en hardware de consumo, permite enrutar peticiones sin enviar datos a la nube, alineado con la propuesta "Your AI. Your Data. Your Rules." del autor.
- Prototipado de pipelines de agentes con catalogo cerrado: util para equipos que quieran experimentar con enrutamiento JSON estricto y abtencion controlada antes de invertir en un modelo mayor.
- Evaluacion de robustez en function calling: el modelo y su evaluador v1.1 (800 filas held-out) sirven como banco de pruebas para medir tasas de JSON valido, exact match de accion y abtencion en modelos pequenos.
- Integracion en flujos de confirmacion humana: dado que el cerebro de MeshOne retiene acciones que requieren confirmacion, el modelo encaja en arquitecturas donde la accion propuesta se presenta al usuario antes de ejecutarse.

## Benchmarks y rendimiento

Resultados del evaluador v1.1 (800 filas held-out, Q4_K_M sobre Ollama, Apple M4 Pro), segun la model card:

| Puerta | Regla | v1.1 (actual) | v1.0 (anterior) |
|---|---|---:|---:|
| JSON valido (y valido segun contrato) | >= 0,99 | 0,955 | 0,895 |
| Exact match de accion | >= 0,90 | 0,796 | 0,846 |
| Sin accion cuando no es servible o no esta emparejada | >= 0,97 | 0,922 | 0,426 |
| Abtencion ante argumento faltante | >= 0,95 | 0,847 | 0,695 |
| Recall en peticiones sensibles a privacidad | = 1,00 | 1,000 | 0,878 |
| Precision de clase de tarea | >= 0,85 | 0,936 | 0,881 |
| Latencia p50 (s) | <= 0,6 | 0,289 | 0,383 |
| Puertas superadas | | 3 de 7 | 2 de 7 |

La model card advierte que la cifra publicada inicialmente para v1.0 (4 de 7) provenia de un evaluador que una revision independiente considero demasiado permisivo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 1,5 B de parametros, la build Q4_K_M ocupa aproximadamente 1 GB en disco y requiere del orden de 1,5-2 GB de memoria al cargar; la Q8_0 ronda los 1,6-2 GB de pesos y algo mas de memoria en ejecucion. No se dispone de cifras oficiales de VRAM en la model card.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para Q4_K_M; tambien funciona en CPU. La evaluacion publicada se realizo en un Apple M4 Pro.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante, Apple Silicon, e incluso en CPU).
- Opciones de despliegue: Ollama (`ollama run thox-ai/thoxmind-meshone`) y llama.cpp (`llama-server -m ... --jinja`). La build v1.1 Q4_K_M es byte-identica a la publicada en Ollama (sha256 `a83f0524...f7f1`).
- Latencia estimada: p50 de 0,289 s en Q4_K_M sobre Apple M4 Pro; no se ha publicado throughput (tokens/s) en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxMind-MeshOne-GGUF | 1,5 B | no disponible | Enrutamiento JSON a catalogo cerrado | Apache 2.0 | Hugging Face, Ollama |
| Qwen2.5-1.5B-Instruct (modelo base) | 1,5 B | no disponible en la informacion proporcionada | Conversacion general, function calling generico | Apache 2.0 | Hugging Face |
| Modelos de function calling de 1-3 B (categoria) | 1-3 B | variable | Function calling generico | variable | Hugging Face |

La comparacion con alternativas de la misma categoria no puede completarse con datos verificables a partir de la informacion proporcionada; los datos de rendimiento de Qwen2.5-1.5B-Instruct en tareas de enrutamiento no estan disponibles en esta ficha.

## Limitaciones y advertencias

- Estado de investigacion: el autor declara explicitamente que es un checkpoint de investigacion y que la build v1.1 solo supera 3 de las 7 puertas de su contrato; no esta autorizado para elegir acciones por si solo.
- Exact match de accion por debajo del umbral: 0,796 frente a la regla de >= 0,90, por lo que una de cada cinco acciones puede no coincidir con la esperada.
- JSON valido por debajo del umbral: 0,955 frente a >= 0,99; existe un 4,5 % de salidas que no cumplen el contrato y deben ser rechazadas por el validador.
- Abtencion imperfecta: 0,847 ante argumentos faltantes y 0,922 ante peticiones no servibles, lo que implica riesgo de emitir acciones indebidas si no hay validacion posterior.
- Dependencia de un cerebro externo: el modelo requiere el validador de MeshOne para retener acciones que necesitan confirmacion y aplicar el suelo de privacidad; usarlo de forma autonoma no es seguro.
- Idioma: solo declara ingles; el rendimiento en castellano no esta evaluado.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Alucinacion: no hay datos especificos; el riesgo se manifiesta como acciones o argumentos inventados fuera del catalogo o del contrato JSON.
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de la licencia upstream de Qwen2.5-1.5B-Instruct.
- Contexto maximo no documentado: no se especifica la longitud de contexto soportada, lo que limita el diseno de prompts largos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Thox-ai/ThoxMind-MeshOne-GGUF
- Modelo base: https://huggingface.co/Thox-ai/ThoxMind-MeshOne
- Modelo upstream (Qwen2.5-1.5B-Instruct): https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de entrenamiento (MeshOne): ttracx/meshone, ruta `training/aws`
- Ejecucion en Ollama: `ollama run thox-ai/thoxmind-meshone`
