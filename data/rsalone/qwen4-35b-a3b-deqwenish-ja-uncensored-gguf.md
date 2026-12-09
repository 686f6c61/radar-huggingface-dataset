# rSalone/Qwen4-35B-A3B-Deqwenish-JA-uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Deqwenish-JA-uncensored es un ajuste fino (LoRA fusionado) del modelo Qwen4-35B-A3B de Alibaba, publicado por el usuario rSalone en Hugging Face. Su objetivo concreto es corregir un comportamiento caracteristico del modelo base: la mezcla de caracteres chinos, coreanos, cirilicos y palabras en ingles dentro de respuestas redactadas en japones. Ademas, parte de una variante previa (L4-35) a la que se le elimino una direccion de rechazo en las capas 4 a 35, de ahi la etiqueta "uncensored". El resultado es un modelo especializado en japones, sin filtros de rechazo, distribuido unicamente en formato GGUF.

El modelo hereda la arquitectura del Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) y mecanismos de atencion hibridos (atencion completa, atencion lineal e indexer). El repositorio incluye cuantizaciones desde BF16 hasta Q3_K_M, ademas de un proyector multimodal (`mmproj-BF16.gguf`) que habilita entrada de imagenes. Segun los datos de safetensors, el checkpoint cuenta con 56.376.721.280 parametros totales, aunque el nombre comercial hace referencia a 35B (parametros activos).

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de "de-qwenizacion" (correccion de contaminacion linguistica) mediante reescritura de spans con modelos mayores y entrenamiento LoRA selectivo; por otro, sirve como ejemplo de publicacion de un modelo afinado sin datos de entrenamiento liberados y con licencia Apache-2.0 heredada. Es un caso util para quienes trabajan con japones en produccion y necesitan respuestas limpias en ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (atencion completa, atencion lineal e indexer) |
| Parametros totales | 56.376.721.280 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica 35B-A3B, es decir, 3B activos, pero no se confirma en la model card) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea `-c 262144` (262.144 tokens) |
| Tipos de cuantizacion | BF16, Q8_K_XL, Q8_0, NVFP4-Q8ATTN, Q4_K_M, Q4_K_XL, Q3_K_XL, Q3_K_M |
| Idiomas soportados | japones (ja); el modelo base soporta mas idiomas, pero el ajuste esta orientado a japones |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivos divididos en BF16, Q8_K_XL y Q8_0; unicos en el resto) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos. La model card menciona explicitamente tres componentes de atencion: atencion completa, atencion lineal e indexer. Tambien cita "hyper-connections", "shared expert" y "PLE" (probablemente positional language embedding o componente similar) como tensores que se mantienen en Q8_0 en las cuantizaciones Q4_K_M y Q3_K_M para evitar degradacion. Los expertos enrutados no se entrenaron durante el ajuste LoRA: los objetivos fueron atencion, atencion lineal y el experto compartido (310 tensores), con r=16, alpha=32, learning rate 2e-4 con warmup del 5%, weight decay 0.01, 16 ejemplos por actualizacion y longitud maxima de 32 (el texto de la model card se corta en ese punto, por lo que el valor completo no esta disponible).

El proceso de construccion del dataset es el elemento mas interesante. Se partio de tres subconjuntos del dataset abierto japones `llm-jp/llm-jp-4.1-thinking-sft-data` (magpie, multiturn_calm3 y random_to_fixed_multiturn_calm3, todos Apache-2.0), descartando conversaciones con respuestas en chino o con rechazos, y muestreando 2.831 conversaciones de 439.852 pares conversacion-nivel de razonamiento. Esas prompts se enviaron al Qwen4-35B-A3B oficial para recoger sus respuestas con thinking activado (2.827 conversaciones, 6.678 respuestas). Despues, modelos mayores reescribieron unicamente los spans con texto extranjero, descartando reescrituras que alteraran contenido o estructura (codigo, encabezados, tablas). Pasaron 4.763 respuestas (2.665 reescritas, 2.098 sin cambios), y el conjunto final quedo en 1.944 conversaciones con 5.350 turnos de asistente. No hubo destilacion de otro modelo: las respuestas originales son del propio Qwen4. Las conversaciones adultas (130 de 1.944) se reescribieron solo con un modelo local, sin enviar nada a APIs externas. Los datos de entrenamiento no se publican.

## Capacidades

- Generacion de texto y razonamiento en japones con modo thinking activable (la model card menciona pensamiento y respuestas separadas, con etiquetas think).
- Respuestas en japones con menor contaminacion de chino, coreano, cirilico e ingles que el modelo base.
- Entrada de imagenes mediante el proyector `mmproj-BF16.gguf` (verificado con llama-server en Q4_K_M y Q3_K_M).
- Conversacion multi-turno (el dataset de entrenamiento incluye conversaciones multiturno).
- Sin direccion de rechazo en las capas 4 a 35 (variante "uncensored"), lo que elimina negativas a responder.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional.
- Capacidades del modelo base (codigo, matematicas, tool calling) presumiblemente conservadas, aunque no se documentan explicitamente en la model card.

## Casos de uso

- Atencion al cliente en japones: el ajuste reduce la aparicion de caracteres chinos y palabras en ingles dentro de respuestas japonesas, lo que mejora la naturalidad en conversaciones multi-turno con contexto largo (el ejemplo de despliegue usa 262.144 tokens de ventana).
- Generacion de contenido editorial en japones: util para redactar articulos o documentacion donde la mezcla de kanji fuera de JIS X 0213 o terminos en ingles intercalados resulta inaceptable.
- Traduccion y localizacion: al conservar las capacidades del modelo base y limpiar la salida japonesa, sirve como motor de traduccion hacia japones en pipelines de localizacion.
- Procesamiento de documentos con imagenes: gracias al proyector multimodal, se puede usar para extraer y resumir texto de capturas o escaneos, respondiendo en japones limpio.
- Asistentes conversacionales sin filtros: la variante uncensored permite desplegar asistentes para dominios sensibles (ficcion adulta, temas medicos o legales) donde los rechazos del modelo base serian un obstaculo.
- Investigacion sobre contaminacion linguistica: el modelo y su metodologia (reescritura de spans, LoRA selectivo sobre atencion y experto compartido) son una referencia para estudiar como corregir sesgos idiomaticos sin reentrenar los expertos enrutados.
- Despliegue en local con llama.cpp: las cuantizaciones Q4_K_XL (36 GB) y Q3_K_M (30 GB) permiten ejecutar el modelo en estaciones de trabajo con GPUs de consumo alto o en servidores con VRAM limitada.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). El unico dato de evaluacion es la tasa de respuestas con texto extranjero mezclado sobre 97 prompts no usados en entrenamiento:

| Modelo | Respuestas con mezcla | Ejecuciones |
|---|---:|---:|
| Base (L4-35) | 73 / 97 | 1 |
| Este modelo | 30 / 97, 25 / 97, 21 / 97 | 3 |

La medicion se hizo con thinking activado (temperatura 1.0, top_p 0.95, top_k 20), contando como "mezcla" cualquier kanji fuera de JIS X 0213, hangul, cirilico o palabra en ingles intercalada entre texto japones, mediante reglas de caracteres. Aproximadamente un cuarto de las respuestas del modelo ajustado sigue conteniendo algo de mezcla. Tambien se publican metricas de calidad de cuantizacion (KL y ratio de perplejidad frente a BF16 sobre 40 fragmentos de texto propio: documentos japoneses, documentos ingleses y codigo Python):

| Archivo | Tamano | KL vs BF16 | Ratio PPL |
|---|---:|---:|---:|
| BF16 | 113 GB | – | – |
| Q8_K_XL | 62 GB | 0.0125 | 1.002 |
| Q8_0 | 60 GB | 0.0165 | 1.000 |
| NVFP4-Q8ATTN | 44 GB | 0.0312 | 1.002 |
| Q4_K_M | 37 GB | 0.0296 | 1.004 |
| Q4_K_XL | 36 GB | 0.0258 | 1.005 |
| Q3_K_XL | 31 GB | 0.0450 | 1.013 |
| Q3_K_M | 30 GB | 0.0576 | 1.011 |

Para NVFP4-Q8ATTN se reporta un Top-1 match del 91,4% frente a BF16. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 113 GB para BF16, 60-62 GB para Q8, 44 GB para NVFP4-Q8ATTN, 36-37 GB para Q4, y 30-31 GB para Q3. Hay que sumar margen para el contexto KV cache, que con ventanas de 262.144 tokens puede ser considerable.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para BF16 y Q8; para Q4 y Q3, una RTX 4090 (24 GB) no basta con una sola unidad, pero dos RTX 4090 o una RTX 6000 Ada (48 GB) si pueden alojar Q4_K_XL.
- Cabe en GPU de consumo: Q3_K_M (30 GB) y Q4_K_XL (36 GB) requieren configuraciones multi-GPU o GPUs de 48 GB; no cabe en una unica GPU de 24 GB.
- Opciones de despliegue: llama.cpp (llama-server, version master de 2026-12-08, commit de96f03, verificada por el autor), y por extension cualquier runtime compatible con GGUF. No se mencionan vLLM, TGI u Ollama en la model card.
- Latencia y throughput: no disponibles. El autor solo confirma carga, respuesta a tres preguntas en japones y entrada de imagen en llama-server.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Deqwenish-JA-uncensored | 56,4B totales (3B activos segun nombre) | no disponible (ejemplo con 262.144) | Japones limpio, sin rechazos, GGUF | Apache-2.0 | Hugging Face, solo GGUF |
| Qwen4-35B-A3B (base) | 56,4B totales | no disponible | Modelo generalista de Alibaba | Apache-2.0 | Hugging Face, safetensors y GGUF |
| Qwen4-35B-A3B-uncensored-L4-35 (rSalone) | 56,4B totales | no disponible | Base sin direccion de rechazo | Apache-2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B-Deqwenish-JA-uncensored-Basalt (rSalone) | 56,4B totales | no disponible | Mismo ajuste en pack NVFP4 calibrado (34,4 GB) | Apache-2.0 | Hugging Face |

La comparativa se limita a variantes del mismo linaje porque la model card no cita alternativas externas. Frente al base, este modelo reduce la mezcla linguistica (de 73/97 a 21-30/97) y elimina rechazos, a costa de perder generalidad multilingue y de no publicar los datos de entrenamiento.

## Limitaciones y advertencias

- Aproximadamente un cuarto de las respuestas sigue conteniendo mezcla de texto extranjero; la correccion es parcial, no total.
- El ajuste esta orientado exclusivamente al japones; el rendimiento en otros idiomas no se documenta y probablemente se degrade respecto al base.
- La variante "uncensored" elimina una direccion de rechazo, lo que aumenta el riesgo de generar contenido danino, ilegal o sexualmente explicito sin filtros. Requiere moderacion externa en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de veracidad ni de razonamiento en la informacion disponible.
- Los datos de entrenamiento no se liberan, lo que impide auditar la composicion del dataset y reproducir el ajuste.
- La model card esta truncada en la seccion de hiperparametros (longitud maxima de 32), por lo que no se conoce la configuracion completa de entrenamiento.
- El modelo se distribuye solo en GGUF; no hay safetensors del ajuste publicados en este repositorio, lo que limita su uso con frameworks que requieren pesos completos.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias y la responsabilidad sobre el contenido generado recae en el desplegador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/rSalone/Qwen4-35B-A3B-Deqwenish-JA-uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante previa sin rechazos: https://huggingface.co/rSalone/Qwen4-35B-A3B-uncensored-L4-35-GGUF
- Pack NVFP4 calibrado (Basalt v0.7.1): https://huggingface.co/rSalone/Qwen4-35B-A3B-Deqwenish-JA-uncensored-Basalt
- Dataset de entrenamiento: https://huggingface.co/datasets/llm-jp/llm-jp-4.1-thinking-sft-data
- Cuantizaciones de referencia de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
