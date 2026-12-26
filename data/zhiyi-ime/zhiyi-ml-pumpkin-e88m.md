# zhiyi-ime/zhiyi-ml-pumpkin-E88M

## Resumen

Zhiyi ml-pumpkin E88M (identificador `zhiyi-ime/zhiyi-ml-pumpkin-E88M`, tambien citado como "ml-pumpkin-1222" en la model card) es un modelo multimodal de entrada para metodos de entrada (IME) desarrollado por el proyecto Zhiyi IME. No es un modelo generativo de proposito general, sino un clasificador y generador de siguiente unidad entrenado especificamente para tareas de escritura: eleccion de palabra candidata, composicion de texto a partir de silabas tecleadas y prediccion de la siguiente palabra o signo de puntuacion.

La arquitectura parte de `jhu-clsp/mmBERT-small` como modelo base: 16 capas ModernBERT de anchura 384 con un tokenizador de 100.000 tokens, que leen hasta 256 tokens de contexto. Sobre esa base se anade una tabla de memoria de n-gramas con hash compartida (2.000.003 filas x 64, almacenada como cuantizacion por producto PQ16 de 32 MB) y un decodificador de 8 capas (4 con self-attention y 4 ligeras con cross-attention coseno). El modelo distribuye un unico archivo ONNX.

Su relevancia actual radica en la cobertura multilingue y de codigos de entrada: pinyin simplificado con tonos tecleados, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi para chino; kana para japones; hangul para coreano, y vietnamita, todo en un unico modelo de unos 92 millones de parametros efectivos (aproximadamente 124 millones de pesos contabilizados en los metadatos del Hub), lo que permite ejecutarlo en local en CPUs y GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (16 capas ModernBERT, anchura 384) + tabla de memoria de n-gramas con hash (PQ16) + decodificador de 8 capas (4 con self-attention, 4 con cross-attention coseno) |
| Parametros totales | 124.022.665 segun metadatos del Hub; la model card declara unos 92 M de parametros efectivos mas una tabla de 128 M de valores consultados |
| Parametros activos | No aplica (no es MoE); la model card indica ~92 M efectivos en red que ejecuta |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | Tabla de n-gramas en cuantizacion por producto PQ16; pesos exportados a ONNX y safetensors (no se detallan otras cuantizaciones) |
| Idiomas soportados | Chino (simplificado y tradicional), ingles, japones, coreano, vietnamita y cantonés (yue) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (libreria declarada `onnx`) y safetensors |

## Arquitectura y entrenamiento

El modelo sigue la estela de Gemma 3n en su nomenclatura de "parametros efectivos": la parte densa ronda los 92 millones de parametros y se complementa con una tabla de memoria de n-gramas con hash de 2.000.003 filas x 64 valores, almacenada en cuantizacion por producto de 16 grupos (PQ16) y con un tamano de 32 MB. Esta tabla solo se consulta (unas pocas filas por posicion), por lo que aporta memoria de contexto a coste computacional casi nulo. El decodificador de 8 capas combina 4 capas con self-attention y 4 capas ligeras con cross-attention coseno mas un bloque feed-forward, y se exporta junto al encoder en un solo archivo ONNX.

En cuanto al entrenamiento, la model card indica que la version 1222 se construyo realizando una ronda corta adicional sobre la mezcla de datos de la version anterior mas las nuevas filas (tonos en pinyin simplificado y codigos Array 30 y Dayi), y promediando los pesos 0.7 / 0.3 con ml-pumpkin-1214. No se proporcionan datos sobre el numero total de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion declarada se realiza en PyTorch fp32 con la tabla en PQ16.

## Capacidades

- Eleccion de palabra candidata en chino simplificado (pinyin completo con o sin tonos tecleados), ingles, chino tradicional (pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30 y Dayi), japones, coreano y vietnamita.
- Composicion de texto: transforma entrada larga en una frase token a token, un caracter por silaba tecleada (un kana en japones), en chino simplificado, tradicional y japones, generando 8 frases con beam 8 y reordenandolas con el mismo decodificador leido como modelo de lenguaje.
- Prediccion de siguiente palabra en los seis idiomas del modelo, incluyendo completado tras commit, a mitad de texto (leyendo tambien el texto posterior al cursor) y caracteres sueltos cuando se solicitan.
- Prediccion de signos de puntuacion como unidad siguiente (`，`, `。`, `！`, `.`, `,` y el resto de marcas de cada idioma).
- Clasificacion de texto (`pipeline_tag: text-classification`) con una puntuacion por candidato.
- Manejo de tonos tecleados en pinyin simplificado (unidad de silaba + 3833 x tono, tonos 1-4 y 5 neutro), expuesto en `config.json` bajo `ml.tones`.
- Codigos de forma tradicional Array 30 (`array:`) y Dayi (`dayi:`), expuestos bajo `ml.shape_marks`.
- Ejecucion en un unico archivo ONNX, con interfaz de entrada/salida compatible con ml-pumpkin-1214.
- No dispone de capacidades de vision, audio ni de generacion libre de texto fuera de las tareas descritas.

## Casos de uso

- Metodos de entrada de escritorio y moviles: el modelo se integra como motor de clasificacion de candidatos y prediccion de siguiente palabra en teclados chinos, japoneses, coreanos y vietnamitas, aprovechando que cubre pinyin, Zhuyin, Jyutping, Cangjie, Quick, Array 30, Dayi y kana en un solo archivo ONNX.
- Barra de candidatos en tiempo real: con 256 tokens de contexto y 92 M de parametros efectivos, la puntuacion por candidato se ejecuta con latencia baja en CPU, adecuada para responder en cada pulsacion de tecla.
- Composicion de frases en chino simplificado y tradicional: a partir de pinyin largo tecleado sin espacios, el decodificador genera 8 hipotesis con beam 8 y las reordena, util en entornos donde el usuario escribe silaba a silaba sin seleccionar palabra.
- Escritura de cantonés con Jyutping: la model card reporta un 52.0% de composicion reordenada en Jyutping frente al 51.2% de la version anterior, lo que hace viable su uso como motor de entrada para usuarios de cantonés.
- Prediccion de puntuacion en procesadores de texto y editores: al tratar las marcas de puntuacion como una unidad mas, el modelo puede sugerir `，` o `。` tras la palabra confirmada, reduciendo el cambio de teclado o de capa.
- Sistemas de autocompletado en buscadores y campos de formulario multilingues: la prediccion de siguiente palabra en ingles (24.5% en top-1, 44.1% en top-5) permite ofrecer sugerencias en cuadros de busqueda y campos de entrada.
- Despliegue en dispositivos con recursos limitados: al ocupar 2.1 GB el repositorio completo y ejecutarse en ONNX con tabla PQ16 de 32 MB, puede embeberse en aplicaciones de escritorio o moviles sin GPU dedicada.

## Benchmarks y rendimiento

La model card publica resultados internos comparando ml-pumpkin-1222 con ml-pumpkin-1214 (evaluacion en PyTorch fp32 con tabla en PQ16). No se incluyen benchmarks estandar como MMLU, HumanEval o GSM8K, ya que el modelo no esta orientado a esas tareas.

| Prueba (PyTorch, tabla PQ16) | ml-pumpkin-1214 | ml-pumpkin-1222 |
|---|---|---|
| Eleccion de palabra, palabras y pares, pinyin simplificado (4.719): sin tonos / todas las silabas con tono | 91.5 / 92.2% | 91.6 / 92.9% |
| Eleccion de palabra, entrada larga (1.345): sin tonos / todas las silabas con tono | 86.4 / 89.6% | 86.5 / 90.0% |
| Composicion, pinyin largo (3.000), frase completa: sin tonos / todas las silabas / aproximadamente mitad | 62.8 / 66.3 / 62.3% | 62.7 / 67.1 / 63.3% |
| Eleccion de palabra Array 30 (3.000 filas) | 83.2% | 88.0% |
| Eleccion de palabra Dayi (3.000 filas) | 85.0% | 88.6% |
| Cangjie 5 (referencia) | 95.5% | 95.4% |
| Quick 3 (referencia) | 79.4% | 79.3% |
| Eleccion de palabra, neutral v2 / v3 / v4 / v5 | 94.97 / 94.53 / 91.92 / 76.88% | 94.82 / 94.50 / 92.08 / 76.86% |
| Composicion reordenada, web / chat | 58.6 / 46.5% | 57.8 / 46.3% |
| Composicion reordenada, pinyin tradicional / Zhuyin / Jyutping | 56.1 / 79.8 / 51.2% | 56.1 / 79.3 / 52.0% |
| Composicion reordenada, kana japones | 77.8% | 77.6% |
| Siguiente palabra, chino, primero / en el top 5 | 15.6 / 27.8% | 15.7 / 28.0% |
| Siguiente unidad, incluyendo caracteres sueltos | 20.8 / 36.8% | 20.4 / 36.9% |
| Siguiente palabra, ingles | 24.0 / 43.9% | 24.5 / 44.1% |
| Completado en ingles | 27.9 / 38.0% | 26.4 / 39.5% |
| Completado en japones | 53.0 / 75.2% | 52.0 / 75.2% |

La model card senala que, en los conjuntos completos de eleccion de palabra (23 en total), 10 mejoran y 12 empeoran, sin ninguna caida superior a 0.5 puntos. Para Array 30 y Dayi, la referencia de orden de tabla de codigos es 54.9% y 57.6% respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~92 M de parametros efectivos en fp32 cabria en torno a 0.5 GB, y en ONNX cuantizado bastante menos, pero la model card no publica cifras de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo es apto para GPUs de consumo como RTX 4090, aunque no se confirma con datos oficiales.
- Capacidad en GPU de consumo: si, segun el tamano del modelo (~92 M efectivos y tabla PQ16 de 32 MB), cabe sin problemas en tarjetas consumer y en CPU, aunque el dato no esta publicado por el autor.
- Opciones de despliegue: ONNX Runtime (formato principal, libreria declarada `onnx`) y safetensors para carga en PyTorch. No se mencionan soportes especificos para vLLM, llama.cpp, Ollama o TGI, que normalmente no cubren este tipo de modelo clasificador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zhiyi-ml-pumpkin-E88M (1222) | ~92 M efectivos (124 M en Hub) | 256 tokens | Apache 2.0 | Hugging Face (onnx, safetensors) | Pinyin con tonos, Array 30 y Dayi; composicion y siguiente palabra |
| zhiyi-ml-pumpkin-1214 | Similar | 256 tokens | Apache 2.0 | Historial del repositorio | Sin tonos en pinyin simplificado ni Array 30/Dayi |
| zhiyi-ml-flash-E73M | No disponible | No disponible (la card indica la mitad que pumpkin) | No disponible | Hugging Face (zhiyi-ime) | Mismo diseno con la mitad de profundidad y 2 capas ligeras |
| jhu-clsp/mmBERT-small | No disponible | No disponible | No disponible | Hugging Face | Modelo base del que deriva; no es un IME |

No se dispone de datos para comparar con otras familias de modelos de metodo de entrada de terceros.

## Limitaciones y advertencias

- El modelo esta disenado unicamente para tareas de IME (eleccion de palabra, composicion y siguiente palabra); no es un LLM conversacional ni soporta generacion libre.
- Ventana de contexto limitada a 256 tokens, lo que restringe la cantidad de texto circundante que puede considerar en entrada larga.
- Riesgo de alucinacion en el sentido de candidatos incorrectos: la accuracy reportada en composicion reordenada en chat es del 46.3%, y en prediccion de siguiente palabra china el top-1 es del 15.7%, por lo que las sugerencias deben presentarse como candidatas, no como resultado unico.
- El modelo base mmBERT-small introduce los sesgos de sus datos de entrenamiento; la model card no documenta analisis de sesgo.
- No se detallan los datos de entrenamiento ni la composicion del dataset, lo que dificulta auditar posibles sesgos por idioma o dominio.
- La cobertura de idiomas se limita a chino simplificado y tradicional, ingles, japones, coreano, vietnamita y cantonés; otros idiomas no estan soportados.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribucion y el estado de los datos de entrenamiento que el autor no detalla.
- Para produccion, conviene fijar la version del modelo (1214 vs 1222) porque los pesos se promediaron 0.7 / 0.3 y algunas metricas empeoran ligeramente en la version nueva.
- La model card se centra en la version 1222 mientras que el identificador del repositorio es E88M; conviene verificar en produccion a que version corresponden los archivos descargados.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-ml-pumpkin-E88M
- Repositorio Zhiyi IME en GitHub: https://github.com/dd1000001000/zhiyi_ime
- Familia Zhiyi en Hugging Face: https://huggingface.co/zhiyi-ime
- Version Flash 1222: https://huggingface.co/zhiyi-ime/zhiyi-ml-flash-E73M
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
