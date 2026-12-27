# Xylolabs/Phi-4-mini-instruct-NVFP4

## Resumen

Phi-4-mini-instruct-NVFP4 es una cuantización en formato NVFP4 (4 bits en pesos) del modelo microsoft/Phi-4-mini-instruct, publicada por Xylolabs y pensada para su despliegue en vLLM. El modelo base es un transformer ligero de la familia Phi-4 con 128K tokens de ventana de contexto, entrenado sobre datos sintéticos y webs públicas filtradas con énfasis en razonamiento matemático y lógico, y afinado mediante supervisión y DPO para seguir instrucciones y hacer function calling.

La variante NVFP4 mantiene los pesos de las 128 capas de atención y MLP en 4 bits y deja los embeddings (que también actúan como capa de salida) en BF16. El resultado es un repositorio de 3,1 GB que, según la model card, arranca con vLLM 0.34.0 en una única NVIDIA DGX Spark usando `--quantization modelopt_fp4`, lo que permite servir el modelo en hardware de borde o escritorio con memoria limitada.

Es relevante ahora porque demuestra que la cuantización a 4 bits con solo pesos (W4A16) puede preservar un acuerdo top-1 del 88,18% con BF16 y una divergencia KL media de 0,06835, con una perplejidad en WikiText-2 de 14,8 frente a 14,1 del modelo en BF16, lo que facilita despliegues de bajo coste sin renunciar demasiado a la calidad del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Phi-4, tag `phi3`) con 128 capas de atención y MLP cuantizadas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128K tokens (según el modelo base) |
| Tipos de cuantizacion | NVFP4 (W4A16, pesos de 4 bits, activaciones en BF16; embeddings en BF16) |
| Idiomas soportados | no disponibles (el modelo base declara uso multilingüe) |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint `cfbefacb` de microsoft/Phi-4-mini-instruct. Las 128 capas de atención y MLP llevan pesos de 4 bits generados con NVIDIA ModelOpt (`modelopt_fp4`), mientras que la capa de embeddings, que se reutiliza como cabeza de salida (tied embeddings), permanece en BF16. La cuantización es de solo pesos: la model card advierte de que, si además se usan activaciones de 4 bits, la perplejidad en la DGX Spark sube a 16,3 (WikiText-2) y 27,1 (held-out) frente a 14,8 y 25,0 con pesos redondeados únicamente.

El modelo base se entrenó con datos sintéticos y web pública filtrada, con foco en datos densos en razonamiento, y dispone de una ventana de contexto de 128K tokens. Tras el preentrenamiento recibió ajuste supervisado (SFT) y optimización por preferencias directas (DPO) para mejorar la adherencia a instrucciones, el function calling y las medidas de seguridad. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto conversacional en inglés y multilingüe según el modelo base.
- Razonamiento matemático y lógico, con especial énfasis en tareas de varios pasos.
- Soporte de function calling y tool calling, heredado del ajuste del modelo base.
- Adecuado para escenarios de agentes y cadenas de razonamiento de varios pasos por su ventana de 128K.
- Instrucciones multi-turno en chats; la model card evalúa el acuerdo con BF16 sobre ventanas de chat.
- Sin capacidades multimodales (no es la variante multimodal de Phi-4).
- Compatible con Text Generation Inference y endpoints compatibles según los tags del repositorio.
- Inferencia cuantizada compatible con vLLM usando el backend `modelopt_fp4`.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones de varios turnos con mucho historial gracias a los 128K tokens de contexto del modelo base, y su tamaño cuantizado abarata servir la sesión en GPUs modestas.
- Generación de código en producción: el soporte de function calling permite integrarlo en pipelines de CI/CD para revisar diffs, sugerir parches o llamar a herramientas internas.
- Razonamiento matemático en tutores educativos: el foco del modelo base en datos de razonamiento lo hace útil para explicar paso a paso problemas de álgebra y probabilidad en entornos escolares.
- Asistentes locales en escritorio o borde: con 3,1 GB de pesos y ejecución en una DGX Spark cabe en un mini-PC con GPU NVIDIA Blackwell, útil para aplicaciones off-line con privacidad de datos.
- Extracción de información estructurada: el function calling y la instrucción afinada permiten convertir texto libre en JSON validado por esquemas.
- Agentes de automatización de tareas: cadenas de razonamiento de varios pasos con 128K de contexto permiten mantener el estado de tareas largas de automatización.
- Evaluación comparativa de cuantizaciones: los ficheros BENCHMARKS.md y accuracy-by-size.csv sirven para decidir qué nivel de cuantización usar en producción según presupuesto de memoria.

## Benchmarks y rendimiento

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 3,04 GB | 0,06014 | 0,08676 | 0,05814 | 0,06835 | 88,18% | 6/7 (BF16 6/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 14,8 | 25,0 |
| BF16, NVIDIA DGX Spark | — | 14,1 | 24,0 |

Las métricas de KL y top-1 se calculan sobre 80 ventanas de WikiText-2, 38 de chat y 40 held-out, todas de 512 tokens. Si se activan además 4 bits en las activaciones, la perplejidad sube a 16,3 (WikiText-2) y 27,1 (held-out). No se aportan resultados de benchmarks clásicos como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 3,1 GB de pesos en NVFP4, más overhead de KV cache; con contexto corto debería caber en GPUs con 8 GB de VRAM.
- GPU compatibles: NVIDIA DGX Spark (GB10, arquitectura Blackwell) es la plataforma validada en la model card; el soporte NVFP4 requiere GPUs NVIDIA Blackwell (B100, B200, RTX 50xx) para kernels nativos.
- En GPUs no Blackwell (A100, H100, RTX 4090) vLLM probablemente no aplique los kernels NVFP4 y será necesario recurrir a otra cuantización (por ejemplo, FP8 o INT4 AWQ/GPTQ) del mismo modelo base.
- Opciones de despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4 --gpu-memory-utilization 0.8`; el soporte en llama.cpp, Ollama o TGI no está verificado en la información disponible.
- Latencia y throughput: no disponibles; solo se indica que el modelo arranca y se sirve en una única DGX Spark.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-instruct-NVFP4 | no disponible (base Phi-4-mini-instruct) | 128K | Perplejidad 14,8 (WikiText-2) en DGX Spark; top-1 88,18% frente a BF16 | MIT | Hugging Face, requiere vLLM 0.34.0 |
| microsoft/Phi-4-mini-instruct (BF16) | no disponible | 128K | Perplejidad 14,1 (WikiText-2) en DGX Spark | MIT | Hugging Face |
| Otras cuantizaciones del modelo base (p. ej. 8 bits ModelOpt) | no disponible | 128K | La model card enlaza `accuracy-by-size.csv` con datos comparativos | MIT | Hugging Face |

La comparativa directa con otros modelos del mismo tamaño (Gemma 3 4B, Qwen 2.5 3B, Llama 3.2 3B) no está disponible en la información suministrada.

## Limitaciones y advertencias

- La cuantización introduce una pérdida medible de calidad frente a BF16: top-1 del 88,18% y KL media de 0,06835 sobre las ventanas evaluadas; conviene validar en la tarea final antes de producción.
- La model card advierte de que activar 4 bits en activaciones degrada la perplejidad (16,3 y 27,1), por lo que debe mantenerse la configuración W4A16 validada.
- Al ser un derivado cuantizado del modelo base, hereda sus sesgos y riesgos de alucinación; no hay evaluación de sesgos específica de la versión NVFP4.
- El soporte NVFP4 depende de vLLM 0.34.0 o superior y de GPUs NVIDIA Blackwell; en otras plataformas no funciona el backend `modelopt_fp4`.
- La model card del modelo base aclara que no ha sido evaluado para todos los usos; los usuarios deben valorar precisión, seguridad y equidad por caso de uso.
- La licencia MIT permite uso comercial, pero Microsoft mantiene avisos de terceros en NOTICE.md que deben conservarse en la redistribución.
- El repositorio no especifica la lista de idiomas soportados; el modelo base declara uso multilingüe pero con rendimiento desigual entre idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-NVFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Paper técnico: https://huggingface.co/papers/2503.01743
- Blog de Microsoft: https://aka.ms/phi4-feb2025
- Phi Cookbook: https://github.com/microsoft/PhiCookBook
- Phi Portal: https://azure.microsoft.com/en-us/products/phi
- Repositorio Tensix BFP GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Demo en Azure: https://aka.ms/phi-4-mini/azure
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/microsoft/phi-4-mini
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-NVFP4/resolve/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-NVFP4/resolve/main/accuracy-by-size.csv
