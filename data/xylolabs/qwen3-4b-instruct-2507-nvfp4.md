# Xylolabs/Qwen3-4B-Instruct-2507-NVFP4

## Resumen

Qwen3-4B-Instruct-2507-NVFP4 es una version cuantizada en NVFP4 del modelo Qwen/Qwen3-4B-Instruct-2507, publicada por Xylolabs. Se trata de un checkpoint de generacion de texto de 4.000 millones de parametros (arquitectura Qwen3, transformer denso) convertido a formato FP4 E2M1 con cuantizacion por grupos de 16 (W4A16), lo que reduce el peso del repositorio a 2,822 GB frente al BF16 original. La cuantizacion se aplico con OBS/GPTQ sobre las 36 capas del decodificador, manteniendo embeddings, normalizaciones y `lm_head` en BF16.

El interes practico de esta ficha radica en que permite desplegar un modelo de 4B con una huella de memoria muy reducida y una perdida de fidelidad medida (KL media de 0,0239 en WikiText-2 y acuerdo top-1 del 93,13 % frente al BF16 de referencia), lo que lo hace atractivo para inferencia en GPU con soporte nativo de FP4. La licencia Apache 2.0 del modelo base se mantiene, por lo que es apto para uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), 36 capas de decodificador |
| Parametros totales | 4B (modelo base Qwen3-4B-Instruct-2507) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (ModelOpt, group-16 FP4 E2M1, W4A16); embeddings, norms y lm_head en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,8 GB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo Qwen3-4B-Instruct-2507 (revision `cdbee75f17c01a7cc42f958dc650907174af0554`), no un modelo entrenado desde cero. La arquitectura subyacente es un transformer denso de la familia Qwen3 con 36 capas de decodificador. La cuantizacion se realizo con la herramienta ModelOpt de NVIDIA usando cuantizacion por grupos de 16 en formato FP4 E2M1 con activaciones en BF16 (esquema W4A16), aplicando OBS/GPTQ a lo largo de todas las capas del decodificador.

Los tensores de embeddings, las capas de normalizacion y la cabeza de salida (`lm_head`) se mantienen en BF16 para preservar la fidelidad numerica en los puntos mas sensibles. No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en un solo turno y multi-turno (etiqueta `conversational`).
- Razonamiento y respuesta a instrucciones, heredados del modelo base Qwen3-4B-Instruct-2507.
- Generacion de codigo y matematicas (capacidades del modelo base, no verificadas de forma independiente en esta ficha).
- Compatible con `text-generation-inference` y con endpoints compatibles (`endpoints_compatible`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un coste de memoria muy bajo gracias a la cuantizacion NVFP4, lo que permite desplegar varias instancias en una sola GPU para atender picos de trafico.
- Generacion de codigo asistida en IDE: al ser un modelo de 4B con licencia Apache 2.0 y pesos de 2,8 GB, puede ejecutarse en estaciones de trabajo con GPU consumer para autocompletado y explicacion de codigo sin depender de servicios externos.
- Clasificacion y extraccion de informacion en pipelines de datos: su bajo coste de inferencia lo hace adecuado para procesar grandes volumenes de texto en tareas de etiquetado, resumen o extraccion estructurada.
- Prototipado rapido de aplicaciones conversacionales: la compatibilidad con `text-generation-inference` y endpoints estandar permite integrarlo en stacks existentes sin cambios de infraestructura.
- Investigacion en cuantizacion: el checkpoint incluye metricas de fidelidad (KL y acuerdo top-1) frente al BF16, lo que lo convierte en una referencia util para estudiar el impacto de FP4 en modelos de 4B.
- Servicio de inferencia de bajo coste en produccion: con W4A16 y pesos de 2,8 GB, cabe en GPUs con poca VRAM y permite escalar horizontalmente con coste reducido.
- Evaluacion comparativa de tecnicas de cuantizacion: los ficheros `BENCHMARKS.md` y `accuracy-by-size.csv` facilitan la comparacion frente a otros esquemas (INT8, INT4, etc.).

## Benchmarks y rendimiento

Metricas de fidelidad frente al modelo BF16 de referencia, medidas en NVIDIA H200 con PyTorch y `transformers 5.27.0` en esquema W4A16:

| Metrica | Valor |
|---|---|
| Tamano del checkpoint | 2,822 GB |
| WikiText-2 KL | 0,023873 |
| WikiText-2 top-1 | 93,13 % |
| Chat KL | 0,058978 |
| Chat top-1 | 92,36 % |
| Held-out KL | 0,021945 |
| Held-out top-1 | 94,06 % |
| Answer check | 31/33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; las metricas anteriores miden fidelidad respecto al BF16, no capacidad absoluta.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,8 GB para los pesos en NVFP4 (W4A16), mas la memoria de activaciones y KV cache, que depende de la longitud de contexto y del tamano de batch.
- GPU recomendadas: NVIDIA H200 (entorno de medida del autor); en general, GPUs NVIDIA con soporte nativo de FP4 (arquitecturas Blackwell y superiores) para aprovechar el formato. En GPUs sin soporte FP4, el modelo puede cargarse pero la aceleracion no sera la nativa.
- Cabe en GPU consumer: si, en terminos de VRAM, cualquier GPU con al menos 4-6 GB libres puede alojar los pesos; el rendimiento dependera del soporte de FP4 de la GPU.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (tag `text-generation-inference`), endpoints compatibles. No se menciona soporte de llama.cpp, Ollama ni vLLM en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Instruct-2507-NVFP4 | 4B | No disponible | NVFP4 (W4A16) | Apache 2.0 | Hugging Face (85 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (BF16) | 4B | No disponible | BF16 | Apache 2.0 | Hugging Face (modelo base) |
| Otras cuantizaciones del mismo base (INT8, INT4, GGUF) | 4B | No disponible | Varias | Apache 2.0 | No verificado en la informacion proporcionada |

El checkpoint NVFP4 se diferencia del BF16 original por su menor huella (2,822 GB frente al peso completo en BF16) y por una perdida de fidelidad cuantificada (KL media en torno a 0,02-0,06 y acuerdo top-1 superior al 92 %). No se dispone de datos comparativos frente a otras tecnicas de cuantizacion en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad respecto al BF16: KL de 0,0239 en WikiText-2, 0,0590 en chat y 0,0219 en held-out, con acuerdo top-1 entre el 92,36 % y el 94,06 %.
- El formato NVFP4 (W4A16) requiere hardware con soporte nativo de FP4 para obtener el maximo rendimiento; en GPUs sin esa capacidad el beneficio de velocidad puede no materializarse.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de este checkpoint en la informacion proporcionada.
- La longitud de contexto no esta documentada en la ficha; debe consultarse la model card del modelo base para planificar aplicaciones que dependan de ventanas largas.
- El modelo tiene un numero bajo de descargas (85) y no cuenta con likes ni validacion comunitaria extensa; conviene validar su comportamiento en el caso de uso concreto antes de llevarlo a produccion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los ficheros `LICENSE` y `NOTICE` del repositorio por si incluyen avisos adicionales.
- El recuento de parametros no esta verificado en la informacion proporcionada; el tamano de 4B procede del nombre del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Benchmarks del autor: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-NVFP4/blob/main/accuracy-by-size.csv
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
