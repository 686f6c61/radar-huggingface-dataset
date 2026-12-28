# Xylolabs/LFM2.5-8B-A1B-NVFP4

## Resumen

LFM2.5-8B-A1B-NVFP4 es una cuantización NVFP4 (pesos de 4 bits, activaciones de 16 bits) del modelo LiquidAI/LFM2.5-8B-A1B, publicada por Xylolabs para su uso con vLLM. El modelo original es un Mixture of Experts híbrido de Liquid AI con 8,3 B de parámetros totales y 1,5 B activos, disenado para despliegue en dispositivo y asistencia en flujo agéntico. La cuantización reduce el peso del checkpoint a 5,14 GB, lo que permite servirlo en GPU de 12 GB.

Esta variante mantiene la arquitectura lfm2_moe del modelo base: 24 capas (18 de convolución doblemente condicionada y 6 de atención GQA), ventana de contexto de 128 000 tokens y un presupuesto de entrenamiento de 38 billones de tokens. El checkpoint se publica en formato safetensors con cuantización NVFP4 generada mediante ModelOpt: 2 178 matrices de atención, convolución, MLP y expertos en 4 bits, mientras que embeddings, capa de salida, convoluciones depthwise y los 22 routers de expertos permanecen en BF16.

La relevancia de esta ficha es práctica: ofrece una ruta de despliegue del modelo en vLLM 0.34.0 con un único nodo NVIDIA DGX Spark, con datos de degradación medidos frente al original BF16 (KL media de 0,13217 y 83,99 % de acuerdo top-1) y requisitos de memoria documentados.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM2.5 híbrida MoE (lfm2_moe): 18 capas de convolución doblemente condicionada + 6 capas GQA |
| Parámetros totales | 8,3 B (modelo base) |
| Parámetros activos | 1,5 B |
| Longitud de contexto | 128 000 tokens (modelo base); la model card de la cuantización documenta 32K de KV cache como referencia de memoria |
| Tipos de cuantización | NVFP4 W4A16 (pesos de 4 bits, activaciones de 16 bits) mediante ModelOpt; los embeddings, la capa de salida, las convoluciones depthwise y los 22 routers de expertos se mantienen en BF16 |
| Idiomas soportados | Inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués y español (datos del modelo base; la metadata de la cuantización no los declara) |
| Licencia | LFM Open License v1.0 (no cubre uso comercial por entidades legales, incluidas afiliadas, con ingresos anuales de 10 millones de USD o más) |
| Formato de pesos | safetensors (repo de 5,2 GB; pesos NVFP4 de 5,14 GB) |

## Arquitectura y entrenamiento

El modelo base combina 18 capas de convolución doblemente condicionada con 6 capas de atención grouped-query (GQA) en una configuración MoE de 8,3 B de parámetros totales y 1,5 B activos. La capa de embeddings y la de salida están compartidas y el vocabulario es de 128 000 tokens. El entrenamiento del modelo original consumió 38 billones de tokens y se optimizó posteriormente con refuerzo (reasoning tuning) para instrucciones y tareas agénticas; la model card de la cuantización no detalla la composición del dataset ni los métodos de alineamiento concretos (RLHF, DPO u otros).

La cuantización se ha realizado con ModelOpt en formato NVFP4 y afecta a 2 178 matrices de atención, convolución, MLP y expertos. Un detalle técnico relevante: la variante con activaciones también en 4 bits empeora la degradación (KL media 0,27155 y perplejidad en held-out 34,4 frente a 31,9), por lo que Xylolabs publica únicamente el archivo W4A16. Los 22 routers de expertos se dejan en precisión completa para no perturbar la asignación de tokens.

## Capacidades

- Generación de texto conversacional e instrucciones complejas, con ajuste de razonamiento (reasoning-tuned).
- Encadenado de tool calls y function calling para flujos agénticos multi-paso.
- Razonamiento de múltiples pasos en contexto largo de hasta 128 000 tokens.
- Multilingüe en 10 idiomas, incluido español.
- Modelo exclusivamente de texto: no dispone de visión ni audio.
- No se documentan capacidades de «thinking mode» con etiquetas think en la información disponible.

## Casos de uso

- Asistente personal en dispositivo: el modelo puede ejecutarse sobre una GPU de 12 GB o, en su formato GGUF del modelo base, sobre CPU; encadena llamadas a herramientas y sigue instrucciones complejas sin cruzar peticiones a la nube.
- Agente de automatización de tareas sobre APIs: con 1,5 B de parámetros activos por paso, soporta bucles de tool calling con coste computacional bajo por iteración, adecuado para automatizaciones de larga duración.
- Atención al cliente multilingüe: el checkpoint cubre 10 idiomas y 128 000 tokens de contexto, suficiente para incorporar base de conocimiento y alternar entre idiomas en la misma conversación.
- Procesado de documentos extensos en local: contratos, informes o registros que caben en 128K se procesan en una única ventana, con la ventaja de confidencialidad de un despliegue on-premise.
- Servicio de inferencia en vLLM con cuantización FP4: se lanza con `vllm serve Xylolabs/LFM2.5-8B-A1B-NVFP4 --quantization modelopt_fp4 --gpu-memory-utilization 0.8`, documentado en una única DGX Spark.
- Generación de código asistida: el modelo base está orientado a agentes y seguimiento de instrucciones, por lo que se usa razonablemente en copilotos de código locales, aunque no se han publicado benchmarks específicos de programación para esta cuantización.
- Prototipado rápido en equipos de desarrollo con GPU consumer: al caber en ~12 GB de VRAM, se puede desplegar en portátiles con GPU compatible FP4 sin infraestructura dedicada.

## Benchmarks y rendimiento

Datos de degradación medidos por el autor frente al original BF16 (KL y acuerdo top-1 sobre ventanas de 512 tokens: 80 de WikiText-2, 39 de chat y 40 held-out):

| Métrica | NVFP4 W4A16 | BF16 |
|---|---:|---:|
| Tamaño del checkpoint | 5,14 GB | no disponible |
| KL WikiText-2 | 0,14029 | referencia |
| KL chat | 0,13072 | referencia |
| KL held-out | 0,12551 | referencia |
| KL media | 0,13217 | referencia |
| Acuerdo top-1 | 83,99 % | referencia |
| Perplejidad WikiText-2 (vLLM, DGX Spark, solo pesos) | 45,0 | 43,7 |
| Perplejidad held-out (vLLM, DGX Spark) | 31,9 | 30,3 |

La model card del modelo base menciona resultados en el índice AA-Omniscience de Artificial Analysis, pero no se han publicado cifras concretas de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 5,1 GB y la KV cache para 32K de contexto 0,4 GB. Con el overhead de vLLM (3,3 GB en la prueba del autor), se recomienda una GPU de 12 GB.
- GPU probada: NVIDIA DGX Spark, con vLLM 0.34.0 y `--quantization modelopt_fp4`. No se documentan otras GPU compatibles NVFP4 en la información disponible.
- Cabe en GPU consumer de 12 GB siempre que el kernel FP4 esté soportado; para hardware sin NVFP4, el modelo base ofrece GGUF y ONNX.
- Opciones de despliegue: vLLM (documentado). El modelo base dispone de soporte de día uno para llama.cpp, MLX, vLLM y SGLang, y publicación en GGUF y ONNX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| LFM2.5-8B-A1B-NVFP4 (esta ficha) | 8,3 B totales / 1,5 B activos | 128K (base) | NVFP4 W4A16 | LFM Open License v1.0 | HF, safetensors |
| LiquidAI/LFM2.5-8B-A1B | 8,3 B / 1,5 B activos | 128K | BF16 | LFM Open License v1.0 | HF, modelo base |
| LFM2.5-8B-A1B-GGUF | 8,3 B / 1,5 B activos | 128K | GGUF (varias) | LFM Open License v1.0 | HF |
| LFM2.5-8B-A1B-Base | 8,3 B / 1,5 B activos | 128K | BF16 | LFM Open License v1.0 | HF, preentrenado |

No se dispone de comparativas publicadas frente a otros modelos de la misma clase en la información proporcionada.

## Limitaciones y advertencias

- Degradación medible por cuantización: la perplejidad en WikiText-2 sube de 43,7 a 45,0 y el acuerdo top-1 cae al 83,99 %; en uso sensible a precisión conviene evaluar el modelo base en BF16.
- Requiere kernel NVFP4: la ejecución en vLLM se documenta con `--quantization modelopt_fp4` y GPU DGX Spark; otras GPU o versiones de vLLM pueden no soportarlo.
- Licencia restrictiva: LFM Open License v1.0 excluye el uso comercial por entidades legales (incluidas afiliadas) con ingresos anuales de 10 millones de USD o más. La licencia no se cubre en el checkpoint cuantizado, sino en el archivo `LICENSE` del repo.
- Riesgo de alucinación: el modelo base incluye ajuste de razonamiento, pero no se han publicado métricas de fidelidad en esta cuantización.
- Modelo solo texto: no admite entrada multimodal.
- Sesgos: los datos de entrenamiento (38 billones de tokens) no detallan composición ni mitigaciones de sesgo, por lo que persisten sesgos típicos de corpus web multilingües.
- Dependencia futura del código: la cuantización se atiene a la versión 0.34.0 de vLLM; cambios en el formato NVFP4 o en ModelOpt pueden requerir reconversión.
- Idiomas: la lista de 10 idiomas pertenece al modelo base; la metadata del checkpoint cuantizado no declara idiomas soportados, por lo que conviene verificar el comportamiento multilingüe en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-8B-A1B-NVFP4
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Modelo base preentrenado: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-Base
- GGUF del modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-GGUF
- Blog de Liquid AI sobre LFM2.5-8B-A1B: https://www.liquid.ai/blog/lfm2-5-8b-a1b
- Documentación de LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- Plataforma LEAP: https://leap.liquid.ai/
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
- Repositorio de la herramienta de cuantización (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- vLLM: https://github.com/vllm-project/vllm
- Papers citados en la metadata (arXiv: 2511.23404 y 2607.15232): https://arxiv.org/abs/2511.23404 y https://arxiv.org/abs/2607.15232
- BENCHMARKS.md y accuracy-by-size.csv del repo: https://huggingface.co/Xylolabs/LFM2.5-8B-A1B-NVFP4/blob/main/BENCHMARKS.md y https://huggingface.co/Xylolabs/LFM2.5-8B-A1B-NVFP4/blob/main/accuracy-by-size.csv
