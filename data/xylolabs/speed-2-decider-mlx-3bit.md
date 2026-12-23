# Xylolabs/Speed-2-Decider-MLX-3bit

## Resumen

Speed-2-Decider-MLX-3bit es una cuantización en 3 bits (group size 64) para Apple Silicon mediante la librería MLX del modelo base sKT-Ai-Labs/Speed-2-Decider, desarrollado por Xylolabs Inc. y el autor Jiyong Youn (hletrd). El modelo original es un Mixture-of-Experts (MoE) ligero entrenado desde cero para un propósito muy específico: tomar decisiones tipadas (typed decisions). Dado un estado o contexto y un conjunto de opciones etiquetadas, el modelo selecciona la opción óptima y devuelve probabilidades calibradas sobre cada alternativa.

La relevancia de esta variante concreta radica en su tamaño: los pesos del repositorio ocupan 0,4 GB, lo que permite ejecutar un modelo MoE con capacidades de decisión en equipos con memoria muy limitada, incluidos portátiles con Apple Silicon. La cuantización se realizó mapeando de forma sin pérdidas la arquitectura original `Speed2CausalLM` a la clase estándar `MixtralForCausalLM` (PCC = 1,000000), manteniendo los embeddings atados y la atención en 8 bits y los routers MoE en FP16 para preservar la calidad de enrutamiento.

El modelo está pensado para casos de uso donde se requiere una decisión discreta y explicable (clasificación, enrutamiento, selección de acciones en agentes) en lugar de generación libre de texto, y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), mapeada a `MixtralForCausalLM` |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 3 bits (group_size=64); embeddings atados y atención en 8 bits; routers MoE en FP16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 0,416 GB |

## Arquitectura y entrenamiento

El modelo base Speed-2-Decider es un Mixture-of-Experts entrenado desde cero por sKT-Ai-Labs para decisiones tipadas. La variante MLX-3bit conserva la topología MoE del original, pero remapea la clase `Speed2CausalLM` a `MixtralForCausalLM` de forma sin pérdidas (PCC = 1,000000), lo que permite ejecutarlo con `mlx-lm` sin código personalizado. La cuantización aplica 3 bits con `group_size=64` a los pesos de las capas, mientras que los embeddings atados y las proyecciones de atención se mantienen en 8 bits y los routers MoE en FP16, una decisión de diseño orientada a no degradar la selección de expertos.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La model card sí documenta métricas de fidelidad de la cuantización: divergencia KL media de 0,045838 y acuerdo top-1 medio del 81,67 % frente al modelo original, con un 53/64 (82,8 %) de decisiones correctas en un conjunto de 64 prompts.

## Capacidades

- Toma de decisiones tipadas: dado un estado y una lista de opciones etiquetadas, selecciona la mejor opción.
- Cálculo de probabilidades calibradas sobre todas las opciones candidatas (función `decide` documentada en la model card).
- Generación de texto condicionada a un formato de prompt específico (`### User:` / `### Assistant:`).
- Enrutamiento y clasificación de entradas hacia categorías predefinidas.
- Integración con `mlx-lm` para ejecución en Apple Silicon.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el mensaje del cliente y una lista de equipos (facturación, envíos, técnico) y devuelve la opción con mayor probabilidad, integrándose en un sistema de triaje automático.
- Selección de acciones en agentes: en un bucle de agente, el modelo elige la siguiente acción entre un conjunto finito de herramientas o comandos disponibles, con probabilidades que permiten aplicar umbrales de confianza.
- Clasificación binaria y multietiqueta en pipelines de datos: decisiones del tipo `true`/`false` o categorías cerradas sobre registros estructurados, aprovechando el formato de opciones etiquetadas.
- Moderación de contenido: evaluar si un texto cumple o infringe una política concreta, devolviendo la decisión y la probabilidad asociada para escalar casos dudosos.
- Sistemas de recomendación discreta: elegir entre un conjunto pequeño de productos, planes o rutas según el estado del usuario, con probabilidades calibradas para ordenar alternativas.
- Ejecución en portátiles Apple Silicon: al ocupar 0,416 GB de pesos, el modelo puede desplegarse en equipos con memoria unificada reducida para prototipado, demos locales o aplicaciones de escritorio con decisiones en tiempo real.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente al modelo base, no benchmarks estándar (MMLU, HumanEval, GSM8K).

| Build | Pesos (GB) | KL media | Top-1 medio | Decisión en 64 prompts |
|---|---:|---:|---:|---:|
| MLX-3bit | 0,416 | 0,045838 | 81,67 % | 53/64 (82,8 %) |
| MLX-4bit | 0,491 | 0,024807 | 87,34 % | 58/64 (90,6 %) |
| MLX-6bit | 0,642 | 0,015532 | 90,19 % | 59/64 (92,2 %) |
| MLX-8bit | 0,793 | 0,014588 | 90,58 % | 60/64 (93,8 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 0,4 GB de pesos en 3 bits; con overhead de ejecución de MLX, cabe holgadamente en menos de 1 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No está diseñado para GPU NVIDIA en este formato; para CUDA existen las variantes GGUF y NVFP4 del mismo autor.
- Cabe en GPU consumer: sí, en cualquier Mac con Apple Silicon; también en GPUs de gama baja si se usa la variante GGUF con llama.cpp.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), y para otros formatos llama.cpp/Ollama (GGUF) o vLLM/TGI con la variante NVFP4.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Speed-2-Decider-MLX-3bit | no disponible (MoE) | no disponible | KL 0,0458; top-1 81,67 % | Apache 2.0 | MLX (Apple Silicon) |
| Speed-2-Decider-MLX-4bit | no disponible (MoE) | no disponible | KL 0,0248; top-1 87,34 % | Apache 2.0 | MLX (Apple Silicon) |
| Speed-2-Decider-MLX-8bit | no disponible (MoE) | no disponible | KL 0,0146; top-1 90,58 % | Apache 2.0 | MLX (Apple Silicon) |
| Speed-2-Decider (base) | no disponible (MoE) | no disponible | referencia | Apache 2.0 | Transformers (CUDA) |

No se dispone de datos de modelos externos comparables de la misma categoría (decisión tipada con MoE ligero) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en decisiones tipadas; no es un modelo de propósito general y su rendimiento en generación libre de texto no está documentado.
- La cuantización a 3 bits introduce una degradación medible: el acuerdo top-1 baja al 81,67 % frente al 90,58 % de la versión de 8 bits, y la tasa de decisión correcta en 64 prompts cae al 82,8 % frente al 93,8 %. El propio autor la etiqueta como "below 4.5 bpw; intended for memory-limited setups".
- Riesgo de alucinación en la selección de opciones: si las opciones no cubren el caso real, el modelo forzará una elección entre las disponibles.
- No se documentan sesgos conocidos ni cobertura de idiomas; la model card solo muestra ejemplos en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base sKT-Ai-Labs/Speed-2-Decider.
- El formato MLX solo es ejecutable en Apple Silicon; para otros entornos hay que usar las variantes GGUF o NVFP4.
- La longitud de contexto no está especificada, lo que limita el diseño de prompts largos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-MLX-3bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider
- Variante GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-NVFP4
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-mlx-3bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
