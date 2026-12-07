# pbomaster/Qwen4-35B-A3B-KO-Gate-Q8_0

## Resumen

Qwen4-35B-A3B-KO-Gate-Q8_0 es un ajuste fino del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario pbomaster. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, y este ajuste anade una correccion en la capa de salida denominada KO-Gate, cuyo objetivo es reducir la mezcla involuntaria de palabras y caracteres de otros idiomas (principalmente ingles) durante la generacion de texto en coreano.

La modificacion no altera los pesos del cuerpo del modelo: se aplica sobre la capa de salida un vector de 2.048 dimensiones que representa la diferencia de senal interna entre contextos de prosa coreana y contextos de traduccion o codigo, de modo que cuando el contexto se parece a una narracion en coreano se penalizan ciertos tokens no hangul. El modelo se distribuye en formato `.basalt`, el formato propietario del motor Basalt, con tres variantes de cuantizacion (Q8_0, NVFP4-Q8 y NVFP4-Q8-PLE_IQ4_NL), y esta pensado para ejecutarse en GPU de consumo como la RTX 5090.

La relevancia actual del modelo es doble: por un lado, aborda un problema practico y poco tratado en modelos multilingues (la contaminacion linguistica en la generacion larga en coreano); por otro, demuestra una tecnica de correccion ligera en la capa de salida que no requiere reentrenamiento completo. La licencia es Apache 2.0 y el modelo esta declarado unicamente para el idioma coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), derivada de Qwen4-35B-A3B; incluye proyector de vision y modelo borrador MTP |
| Parametros totales | 35.000 millones (aproximado, segun el nombre del modelo base) |
| Parametros activos | 3.000 millones (aproximado, segun el nombre del modelo base) |
| Longitud de contexto | 4.096 tokens en la configuracion de evaluacion; no se especifica el maximo arquitectonico del modelo base |
| Tipos de cuantizacion | Q8_0 (expertos enrutados, matrices densas, tablas PLE y capa de salida); NVFP4 (expertos enrutados); IQ4_NL (tablas PLE en la variante compacta); Q2_0 en las matrices de expertos del borrador MTP |
| Idiomas soportados | Coreano (declarado); el modelo base Qwen4-35B-A3B es multilingue, pero este ajuste solo esta evaluado y declarado para `ko` |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (motor Basalt); existe una version separada en Safetensors en el repositorio pbomaster/Qwen4-35B-A3B-KO-Gate |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del Qwen4-35B-A3B: un transformer con 35.000 millones de parametros totales de los que se activan aproximadamente 3.000 millones por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. Incluye ademas un proyector de vision (capacidad multimodal en el modelo base) y un modelo borrador MTP (multi-token prediction) para decodificacion especulativa, ambos empaquetados en los archivos `.basalt`. En la evaluacion publicada se desactivaron tanto el MTP como la vision.

El ajuste KO-Gate no es un reentrenamiento: se comparo la senal interna del modelo al continuar prosa coreana frente a la senal al producir traducciones o codigo, y esa diferencia se comprimio en un vector de 2.048 dimensiones que modula la capa de salida. Cuando el contexto se aproxima a la prosa coreana, se reducen las puntuaciones de determinados tokens no hangul; cuando el usuario pide una traduccion o codigo, la correccion se atenua. El checkpoint base corresponde a la revision `849378c8db0d4537b7c6731738147378729d8920` de Qwen/Qwen4-35B-A3B. No se documentan en la informacion disponible el volumen de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en coreano con reduccion de mezcla involuntaria de otros idiomas (de 1.374 segmentos de mezcla a 33 en la evaluacion de prosa larga).
- Comprension lectora y respuesta extractiva en coreano (evaluado en KorQuAD 1.0).
- Razonamiento y conocimiento en coreano mediante preguntas de opcion multiple (evaluado en KMMLU y Belebele).
- Generacion de prosa larga (1.000-1.500 caracteres, 5-8 parrafos) manteniendo coherencia de formato.
- Capacidad multimodal de vision heredada del modelo base (proyector incluido en los archivos), aunque no evaluada en este ajuste.
- Decodificacion especulativa mediante modelo borrador MTP incluido en los archivos.
- Soporte de plantilla de chat (aplicada en todas las evaluaciones publicadas).
- Capacidad multilingue del modelo base teoricamente presente, pero el ajuste esta disenado y declarado para coreano.

## Casos de uso

- Generacion de contenido editorial en coreano: el modelo puede redactar articulos, resenas o guiones de 1.000-1.500 caracteres en varios parrafos sin que aparezcan palabras en ingles insertadas en mitad de una frase coreana, que es precisamente el fallo que corrige KO-Gate.
- Atencion al cliente en coreano: conversaciones multi-turno con contexto de hasta 4.096 tokens, donde la coherencia linguistica es critica para la percepcion de calidad; la reduccion de mezcla de idiomas evita respuestas que parezcan generadas por un sistema extranjero.
- Traduccion y localizacion: aunque la correccion se atenua cuando el usuario pide una traduccion, el modelo conserva la capacidad de producir texto en otros idiomas bajo instruccion explicita, lo que permite usarlo en pipelines de localizacion con control de idioma por prompt.
- Respuesta extractiva sobre documentos coreanos: preguntas sobre contratos, manuales o normativa en coreano, devolviendo el fragmento literal del texto (evaluado en KorQuAD con F1 de 68,04).
- Evaluacion academica y test de conocimiento: resolucion de preguntas tipo examen en 45 materias (KMMLU) con respuestas de opcion multiple restringidas a un digito, util para sistemas de autoevaluacion o tutoria.
- Despliegue en estacion de trabajo con GPU de consumo: con la variante NVFP4-Q8-PLE_IQ4_NL (35,46 GB) o NVFP4-Q8 (45,70 GB) puede ejecutarse en una RTX 5090 de 32 GB usando unos 19,2 GiB de VRAM a 4.096 tokens de contexto, lo que permite prototipado local sin infraestructura de centro de datos.
- Investigacion sobre control linguistico en LLM: el vector KO-Gate de 2.048 dimensiones y la metodologia de evaluacion publicada (60 respuestas, dos semillas, juez unico) sirven como referencia reproducible para estudiar la contaminacion linguistica en modelos multilingues.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), medidos con el archivo Q8_0 en una RTX 5090 de 32 GB, plantilla de chat, modo de razonamiento desactivado y decodificacion greedy:

| Benchmark | Metrica | Qwen4-35B-A3B original Q8_0 | KO-Gate Q8_0 |
|---|---|---:|---:|
| Belebele (coreano, 900 preguntas) | Exactitud | 802/900 (89,11%) | 802/900 (89,11%) |
| KMMLU (45 materias, 20 preguntas por materia) | Exactitud | 478/900 (53,11%) | 478/900 (53,11%) |
| KorQuAD 1.0 (subconjunto de 500 preguntas) | Exact Match | 199/500 (39,80%) | 210/500 (42,00%) |
| KorQuAD 1.0 (mismas 500 preguntas) | F1 por caracter | 66,80 | 68,04 |

Evaluacion de mezcla linguistica en prosa larga (KoMT-Bench, 30 preguntas de primer turno, 60 respuestas por modelo, temperatura 0,7, top-p 0,8, top-k 20, maximo 2.048 tokens):

| Metrica | Original Q8_0 | KO-Gate Q8_0 |
|---|---:|---:|
| Respuestas con al menos una mezcla no intencionada | 57/60 (95,0%) | 25/60 (41,7%) |
| Segmentos de mezcla no intencionada | 1.374 | 33 |
| Mediana de segmentos de mezcla por respuesta | 4 | 0 |
| Segmentos de mezcla por 10.000 caracteres | 102,15 | 3,00 |
| Respuestas con caracteres no hangul (incluidos nombres propios y formulas) | 58/60 (96,7%) | 40/60 (66,7%) |
| Mediana de longitud de respuesta (caracteres) | 1.753,5 | 1.598 |
| Respuestas con 5 o mas parrafos | 58/60 | 57/60 |
| Respuestas truncadas por limite de salida | 14/60 | 8/60 |

Las variantes NVFP4 no fueron evaluadas por el autor. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 19,2 GiB a 4.096 tokens de contexto con las variantes NVFP4 (medido en RTX 5090 con cache KV INT8); el archivo Q8_0 completo ocupa 61,80 GB en disco, la variante NVFP4-Q8 45,70 GB y la NVFP4-Q8-PLE_IQ4_NL 35,46 GB.
- GPU recomendadas: RTX 5090 (32 GB) es la unica GPU de consumo validada por el autor; para las variantes NVFP4 se confirma carga y generacion corta en coreano. Para el archivo Q8_0 completo se necesita al menos 62 GB de memoria (A100 80 GB, H100 80 GB o varias GPU).
- Cabe en GPU de consumo: si, la variante NVFP4-Q8-PLE_IQ4_NL (35,46 GB) y la NVFP4-Q8 (45,70 GB) estan pensadas para una RTX 5090; el autor indica que el motor coloca parte de los expertos en RAM del sistema (64 GB en el equipo de prueba).
- Opciones de despliegue: motor Basalt v0.7.0 (unico soportado para el formato `.basalt`); existe una version en Safetensors para otros motores, pero no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; solo se documenta el uso de memoria (19,2 GiB a 4.096 tokens) y la configuracion de decodificacion greedy para las evaluaciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en coreano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-Gate (este) | 35B totales / 3B activos | 4.096 tokens en evaluacion | KorQuAD F1 68,04; Belebele 89,11%; KMMLU 53,11% | Apache 2.0 | Hugging Face, formato `.basalt` |
| Qwen4-35B-A3B original | 35B totales / 3B activos | no disponible | KorQuAD F1 66,80; Belebele 89,11%; KMMLU 53,11% | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Basalt (NVFP4 oficial) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, 34,38 GB |

La comparativa se limita al modelo base y a la variante oficial de Basalt, unicos modelos con datos en la informacion disponible. No se dispone de datos de otros modelos coreanos comparables (por ejemplo, de la familia EXAONE o HyperCLOVA) para esta ficha.

## Limitaciones y advertencias

- La correccion KO-Gate puede penalizar tokens legitimos: nombres propios en ingles, terminos tecnicos, formulas y expresiones de traduccion pueden verse afectados, ya que la distincion de contexto no es perfecta (el autor lo reconoce explicitamente).
- En la evaluacion de prosa, el 66,7% de las respuestas del modelo corregido seguian conteniendo algun caracter no hangul (frente al 96,7% del original); la correccion reduce la mezcla no intencionada, no la elimina.
- Los benchmarks son declarados por el autor, no verificados de forma independiente, y la evaluacion de prosa uso un unico juez de IA sin segundo revisor.
- Las variantes NVFP4 no han sido evaluadas: el autor no garantiza que reproduzcan los resultados del Q8_0.
- El rendimiento en contexto largo no fue medido; todas las evaluaciones usan 4.096 tokens y el maximo arquitectonico del modelo base no se documenta.
- El modelo esta declarado solo para coreano; su comportamiento en otros idiomas, aunque herede el multilingusimo del base, no esta evaluado.
- El formato `.basalt` requiere el motor Basalt v0.7.0; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la integracion en infraestructura estandar.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo LLM generativo, puede producir respuestas factualmente incorrectas con alta fluidez.
- Sesgos: no documentados por el autor; el modelo base Qwen puede arrastrar sesgos de sus datos de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero al ser un ajuste sobre un modelo de terceros conviene revisar los terminos del modelo base Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate-Q8_0
- Version en Safetensors: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Basalt: https://github.com/jesdga95/basalt
- Pack NVFP4 oficial de Basalt para Qwen4-35B-A3B: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- Dataset KMMLU: https://huggingface.co/datasets/HAERAE-HUB/KMMLU
- KorQuAD 1.0 (datos y evaluacion): https://korquad.github.io/category/1.0_KOR.html
- KoMT-Bench: https://github.com/LG-AI-EXAONE/KoMT-Bench
