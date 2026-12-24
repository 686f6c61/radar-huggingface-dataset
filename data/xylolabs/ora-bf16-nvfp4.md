# Xylolabs/Ora-BF16-NVFP4

## Resumen
Ora-BF16-NVFP4 es una versión cuantizada en NVFP4 (FP4 E2M1) del modelo Amazon-FAR/Ora-BF16, un modelo de visión-lenguaje-acción (VLA) de 9B parámetros orientado a robótica que razona en texto y controla dos brazos robóticos a 30 Hz. La cuantización la ha realizado Xylolabs (revisión base `88b958391a`) con ModelOpt de NVIDIA, y está pensada para despliegue en inferencia acelerada sobre GPU con soporte FP4, como Blackwell o NVIDIA DGX Spark. El modelo base Ora-BF16 se apoya en Qwen3.5-9B y conserva el procesador de cámara, el tokenizador de texto y el tokenizador de acciones robóticas. Su relevancia es actual: reduce el peso de los pesos a 8.94 GB sin reentrenar el modelo, manteniendo un acuerdo top-1 del 91.58% frente al BF16 de referencia y permitiendo servir el modelo con vLLM mediante el backend `modelopt_fp4` con una ventana declarada de 32768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (decoder de texto) + encoder de visión + tokenizador de acciones para control robótico (VLA) |
| Parametros totales | 9B (según la model card del modelo base); no se ha verificado el recuento de parámetros del repo cuantizado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens en el comando de servicio vLLM documentado |
| Tipos de cuantizacion | NVFP4 / FP4 E2M1, grupo 16, con `weight`, `weight_scale` y `weight_scale_2` (ModelOpt); 248 proyecciones lineales del decoder en 32 capas cuantizadas; pesos de visión, embeddings, lm_head y normas en BF16/no modificados |
| Idiomas soportados | no disponible (el corpus de calibración es multilingüe, código y chat, sin lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (quantized con ModelOpt), librería transformers; 8.94 GB servido en vLLM, 9.1 GB de tamaño de repo |

## Arquitectura y entrenamiento
El modelo cuantizado deriva de Amazon-FAR/Ora-BF16, un policy VLA de 9B basado en Qwen3.5-9B, con decoder de texto de 32 capas (248 proyecciones lineales cuantizadas), encoder de visión (333 tensores en el modelo base, no cuantizados) y un tokenizador de acciones para controlar dos brazos robóticos a 30 Hz. La model card del modelo base indica que el policy se exportó en BF16 sin cuantización, y que el paper, el código de entrenamiento y la infraestructura de RL están "coming soon"; no se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO.

La cuantización NVFP4 de Xylolabs se calibró sobre un corpus de 128 ventanas de 512 tokens (texto multilingüe, código y chat) sin solapamiento con los conjuntos de evaluación. La revisión indicada en la card menciona que, al fusionar capas en vLLM, se compartió una única escala y se eliminaron las escalas de activación porque el redondeo de activaciones penalizaba la exactitud en GPU Blackwell; por eso los pesos servidos son de tipo W4A16 (pesos en 4 bits, activaciones en BF16).

## Capacidades
- Generación de texto, razonamiento y conversación multilingüe.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- Control robótico tipo VLA: acción de dos brazos a 30 Hz con tokenizador de acciones propio.
- Integración con vLLM vía `--quantization modelopt_fp4`.
- Capacidades de agente, tool calling, visión de documento o audio: no disponibles en la información suministrada.

## Casos de uso
- Control de brazos robóticos en tiempo real: el modelo genera acciones a 30 Hz y recibe imagen de cámara y texto de instrucción; la cuantización NVFP4 reduce el tamaño para operar en dispositivos con GPU Blackwell.
- Investigación en robótica con despliegue en DGX Spark: la card muestra arranque verificado en una NVIDIA DGX Spark con vLLM 0.35.0rc1.dev499, lo que facilitaría prototipos de laboratorio.
- Comparativa de cuantización para VLA: este checkpoin­t sirve como referencia de trade-off exactitud/tamaño (mean KL 0.03029, top-1 91.58%) frente al BF16 original.
- Evaluación de políticas robóticas de visión-lenguaje-acción en entornos simulados o bancos de pruebas: el pipeline `image-text-to-text` permite usar el modelo como policy condicionada por imagen y texto.
- Despliegue en servicios endpoint-compatible: los tags incluyen `endpoints_compatible`, por lo que se podría exponer como servicio HTTP de inferencia para aplicaciones de robótica.
- Benchmarking de cuantización de modelos Qwen3.5: sirve para validar el backend `modelopt_fp4` de vLLM en arquitecturas transformer de 9B.

## Benchmarks y rendimiento

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 8.94 GB | 0.03203 | 0.03210 | 0.02674 | 0.03029 | 91.58% | 6/7 (BF16 6/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad Held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 22.6 | 696.3 |
| BF16, NVIDIA DGX Spark | — | 22.3 | 681.0 |

La card indica además que con activaciones también en 4 bits la perplejidad fue 22.5 y 730.6 en DGX Spark en lugar de 22.6 y 696.3. No se publican MMLU, HumanEval, GSM8K ni benchmarks de robótica en la información suministrada.

## Requisitos de hardware
- VRAM estimada para inferencia: el repo pesa 9.1 GB y la card informa de 8.94 GB servido en vLLM; a eso se le debe sumar el contexto KV y la carga del runtime.
- GPU recomendadas: NVIDIA DGX Spark (única plataforma verificada en la card), presumiblemente otras GPU Blackwell con soporte NVFP4.
- GPU consumer: no disponible; no se confirma compatibilidad con RTX consumer.
- Despliegue: vLLM con `--quantization modelopt_fp4 --max-model-len 32768`; otros runtimes (llama.cpp, Ollama, TGI) no están documentados en la información disponible.
- Latencia y throughput: no se proporcionan cifras de latencia ni tokens/s; la card indica que el modelo base controla dos brazos a 30 Hz, pero no de forma cuantificada para esta versión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Xylolabs/Ora-BF16-NVFP4 | 9B (base) | 32768 | NVFP4 W4A16 | Apache 2.0 | Mean KL 0.03029, top-1 91.58%, ppl 22.6 / 696.3 |
| Amazon-FAR/Ora-BF16 | 9B | no disponible | BF16 | Apache 2.0 | ppl 22.3 / 681.0 en DGX Spark |
| Qwen/Qwen3.5-9B | 9B (base) | no disponible | BF16 | no disponible | no disponible (modelo base en el que se inspira Ora) |

No se han encontrado otros modelos VLA de 9B comparables en la información suministrada.

## Limitaciones y advertencias
- La cuantización a NVFP4 introduce degradaciones de perplejidad: 22.6 frente a 22.3 en WikiText-2 y 696.3 frente a 681.0 en held-out, con un top-1 de acuerdo del 91.58% (no es 100% equivalente al BF16).
- No están documentados sesgos, riesgos de alucinación ni evaluaciones de seguridad del modelo.
- El modelo base remite a un paper y a un repositorio de entrenamiento "coming soon", por lo que no hay información de datos de entrenamiento ni de RL posterior.
- Licencia Apache 2.0 permisiva para uso comercial, pero el uso robótico exige validación adicional de seguridad (no se documenta evaluación física).
- La versión de vLLM recomendada (`main`/0.35.0rc1.dev499) es de desarrollo, no estable; la card advierte de correcciones recientes en la configuración.
- El número de descargas (85) y likes (0) sugieren poca validación comunitaria hasta la fecha.

## Enlaces
- https://huggingface.co/Xylolabs/Ora-BF16-NVFP4
- https://huggingface.co/Amazon-FAR/Ora-BF16
- https://github.com/amazon-far/Ora
- https://ora-omni.github.io
- https://huggingface.co/spaces/Amazon-FAR/Ora
- https://github.com/XylolabsInc/tensix-bfp-gptq
- https://huggingface.co/Qwen/Qwen3.5-9B
- https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- https://huggingface.co/Xylolabs/Ora-BF16-NVFP4/blob/main/BENCHMARKS.md
- https://huggingface.co/Xylolabs/Ora-BF16-NVFP4/blob/main/accuracy-by-size.csv
