# Xylolabs/Llama-3.1-8B-Instruct-MLX-6bit

## Resumen

Llama-3.1-8B-Instruct-MLX-6bit es una cuantizacion de 6 bits de los pesos de `meta-llama/Llama-3.1-8B-Instruct`, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en hardware Apple Silicon. No se trata de un modelo entrenado desde cero, sino de una version comprimida del modelo instructivo de 8.000 millones de parametros de Meta, pensada para reducir el espacio en disco y la memoria unificada necesaria sin degradar de forma significativa la calidad de generacion respecto al original en BF16.

El modelo base es un transformer autorregresivo de la familia Llama 3.1, con atencion de consultas agrupadas (GQA), una ventana de contexto de 128.000 tokens y un corte de conocimiento en diciembre de 2023. La version instructiva fue alineada mediante SFT y RLHF por Meta. Esta variante concreta aplica una calibracion con Full-Hessian Block-OBS, GPTQ intra-bloque y reconstruccion por bloques, con un tamano de grupo de 64 y 6,50 bits efectivos por peso, lo que da como resultado un repositorio de 6,525 GB en dos ficheros safetensors.

Su relevancia practica es acotada pero clara: permite ejecutar un modelo de 8B con contexto largo en Macs con memoria unificada moderada (a partir de 16 GB), manteniendo una concordancia top-1 del 97,57 % frente a la referencia BF16 en el conjunto held-out. Es una opcion de despliegue local, no un modelo nuevo con capacidades propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (Llama 3.1) con Grouped-Query Attention (GQA) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | 6 bits afines con group_size=64 (6,50 bits efectivos por peso); embeddings y lm_head en 8 bits afines (g64); normas en bfloat16 |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y thai (segun el modelo base) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (MLX), 2 ficheros; tamano del repo 6,5 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer denso con GQA para mejorar la escalabilidad en inferencia, entrenado por Meta sobre mas de 15 billones de tokens de una mezcla de datos publicos en linea, con corte de conocimiento en diciembre de 2023. La version instructiva incorpora SFT y RLHF para alinear el comportamiento hacia respuestas utiles y seguras.

Esta publicacion no aporta entrenamiento adicional: es un proceso de cuantizacion post-entrenamiento. Xylolabs aplica calibracion Full-Hessian Block-OBS combinada con GPTQ intra-bloque y reconstruccion por bloques, usando grupos de 64 pesos. El esquema de precision es mixto: las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y de MLP (`gate_proj`, `up_proj`, `down_proj`) en las 32 capas se cuantizan a 6 bits, mientras que `embed_tokens` y `lm_head` se mantienen en 8 bits y las normas en bfloat16, una decision habitual para preservar la calidad en las capas mas sensibles. El resultado son 6,50 bits efectivos por peso y un fichero de 6,525 GB.

## Capacidades

- Generacion de texto conversacional y de tipo asistente, heredada del modelo instructivo original.
- Razonamiento de proposito general y respuesta a instrucciones multi-turno.
- Generacion de codigo y texto tecnico, con salida de texto y codigo.
- Capacidades multilingues en ingles, aleman, frances, italiano, portugues, hindi, espanol y thai.
- Procesamiento de contextos largos de hasta 128.000 tokens, util para documentos extensos o historiales de conversacion amplios.
- Soporte de tool calling y function calling heredado de Llama 3.1 Instruct (dependiente del prompt y del runtime MLX empleado).
- No dispone de vision, audio ni modo de razonamiento explicito con etiquetas think; es un modelo exclusivamente de texto.

## Casos de uso

- Asistente local en Mac: ejecucion de un chatbot instructivo de 8B en un portatil o Mac mini con memoria unificada de 16 GB o mas, usando `mlx-lm`, sin depender de la nube.
- Procesamiento de documentos largos: resumen y extraccion de informacion de contratos, informes o articulos de hasta 128.000 tokens, aprovechando la ventana de contexto del modelo base.
- Generacion de codigo en local: autocompletado y explicacion de fragmentos en editores o scripts, adecuado por su tamano contenido y su soporte de instrucciones.
- Prototipado rapido de aplicaciones de IA: validacion de prompts y flujos conversacionales en hardware de consumo antes de migrar a un despliegue en servidor.
- Traduccion y redaccion multilingue: tareas de traduccion entre los ocho idiomas soportados y redaccion asistida en espanol, frances, aleman, etc.
- Filtrado y clasificacion de texto por lotes: etiquetado de correos, tickets o resenas en local, donde el rendimiento por token importa mas que la precision absoluta.
- Entornos con requisitos de privacidad: inferencia completamente offline en equipos Apple, sin enviar datos a servicios externos.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor son metricas de fidelidad de la cuantizacion frente a la referencia BF16 de Meta (bos=128000, step=256), no benchmarks de tareas estandar:

| Variante | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,532 | 0,000373 | 99,15 | 0,000483 | 98,59 | 6/7 |
| Xylolabs MLX 6-bit | 6,525 | 0,002071 | 98,00 | 0,002190 | 97,57 | 6/7 |
| Xylolabs MLX 4-bit | 4,643 | 0,049026 | 88,53 | 0,046646 | 89,28 | 6/7 |
| Xylolabs MLX 3-bit | 4,221 | 0,098257 | 86,02 | 0,103999 | 84,87 | 5/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta variante cuantizada.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 6,5 GB solo para los pesos; con overhead de KV cache y runtime, planificar al menos 8-10 GB para contextos cortos y bastante mas para contextos largos (la KV cache de 128k tokens es considerable).
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante la libreria MLX; no esta pensado para GPU NVIDIA ni AMD.
- Cabe en equipos de consumo: si, en Macs con 16 GB de memoria unificada o mas; con 8 GB el margen es muy ajustado.
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y API Python), `mlx_lm.server` para exponer un endpoint compatible con OpenAI; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que requieren otros formatos de pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del chip Apple concreto y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Formato | Licencia |
|---|---:|---:|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct MLX 6-bit | 8,03B | 128k | 6 bits (6,50 bpw) | safetensors MLX | Llama 3.1 Community |
| Xylolabs Llama-3.1-8B-Instruct MLX 8-bit (misma familia) | 8,03B | 128k | 8 bits | safetensors MLX | Llama 3.1 Community |
| meta-llama/Llama-3.1-8B-Instruct (BF16) | 8,03B | 128k | BF16 | safetensors | Llama 3.1 Community |
| Cuantizaciones GGUF de Llama 3.1 8B (p. ej. Q6_K) | 8,03B | 128k | ~6,5 bpw | GGUF | Llama 3.1 Community |

La comparativa de rendimiento entre estas variantes debe hacerse con cuidado: las metricas KL y top-1 publicadas solo son validas dentro de la propia familia Xylolabs, y no hay datos de benchmarks de tareas para comparar directamente con otras cuantizaciones de la comunidad.

## Limitaciones y advertencias

- Es una cuantizacion: introduce perdida de fidelidad medible (KL de 0,002071 en WikiText-2 y 97,57 % de concordancia top-1 en held-out), mayor que la variante de 8 bits pero mucho menor que la de 4 bits.
- Hereda los sesgos y riesgos de alucinacion del modelo base Llama 3.1 8B Instruct; no se ha realizado una evaluacion de seguridad especifica sobre esta variante.
- El contexto de 128k es el del modelo base, pero el rendimiento efectivo en contextos muy largos no se ha validado en esta cuantizacion.
- La licencia Llama 3.1 Community impone restricciones de uso comercial (umbral de 700 millones de usuarios mensuales, obligaciones de atribucion y politica de uso aceptable); conviene revisar el texto completo antes de un despliegue en produccion.
- Exclusivo para MLX y hardware Apple Silicon; no es portable a otros runtimes sin reconversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre su calidad.
- El modelo base tiene corte de conocimiento en diciembre de 2023 y no dispone de vision, audio ni modo de razonamiento explicito.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-6bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- README de Meta Llama 3: https://github.com/meta-llama/llama3
- Recetas de Llama: https://github.com/meta-llama/llama-recipes
- Libreria MLX-LM: https://github.com/ml-explore/mlx-lm
