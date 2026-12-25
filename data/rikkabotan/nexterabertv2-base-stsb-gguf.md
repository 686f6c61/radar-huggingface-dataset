# RikkaBotan/NexteraBERTv2-base-stsb-gguf

## Resumen

NexteraBERTv2-base-stsb-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-base-stsb, un encoder basado en la arquitectura NexteraBERTv2 con 128,7 millones de parametros afinado para la tarea STS-B (Semantic Textual Similarity Benchmark). Lo publica el investigador independiente RikkaBotan y esta pensado para ejecutarse en CPU sin dependencias de PyTorch, mediante el runtime C++ propio NexteraBERTv2.cpp.

El modelo resuelve tareas de clasificacion de texto y regresion de similitud semantica en ingles: recibe una o dos frases y devuelve logits. Su relevancia actual radica en que ofrece una via de despliegue ligera (archivos de 90,6 MiB a 494,6 MiB, con fidelidad numerica practicamente identica al modelo fp32 original y una aceleracion de 2,3x a 5,0x frente a PyTorch fp32 en CPU) para entornos sin GPU y sin stack de aprendizaje profundo.

La licencia es MIT, el idioma soportado es unicamente ingles, y la ventana de contexto y los hiperparametros exactos del encoder no estan documentados en la informacion disponible. Los archivos usan el contenedor GGUF y los formatos de cuantizacion de ggml, pero llama.cpp no reconoce esta arquitectura: no cargan en `llama-server` ni en `llama-embedding`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder NexteraBERTv2 (transformer encoder) con cabeza de clasificacion de secuencias |
| Parametros totales | 128.751.063 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml); cada archivo incluye pesos, hiperparametros, tokenizador y cabeza del modelo |

Detalle de los archivos publicados:

| Archivo | Tipo | Precision | Tamano |
|---|---|---|---:|
| `NexteraBERTv2-base-stsb-F32.gguf` | F32 | Sin cuantizar | 494,6 MiB |
| `NexteraBERTv2-base-stsb-F16.gguf` | F16 | Media precision | 250,0 MiB |
| `NexteraBERTv2-base-stsb-Q8_0.gguf` | Q8_0 | 8 bits | 135,4 MiB |
| `NexteraBERTv2-base-stsb-Q6_K.gguf` | Q6_K | 6 bits | 111,9 MiB |
| `NexteraBERTv2-base-stsb-Q5_K_M.gguf` | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 101,0 MiB |
| `NexteraBERTv2-base-stsb-Q4_K_M.gguf` | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 90,6 MiB |

## Arquitectura y entrenamiento

La arquitectura es un encoder de la familia NexteraBERTv2 con 128.751.063 parametros (modelo "base"), sobre el que se anade una cabeza de clasificacion de secuencias para STS-B. El modelo base declarado es RikkaBotan/NexteraBERTv2-base-stsb, un modelo afinado para clasificacion de secuencias; esta ficha corresponde unicamente a la cuantizacion de esos pesos, por lo que no cambia el entrenamiento ni el comportamiento funcional del original.

La cuantizacion se aplica solo a los pesos bidimensionales de las capas lineales y a la matriz de embeddings. Las normalizaciones, los kernels de convolucion, los sesgos y el resto de tensores pequenos permanecen en coma flotante de 32 bits. Los tipos K requieren filas con un multiplo de 256 pesos; las filas que no cumplen esa condicion usan el tipo uniforme mas cercano (la misma regla que aplica llama.cpp). El runtime C++ ademas cuantiza las activaciones de los tipos cuantizados a 8 bits y ejecuta con un kernel int8: todos los tipos cuantizados corren a la misma velocidad, y el tipo solo afecta al tamano en disco y a la precision numerica. No hay informacion disponible sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones adicionales mas alla de la propia cuantizacion.

## Capacidades

- Clasificacion de texto y regresion de similitud semantica en ingles con una o dos secuencias de entrada (STS-B).
- Salida de logits numericos mediante `model.logits("frase 1", "frase 2")` o con una sola frase si se omite la segunda.
- Ejecucion en CPU sin PyTorch, usando el runtime C++ `nexterabertv2-cli` o su binding de Python (`nexterabertv2_cpp`), con kernel int8 para los tipos cuantizados.
- Carga alternativa en el modelo PyTorch original de forma descuantizada mediante `python/nexterabert_v2_gguf.py` (menor en disco, pero sin aceleracion).
- Cada archivo GGUF es autocontenido: incluye pesos, hiperparametros, tokenizador y cabeza del modelo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, generacion de texto libre, codigo, matematicas, vision ni audio.
- Sin capacidades multilingues: solo ingles.

## Casos de uso

- Similitud semantica de pares de frases en ingles: el modelo reproduce fielmente la puntuacion del modelo fp32 (Spearman 94,60 en la validacion usada por el autor), por lo que sirve para puntuar pares de frases en tareas de ranking o deduplicacion.
- Deduplicacion de articulos, titulos o entradas de catalogo: se ejecuta en CPU con `nexterabertv2-cli` o el binding de Python, sin instalar PyTorch, y con archivos de 90-250 MiB que caben en cualquier servidor.
- Servicio de clasificacion de bajo coste en entornos sin GPU: los tipos cuantizados corren en el kernel int8 del runtime C++, que segun el autor es entre 2,3x y 5,0x mas rapido que PyTorch fp32 en CPU para una secuencia, y entre 2,0x y 3,5x para un lote de 8.
- Filtrado y anotacion por lotes en pipelines de datos: el archivo Q4_K_M (90,6 MiB) permite procesar grandes volumenes de pares de frases con huella de disco y memoria minima.
- Despliegue embebido o en contenedores minimalistas: al ser binarios GGUF autocontenidos y ejecutarse con un runtime C++ sin dependencias de PyTorch, resultan adecuados para imagenes Docker pequenas o entornos con recursos restringidos.
- Evaluacion de calidad de traducciones o respuestas generadas: comparando la pregunta/instruccion original con la respuesta generada mediante la puntuacion de similitud semantica devuelta por los logits.
- Validacion numerica de tecnicas de cuantizacion: los archivos publicados permiten medir la deriva de Spearman y la similitud coseno frente al modelo fp32 en una tarea concreta (Q8_0 se mantiene dentro de 0,4 puntos de fp32 y Q4_K_M dentro de 1,3).

## Benchmarks y rendimiento

El autor no publica benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible, pero si un estudio de fidelidad frente al modelo fp32, con 500 ejemplos de validacion, de los cuales se presentan resultados. Las puntuaciones distintas de la similitud coseno van multiplicadas por 100:

| Modelo o tipo | Spearman | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | 94,60 | - |
| F32 | 94,59 | 1,0000 |
| F16 | 94,60 | 1,0000 |
| Q8_0 | 94,60 | 1,0000 |
| Q6_K | 94,59 | 1,0000 |
| Q5_K_M | 94,60 | 1,0000 |
| Q4_K_M | 94,60 | 0,9999 |

No se han publicado resultados de benchmarks de comparacion con otros modelos en la informacion disponible.

## Requisitos de hardware

- Inferencia exclusiva en CPU: el runtime NexteraBERTv2.cpp no usa GPU, no necesita PyTorch y ejecuta los tipos cuantizados en un kernel int8.
- Huella en disco: 90,6 MiB (Q4_K_M) a 494,6 MiB (F32); en memoria, el archivo cargado mas los buffers de trabajo del runtime, cuya cifra exacta no esta documentada.
- Apto para cualquier equipo de sobremesa o portatil: el propio autor mide las latencias en un Intel Core Ultra 7 265K con 18 hilos.
- Aceleracion frente a PyTorch fp32 en CPU: de 2,3x a 5,0x por secuencia y de 2,0x a 3,5x con lote de 8, segun el autor, midiendo sobre los encoders extratiny, small y base.
- Todos los tipos cuantizados (Q8_0 a Q4_K_M) tienen la misma velocidad porque comparten kernel int8; solo cambian tamano y precision.
- Opciones de despliegue: `nexterabertv2-cli` (C++), binding Python `nexterabertv2_cpp`, o el script `python/nexterabert_v2_gguf.py` para cargar el archivo descuantizado en el modelo PyTorch.
- No son compatibles con `llama-server`, `llama-embedding`, vLLM ni TGI: llama.cpp no reconoce la arquitectura NexteraBERTv2.
- Latencia y throughput concretos no disponibles; la grafica publicada en el repositorio del runtime muestra solo latencias por secuencia en el caso medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NexteraBERTv2-base-stsb-gguf | 128.751.063 | No disponible | Clasificacion de secuencias (STS-B, ingles) | MIT | GGUF, runtime C++ propio; no compatible con llama.cpp |

No se dispone de datos en la informacion proporcionada para comparar con otros modelos de la misma categoria (mismo tamano o misma tarea), ya que el autor solo referencia como modelo base la version sin cuantizar del propio modelo, RikkaBotan/NexteraBERTv2-base-stsb, de la que este fichero es una cuantizacion.

## Limitaciones y advertencias

- Sesgo y dominio: la model card no documenta analisis de sesgos; el idioma soportado es solo ingles.
- Riesgo de alucinacion no aplica en el sentido generativo (es un encoder de clasificacion), pero los logits pueden degradarse en pares de frases fuera de la distribucion del benchmark STS-B.
- Incompatibilidad de herramienta: los archivos usan el contenedor GGUF y formatos ggml, pero llama.cpp no reconoce esta arquitectura; no funcionan en `llama-server` ni `llama-embedding`, y tampoco en backends que dependan de llama.cpp.
- Dependencia del runtime propietario (aunque abierto): no hay soporte para vLLM, TGI ni Ollama segun la informacion disponible.
- El runtime C++ cuantiza las activaciones a 8 bits en los tipos cuantizados, lo que introduce una deriva adicional de hasta 0,4 puntos (Q8_0) y 1,3 puntos (Q4_K_M) segun las mediciones del autor.
- No se documentan hiperparametros del modelo, ventana de contexto ni datos de entrenamiento, lo que dificulta evaluar su comportamiento fuera de STS-B.
- La licencia MIT del modelo base se mantiene en la cuantizacion (cuantizar no cambia los terminos), por lo que el uso comercial esta permitido segun la model card.
- El repositorio pesa 1,2 GB porque incluye las seis variantes; conviene descargar solo el archivo necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-base-stsb-gguf
- Modelo base (sin cuantizar): https://huggingface.co/RikkaBotan/NexteraBERTv2-base-stsb
- Repositorio del runtime C++ NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Grafica de velocidad (latencia CPU frente a PyTorch): https://github.com/Rikka-Botan/NexteraBERTv2.cpp/raw/main/assets/speed.png
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
