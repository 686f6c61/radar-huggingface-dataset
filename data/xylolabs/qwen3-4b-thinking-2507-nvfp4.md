# Xylolabs/Qwen3-4B-Thinking-2507-NVFP4

## Resumen

Xylolabs/Qwen3-4B-Thinking-2507-NVFP4 es una cuantizacion NVFP4 (W4A16) del modelo Qwen/Qwen3-4B-Thinking-2507, un modelo de generacion de texto de 4.000 millones de parametros con modo de razonamiento ("thinking") de la familia Qwen3. La cuantizacion la publica Xylolabs, no el equipo original de Qwen, y se genera con ModelOpt sobre la revision `768f209d9e` del modelo base.

El modelo aplica pesos en formato FP4 (W4A16) con los `embed_tokens` y `lm_head` atados y las capas de normalizacion mantenidas en BF16, lo que reduce el repositorio a 2,82 GB en un unico shard. Esta pensado para servir el modelo en vLLM con `--quantization modelopt_fp4`, con una ventana de contexto maxima de 32.768 tokens en la configuracion documentada.

Su relevancia practica es que permite ejecutar un modelo de razonamiento de 4B con una calidad numerica muy cercana a BF16 (KL media de 0,02973 y 93,11 % de coincidencia top-1 frente a BF16 en las ventanas evaluadas) en GPUs con soporte de FP4 (NVIDIA H200 y DGX Spark en las pruebas del autor), reduciendo la huella de memoria frente al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3, derivado del modelo base); cuantizacion NVFP4 W4A16 |
| Parametros totales | 4B (segun el nombre del modelo base; recuento de parametros no verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (segun el comando de vLLM documentado) |
| Tipos de cuantizacion | NVFP4 (W4A16) con ModelOpt; etiqueta del repo: 8-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (un unico shard, 2,82 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3-4B-Thinking-2507, un modelo transformer denso de 4.000 millones de parametros de la familia Qwen3, variante "Thinking" especializada en razonamiento. Xylolabs ha publicado una cuantizacion NVFP4 generada con NVIDIA ModelOpt en el esquema `W4A16_NVFP4`, en la que los pesos se almacenan en FP4 y las activaciones se mantienen a 16 bits. Los `embed_tokens` y `lm_head` estan atados y las layer norms permanecen en BF16. La revision del modelo base usada es `768f209d9ea81521153ed38c47d515654e938aea`.

No se publican en la model card datos sobre los corpus de entrenamiento del modelo base, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion se publico el 13 de diciembre de 2026 y se actualizo el 22 de diciembre de 2026 reemplazando los pesos para que las capas que vLLM fusiona compartan una misma escala. No hay informacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking" (la model card menciona etiquetas think del modelo base).
- Generacion de codigo y resolucion de problemas matematicos como parte del comportamiento estandar de la familia Qwen3.
- Conversacion multiturno (etiqueta `conversational`).
- Compatibilidad con text-generation-inference y `endpoints_compatible`.
- Compatibilidad con servidores vLLM mediante el adaptador `modelopt_fp4`.
- Soporte multilingue: no disponible en la informacion.
- Tool calling, function calling y uso de agentes: no disponible en la informacion proporcionada para esta ficha.
- Capacidades multimodales (vision, audio): no disponible; el modelo es solo texto.

## Casos de uso

- Servicio de razonamiento en produccion con vLLM: desplegar el modelo con `--quantization modelopt_fp4 --max-model-len 32768` para servir peticiones de razonamiento y generacion de texto con contexto de 32.768 tokens, aprovechando la reduccion de memoria de NVFP4 frente a BF16.
- Asistente conversacional multiturno: con la etiqueta `conversational` y 32.768 tokens de contexto, es apto para chats con historial largo en entornos de atencion al usuario.
- Generacion de codigo asistida: reemplazo del modelo BF16 en pipeline de autocompletado o generacion de codigo, manteniendo casi la misma calidad numerica (93,11 % de coincidencia top-1 frente a BF16).
- Evaluacion de cuantizaciones y comparativas de precision: los datos publicados (KL, perplejidad en WikiText-2 y datos held-out) permiten usar este modelo como referencia para medir el impacto de NVFP4 en Qwen3-4B.
- Despliegue en hardware de borde con soporte FP4: el autor valida el modelo en NVIDIA DGX Spark con las mismas metricas de perplejidad que en H200 (17,9 en WikiText-2 y 15,1 en held-out), siendo una opcion para entornos con restricciones de memoria.
- Integracion en backends compatibles con text-generation-inference: la etiqueta `endpoints_compatible` permite encajar el modelo en endpoints gestionados existentes.

## Benchmarks y rendimiento

Metricas de precision publicadas por el autor frente a BF16 (80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens):

| Cuantizacion | Tamano | KL WikiText-2 | KL chat | KL held-out | KL media | Top-1 | Respuestas |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 2,82 GB | 0,02723 | 0,03513 | 0,02683 | 0,02973 | 93,11 % | 7/7 (BF16 7/7) |

Perplejidad servida en vLLM:

| Configuracion | Hardware | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4 | NVIDIA H200 | 17,9 | 15,1 |
| BF16 | NVIDIA H200 | 17,2 | 14,8 |
| Xylolabs NVFP4 | NVIDIA DGX Spark | 17,9 | 15,1 |
| BF16 | NVIDIA DGX Spark | 17,2 | 14,8 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion ni para el modelo base en esta ficha. Existen datos adicionales en `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio.

## Requisitos de hardware

- Tamano del repositorio: 2,82 GB en un unico shard, lo que acota la memoria de pesos en inferencia.
- El comando de referencia del autor arranca en vLLM 0.35.0 sobre una NVIDIA H200; tambien se valida en NVIDIA DGX Spark.
- La cuantizacion es NVFP4, por lo que depende de GPUs con soporte de FP4 (H200, DGX Spark y arquitecturas compatibles); no se indica compatibilidad con GPU consumer en la informacion disponible.
- Opciones de despliegue: vLLM (`--quantization modelopt_fp4`) y text-generation-inference / endpoints compatibles segun las etiquetas del repo; llama.cpp, Ollama y TGI especificamente no esta confirmado en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.
- Longitud de contexto maxima documentada en vLLM: 32.768 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-NVFP4 | 4B (nombre del base) | 32.768 | Safetensors (1 shard) | NVFP4 W4A16 | Apache 2.0 | Hugging Face; 489 descargas |
| Qwen/Qwen3-4B-Thinking-2507 (BF16) | 4B | No disponible | Safetensors | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-4B-Thinking-2507 | 4B | No disponible | No disponible | No disponible | Heredada del base | No disponible |

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (mismo tamano o misma tarea) aparte del modelo base BF16. Las cifras de precision del apartado anterior comparan la cuantizacion con la version BF16 del mismo modelo.

## Limitaciones y advertencias

- Riesgo de degradacion numerica propia de la cuantizacion a 4 bits: KL media de 0,02973 y 93,11 % de coincidencia top-1 frente a BF16, con un aumento de perplejidad de 17,2 a 17,9 en WikiText-2 y de 14,8 a 15,1 en held-out.
- Posible riesgo de alucinacion inherente a modelos de lenguaje; la informacion disponible no proporciona mediciones especificas.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede asumir cobertura multilingue concreta.
- Compatibilidad: la cuantizacion NVFP4 requiere hardware y backend con soporte `modelopt_fp4`; no se garantiza su ejecucion en GPUs sin FP4 aunque el repo etiquete "8-bit".
- La cuantizacion fue actualizada el 22 de diciembre de 2026 para compartir escala en capas fusionadas por vLLM, lo que implica cambios en los pesos respecto a la publicacion inicial.
- La model card no incluye la model card original del modelo base; cualquier limitacion adicional deberia consultarse en Qwen/Qwen3-4B-Thinking-2507.
- Licencia Apache 2.0: uso comercial permitido, siempre que se respeten los terminos de `LICENSE` y las notas de `NOTICE`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio del autor (referenciado en badges): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks adicionales en el repo: `BENCHMARKS.md` y `accuracy-by-size.csv` (en el propio repositorio de Hugging Face)
- Licencia: `LICENSE` y `NOTICE` (en el propio repositorio de Hugging Face)
