# Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4

## Resumen

Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4 es una cuantizacion NVFP4 (formato `W4A16_NVFP4` de NVIDIA ModelOpt) del modelo Qwen/Qwen3-30B-A3B-Thinking-2507, un transformer de tipo Mixture-of-Experts (MoE) de Qwen con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La cuantizacion reduce el repositorio de 61,07 GB en BF16 a 18,09 GB distribuidos en cuatro shards de safetensors, lo que permite servir el modelo en hardware con memoria limitada sin renunciar a la arquitectura MoE original.

El trabajo lo publica la cuenta Xylolabs y mantiene la licencia Apache 2.0 del modelo base. Los 18.624 pesos lineales de atencion y de expertos MoE se cuantizan a 4 bits E2M1 con micro-escalas E4M3 (`group_size=16`), mientras que los embeddings, `lm_head`, las capas RMSNorm y las 48 compuertas de enrutamiento MoE permanecen en BF16 exacto del modelo original. El modelo base pertenece a la familia "Thinking" de Qwen3, orientada a razonamiento con etiquetas think, y esta pensado para despliegue en vLLM con el parser de razonamiento `qwen3`.

Su relevancia actual es practica: ofrece una via para ejecutar un MoE de 30B en una unica GPU con memoria moderada (la model card cita una NVIDIA DGX Spark) manteniendo una divergencia KL media de 0,02391 frente al BF16 y un acuerdo top-1 del 94,15% sobre las ventanas evaluadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen3_moe), 48 compuertas de enrutamiento MoE |
| Parametros totales | 30B (segun el nombre del modelo base; no verificado en la informacion proporcionada) |
| Parametros activos | 3B aproximados (segun el sufijo A3B del modelo base; no verificado) |
| Longitud de contexto | 32.768 tokens (configurado con `--max-model-len 32768` en el ejemplo de vLLM) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos 4 bits E2M1 con micro-escalas E4M3, `group_size=16`); embeddings, `lm_head`, RMSNorm y routers en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 18,09 GB), formato ModelOpt |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen3, con 48 compuertas de enrutamiento y pesos lineales de atencion y expertos. Esta variante no reentrena el modelo: aplica cuantizacion post-entrenamiento NVFP4 mediante ModelOpt, cuantizando los 18.624 pesos lineales de atencion y expertos MoE a 4 bits E2M1 con micro-escalas E4M3 de grupo 16, y dejando en BF16 exacto los embeddings, `lm_head`, las capas RMSNorm y las compuertas de enrutamiento. La model card indica que en la revision del 23 de diciembre de 2026 se reemplazaron los pesos para que las capas que vLLM fusiona compartan una unica escala, corrigiendo una perdida de precision notable de los ficheros anteriores.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni sobre si hubo RLHF o DPO. La variante "Thinking" del modelo base implica un modo de razonamiento con etiquetas think, gestionado en vLLM mediante `--reasoning-parser qwen3`.

## Capacidades

- Generacion de texto conversacional en formato chat, con soporte de modo de razonamiento mediante etiquetas think.
- Razonamiento multi-paso y cadenas de pensamiento propias de la variante Thinking de Qwen3.
- Capacidad de codigo y matematicas heredada del modelo base Qwen3 (no se detallan resultados concretos en la informacion disponible).
- Compatible con endpoints (`endpoints_compatible` en los tags) y con el pipeline `text-generation` de transformers.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible; el pipeline declarado es solo de generacion de texto.
- Idiomas: no disponible.

## Casos de uso

- Despliegue de un MoE de 30B en una unica GPU con memoria moderada: la cuantizacion a 18,09 GB permite cargar el modelo en equipos como la NVIDIA DGX Spark citada en la model card, manteniendo el acuerdo top-1 del 94,15% con BF16.
- Servicio de chat con razonamiento en produccion: mediante `vllm serve --quantization modelopt_fp4 --reasoning-parser qwen3` se obtiene un endpoint compatible con la API de OpenAI que separa el razonamiento (etiquetas think) de la respuesta final.
- Asistente tecnico con contexto largo: la ventana configurada de 32.768 tokens permite conversaciones multi-turno y analisis de documentos extensos en una sola pasada.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, utiles para decidir entre NVFP4 y otras precisiones segun el compromiso tamano/precision.
- Prototipado de agentes y pipelines de generacion de texto en entornos con VRAM limitada, aprovechando que solo se activan aproximadamente 3B de parametros por token.
- Inferencia en infraestructura NVIDIA con soporte de FP4: el formato ModelOpt NVFP4 esta pensado para GPUs NVIDIA recientes y el stack vLLM (probado con vLLM 0.35.0rc1.dev1031).

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente al BF16 (divergencia KL y acuerdo top-1) sobre 80 ventanas de WikiText-2, 39 de chat y 40 ventanas reservadas de 512 tokens, usando las escalas que aplica vLLM:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 18,09 GB | 0,02191 | 0,02526 | 0,02456 | 0,02391 | 94,15% | 1/7 (BF16 1/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 10,1 | 9,3 |
| BF16, NVIDIA DGX Spark | - | 9,8 | 9,2 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 18,09 GB en safetensors, por lo que se necesita al menos esa cantidad mas el margen de cache KV para 32.768 tokens de contexto.
- GPU recomendadas: NVIDIA DGX Spark (citada como plataforma de prueba en la model card); el formato NVFP4 requiere GPUs NVIDIA con soporte de FP4.
- Cabe en GPU consumer: no disponible; no se especifican modelos consumer compatibles con NVFP4.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (probado en vLLM 0.35.0rc1.dev1031). No se mencionan llama.cpp, Ollama, TGI ni otras alternativas para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4 | 30B MoE (3B activos) | 32.768 | NVFP4 W4A16, 18,09 GB | Apache 2.0 | KL media 0,02391; top-1 94,15% frente a BF16 |
| Qwen/Qwen3-30B-A3B-Thinking-2507 (BF16) | 30B MoE (3B activos) | no disponible en esta ficha | BF16, 61,07 GB | Apache 2.0 | Referencia de precision; perplejidad 9,8 en WikiText-2 |
| NVFP4/Qwen3-30B-A3B-Thinking-2507-FP4 | 30B MoE (3B activos) | no disponible | NVFP4, escalas separadas en 5.711 grupos | no disponible | La model card senala que sus puntuaciones reflejan la fusion de escalas de vLLM, no la calidad del redondeo |

## Limitaciones y advertencias

- La cuantizacion introduce una perdida de precision medible: perplejidad en WikiText-2 de 10,1 frente a 9,8 en BF16, y KL media de 0,02391.
- El formato NVFP4/ModelOpt esta atado a vLLM y a GPUs NVIDIA compatibles con FP4; no hay soporte documentado en llama.cpp, Ollama u otros motores.
- El ejemplo de despliegue usa una version de desarrollo de vLLM (0.35.0rc1.dev1031), lo que implica riesgo de cambios de API.
- Los pesos se reemplazaron el 23 de diciembre de 2026 para corregir la fusion de escalas; versiones anteriores del repositorio daban resultados mucho menos precisos en vLLM.
- No se dispone de informacion sobre idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- Aunque la licencia es Apache 2.0, el uso comercial debe revisarse tambien contra los terminos del modelo base Qwen3-30B-A3B-Thinking-2507.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-30b-a3b-thinking-2507-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de Xylolabs (assets y codigo): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Thinking-2507-NVFP4/blob/main/accuracy-by-size.csv
