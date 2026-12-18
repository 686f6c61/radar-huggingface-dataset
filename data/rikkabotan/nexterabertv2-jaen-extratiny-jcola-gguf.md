# RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcola-gguf

## Resumen

NexteraBERTv2-JaEn-extratiny-jcola-gguf es la version cuantizada en formato GGUF del modelo de clasificacion de secuencias RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcola, desarrollado por el investigador independiente japones RikkaBotan. Se trata de un encoder basado en la arquitectura NexteraBERTv2, ajustado para tareas de clasificacion de texto en japones e ingles, y distribuido en seis variantes de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que van de 126 MiB a 24,4 MiB.

El modelo resuelve el problema de desplegar un clasificador de texto bilingue ja/en en entornos con recursos muy limitados: la variante Q4_K_M ocupa apenas 24,4 MiB y mantiene un 99,20 % de acuerdo con el modelo original en fp32. Es relevante porque demuestra que es posible cuantizar encoders con perdida minima de precision y publicar artefactos autocontenidos (pesos, hiperparametros, tokenizador y cabeza de clasificacion en un solo archivo).

La particularidad tecnica mas destacable es que, aunque los archivos usan el contenedor GGUF y los formatos de cuantizacion de ggml, llama.cpp no reconoce esta arquitectura, por lo que no cargan en `llama-server` ni en `llama-embedding`. La carga se realiza mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descomprime los pesos al modelo PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NexteraBERTv2 (encoder tipo BERT) |
| Parametros totales | no disponible (variante "extratiny"; repo de 0,3 GB con las seis cuantizaciones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (contenedor ggml; pesos 2D de capas lineales y matriz de embeddings cuantizados; normas, kernels de convolucion, sesgos y tensores pequenos en float32) |
| Tarea | text-classification (sequence classification) |
| Libreria | gguf (carga via NexteraBERTv2.cpp, no llama.cpp) |
| Modelo base | RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcola |
| Tamano del repo | 0,3 GB |

Tamano de cada archivo:

| Archivo | Tipo | Pesos | Tamano |
|---|---|---|---:|
| NexteraBERTv2-JaEn-extratiny-jcola-F32.gguf | F32 | sin cuantizar | 126,0 MiB |
| NexteraBERTv2-JaEn-extratiny-jcola-F16.gguf | F16 | media precision | 66,2 MiB |
| NexteraBERTv2-JaEn-extratiny-jcola-Q8_0.gguf | Q8_0 | 8 bits | 38,2 MiB |
| NexteraBERTv2-JaEn-extratiny-jcola-Q6_K.gguf | Q6_K | 6 bits | 31,4 MiB |
| NexteraBERTv2-JaEn-extratiny-jcola-Q5_K_M.gguf | Q5_K_M | 5 bits, proyecciones de salida a 6 bits | 27,8 MiB |
| NexteraBERTv2-JaEn-extratiny-jcola-Q4_K_M.gguf | Q4_K_M | 4 bits, proyecciones de salida a 6 bits | 24,4 MiB |

## Arquitectura y entrenamiento

La arquitectura es NexteraBERTv2, un encoder de tipo transformer bidireccional orientado a clasificacion de secuencias. El modelo base fue ajustado (fine-tuned) para tareas de clasificacion de texto en japones e ingles, segun indican las etiquetas del repo (`encoder`, `text-classification`, `ja`, `en`). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; el modelo es un encoder de clasificacion, por lo que no cabe esperar un ajuste por preferencias al uso.

La innovacion tecnica principal de esta publicacion es el proceso de cuantizacion: solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings, mientras que normas, kernels de convolucion, sesgos y otros tensores pequenos permanecen en float32. Los tipos K exigen filas con un multiplo de 256 pesos; las filas que no cumplen esa condicion usan el tipo uniforme mas cercano, siguiendo la regla de llama.cpp. Cada archivo GGUF es autocontenido: incluye pesos, hiperparametros, tokenizador y cabeza del modelo.

## Capacidades

- Clasificacion de secuencias de texto (pipeline `text-classification`), con soporte para pares de frases (`tokenizer("first sentence", "second sentence")`).
- Procesamiento bilingue japones e ingles.
- Inferencia en modo encoder con posiciones enmascaradas (masked positions).
- Salida de logits por clase, apta para tareas de clasificacion supervisada.
- No es un modelo generativo: no tiene modo de razonamiento, tool calling, capacidades de agente, vision ni audio.
- Distribucion en seis niveles de cuantizacion con degradacion controlada y medible frente al modelo fp32.

## Casos de uso

- Clasificacion de resenas o comentarios en japones e ingles: el modelo recibe una frase y devuelve logits por clase; con 24,4 MiB en Q4_K_M puede ejecutarse en CPU y desplegarse en servicios de moderacion o analisis de sentimiento con coste minimo.
- Deteccion de pares de frases (parafrasis, similitud, implicacion): el tokenizador acepta dos frases como entrada, lo que permite entrenar o usar cabezas de clasificacion de pares en tareas de comparacion semantica.
- Filtrado previo en pipelines de datos: al ser un encoder de 24-38 MiB, puede clasificar grandes volumenes de documentos antes de pasarlos a un LLM generativo, reduciendo coste computacional.
- Clasificacion de tickets o correos en atencion al cliente: la variante Q8_0 (38,2 MiB) mantiene un 100 % de acuerdo con fp32 en la validacion, adecuada para entornos de produccion con requisitos de fidelidad.
- Despliegue en dispositivos de borde o entornos embebidos: la variante Q4_K_M cabe en memoria muy reducida, lo que permite inferencia local en Raspberry Pi o contenedores ligeros.
- Investigacion sobre cuantizacion de encoders: los datos de acuerdo y coseno frente a fp32 permiten estudiar el impacto de cada tipo de cuantizacion en tareas de clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible. El autor publica unicamente metricas de fidelidad de la cuantizacion frente al modelo fp32, evaluadas sobre 500 ejemplos de validacion (posiciones enmascaradas para un encoder):

| Tipo de archivo | Acuerdo con fp32 (%) | Coseno con fp32 |
|---|---:|---:|
| PyTorch fp32 | - | - |
| F32 | 100,00 | 1,0000 |
| F16 | 100,00 | 0,9998 |
| Q8_0 | 100,00 | 0,9992 |
| Q6_K | 100,00 | 0,9992 |
| Q5_K_M | 100,00 | 0,9984 |
| Q4_K_M | 99,20 | 0,9836 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 24,4 MiB (Q4_K_M) y 126,0 MiB (F32) solo para los pesos; el modelo se descomprime a PyTorch, por lo que el consumo real en memoria es el del modelo fp32 en RAM/VRAM mas el archivo cargado.
- GPU recomendadas: no se requiere GPU; el modelo cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y funciona en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU, e incluso en dispositivos sin GPU dedicada.
- Opciones de despliegue: carga mediante `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp (funcion `load_model`), que descomprime los pesos al modelo PyTorch. No es compatible con `llama-server`, `llama-embedding`, vLLM, TGI ni Ollama, ya que llama.cpp no reconoce la arquitectura NexteraBERTv2.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NexteraBERTv2-JaEn-extratiny-jcola-gguf | no disponible ("extratiny") | no disponible | cc-by-sa-4.0 | GGUF (via NexteraBERTv2.cpp) | Encoder ja/en, 6 cuantizaciones, 24,4-126 MiB |
| RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcola | no disponible | no disponible | cc-by-sa-4.0 | PyTorch (safetensors presumible) | Modelo base sin cuantizar |
| BERT multilingue (referencia generica) | ~110M (base) | 512 tokens tipicos | Apache 2.0 (segun variante) | PyTorch, ONNX, GGUF via llama.cpp | No dispone de cuantizacion GGUF propia para esta arquitectura |
| DistilBERT multilingue (referencia generica) | ~66M | 512 tokens tipicos | Apache 2.0 | PyTorch, ONNX | Sin variante GGUF oficial |

Nota: los datos de los modelos de referencia son genericos y no provienen de la informacion proporcionada; se incluyen solo como orientacion de categoria.

## Limitaciones y advertencias

- No es compatible con llama.cpp: pese a usar el contenedor GGUF, los archivos no cargan en `llama-server` ni `llama-embedding`; es necesario el script de NexteraBERTv2.cpp.
- La carga implica descomprimir los pesos a PyTorch, por lo que el ahorro de disco no se traduce directamente en ahorro de memoria en tiempo de ejecucion.
- Solo soporta japones e ingles; no hay datos sobre otros idiomas.
- Al ser un encoder de clasificacion, no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- No se dispone de informacion sobre sesgos, tasas de alucinacion (no aplica a clasificacion, pero si a errores de clasificacion), ni sobre el dataset de entrenamiento.
- La licencia cc-by-sa-4.0 es copyleft: obliga a compartir las obras derivadas bajo la misma licencia y a dar atribucion, lo que puede restringir el uso comercial propietario.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no hay evidencia de uso en produccion ni validacion externa.
- No hay datos de longitud de contexto ni de parametros totales en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcola-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-JaEn-extratiny-jcola
- Repositorio NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Twitter del autor: https://twitter.com/peony__snow
