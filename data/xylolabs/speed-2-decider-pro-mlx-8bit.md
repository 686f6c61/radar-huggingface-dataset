# Xylolabs/Speed-2-Decider-Pro-MLX-8bit

## Resumen

Speed-2-Decider-Pro-MLX-8bit es una cuantización en 8 bits (formato MLX, `group_size=64`) del modelo Speed-2-Decider-Pro de sKT-Ai-Labs, publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería ml-explore/mlx-lm. El modelo base es un Mixture-of-Experts (MoE) entrenado desde cero para un propósito muy concreto: tomar decisiones tipadas. Dado un estado o contexto y una lista de opciones etiquetadas (`Options:`), el modelo selecciona la mejor alternativa y, mediante un procedimiento de cálculo de verosimilitudes, devuelve probabilidades calibradas entre todas las candidatas.

La versión publicada mantiene los pesos mapeados de `Speed2CausalLM` a la arquitectura estándar `MixtralForCausalLM` de forma declarada como sin pérdida (PCC = 1.000000), lo que permite cargarlo con las herramientas estándar de MLX sin código personalizado. Los embeddings atados y la atención se mantienen en 8 bits, mientras que los routers del MoE permanecen en FP16 para preservar la precisión de la selección de expertos.

Su relevancia práctica radica en que reduce el peso del modelo a 0,793 GB, permitiendo inferencia local en equipos con Apple Silicon y memoria limitada, con una degradación mínima frente a la versión completa: la model card reporta un KL medio de 0,017214 y un 89,43 % de acuerdo top-1 en su conjunto de evaluación. Es una opción útil para sistemas de enrutamiento, clasificación de intenciones y toma de decisiones estructurada en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), mapeada a `MixtralForCausalLM` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (`group_size=64`); routers MoE en FP16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (biblioteca MLX) |

## Arquitectura y entrenamiento

Speed-2 es un modelo Mixture-of-Experts ligero entrenado desde cero por sKT-Ai-Labs para decisiones tipadas. La arquitectura original (`Speed2CausalLM`) se ha remapeado a la implementación estándar `MixtralForCausalLM` de forma declarada como sin pérdida (`PCC = 1.000000`), de modo que los pesos son compatibles con mlx-lm y con el ecosistema Mixtral sin necesidad de `trust_remote_code` en la variante MLX. En esta cuantización, los embeddings atados y las capas de atención se almacenan en 8 bits con grupo de 64, mientras que los routers del MoE se mantienen en FP16 para no degradar la asignación de tokens a expertos.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se especifica el número de parámetros totales o activos ni la longitud de contexto del modelo base. La evaluación publicada se centra en la fidelidad de la cuantización: KL medio, acuerdo top-1 y acierto en un conjunto de 64 prompts de decisión, comparando las variantes de 3, 4, 6 y 8 bits.

## Capacidades

- Toma de decisiones tipadas: dado un estado y un conjunto de opciones con etiquetas, devuelve la opción óptima.
- Cálculo de probabilidades calibradas entre todas las opciones candidatas mediante comparación de verosimilitudes (el procedimiento está documentado en la model card).
- Generación de texto autoregresiva en formato conversacional (`### User:` / `### Assistant:`).
- Enrutamiento y clasificación de intenciones en flujos de atención al cliente o triaje de tickets.
- Ejecución local en Apple Silicon mediante mlx-lm.
- No se documentan capacidades de tool calling, agentes, visión, audio, matemáticas avanzadas ni multilingüismo.

## Casos de uso

- **Enrutamiento de tickets de soporte**: el modelo recibe el mensaje del cliente como estado y una lista de equipos (facturación, envíos, técnico) como opciones, y devuelve la etiqueta con su probabilidad. Es adecuado porque su entrenamiento específico para decisiones tipadas produce salidas estructuradas directamente consumibles por un sistema de asignación.
- **Clasificación de intenciones en chatbots**: en un pipeline de atención al cliente, se usa para decidir la siguiente acción (pedir más información, escalar, cerrar) a partir del historial, sustituyendo a un clasificador entrenado a medida.
- **Control de flujos automatizados**: en un orquestador de tareas, el modelo decide entre ramas predefinidas (`retry`, `abort`, `escalate`) según el estado del proceso, con probabilidades que permiten aplicar umbrales de confianza.
- **Filtrado y moderación binaria**: con opciones `true`/`false`, sirve para decidir si un contenido cumple una política, aprovechando la salida probabilística para ajustar el umbral de revisión humana.
- **Prototipado en local en macOS**: desarrolladores que trabajan en Mac pueden ejecutar el modelo con `mlx_lm.generate` en 0,793 GB de pesos, lo que permite iterar sobre prompts de decisión sin depender de una GPU en la nube.
- **Evaluación de cuantizaciones**: el propio repositorio incluye comparativas entre 3, 4, 6 y 8 bits, por lo que es un caso de uso real para medir el impacto de la cuantización en tareas de decisión antes de desplegar una variante concreta.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización frente al modelo base, no benchmarks estándar (MMLU, HumanEval, GSM8K):

| Build | Pesos (GB) | KL medio | Top-1 medio | Decision (64 prompts) |
|---|---:|---:|---:|---:|
| MLX-3bit | 0,416 | 0,047158 | 81,77 % | 52/64 (81,2 %) |
| MLX-4bit | 0,491 | 0,027540 | 86,58 % | 57/64 (89,1 %) |
| MLX-6bit | 0,642 | 0,017639 | 89,24 % | 58/64 (90,6 %) |
| **MLX-8bit** | 0,793 | 0,017214 | 89,43 % | 58/64 (90,6 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible.

## Requisitos de hardware

- **VRAM/unified memory estimada**: los pesos ocupan 0,793 GB en 8 bits; con overhead de contexto y activaciones, la inferencia cabe holgadamente en 2 GB de memoria unificada.
- **GPU recomendadas**: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No está pensado para GPU NVIDIA en este formato; para CUDA existen las variantes GGUF y NVFP4 del mismo autor.
- **Consumer GPU**: sí, en cualquier Mac con Apple Silicon; el tamaño de 0,793 GB lo hace viable incluso en configuraciones base de 8 GB de RAM unificada.
- **Opciones de despliegue**: mlx-lm (`mlx_lm.generate --model Xylolabs/Speed-2-Decider-Pro-MLX-8bit`). Para otros entornos, el autor ofrece builds GGUF y NVFP4.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Pesos (GB) | KL medio | Top-1 medio | Licencia | Formato |
|---|---:|---:|---:|---|---|
| Speed-2-Decider-Pro-MLX-8bit | 0,793 | 0,017214 | 89,43 % | apache-2.0 | MLX safetensors |
| Speed-2-Decider-Pro-MLX-6bit | 0,642 | 0,017639 | 89,24 % | apache-2.0 | MLX safetensors |
| Speed-2-Decider-Pro-MLX-4bit | 0,491 | 0,027540 | 86,58 % | apache-2.0 | MLX safetensors |
| Speed-2-Decider-Pro-GGUF | no disponible | no disponible | no disponible | apache-2.0 | GGUF |

No se dispone de datos sobre modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo está diseñado específicamente para decisiones tipadas; fuera de ese formato de prompt su comportamiento no está documentado y puede degradarse.
- No se documentan sesgos conocidos, pero tampoco se ha publicado información sobre la composición del dataset de entrenamiento, lo que impide evaluar riesgos de sesgo.
- Riesgo de alucinación: no evaluado en la información disponible; al tratarse de una tarea de selección entre opciones cerradas, el riesgo se limita a elegir mal la opción, pero el cálculo de probabilidades asume que las etiquetas son mutuamente excluyentes.
- No se conoce la longitud máxima de contexto del modelo base ni el soporte multilingüe; los ejemplos de la model card están en inglés.
- La cuantización de 8 bits introduce una pequeña pérdida de fidelidad (KL medio 0,017214 frente al modelo sin cuantizar), aunque el acierto en decisiones es idéntico al de 6 bits (58/64).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base `sKT-Ai-Labs/Speed-2-Decider-Pro` por si impusiera condiciones adicionales.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni requisitos de VRAM.

## Enlaces

- [Hugging Face: Xylolabs/Speed-2-Decider-Pro-MLX-8bit](https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-8bit)
- [Modelo base: sKT-Ai-Labs/Speed-2-Decider-Pro](https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro)
- [Variante MLX-3bit](https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-3bit)
- [Variante MLX-4bit](https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-4bit)
- [Variante MLX-6bit](https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-MLX-6bit)
- [Variante GGUF](https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-GGUF)
- [Variante NVFP4](https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-NVFP4)
- [Guía del model zoo de Xylolabs](https://modelzoo.xylolabs.com/m/speed-2-decider-pro-mlx-8bit/)
- [ml-explore/mlx-lm](https://github.com/ml-explore/mlx-lm)
- [Repositorio tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
