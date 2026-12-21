# Xylolabs/Qwen2.5-14B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-14B-Instruct-NVFP4 es una version cuantizada en NVFP4 del modelo Qwen2.5-14B-Instruct de Alibaba Qwen, publicada por Xylolabs. Se trata de un checkpoint de 10,548 GB distribuido en 3 shards en formato safetensors, generado con ModelOpt bajo el esquema W4A16_NVFP4: los pesos de las capas lineales se almacenan en FP4 de 4 bits, mientras que `embed_tokens`, `lm_head` y las layer norms se mantienen en BF16.

El modelo resuelve el problema de desplegar un LLM de 14.000 millones de parametros con requisitos de memoria sensiblemente reducidos frente al BF16 original, manteniendo una fidelidad alta respecto al modelo de referencia. Segun las mediciones del autor en NVIDIA H200 (PyTorch, transformers 5.27.0, W4A16), la divergencia KL media frente a BF16 es de 0,062670 en WikiText-2, 0,069258 en chat y 0,018111 en texto held-out, con una tasa de acierto en answer check de 32/33, identica a la del modelo BF16.

Es relevante ahora porque NVFP4 es el formato de cuantizacion nativo de las GPU Blackwell de NVIDIA, y permite servir modelos de 14B en un unico acelerador con un footprint de pesos de aproximadamente 10,5 GB, facilitando despliegues en vLLM con endpoints compatibles. La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado con ModelOpt W4A16_NVFP4 |
| Parametros totales | 14B (modelo base Qwen2.5-14B-Instruct); recuento sin verificar en el repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-14B-Instruct) |
| Tipos de cuantizacion | NVFP4 (W4A16): pesos en FP4 de 4 bits, activaciones en 16 bits; `embed_tokens`, `lm_head` y layer norms en BF16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards, 10,548 GB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo Qwen2.5-14B-Instruct (revision `cf98f3b3bbb457ad9e2bb7baf9a0125b6b88caa8`). La arquitectura subyacente es un transformer decoder-only de la familia Qwen2.5, con atencion causal estandar y las mejoras de la generacion 2.5 de Qwen. La cuantizacion se ha realizado con NVIDIA ModelOpt en el esquema W4A16_NVFP4: las matrices de peso de las capas lineales se representan en FP4, con escalas de cuantizacion, mientras que los componentes sensibles a la precision (`embed_tokens`, `lm_head` y layer norms) permanecen en BF16 para preservar la calidad.

No se dispone de informacion sobre el proceso de entrenamiento original del modelo base en la documentacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF o DPO). El autor no documenta un proceso de calibracion detallado mas alla de la evaluacion de precision frente a BF16 en WikiText-2, conversaciones de chat y texto held-out, con metricas de divergencia KL y acuerdo top-1. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles y otros idiomas (heredadas del modelo base Qwen2.5-14B-Instruct; el listado concreto de idiomas no esta disponible en la informacion proporcionada).
- Razonamiento, matematicas y generacion de codigo, segun las capacidades del modelo base Qwen2.5-14B-Instruct.
- Soporte de tool calling y function calling (capacidad del modelo base; no verificada de forma independiente en esta cuantizacion).
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags del repositorio.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion proporcionada.

## Casos de uso

- Despliegue de un asistente conversacional de 14B en una unica GPU Blackwell: el footprint de pesos de 10,548 GB permite servir el modelo en vLLM con endpoints compatibles, reduciendo el coste de memoria frente al BF16 original.
- Generacion de codigo en pipelines de desarrollo: el modelo base Qwen2.5-14B-Instruct destaca en tareas de programacion y puede integrarse en herramientas de autocompletado o revision de codigo, con la cuantizacion NVFP4 reduciendo los requisitos de VRAM en produccion.
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con el contexto heredado del modelo base, y su tamano cuantizado facilita escalar varias instancias por nodo.
- Procesamiento de documentos y resumenes: la ventana de contexto del modelo base permite tratar documentos largos, y la fidelidad medida frente a BF16 (KL de 0,018111 en texto held-out) limita la degradacion en tareas de comprension.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye BENCHMARKS.md y accuracy-by-size.csv, utiles para investigadores que comparan formatos NVFP4 frente a BF16 u otras cuantizaciones en tareas de lenguaje.
- Prototipado rapido en entornos con VRAM limitada: al reducir el peso a ~10,5 GB, el modelo puede cargarse en configuraciones donde el BF16 de 14B no cabria, manteniendo un acuerdo top-1 superior al 91% en WikiText-2.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al modelo BF16, medidas en NVIDIA H200 (PyTorch, transformers 5.27.0, W4A16):

| Conjunto | KL | Top-1 | Answer check |
|---|---:|---:|---:|
| WikiText-2 | 0,062670 | 91,50% | 32/33 (BF16: 32/33) |
| Chat | 0,069258 | 92,63% | no disponible |
| Held-out | 0,018111 | 94,63% | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 10,548 GB; con overhead de activaciones y KV cache, el modelo requiere aproximadamente 12-16 GB de VRAM segun longitud de contexto y batch.
- GPU recomendadas: NVIDIA H200 (usada por el autor para las mediciones); el formato NVFP4 esta orientado a GPU Blackwell de NVIDIA, que soportan FP4 de forma nativa.
- Compatibilidad con GPU consumer: no disponible en la informacion proporcionada; el soporte de NVFP4 depende de la generacion de GPU y del backend de inferencia.
- Opciones de despliegue: vLLM (referenciado en la model card), text-generation-inference y endpoints compatibles; el modelo usa `transformers` como libreria.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-14B-Instruct-NVFP4 | 14B | no disponible | NVFP4 (W4A16), 10,548 GB | apache-2.0 | Hugging Face (206 descargas) |
| Qwen/Qwen2.5-14B-Instruct | 14B | no disponible en la informacion proporcionada | BF16 | apache-2.0 | Hugging Face (modelo base) |
| Otras cuantizaciones de Qwen2.5-14B-Instruct (p. ej. GPTQ/AWQ/GGUF) | 14B | no disponible | 4-8 bits | apache-2.0 (heredada) | no disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a cuantizaciones genericas; no se dispone de datos de rendimiento de alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una divergencia medible frente a BF16 (KL de 0,062670 en WikiText-2 y 0,069258 en chat), aunque el acuerdo top-1 se mantiene por encima del 91%.
- El formato NVFP4 requiere hardware y backends compatibles; no es un formato universal como GGUF y puede no ejecutarse en GPU no Blackwell.
- No se documentan sesgos conocidos especificos de esta cuantizacion; los sesgos del modelo base Qwen2.5-14B-Instruct no se detallan en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; es una caracteristica inherente a los LLM de este tamano.
- La lista de idiomas soportados no esta disponible en la informacion proporcionada, por lo que no se puede garantizar el rendimiento multilingue de esta version cuantizada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar LICENSE y NOTICE del repositorio, asi como las condiciones del modelo base.
- El recuento de parametros del repositorio esta sin verificar; no se deben inferir tamanos de pesos o VRAM a partir de el.
- El modelo tiene un uso muy bajo en la plataforma (206 descargas, 0 likes), por lo que la validacion comunitaria es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-14b-instruct-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio del proyecto de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
