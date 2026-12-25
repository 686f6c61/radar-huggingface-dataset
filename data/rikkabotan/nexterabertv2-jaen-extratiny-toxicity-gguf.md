# RikkaBotan/NexteraBERTv2-JaEn-extratiny-toxicity-gguf

## Resumen

NexteraBERTv2-JaEn-extratiny-toxicity-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-JaEn-extratiny-toxicity, un encoder afinado para clasificacion de secuencias (pipeline text-classification) orientado a la deteccion de toxicidad en japones e ingles. Lo desarrolla RikkaBotan, un investigador independiente japones, y se publica bajo licencia MIT.

El paquete ofrece seis variantes de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que ocupan entre 24,4 MiB y 126,0 MiB, cada una autocontenida: incluye pesos, hiperparametros, tokenizador y cabeza de clasificacion. La particularidad tecnica es que, aunque usa el contenedor GGUF y los formatos de cuantizacion de ggml, la arquitectura no es reconocida por llama.cpp, por lo que requiere el runtime C++ propio NexteraBERTv2.cpp (con binding de Python) y no carga en `llama-server` ni `llama-embedding`.

Es relevante ahora por su eficiencia: la inferencia se ejecuta en CPU sin PyTorch, con un kernel int8 que procesa todos los tipos cuantizados a la misma velocidad, y Q4_K_M resulta entre 2,3 y 5,0 veces mas rapido que el modelo fp32 en PyTorch para una secuencia (2,0 a 3,5 veces para un lote de 8) sobre un Core Ultra 7 265K con 18 hilos, manteniendo una concordancia del 100 % con fp32 y una similitud coseno de 0,9997.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder (familia NexteraBERTv2 v2, variante "extratiny") con cabeza de clasificacion de secuencias |
| Parametros totales | No disponible (el nombre indica variante "extratiny"; no se publica el numero exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0 (8 bits), Q6_K (6 bits), Q5_K_M (5 bits con proyecciones de salida a 6 bits), Q4_K_M (4 bits con proyecciones de salida a 6 bits) |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml), autocontenido con tokenizador y cabeza de clasificacion |

Tabla de ficheros publicados:

| Fichero | Tipo | Pesos | Tamano |
|---|---|---:|---:|
| NexteraBERTv2-JaEn-extratiny-toxicity-F32.gguf | F32 | sin cuantizar | 126,0 MiB |
| NexteraBERTv2-JaEn-extratiny-toxicity-F16.gguf | F16 | media precision | 66,2 MiB |
| NexteraBERTv2-JaEn-extratiny-toxicity-Q8_0.gguf | Q8_0 | 8 bits | 38,2 MiB |
| NexteraBERTv2-JaEn-extratiny-toxicity-Q6_K.gguf | Q6_K | 6 bits | 31,4 MiB |
| NexteraBERTv2-JaEn-extratiny-toxicity-Q5_K_M.gguf | Q5_K_M | 5 bits, salida a 6 | 27,8 MiB |
| NexteraBERTv2-JaEn-extratiny-toxicity-Q4_K_M.gguf | Q4_K_M | 4 bits, salida a 6 | 24,4 MiB |

## Arquitectura y entrenamiento

El modelo base es un encoder afinado para clasificacion de secuencias (cabeza de clasificacion incluida en los ficheros GGUF). Solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings; las normas, los nucleos de convolucion, los sesgos y el resto de tensores pequenos permanecen en flotantes de 32 bits. Las cuantizaciones de tipo K requieren filas cuyo numero de pesos sea multiplo de 256; las demas filas usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp.

No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset (mas alla de la tarea de toxicidad en ja/en), ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la innovacion arquitectonica especifica de la familia NexteraBERTv2 v2 respecto a otros encoders; si se documenta el criterio de validacion de la cuantizacion: cada fichero se desquantiza y se ejecuta en el mismo modelo PyTorch, de modo que la unica diferencia sea la cuantizacion de pesos, evaluado sobre 500 ejemplos de validacion con posiciones enmascaradas.

## Capacidades

- Clasificacion de texto y secuencias en japones e ingles (pipeline text-classification).
- Deteccion de toxicidad, segun indica el sufijo toxicity del nombre.
- Clasificacion de pares de frases: la API de ejemplo acepta una o dos cadenas (`model.logits("first sentence", "second sentence (or omit)")`).
- Inferencia en CPU sin PyTorch mediante el runtime C++ NexteraBERTv2.cpp (`nexterabertv2-cli` o su binding de Python), con kernel int8 para los tipos cuantizados.
- Carga alternativa en PyTorch desquantizando el GGUF mediante `python/nexterabert_v2_gguf.py` (mas ligero en disco, no mas rapido).
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio: es un encoder de clasificacion.

## Casos de uso

- Moderacion de comentarios en plataformas con usuarios japoneses: clasificar cada comentario con Q4_K_M (24,4 MiB) en CPU y filtrar toxicidad antes de publicar, con latencia de milisegundos y concordancia del 100 % con fp32.
- Filtrado de resenas de producto en comercio electronico bilingue ja/en: procesar lotes de 8 textos en CPU con una reduccion de 2,0 a 3,5 veces frente a PyTorch fp32, suficiente para rellenar puntuaciones de toxicidad en un pipeline nocturno.
- Precribado de datos de entrenamiento en NLP: usar la variante F32 (126,0 MiB) como referencia para depurar listas de corpus en japones e ingles eliminando muestras toxicas antes de entrenar modelos mayores.
- Clasificacion en entornos con hardware muy limitado (edge, contenedores pequenos, servidores sin GPU): los ficheros de 24,4 a 38,2 MiB caben en memoria sin problemas y no requieren instalar PyTorch.
- Deteccion de pares de oraciones en ja/en, por ejemplo para verificar la toxicidad de un par (consulta, respuesta) en sistemas de preguntas y respuestas: la API de logits admite dos cadenas.
- Servicio de clasificacion por lotes en un servicio Python existente: el binding `nexterabertv2_cpp.NexteraBERTv2` se integra con `huggingface_hub.hf_hub_download` en unas pocas lineas, sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). Los unicos datos de rendimiento publicados son de fidelidad de la cuantizacion, sobre 500 ejemplos de validacion (puntuaciones multiplicadas por 100 salvo la similitud coseno):

| Tipo de fichero | Concordancia con fp32 | Similitud coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | - | - |
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 1,0000 |
| Q8_0 | 100,00 | 1,0000 |
| Q6_K | 100,00 | 1,0000 |
| Q5_K_M | 100,00 | 0,9999 |
| Q4_K_M | 100,00 | 0,9997 |

El runtime C++ cuantiza ademas las activaciones a 8 bits para los tipos cuantizados; segun la model card, Q8_0 se mantuvo dentro de 0,4 puntos respecto a fp32 y Q4_K_M dentro de 1,3. En velocidad sobre un Core Ultra 7 265K con 18 hilos (una secuencia), Q4_K_M en el runtime C++ es entre 2,3 y 5,0 veces mas rapido que el modelo PyTorch fp32 (2,0 a 3,5 veces con lote de 8). Todos los tipos cuantizados corren a la misma velocidad porque comparten el kernel int8.

## Requisitos de hardware

- VRAM estimada: no disponible (el modelo se ejecuta en CPU; el tamano de los pesos va de 24,4 MiB a 126,0 MiB, margen comodo para RAM de cualquier equipo).
- GPU recomendadas: no aplica ni se documentan; el runtime C++ ejecuta la inferencia en CPU y el kernel int8 es el camino optimizado.
- ¿Cabe en consumer GPU? No disponible (no hay ruta GPU documentada para estos GGUF en llama.cpp).
- Opciones de despliegue: runtime C++ NexteraBERTv2.cpp (`nexterabertv2-cli`) o su binding de Python; carga desquantizada en PyTorch con `python/nexterabert_v2_gguf.py`; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia de una secuencia medida en Core Ultra 7 265K (18 hilos) sobre los encoders extratiny/small/base; Q4_K_M es 2,3 a 5,0 veces mas rapido que PyTorch fp32 (2,0 a 3,5 veces con lote de 8). No se publican cifras absolutas en milisegundos.

## Comparativa con modelos similares

No disponible. En la informacion proporcionada no se incluyen modelos comparables del mismo tamano o de la misma tarea de toxicidad ja/en, ni datos cruzados con alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-extratiny-toxicity-gguf | No disponible ("extratiny") | No disponible | Concordancia 100 % con fp32, coseno 0,9997 (Q4_K_M) | MIT | GGUF en Hugging Face, runtime C++ propio |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es compatible con llama.cpp: los ficheros no cargan en `llama-server` ni `llama-embedding`, pese a usar GGUF y la cuantizacion de ggml. Requiere el runtime de NexteraBERTv2.cpp o la carga desquantizada en PyTorch.
- Ambito de idioma limitado a japones e ingles; no se declara soporte para castellano ni otros idiomas.
- Es un modelo de clasificacion (encoder), no generativo: no sirve para tareas de generacion, agentes o tool calling.
- Riesgo de alucinacion y sesgos: el paquete de cuantizacion no documenta sesgos especificos; cualquier problema de sesgo o de calidad de clasificacion hereda del modelo base RikkaBotan/NexteraBERTv2-JaEn-extratiny-toxicity, cuya card no se ha facilitado en la informacion disponible.
- Para tareas de toxicidad, la decision debe revisarse con un umbral calibrÃ§ado: el autor lo remite a la card del modelo base, no incluida aqui.
- Los tipos K exigen filas con numero de pesos multiplo de 256; las filas que no cumplen esa regla se cuantizan con el tipo uniforme mas cercano, con el posible efecto en precision que ello implique.
- Licencia MIT: permisiva para uso comercial y modificacion, pero se recomienda verificar los terminos del modelo base antes de desplegar en produccion.
- En produccion, tener en cuenta que el runtime C++ cuantiza activaciones a 8 bits: si la aplicacion exige maxima fidelidad, preferir Q8_0 (desviacion <= 0,4 puntos) o F32/F16.

## Enlaces

- Repositorio GGUF: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-toxicity-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-toxicity
- Runtime C++ NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de latencia del runtime C++ frente a PyTorch: https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil X (Twitter) del autor: https://twitter.com/peony__snow
