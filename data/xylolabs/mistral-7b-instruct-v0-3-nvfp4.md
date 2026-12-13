# Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4

## Resumen

Mistral-7B-Instruct-v0.3-NVFP4 es una cuantizacion de pesos en formato NVFP4 del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, publicada por Xylolabs. El modelo base es un transformer decoder-only de 7.248.023.552 parametros (aproximadamente 7,25 mil millones), entrenado originalmente por Mistral AI para generacion de texto conversacional e instrucciones. Esta version mantiene intactos en BF16 los modulos `embed_tokens`, `lm_head` y las layer norms, mientras que el resto de pesos se almacenan en NVFP4 con esquema W4A16 (pesos de 4 bits, activaciones de 16 bits) generado con NVIDIA ModelOpt.

El interes de esta ficha reside en que es una cuantizacion agresiva (4 bits) que reduce el repo a 4,463 GB en un unico shard, frente a los aproximadamente 14,5 GB que ocuparia el modelo en BF16. Segun la model card, la divergencia KL frente a BF16 en WikiText-2 es de 0,014268 con un 94,74% de acuerdo top-1, y en texto held-out de 0,012507 con un 94,46% de acuerdo top-1, lo que sugiere una degradacion muy contenida para una cuantizacion de 4 bits.

Es relevante ahora porque permite desplegar un modelo de 7B con contexto de 32.768 tokens en GPUs con poca VRAM o en entornos donde el ancho de banda de memoria es el cuello de botella, manteniendo la licencia Apache 2.0 del modelo original. La contrapartida es que NVFP4 requiere hardware con soporte nativo (generacion Blackwell de NVIDIA) para aprovechar el formato; en otras GPUs el rendimiento puede degradarse o requerir kernels especificos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral-7B-Instruct-v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base v0.3) |
| Tipos de cuantizacion | NVFP4 (W4A16, generado con ModelOpt); `embed_tokens`, `lm_head` y layer norms en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base soporta principalmente ingles, frances, aleman, espanol e italiano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 shard, 4,463 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-Instruct-v0.3: un transformer decoder-only denso con atencion de multiples cabezas, RoPE para codificacion posicional, SwiGLU en las capas feed-forward y normalizacion RMSNorm. El modelo base fue entrenado por Mistral AI y posteriormente ajustado por instrucciones; la version v0.3 amplia el vocabulario respecto a v0.2 (hasta aproximadamente 32.768 tokens) y extiende el contexto a 32.768 tokens. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento ni de la composicion del dataset del modelo original.

Esta publicacion concreta no reentrena el modelo: aplica cuantizacion post-entrenamiento en formato NVFP4 mediante NVIDIA ModelOpt con esquema W4A16, manteniendo en BF16 los modulos sensibles a la precision (`embed_tokens`, `lm_head` y layer norms). Segun la model card, el checkpoint se midio en una NVIDIA H200 con PyTorch y `transformers 5.27.0`, comparando frente a BF16 en WikiText-2, conversacion y texto held-out. No se documentan en la informacion disponible innovaciones como decodificacion especulativa o atencion lineal; las innovaciones se limitan al propio esquema de cuantizacion NVFP4.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del ajuste por instrucciones de Mistral-7B-Instruct-v0.3.
- Razonamiento basico y respuesta a instrucciones en formato chat.
- Generacion de codigo y tareas de transformacion de texto, dentro de las capacidades del modelo base de 7B.
- Soporte de tool calling / function calling: el modelo base v0.3 incorpora soporte de llamadas a herramientas, aunque la cuantizacion puede introducir pequenas variaciones en el formato de salida.
- Capacidades multilingues limitadas a las del modelo base (principalmente ingles, frances, aleman, espanol e italiano); no se detallan idiomas en la informacion proporcionada para esta version cuantizada.
- No se documentan capacidades de vision, audio ni modo thinking en la informacion disponible.
- Compatible con `text-generation-inference` y con `endpoints_compatible` segun los tags del repositorio.

## Casos de uso

- Despliegue de un asistente conversacional en GPUs de gama media: con 4,463 GB de pesos, el modelo cabe en GPUs consumer con 8-12 GB de VRAM (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070), permitiendo servir un chatbot de 7B con contexto de hasta 32.768 tokens sin recurrir a cuantizaciones de menor calidad.
- Atencion al cliente automatizada: la ventana de 32.768 tokens permite mantener historiales largos de conversacion y documentacion de soporte en el contexto, con un coste de memoria reducido frente a BF16.
- Generacion de codigo en pipelines de CI/CD: puede integrarse como paso de generacion de parches o resumenes de cambios, siempre que se valide la salida; el soporte de tool calling del modelo base facilita invocarlo desde orquestadores.
- Procesamiento por lotes de documentos largos en servidores con H100 o H200: el formato NVFP4 esta pensado para estas GPUs, donde se obtiene el mayor ahorro de memoria y ancho de banda; util para resumen, extraccion y clasificacion a escala.
- Prototipado e investigacion en entornos con VRAM limitada: permite experimentar con un modelo de 7B ajustado por instrucciones en una sola GPU consumer, reduciendo el coste de iteracion frente a versiones BF16.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye metricas de divergencia KL y acuerdo top-1 frente a BF16, lo que lo convierte en un punto de referencia util para comparar esquemas de cuantizacion de 4 bits en tareas de generacion.
- Despliegue en edge o en estaciones de trabajo con una sola GPU: el shard unico de 4,463 GB simplifica la distribucion y el arranque del modelo en entornos con almacenamiento limitado.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad frente a BF16 medidas en NVIDIA H200 con PyTorch y `transformers 5.27.0` (W4A16):

| Metrica | WikiText-2 | Chat | Held-out |
|---|---:|---:|---:|
| Divergencia KL | 0,014268 | 0,017040 | 0,012507 |
| Acuerdo top-1 | 94,74% | 94,67% | 94,46% |
| Tamano del checkpoint | 4,463 GB | 4,463 GB | 4,463 GB |
| Answer check | 25/33 (BF16 24/33, 0 regresiones) | — | — |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta version cuantizada. Las metricas anteriores miden la fidelidad respecto al modelo BF16, no el rendimiento absoluto en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 4,463 GB; con cache KV para contexto de 32.768 tokens y overhead de runtime, se recomienda al menos 8 GB de VRAM para uso conversacional y 12-16 GB para contextos largos.
- GPU recomendadas: NVIDIA H100 y H200 para aprovechar el formato NVFP4 con kernels nativos; GPUs Blackwell (B200 y sucesoras) como plataforma objetivo del formato.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 3080), aunque el rendimiento de NVFP4 fuera de hardware Blackwell puede no ser optimo y requerir fallback o de-cuantizacion.
- Opciones de despliegue: `transformers` (segun la model card, con `transformers 5.27.0`), `text-generation-inference` (tag del repositorio) y endpoints compatibles; no se documenta soporte explicito de llama.cpp, Ollama o vLLM en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4 | 7,25 B | 32.768 | NVFP4 W4A16 | Apache 2.0 | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.3 (BF16) | 7,25 B | 32.768 | BF16 | Apache 2.0 | Hugging Face |
| Mistral-7B-Instruct-v0.2 | 7,25 B | 32.768 | BF16 y cuantizaciones de la comunidad | Apache 2.0 | Hugging Face |
| Mistral-7B-v0.3 (base) | 7,25 B | 32.768 | BF16 y cuantizaciones de la comunidad | Apache 2.0 | Hugging Face |

La comparativa se limita al ecosistema Mistral-7B porque no se dispone en la informacion proporcionada de datos de rendimiento de esta cuantizacion frente a alternativas de otros fabricantes. La diferencia principal frente al modelo BF16 es el tamano (4,463 GB frente a aproximadamente 14,5 GB) y la fidelidad medida (94,46-94,74% de acuerdo top-1); frente a v0.2, la version v0.3 amplia vocabulario y contexto.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce divergencia respecto a BF16: la model card reporta entre un 5,26% y un 5,54% de desacuerdo top-1 segun el conjunto, lo que puede afectar a tareas sensibles a la precision exacta (formato de tool calling, extraccion de entidades, calculo numerico).
- Riesgo de alucinacion inherente al modelo base de 7B; la cuantizacion puede amplificar errores en generaciones largas.
- El formato NVFP4 requiere soporte de hardware y software especifico (kernels de NVIDIA, `transformers` reciente); en GPUs sin soporte nativo el rendimiento puede degradarse o exigir conversion previa.
- Idiomas soportados no documentados en la informacion de esta version; el modelo base tiene cobertura limitada fuera de ingles, frances, aleman, espanol e italiano.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE del repositorio, asi como respetar las condiciones del modelo base de Mistral AI.
- No se documentan sesgos especificos de esta cuantizacion; se heredan los del modelo base, entrenado principalmente con datos web en ingles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validacion independiente de la comunidad sobre las metricas reportadas.
- No se dispone de soporte documentado para llama.cpp, Ollama o vLLM, lo que limita las opciones de despliegue fuera del ecosistema `transformers`/TGI.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv (referenciado en la model card): https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio de Xylolabs citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- NVIDIA ModelOpt (herramienta de cuantizacion citada): https://github.com/NVIDIA/TensorRT-Model-Optimizer
