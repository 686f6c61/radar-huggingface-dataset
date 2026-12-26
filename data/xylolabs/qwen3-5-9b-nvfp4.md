# Xylolabs/Qwen3.5-9B-NVFP4

## Resumen

Xylolabs/Qwen3.5-9B-NVFP4 es una cuantizacion de Qwen/Qwen3.5-9B (revision upstream c2022362) realizada por Xylolabs, una comunidad independiente no afiliada a Tenstorrent Inc. El resultado es un checkpoint multimodal de 9,36 GB en formato ModelOpt NVFP4 (E2M1) pensado para servirse con vLLM sobre NVIDIA (el autor lo valida en una NVIDIA DGX Spark) y consumido con `transformers`.

El modelo conserva las capacidades imagen-texto del original (pipeline `image-text-to-text`): las 248 proyecciones lineales del decodificador de texto (32 capas) se cuantizan a FP4 E2M1 con grupos de 16, mientras que los 333 tensores del codificador de vision, `embed_tokens`, `lm_head`, las normas FP32 de atencion lineal y los 15 tensores MTP quedan sin perdida. El aviso de contexto del autor sube hasta 32.768 tokens en vLLM (`--max-model-len 32768`).

Es relevante ahora porque reduce el peso a 9,36 GB (frente a un BF16 de referencia) con una degradacion medida y publicada: KL media de 0,02257 y una tasa de acuerdo top-1 con BF16 del 93,39% en ventanas de 512 tokens. El campo de parametros de la ficha de Hugging Face esta sin verificar y no debe usarse para inferir tamano de pesos ni VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador de vision + decodificador de texto Qwen3.5); no disponible si usa MoE o atencion hibrida |
| Parametros totales | no disponible (el recuento de parametros del repo esta sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens configurados y validados en vLLM; no disponible el maximo oficial del modelo base |
| Tipos de cuantizacion | ModelOpt NVFP4 (FP4 E2M1 agrupado en grupos de 16), W4A16 en el checkpoint (sin escalas de activacion); etiquetas de peso "4-bit" y "8-bit"; variantes alternativas del autor en GGUF, MLX-8bit, MLX-6bit, MLX-4bit, MLX-3bit y Tenstorrent-Tensix |
| Idiomas soportados | no disponible (el corpus de calibracion se describe como bilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 9,4 GB, 9,36 GB de pesos segun el autor) |

## Arquitectura y entrenamiento

El modelo hereda dos torres: un codificador de vision con 333 tensores y un decodificador de texto de 32 capas con 248 proyecciones lineales, mas 15 tensores MTP (multi-token prediction) y normas de atencion lineal en FP32 que se mantienen sin cuantizar. Toda la cuantizacion se aplica al decodificador de texto en los pesos de las proyecciones lineales; el rango dinamico de activaciones no se modifica (W4A16). El checkpoint actual tampoco incluye escalas de activacion y las capas que vLLM fusiona comparten una unica escala, lo que evita el coste de recalibrarlas al servir.

La cuantizacion se realizo con OBS/GPTQ sobre un corpus de calibracion bilingue, usando el flujo de ModelOpt NVFP4 E2M1. El autor no documenta el volumen de tokens de calibracion, el detalle del dataset ni el proceso de entrenamiento del modelo base; tampoco menciona fases de RLHF o DPO. Como innovacion tecnica destacable, el repo incluye una comparacion de perdida de precision por tamano de archivo (divergencia KL media y acuerdo top-1 frente a BF16) que permite elegir entre variantes NVFP4, GGUF y MLX segun los requisitos de memoria.

## Capacidades

- Generacion de texto conversacional y razonamiento, heredado de Qwen3.5-9B; incluye soporte de modo "thinking" mediante etiquetas think, aunque el autor no lo documenta en esta model card.
- Razonamiento multimodal imagen-texto: el pipeline declarado es `image-text-to-text` y el codificador de vision se mantiene intacto.
- Respuestas a preguntas sobre imagenes, conteo/lectura de numeros y relacion de formas; el autor mide 20 de 20 pares de formas correctos y 10 de 20 numeros correctos (BF16: 20 y 9).
- Capacidades de codigo y matematicas del modelo base: no disponibles de forma explicita en la informacion proporcionada.
- Tool calling / function calling y comportamiento agente: no disponibles como datos verificados en la informacion proporcionada (las etiquetas del repo no lo mencionan).
- Capacidades multilingues: no disponibles (el corpus de calibracion es bilingue, pero no se enumeran los idiomas).
- Integracion con vLLM mediante `--quantization modelopt_fp4`, con endpoint compatible (`endpoints_compatible` en las etiquetas del repo).

## Casos de uso

- Servicio de inferencia multimodal en vLLM sobre GPUs NVIDIA: el checkpoint se carga directamente con `--quantization modelopt_fp4 --max-model-len 32768`, sin necesidad de escalas de activacion, lo que simplifica despliegues de imagen-texto de 4 bits.
- Asistente de vision en hardware con memoria compartida GPU-CPU: el autor valida el modelo en una DGX Spark con `--gpu-memory-utilization 0.8` para reservar memoria al host; con 9,36 GB de pesos encaja en entornos donde un BF16 de referencia no lo haria.
- Clasificacion y resumen de documentos escaneados con imagenes: al conservar intacto el codificador de vision y `lm_head`, el modelo puede extraer texto e interpretar figuras en flujos de ingestion documental.
- Analisis de capturas y graficos en paneles internos: sirve para extraer relaciones de formas y cifras de imagenes, con la advertencia medida de 10/20 aciertos en numeros, por lo que conviene verificar cifras criticas.
- Prototipado rapido de agentes conversacionales de largo contexto: con 32.768 tokens configurados en vLLM, se pueden mantener conversaciones multi-turno con el historial completo en un unico prompt sin truncado agresivo.
- Evaluacion comparativa de cuantizaciones: el repo publica BENCHMARKS.md y accuracy-by-size.csv, utiles para elegir entre NVFP4, GGUF y MLX segun la relacion tamano/precision real en este modelo.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente a BF16 (no MMLU, HumanEval ni GSM8K, que no estan disponibles). Las cifras de KL se calculan sobre 80 ventanas de WikiText-2, 39 de chat y 40 retenidas de 512 tokens, con las escalas que aplica vLLM.

| Metric | Valor (calculo y fuente segun el autor) |
|---|---|
| Tamano de pesos (W4A16) | 9,36 GB |
| KL WikiText-2 | 0,02733 |
| KL Chat | 0,01666 |
| KL Held-out | 0,02373 |
| KL Media | 0,02257 |
| Acuerdo top-1 con BF16 | 93,39% |
| Respuestas correctas | 6/7 (BF16: 6/7) |

| Servido en vLLM (DGX Spark) | Redondeo | Perplejidad WikiText-2 | Perplejidad Held-out |
|---|---|---:|---:|
| Xylolabs NVFP4 | solo pesos | 11,9 | 15,0 |
| BF16 | - | 11,6 | 14,8 |

Con activaciones de 4 bits ademas de los pesos, la perplejidad en la DGX Spark subio a 12,2 y 15,5 frente a 11,9 y 15,0. En vision, el autor reporta 20/20 pares de formas correctos y 10/20 numeros correctos (BF16: 20 y 9), y un limite de longitud alcanzado en 7 de 43 preguntas sobre imagenes sin respuesta final (BF16: 2 de 43).

## Requisitos de hardware

- VRAM de pesos: 9,36 GB en NVFP4 W4A16 segun la cifra del autor; el repo ocupa 9,4 GB. La memoria total incluiria KV cache y overhead de vLLM, que no esta cuantificado en la informacion disponible.
- GPUs validadas: NVIDIA DGX Spark, con vLLM 0.35.0rc1.dev499. No se documentan otros modelos de GPU probados.
- Cabe en GPU de consumo: no disponible como dato verificado; el autor no publica mediciones en RTX 4090, 4080 u otras consumer.
- Despliegue: vLLM con `--quantization modelopt_fp4` (unico camino documentado). Para otros runtimes el autor ofrece variantes GGUF (llama.cpp/Ollama), MLX (4/6/8/3 bits), y Tenstorrent-Tensix, pero la cuantizacion NVFP4 de este repo no se declara compatible con ellos.
- Latencia y throughput: no disponibles; solo se documentan perplejidades.
- Memoria compartida: en la DGX Spark se recomienda `--gpu-memory-utilization 0.8` para dejar memoria al CPU.

## Comparativa con modelos similares

| Modelo | Tamano | Formato / cuantizacion | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-NVFP4 | 9,36 GB (pesos) | NVFP4 W4A16, safetensors | KL media 0,02257; top-1 93,39% frente a BF16 | Apache-2.0 | HF, 311 descargas (26-12-2026) |
| Qwen/Qwen3.5-9B (BF16) | no disponible | BF16 | Referencia (perplejidad 11,6/14,8) | Apache-2.0 | HF (modelo base) |
| Xylolabs/Qwen3.5-9B-GGUF | no disponible | GGUF | Datos en BENCHMARKS.md del repo | Apache-2.0 | HF |
| Xylolabs/Qwen3.5-9B-MLX-4bit | no disponible | MLX 4-bit | Datos en BENCHMARKS.md del repo | Apache-2.0 | HF |

No se proporcionan otros modelos comparables externos (por ejemplo, de otros autores) en la informacion disponible.

## Limitaciones y advertencias

- Cuantizacion agresiva: la precision numerica de las proyecciones de texto es de 4 bits; el autor documenta un acuerdo top-1 del 93,39% frente a BF16 y un aumento de perplejidad de 11,6 a 11,9 (WikiText-2) y de 14,8 a 15,0 (held-out). En vision, 7 de 43 preguntas agotan el limite de longitud sin respuesta final (frente a 2 de 43 en BF16) y solo 10 de 20 cifras son correctas.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad o alucinacion; el modelo es un LLM multimodal y conserva el riesgo del base.
- Sesgos: no hay analisis publicado de sesgos en la informacion proporcionada.
- Idiomas: no se enumeran; el corpus de calibracion es bilingue y se desconoce el impacto en idiomas distintos de los calibrados.
- Limitaciones de contexto: 32.768 tokens validados en vLLM, pero no se documenta si la ventana efectiva cae en prompts muy largos ni en el modelo base.
- Licencia: Apache-2.0, que permite uso comercial, pero el autor no publica NOTICE con detalle de obligaciones; consulte LICENSE y NOTICE del repo. El proyecto es independiente y no esta avalado por Tenstorrent Inc.; las palabras Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Advertencia de revision: el autor reemplazo los pesos el 2026-12-23 (escalas compartidas en capas fusionadas, sin escalas de activacion); cualquier despliegue que asuma activaciones cuantizadas de 4 bits debe revisar esa actualizacion.
- El recuento de parametros de la ficha de HF esta sin verificar: no debe usarse para dimensionar VRAM ni comparar con el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Revisión upstream: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3.5-9B-GGUF
- Variante MLX-4bit: https://huggingface.co/Xylolabs/Qwen3.5-9B-MLX-4bit
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Argumentos de cuantizacion de vLLM (documentacion): https://docs.vllm.ai/en/latest/features/quantization/modelopt.html (referencia generica; no viene en la informacion proporcionada)
