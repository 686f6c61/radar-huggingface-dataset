# Xylolabs/Qwen2.5-3B-Instruct-NVFP4

## Resumen

Qwen2.5-3B-Instruct-NVFP4 es una version cuantizada en NVFP4 (formato de punto flotante de 4 bits de NVIDIA) del modelo Qwen/Qwen2.5-3B-Instruct, publicada por Xylolabs. Se trata de un checkpoint de generacion de texto conversacional de 3.000 millones de parametros, derivado de la familia Qwen2.5 de Alibaba, que conserva el tokenizer y la arquitectura originales del modelo base y aplica cuantizacion W4A16 con ModelOpt sobre los pesos lineales, manteniendo embeddings atados (`embed_tokens`/`lm_head`) y layer norms en BF16.

El resultado es un unico shard de 2,184 GB, aproximadamente la mitad del peso en BF16 del modelo original, pensado para despliegue en GPU NVIDIA con soporte de NVFP4 (arquitecturas Hopper y posteriores). La model card reporta una divergencia KL media de 0,029930 frente a BF16 en WikiText-2 y una tasa de acuerdo top-1 del 91,85 %, ademas de una comprobacion de respuestas (27/33, identica a BF16), lo que indica una degradacion acotada respecto al modelo sin cuantizar.

Su relevancia actual radica en que permite ejecutar un modelo instructivo de 3B con calidad cercana a BF16 en entornos con memoria limitada, usando el formato nativo de baja precision de las GPU NVIDIA recientes y compatible con vLLM y transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base Qwen2.5-3B-Instruct) |
| Parametros totales | 3B (modelo base Qwen2.5-3B-Instruct; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos en 4 bits, activaciones en 16 bits), via ModelOpt; layer norms y embeddings en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other (ver LICENSE y NOTICE del repositorio) |
| Formato de pesos | safetensors (1 shard, 2,184 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) del checkpoint Qwen/Qwen2.5-3B-Instruct (revision `aa8e72537993ba99e69dfaafa59ed015b17504d1`). La arquitectura subyacente es un transformer decoder-only de la familia Qwen2, con embeddings de entrada y `lm_head` atados y layer norms conservadas en BF16 para limitar la perdida de precision. La cuantizacion se realizo con ModelOpt en esquema W4A16_NVFP4: los pesos de las capas lineales se almacenan en NVFP4 (4 bits con escala de bloque) mientras las activaciones permanecen en 16 bits.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. La model card de esta variante solo documenta la metodologia de cuantizacion y las mediciones de fidelidad frente a BF16, no el entrenamiento original.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento y respuesta a instrucciones multi-turno (capacidades del modelo base; no verificadas especificamente en esta variante cuantizada).
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para esta variante.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no estan listados en el repositorio).
- Capacidades especiales (vision, audio, modo thinking): no disponible; el modelo base es solo de texto.

## Casos de uso

- Despliegue en GPU NVIDIA con soporte NVFP4: el checkpoint de 2,184 GB permite servir el modelo en una unica GPU con memoria reducida, usando el formato nativo de baja precision de arquitecturas Hopper y posteriores, con menor huella de memoria que BF16.
- Asistentes conversacionales de bajo coste: al estar afinado para instrucciones, puede gestionar dialogos multi-turno en aplicaciones de chat o atencion al cliente donde el presupuesto de VRAM sea limitado.
- Generacion de codigo asistida en local: el modelo base Qwen2.5-3B-Instruct es conocido por su rendimiento en tareas de codigo; esta variante permite integrarlo en editores o pipelines locales con requisitos de memoria menores.
- Prototipado rapido de aplicaciones LLM: su tamano compacto y compatibilidad con transformers y text-generation-inference facilitan pruebas de concepto y evaluaciones de calidad antes de escalar a modelos mayores.
- Inferencia en entornos con restricciones de memoria: para servidores con GPU compartida o contenedores con limites de VRAM, la cuantizacion W4A16 reduce el consumo sin cambiar la API del modelo base.
- Evaluacion de cuantizacion en produccion: util como referencia para medir la degradacion real de NVFP4 frente a BF16 en tareas conversacionales, dado que la model card publica metricas KL y top-1 por checkpoint.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200 (PyTorch, transformers 5.27.0, W4A16):

| Metrica | Xylolabs NVFP4 (2,184 GB) |
|---|---|
| WikiText-2 KL | 0,029930 |
| WikiText-2 top-1 | 91,85 % |
| Chat KL | 0,065291 |
| Chat top-1 | 90,68 % |
| Held-out KL | 0,026886 |
| Held-out top-1 | 92,25 % |
| Answer check | 27/33 (BF16: 27/33) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 2,184 GB en disco; con overhead de activaciones y cache KV en W4A16, la inferencia cabe holgadamente en GPU con 8 GB o mas de VRAM (estimacion basada en el tamano de pesos, no verificada).
- GPU recomendadas: NVIDIA H200 (usada para las mediciones de la model card); se requiere soporte de NVFP4, disponible en arquitecturas Hopper y posteriores.
- Compatibilidad con GPU consumer: no disponible en la informacion proporcionada; las GPU consumer con soporte NVFP4 no estan confirmadas.
- Opciones de despliegue: vLLM (referenciado en la model card), transformers, text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-3B-Instruct-NVFP4 | 3B | no disponible | NVFP4 W4A16 (2,184 GB) | other | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct | 3B | no disponible | BF16 (original) | Qwen license | Hugging Face |
| Qwen2.5-3B-Instruct en GGUF | 3B | no disponible | Q4/Q5/Q8 GGUF | Qwen license | Hugging Face (comunidad) |

La comparativa detallada de rendimiento frente a otros modelos de 3B no esta disponible en la informacion proporcionada. La unica comparacion documentada es frente al propio modelo base en BF16, con las metricas KL y top-1 de la seccion de benchmarks.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion respecto a BF16: KL de 0,065291 y top-1 de 90,68 % en el conjunto de chat, la peor de las tres metricas reportadas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; heredados del modelo base Qwen2.5-3B-Instruct.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; el modelo base de 3B tiene menor capacidad de razonamiento que modelos mayores.
- Limitaciones de contexto e idioma: no disponibles en el repositorio; consultar el modelo base.
- Restricciones de licencia: la licencia es `other`; es necesario revisar LICENSE y NOTICE del repositorio antes de cualquier uso comercial, y verificar la licencia del modelo base Qwen2.5-3B-Instruct.
- Dependencia de hardware: NVFP4 requiere GPU NVIDIA con soporte para este formato; no es portable a CPU ni a GPU sin dicha capacidad.
- El recuento de parametros no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- El repositorio tiene pocas descargas (210) y ningun "like", lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-3b-instruct-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
