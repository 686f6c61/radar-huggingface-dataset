# SupratimRK/compact-name-classifier

## Resumen

CompactNameClassifier es un clasificador binario de texto, entrenado desde cero, que determina si una cadena de entrada corresponde a un nombre propio de persona o a una cadena no-nombre (alias de jugador, identificadores alfanumericos, codigos de matricula, etc.). Lo desarrolla SupratimRK y se publica en Hugging Face bajo licencia MIT, con pesos en formato ONNX y un modelo PyTorch de referencia.

Su propuesta de valor no es la capacidad linguistica general, sino la eficiencia extrema en una tarea acotada: 532.482 parametros, vocabulario de 4.000 tokens y un artefacto INT8 de aproximadamente 632 KB que declara una latencia inferior a 0,45 ms por consulta en CPU monohilo. Frente a variantes BERT preentrenadas de ~4,3 M de parametros, el autor reporta una reduccion del 88 % en parametros y del 74-85 % en tamano de artefacto.

Es relevante para pipelines de preprocesado y limpieza de datos donde hay que filtrar nombres reales de identificadores ruidosos a gran volumen y con latencia muy baja, por ejemplo en normalizacion de registros, deteccion de handles o validacion de formularios. No es un modelo generativo ni un LLM: es un encoder transformer de 2 capas y 128 dimensiones ocultas, solo en ingles, con contexto de 20 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder Pre-LN, 2 capas, 128 de hidden, 4 cabezas de atencion, activacion GELU |
| Parametros totales | 532.482 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 20 tokens |
| Tipos de cuantizacion | INT8 (ONNX quantized) y FP32 (ONNX full precision) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model_int8.onnx`, `model.onnx`), PyTorch (`model_weights.pt`), tokenizer JSON y `vocab.txt` |
| Vocabulario | 4.000 tokens WordPiece, 100 % uncased |
| Pooling | Masked Mean Pool + Masked Max Pool concatenados (256 dimensiones) |
| Embeddings | Factorizados: `Embedding(4000, 64) -> Linear(64, 128, bias=False)` |
| Entradas ONNX | `int32` |
| Tamano del artefacto | ~632-647 KB (INT8), ~2,2 MB (FP32) |
| Tarea | Clasificacion binaria de texto (nombre / no-nombre) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer compacto con Pre-LayerNorm (`norm_first=True`), dos capas, 128 dimensiones ocultas y cuatro cabezas de atencion, con activacion GELU. La capa de embeddings esta factorizada: una matriz de 4.000 x 64 proyectada linealmente a 128 dimensiones sin sesgo, lo que reduce a la mitad el peso del embedding sin perder capacidad representacional segun el autor. La representacion final combina masked mean pooling y masked max pooling en un vector de 256 dimensiones; el max pooling actua como detector de anomalias, de modo que un unico token indicativo de ruido (por ejemplo `_`, `CSE3048` o `112`) eleva las activaciones y empuja la clasificacion hacia no-nombre.

El tokenizer es un WordPiece propio, uncased, con normalizacion `NFKC -> Lowercase -> StripAccents` y pre-tokenizacion por espacios, puntuacion y digitos individuales, lo que aisla los caracteres `0`-`9` y evita que identificadores alfanumericos inflen el vocabulario. El entrenamiento se hizo desde cero, sin dependencias preentrenadas, sobre un dataset curado y de-sesgado de 1.606.412 registros (1.458.041 de entrenamiento y 148.371 de validacion), compuesto por aproximadamente 1,18 M de nombres humanos de culturas globales y regionales mas unos 280 k de no-nombres, unigramas, alias de jugador y codigos alfanumericos. La model card no documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa; al ser un clasificador, no aplica generacion autoregresiva.

## Capacidades

- Clasificacion binaria de texto: distingue nombres propios de persona frente a cadenas que no lo son.
- Robustez ante ruido alfanumerico: maneja prefijos numericos, guiones bajos y codigos de matricula segun los ejemplos de la model card (`112_SAYANTIKA BISWAS`, `AYAN CSE3048`).
- Insensibilidad a mayusculas y acentos: la normalizacion se aplica en el tokenizer, por lo que mayusculas, titlecase y diacriticos no afectan a la inferencia.
- Cobertura multirregional de nombres: el dataset incluye nombres de culturas globales y regionales (los ejemplos citan nombres bengalies y occidentales).
- Inferencia de muy baja latencia en CPU: declarada por el autor en menos de 0,45 ms por consulta y 2.228 consultas por segundo en un nucleo de CPU en Node.js.
- Integracion ligera: entradas `int32` en el grafo ONNX para pasar buffers nativos de 32 bits desde Node.js y Python.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Limpieza y normalizacion de bases de datos de contacto: filtrar en lote los campos de nombre que en realidad contienen alias, codigos o relleno, con un coste de CPU minimo incluso a millones de registros.
- Validacion de formularios en el alta de usuarios: rechazar o marcar entradas como `ShadowHunter99` o `AYAN CSE3048` en el campo de nombre antes de persistirlas, con latencia inferior a 1 ms por peticion.
- Deduplicacion y entity resolution: separar tokens que son nombres reales de tokens que son identificadores para mejorar el bloqueo y el emparejamiento de registros.
- Moderacion y saneado de comunidades: detectar handles y gamer tags en contenido generado por usuarios y distinguirlos de nombres reales antes de aplicar politicas.
- Preprocesado para pipelines de NLP y analitica: etiquetar columnas de texto libre como nombre/no-nombre para enmascarar datos personales o dirigir el enrutado de datos.
- Servicio de clasificacion en el borde o en serverless: al ocupar menos de 1 MB en INT8 y correr en CPU monohilo, cabe en funciones ligeras, contenedores minimos o dispositivos con recursos muy limitados.
- Filtrado previo en anonimizacion (PII): como primera pasada barata para decidir que cadenas requieren un detector de entidades mas costoso.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Binary Name Classification | Curated Human Names vs Non-Names (custom) | F1 Score (weighted) | 0,9621 |
| Binary Name Classification | Curated Human Names vs Non-Names (custom) | Accuracy | 0,9445 |

Comparativa de eficiencia declarada por el autor frente a un modelo preentrenado previo:

| Metrica | Modelo preentrenado previo | CompactNameClassifier | Mejora |
|---|---|---|---|
| Tamano INT8 ONNX | 4,30 MB (2,45 MB podado) | ~632 KB | 74-85 % menor |
| Parametros totales | 4.380.000 | 532.482 | 88 % menos |
| Vocabulario | 30.522 tokens | 4.000 tokens | 87 % menor |
| Longitud de secuencia | 16 tokens | 20 tokens | sin truncamiento |
| Latencia CPU monohilo | ~1,20 ms | 0,449 ms | ~2,7x mas rapido |
| Throughput | ~800 q/s | 2.228 q/s | un nucleo de CPU en Node.js |
| Precisión en casos limite | 52,9 % (9/17) | 94,1 % (16/17) | resistente a fugas de handles y codigos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; no aplican a un clasificador de esta naturaleza.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para CPU. El artefacto INT8 ocupa aproximadamente 632-647 KB y el FP32 unos 2,2 MB, por lo que la memoria necesaria es del orden de megabytes.
- GPU recomendadas: no aplica; cualquier GPU moderna puede ejecutarlo, pero no aporta ventaja frente a CPU para esta carga.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU (Raspberry Pi, funciones serverless, contenedores minimos).
- Despliegue: ONNX Runtime (Python y Node.js), con scripts `predict.py` y `model.py` incluidos en el repositorio; el modelo PyTorch `model_weights.pt` permite cargarlo con la clase standalone. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput declarados: 0,449 ms por consulta y 2.228 consultas por segundo en un nucleo de CPU monohilo en Node.js.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Artefacto |
|---|---|---|---|---|---|
| CompactNameClassifier | 532.482 | 20 tokens | Clasificacion binaria nombre/no-nombre | MIT | ONNX INT8 ~632 KB |
| Modelo preentrenado previo citado por el autor | 4.380.000 | 16 tokens | Clasificacion binaria nombre/no-nombre | no disponible | ONNX INT8 ~4,30 MB |
| BERT-base (referencia generica) | 110.000.000 | 512 tokens | Clasificacion de texto generica | Apache 2.0 | safetensors, ONNX |
| DistilBERT (referencia generica) | 66.000.000 | 512 tokens | Clasificacion de texto generica | Apache 2.0 | safetensors, ONNX |

El modelo preentrenado previo es la unica comparacion directa documentada por el autor; BERT-base y DistilBERT se incluyen como referencia de categoria, no como sustitutos directos, ya que no estan especializados en esta tarea ni ofrecen la misma huella de despliegue.

## Limitaciones y advertencias

- Solo ingles: el modelo declara `en` como unico idioma, aunque el dataset incluya nombres de otras culturas; el rendimiento fuera de nombres anglosajones puede degradarse.
- Contexto de 20 tokens: cadenas mas largas se truncan o no se representan por completo; no es adecuado para frases o parrafos.
- Tarea muy acotada: no genera texto, no razona y no responde preguntas; cualquier uso fuera de la clasificacion binaria nombre/no-nombre no esta soportado.
- Riesgo de falsos negativos y positivos en nombres poco frecuentes, transliteraciones, nombres compuestos largos o alias que coincidan con nombres reales.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`); el dataset de evaluacion es propio y no publico, lo que impide reproducir la comparacion.
- Sesgos potenciales derivados del dataset curado: aunque el autor lo describe como de-sesgado, la composicion exacta y los criterios de curacion no se detallan, por lo que puede haber sesgo cultural en la frontera entre nombre y no-nombre.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no se documentan restricciones adicionales.
- En produccion conviene validar el umbral de decision con datos propios, ya que la salida es una probabilidad binaria y el punto de corte optimo depende de la aplicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SupratimRK/compact-name-classifier
- Repositorio GitHub: https://github.com/SupratimRK/.model.base.nc
- ONNX Runtime: https://onnxruntime.ai/
