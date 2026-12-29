# Xylolabs/Speed-2-Decider-Pro-MLX-4bit

## Resumen

Speed-2-Decider-Pro-MLX-4bit es una conversión cuantizada en formato MLX a 4 bits de Speed-2-Decider-Pro, un modelo Mixture-of-Experts (MoE) ligero desarrollado por Xylolabs (a partir del modelo original de sKT-Ai-Labs) entrenado desde cero para emitir decisiones tipadas: dado un estado y un conjunto de opciones etiquetadas, selecciona la opción óptima junto con probabilidades calibradas.

La versión MLX está pensada para ejecutarse en Apple Silicon mediante la librería ml-explore/mlx-lm. La cuantización emplea group_size=64 y un mapeo sin pérdidas desde la arquitectura Speed2CausalLM a la clase estándar MixtralForCausalLM (con correlación PCC=1.000000), manteniendo embeddings atados y atención en 8 bits y los routers MoE en FP16.

Es relevante ahora porque ofrece una alternativa de ~0,5 GB de pesos para automatizar decisiones discretas (enrutado, clasificación con probabilidades normalizadas, políticas de negocio) en hardware de consumo, con una degradación medible y documentada frente a las variantes 6-bit y 8-bit.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo Mixtral; mapeada desde Speed2CausalLM a MixtralForCausalLM |
| Parámetros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MLX 4-bit con group_size=64; embeddings atados y atención en 8-bit; routers MoE en FP16. Variantes disponibles: 3-bit, 4-bit, 6-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

Speed-2-Decider-Pro es un modelo Mixture-of-Experts entrenado desde cero para decisiones tipadas. El formato de entrada esperado es una instrucción y un estado seguidos de una lista `Options:` con pares etiqueta-descripción, y la salida es la etiqueta de la opción seleccionada. Para obtener probabilidades calibradas, la model card proporciona una función que evalúa la log-verosimilitud de cada etiqueta candidata bajo el mismo prefijo y las normaliza con softmax.

La versión MLX-4bit no es un reentrenamiento, sino una cuantización post-entrenamiento del checkpoint original (commit `e2be3b3df203`) con mapeo sin pérdidas a la implementación estándar de Mixtral de mlx-lm. El proceso de cuantización preserva mayor precisión en componentes sensibles: los embeddings atados y la atención se mantienen en 8 bits y los routers MoE en FP16. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Toma de decisiones tipadas: selecciona una opción de una lista etiquetada dado un estado.
- Probabilidades calibradas por opción mediante normalización de log-verosimilitudes de las etiquetas candidatas.
- Generación de texto conversacional con etiquetas de rol (`### User:` / `### Assistant:`).
- Enrutado y clasificación multiclase con etiquetas y descripciones arbitrarias definidas en el prompt.
- Ejecución nativa en Apple Silicon vía MLX y mlx-lm.
- No se documentan capacidades de tool calling, agentes multi-paso, matemáticas, visión ni audio en la información disponible.

## Casos de uso

- Enrutado de tickets de soporte: pasar el mensaje del cliente como estado y equipos como opciones (`billing`, `shipping`, `technical`) para obtener asignación y probabilidades; la model card muestra un ejemplo concreto con salida 0.56/0.29/0.15.
- Decisión de políticas de negocio (por ejemplo, aprobar o denegar un reembolso con opciones `true`/`false`): el formato `Options:` con etiquetas booleanas está contemplado en el quickstart oficial.
- Clasificación con umbral de confianza: usar las probabilidades normalizadas para derivar a revisión humana cuando ninguna opción supere un umbral, aprovechando la calibración.
- Agentes decisores en dispositivos locales: integrar el modelo como "decider" de un pipeline mayor en un Mac con Apple Silicon, donde el peso de 0,491 GB permite cargarlo junto a otros componentes sin competir por memoria.
- Enrutado de consultas en aplicaciones de chat: seleccionar entre bases de conocimiento, herramientas o modelos especializados antes de invocar el sistema correspondiente.
- Prototipado rápido en portátiles: validar prompts de decisión y el formato de opciones con `mlx_lm.generate` sin necesidad de GPU dedicada.
- Evaluación comparativa de cuantizaciones: usar la tabla de precisión publicada (KL, top-1, acierto en 64 prompts) para elegir entre 3, 4, 6 u 8 bits según presupuesto de memoria.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Publica métricas internas de fidelidad de la cuantización frente al modelo original:

| Cuantización | Pesos (GB) | KL media | Top-1 medio | Decisión en 64 prompts |
|---|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 0,416 | 0,047158 | 81,77% | 52/64 (81,2%) |
| Xylolabs MLX 4-bit | 0,491 | 0,027540 | 86,58% | 57/64 (89,1%) |
| Xylolabs MLX 6-bit | 0,642 | 0,017639 | 89,24% | 58/64 (90,6%) |
| Xylolabs MLX 8-bit | 0,793 | 0,017214 | 89,43% | 58/64 (90,6%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Advertencia del autor: las variantes por debajo de 4,5 bpw están pensadas para entornos con memoria limitada.

## Requisitos de hardware

- Tamaño del repo: 0,5 GB; pesos de la variante 4-bit: 0,491 GB. El recuento de parámetros no está verificado, por lo que no se infiere VRAM a partir de él.
- Ejecución nativa en Apple Silicon mediante mlx-lm; el tamaño de pesos cabe con holgura en memoria unificada de cualquier Mac con silicio de Apple reciente.
- GPU recomendadas: no aplica de forma directa; la librería MLX corre en Apple Silicon, no en CUDA. Para CUDA, el autor publica variantes GGUF y NVFP4 del mismo modelo.
- Cabe en hardware de consumo con memoria unificada: el peso de 0,491 GB es inferior a 1 GB.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate`), Model Zoo de Xylolabs; existen builds GGUF y NVFP4 para otros entornos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La información disponible no incluye modelos comparables de terceros. La comparación posible es entre las cuantizaciones del mismo modelo:

| Variante | Pesos (GB) | KL media | Top-1 | Licencia | Formato |
|---|---:|---:|---:|---|---|
| MLX 3-bit | 0,416 | 0,047158 | 81,77% | Apache 2.0 | safetensors (MLX) |
| MLX 4-bit (esta) | 0,491 | 0,027540 | 86,58% | Apache 2.0 | safetensors (MLX) |
| MLX 6-bit | 0,642 | 0,017639 | 89,24% | Apache 2.0 | safetensors (MLX) |
| MLX 8-bit | 0,793 | 0,017214 | 89,43% | Apache 2.0 | safetensors (MLX) |
| GGUF | no disponible | no disponible | no disponible | Apache 2.0 | GGUF |
| NVFP4 | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- Modelo especializado en decisiones sobre opciones predefinidas; no está pensado como chat generalista ni como generador de texto libre extenso.
- Rendimiento dependiente del formato: el prompt debe respetar la estructura de etiquetas de rol y `Options:` con descripciones.
- La cuantización 4-bit pierde precisión: top-1 de 86,58% frente a 89,43% en 8-bit y acierto en decisión de 89,1% frente a 90,6%.
- No se documentan sesgos, composición del dataset ni idiomas de entrenamiento; el soporte multilingüe no está confirmado.
- No se dispone de longitud de contexto documentada, lo que limita estimar el máximo de opciones o de estado soportado.
- Riesgo de alucinación en la etiqueta seleccionada si ninguna opción se ajusta al estado; se recomienda usar las probabilidades calibradas con umbrales.
- Licencia Apache 2.0: uso comercial permitido con atribución; se debe conservar la nota de copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.
- La model card indica que el recuento de parámetros del repo no está verificado y no debe inferirse de él.
- Dependencia de Apple Silicon para este build; para producción en CUDA se requieren GGUF o NVFP4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-4bit
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Variante 3-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-8bit
- Variante GGUF: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-NVFP4
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/speed-2-decider-pro-mlx-4bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-4bit/blob/main/BENCHMARKS.md
