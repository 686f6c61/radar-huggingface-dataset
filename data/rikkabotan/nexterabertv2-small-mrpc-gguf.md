# RikkaBotan/NexteraBERTv2-small-mrpc-gguf

## Resumen

NexteraBERTv2-small-mrpc-gguf es la version cuantizada en formato GGUF del modelo RikkaBotan/NexteraBERTv2-small-mrpc, un encoder de la familia NexteraBERTv2 afinado para clasificacion de secuencias (text-classification) sobre la tarea MRPC (parafraseo de frases en ingles). Lo desarrolla RikkaBotan, un investigador independiente japones, y se publica bajo licencia MIT. El modelo cuenta con 62.002.200 parametros y esta orientado a un unico idioma, el ingles.

Su relevancia practica reside en que ofrece los pesos en seis niveles de cuantizacion (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) con una perdida de fidelidad medida frente al modelo fp32, de modo que puede ejecutarse en entornos con muy poca memoria: el fichero Q4_K_M ocupa 44,2 MiB. Es importante senalar que, aunque usa el contenedor GGUF y los formatos de cuantizacion de ggml, la arquitectura no es reconocida por llama.cpp, por lo que los ficheros no cargan en `llama-server` ni `llama-embedding`, sino mediante el script `python/nexterabert_v2_gguf.py` del proyecto NexteraBERTv2.cpp, que descompone los pesos y los carga en el modelo PyTorch original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (familia NexteraBERTv2) para clasificacion de secuencias |
| Parametros totales | 62.002.200 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (contenedor ggml), cargable solo via NexteraBERTv2.cpp / PyTorch |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia NexteraBERTv2, derivado del checkpoint RikkaBotan/NexteraBERTv2-small-mrpc, que a su vez es un ajuste fino de clasificacion de secuencias. La model card no detalla la configuracion interna (numero de capas, dimension de hidden, cabezas de atencion) ni el proceso de entrenamiento original: no se indica el numero de tokens de preentrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica adicional mas alla de la propia cuantizacion.

La parte especifica de este repositorio es el proceso de cuantizacion, realizado con NexteraBERTv2.cpp. Cada fichero GGUF es autocontenido: incluye pesos, hiperparametros, tokenizer y la cabeza de clasificacion. Solo se cuantizan las matrices bidimensionales de las capas lineales y la matriz de embeddings; las normas, kernels de convolucion, sesgos y demas tensores pequenos permanecen en float32. Las cuantizaciones de tipo K requieren filas con un numero de pesos multiplo de 256; el resto de filas usa el tipo uniforme mas cercano, siguiendo la regla de llama.cpp.

La fidelidad frente al modelo fp32 se evaluo sobre 408 ejemplos de validacion. El F1 del modelo PyTorch fp32 es 92,79; las variantes F32, F16 y Q8_0 mantienen 92,79 con acuerdo del 100,00 % y coseno de 0,9996 o superior; Q6_K obtiene 92,77 (acuerdo 99,51 %, coseno 0,9958); Q5_K_M obtiene 92,96 (acuerdo 99,75 %, coseno 0,9953); y Q4_K_M obtiene 92,44 (acuerdo 99,02 %, coseno 0,9831).

## Capacidades

- Clasificacion de secuencias en ingles: el pipeline declarado es `text-classification`, con la cabeza afinada para la tarea MRPC (determinar si dos frases son parafrasis).
- Procesamiento de pares de frases o de una sola frase, segun el ejemplo de uso de la model card (`tokenizer("first sentence", "second sentence (or omit)")`).
- Inferencia en PyTorch tras descomprimir los pesos GGUF mediante `load_model` del proyecto NexteraBERTv2.cpp.
- Ejecucion con muy bajo consumo de memoria gracias a los formatos cuantizados (desde 44,2 MiB en Q4_K_M).
- No se documentan capacidades de generacion de texto, razonamiento generativo, codigo, matematicas, vision, tool calling, agentes ni modo de razonamiento; es un encoder de clasificacion, no un modelo generativo.

## Casos de uso

- Deteccion de duplicados y parafrasis en un corpus documental: el modelo evalua pares de frases y devuelve logits de clasificacion, util para deduplicar articulos, tickets o registros en ingles.
- Moderacion de contenido basada en similitud: comparar mensajes de usuario con una lista de patrones conocidos para marcar coincidencias semantica o literalmente proximas.
- Enrutado de tickets de soporte: clasificar pares consulta-respuesta o consulta-categoria para asignar automaticamente un departamento en un pipeline de atencion al cliente en ingles.
- Filtrado de pares de preguntas y respuestas en la construccion de datasets: descartar pares no equivalentes antes de entrenar un modelo mayor, usando la variante Q4_K_M por su bajo coste.
- Clasificacion en entornos con recursos limitados: al ocupar 44,2 MiB en Q4_K_M y 67,1 MiB en Q8_0, puede desplegarse en contenedores pequenos, funciones serverless o dispositivos edge para tareas de clasificacion en ingles.
- Verificacion de consistencia en pipelines de datos: comparar campos de texto entre dos fuentes (por ejemplo, titulo y descripcion) para detectar incoherencias antes de ingestar en un almacen de datos.
- Evaluacion comparativa de cuantizaciones: usar los seis ficheros publicados para medir el impacto de la cuantizacion en un caso concreto antes de elegir el formato de produccion.

## Benchmarks y rendimiento

Los unicos datos publicados son las metricas de fidelidad de la cuantizacion frente al modelo fp32, sobre 408 ejemplos de validacion:

| Fichero | Tipo | F1 | Acuerdo con fp32 (%) | Coseno con fp32 |
|---|---|---:|---:|---:|
| PyTorch fp32 | - | 92,79 | - | - |
| F32 | F32 | 92,79 | 100,00 | 1,0000 |
| F16 | F16 | 92,79 | 100,00 | 1,0000 |
| Q8_0 | Q8_0 | 92,79 | 100,00 | 0,9996 |
| Q6_K | Q6_K | 92,77 | 99,51 | 0,9958 |
| Q5_K_M | Q5_K_M | 92,96 | 99,75 | 0,9953 |
| Q4_K_M | Q4_K_M | 92,44 | 99,02 | 0,9831 |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE completo, etc.) en la informacion disponible; el F1 de 92,79 corresponde a la evaluacion de la tarea MRPC sobre el conjunto de validacion indicado.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_M ocupa 44,2 MiB y el F32 240,0 MiB; el modelo se descomprime a PyTorch, por lo que el pico de memoria sera el del modelo fp32 (del orden de unos cientos de MiB para 62 millones de parametros) mas el overhead de PyTorch.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; no requiere A100, H100 ni tarjetas de gama alta.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (por ejemplo, series RTX 20/30/40) e incluso en CPU.
- Opciones de despliegue: no es compatible con vLLM, TGI, Ollama ni llama.cpp (`llama-server`, `llama-embedding` no reconocen la arquitectura). La unica via documentada es `python/nexterabert_v2_gguf.py` del repositorio NexteraBERTv2.cpp, que carga los pesos en PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| NexteraBERTv2-small-mrpc-gguf | 62,0 M | No disponible | Clasificacion de secuencias (MRPC, en) | MIT | GGUF (via NexteraBERTv2.cpp) |
| RikkaBotan/NexteraBERTv2-small-mrpc | 62,0 M (mismo modelo base) | No disponible | Clasificacion de secuencias (MRPC, en) | MIT | Pesos PyTorch del Hub |
| BERT-base (referencia de la familia) | ~110 M | 512 tokens (tipico) | Clasificacion / embeddings | Apache 2.0 (segun variante) | Safetensors / PyTorch |

La comparativa con alternativas externas no esta documentada en la informacion disponible; la unica comparacion directa es con el checkpoint base sin cuantizar, del que este repositorio es una version GGUF con perdida de fidelidad medida (F1 de 92,44 en Q4_K_M frente a 92,79 en fp32).

## Limitaciones y advertencias

- Solo soporta ingles; no hay indicacion de capacidades multilingues.
- Es un modelo de clasificacion de secuencias, no un modelo generativo: no puede usarse para generacion de texto, chat ni razonamiento.
- La arquitectura no es compatible con llama.cpp ni con los servidores habituales que consumen GGUF; requiere el script especifico de NexteraBERTv2.cpp y PyTorch, lo que limita su integracion en stacks estandar.
- La cuantizacion Q4_K_M reduce el F1 de 92,79 a 92,44 y el coseno a 0,9831 frente a fp32; para tareas sensibles conviene usar Q8_0, F16 o F32.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto especificas; al ser un encoder de clasificacion, el riesgo de alucinacion no aplica del mismo modo que en modelos generativos, pero si el de errores de clasificacion en dominios distintos al de entrenamiento.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni documentacion sobre el dataset de entrenamiento original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- La fecha de creacion indicada en el Hub es 2026-12-18; conviene verificar la vigencia y posibles actualizaciones del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-mrpc-gguf
- Modelo base: https://huggingface.co/RikkaBotan/NexteraBERTv2-small-mrpc
- Proyecto NexteraBERTv2.cpp: https://github.com/Rikka-Botan/NexteraBERTv2.cpp
- Perfil del autor en X (Twitter): https://twitter.com/peony__snow
- Logo del autor: https://huggingface.co/RikkaBotan/NexteraBERT-Mezzoforte-220M-en/resolve/main/assets/RikkaBotan_Logo.png
