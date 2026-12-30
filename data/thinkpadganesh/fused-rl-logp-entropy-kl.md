# thinkpadganesh/fused-rl-logp-entropy-kl

## Resumen

`fused-rl-logp-entropy-kl` es un kernel Triton de tres modos (inferencia, entrenamiento con forward y backward, y modo compatible con `torch.compile(fullgraph=True)`) desarrollado por el usuario de Hugging Face `thinkpadganesh` mediante la herramienta kernel-factory. No es un modelo de lenguaje, sino un componente de bajo nivel pensado para acelerar el cálculo fusionado de log-probabilidades, entropía y divergencia KL de Schulman en algoritmos de aprendizaje por refuerzo (PPO, GRPO) aplicados a modelos con vocabularios muy grandes, como Qwen3 (152.064 tokens) o Llama 3 (128.256 tokens).

El problema que resuelve es el cuello de botella de memoria y cómputo que aparece al calcular estas tres magnitudes por token en cada paso de RL: la implementación en PyTorch eager requiere múltiples lecturas y escrituras sobre tensores de logits de gran tamaño. El kernel las fusiona en una sola pasada, logrando según el autor aceleraciones de entre 21,6x y 26,1x sobre eager en una NVIDIA L4 con flush de L2.

Su relevancia radica en que se integra en flujos de entrenamiento de RLHF/RLAIF con frameworks como verl o TRL, donde este cálculo se ejecuta millones de veces por paso de optimización. El artefacto se publica como módulo de la librería `kernels` de Hugging Face, sin pesos ni modelo asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernel Triton (no es un modelo de red neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | código Python/Triton (librería `kernels`) |

## Arquitectura y entrenamiento

El componente es un kernel escrito en Triton y empaquetado con la librería `kernels` de Hugging Face, generado con kernel-factory. Opera sobre tensores `bfloat16` de logits y calcula de forma fusionada tres cantidades: log-probabilidad por token, entropía de la distribución y divergencia KL de Schulman. Ofrece tres modos de ejecución: inferencia, entrenamiento con forward y backward, y un modo compatible con `torch.compile(fullgraph=True)`.

No se dispone de información sobre datos de entrenamiento, ya que no es un modelo entrenado. Los benchmarks publicados por el autor se realizaron en una NVIDIA L4 con Cold-HBM y un flush de L2 de 256 MB, con dos cargas de trabajo: `qwen3_rl_N512_V152064` (512 secuencias, vocabulario de 152.064) y `llama3_rl_N1024_V128256` (1.024 secuencias, vocabulario de 128.256).

## Capacidades

- Cálculo fusionado de log-probabilidad, entropía y KL de Schulman en una única pasada de memoria.
- Tres modos: inferencia, entrenamiento (forward y backward) y `torch.compile(fullgraph=True)`.
- Soporte para vocabularios muy grandes (152.064 y 128.256 tokens).
- Operación en `bfloat16`.
- Integración con frameworks de RL: PPO, GRPO, verl y TRL.
- No incluye generación de texto, visión, tool calling ni capacidades lingüísticas: es un kernel numérico.

## Casos de uso

- Entrenamiento con PPO/GRPO: el kernel calcula log-probabilidades, entropía y KL por token durante la generación de rollouts, reduciendo el tiempo de cada paso de RL de 16,656 ms a 0,653 ms en el caso Qwen3 N512.
- Integración en verl o TRL: se sustituye la implementación eager del cálculo de log-prob/KL por la versión fusionada para acelerar el bucle de entrenamiento en infraestructura existente.
- Modelos con vocabulario extenso: útil en modelos con 128K o 152K tokens donde los tensores de logits dominan el uso de memoria y ancho de banda.
- Pipeline con `torch.compile`: el modo fullgraph permite insertar el kernel en grafos compilados sin romper la captura.
- Backward pass en training: el modo de entrenamiento calcula gradientes de log-prob, entropía y KL de forma fusionada.
- Prototipado de algoritmos de RL: permite medir el impacto del término KL de Schulman con coste computacional reducido.

## Benchmarks y rendimiento

Benchmarks publicados por el autor en NVIDIA L4, Cold-HBM, flush de L2 de 256 MB, `bfloat16`:

| Workload | Eager | Inference | Compile (fullgraph) | Training (fwd+bwd) | Peak BW |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `qwen3_rl_N512_V152064` | 16,656 ms | 0,653 ms (25,5x) | 0,655 ms (25,4x) | 2,075 ms (21,6x) | 79,4% |
| `llama3_rl_N1024_V128256` | 27,679 ms | 1,060 ms (26,1x) | 1,061 ms (26,1x) | 3,400 ms (22,1x) | 82,6% |

No se han publicado comparativas frente a otros kernels fusionados en la información disponible.

## Requisitos de hardware

- Los benchmarks se realizaron en NVIDIA L4 (GPU de perfil inferencia, 24 GB VRAM).
- Al ser un kernel de memoria, la VRAM depende de los tensores de entrada (tamaño del vocabulario y número de secuencias): 512 secuencias × 152.064 tokens en `bfloat16` y 1.024 × 128.256.
- No se especifican requisitos mínimos de cómputo (compute capability); Triton requiere GPU NVIDIA o AMD compatibles.
- Opciones de despliegue: librería `kernels` de Hugging Face, que gestiona la compilación del kernel en tiempo de carga.
- Throughput y latencia: ver tabla de benchmarks; no se proporcionan métricas adicionales de throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros kernels fusionados (por ejemplo, implementaciones de Liger-Kernel u otros).

## Limitaciones y advertencias

- El artefacto no especifica licencia; debe consultarse el repositorio kernel-factory para determinar las condiciones de uso comercial.
- No se documentan idiomas, pipeline ni modelo asociado: es un kernel, no un modelo de lenguaje.
- Los benchmarks son del autor y se limitan a una única GPU (L4) y dos configuraciones concretas; no hay validación independiente.
- El rendimiento puede variar en otras GPU, con otros tamaños de vocabulario o con versiones distintas de Triton/PyTorch.
- Descargas y likes a cero en el momento de la consulta (creado el 29 de diciembre de 2026), lo que implica poca madurez y validación comunitaria.
- No se documentan pruebas de corrección numérica frente a la implementación de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/thinkpadganesh/fused-rl-logp-entropy-kl
- kernel-factory: https://github.com/gan3sh500/kernel-factory
