# thinkpadganesh/fused-moe-grouped-gemm

## Resumen

`thinkpadganesh/fused-moe-grouped-gemm` no es un modelo de lenguaje, sino un kernel de computación publicado como repositorio de kernel en Hugging Face. Lo desarrolla el usuario `thinkpadganesh` y contiene una implementación en Triton de un grouped-GEMM fusionado para capas de mezcla de expertos (MoE), construida con la herramienta `kernel-factory`.

El objetivo del kernel es acelerar la operación de grouped-GEMM que domina el coste computacional en modelos MoE como DeepSeek-V3, Qwen3-MoE, gpt-oss, Inkling y Ergo. El repositorio expone tres modos de ejecución: inferencia, entrenamiento con paso forward y backward, y compatibilidad con `torch.compile(fullgraph=True)`.

Su relevancia radica en la magnitud de las aceleraciones reportadas frente a la ejecución eager en una NVIDIA L4: hasta 7,3 veces más rápido en inferencia y hasta 305,5 veces más rápido en entrenamiento para el caso de 256 expertos. El repositorio no contiene pesos ni artefactos de modelo, y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernel Triton para grouped-GEMM de capas MoE (no es un modelo) |
| Parametros totales | no disponible (no es un modelo con pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los benchmarks usan `bfloat16` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible; se distribuye código de kernel en Python/Triton |

## Arquitectura y entrenamiento

El artefacto implementa un kernel Triton de operación grouped-GEMM, es decir, la multiplicación de matrices agrupada por experto que se ejecuta tras el enrutamiento en una capa MoE. Soporta tres modos: un modo de inferencia, un modo de entrenamiento con forward y backward, y un modo compatible con captura completa de grafo mediante `torch.compile(fullgraph=True)`. El código se generó o construyó con el proyecto `kernel-factory` del mismo autor.

No se trata de un modelo entrenado, por lo que no hay datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF o DPO. La innovación técnica declarada es la fusión de la operación de grouped-GEMM en un único kernel Triton con soporte para backward y para compilación completa, medida en `bfloat16` sobre NVIDIA L4 con entrada Cold-HBM y un vaciado de L2 de 256 MB.

## Capacidades

- Ejecución de grouped-GEMM fusionado para capas MoE en inferencia.
- Soporte de entrenamiento completo: forward y backward en el mismo kernel.
- Compatibilidad con `torch.compile(fullgraph=True)` sin ruptura de grafo.
- Tamaños de carga de trabajo de referencia: 8192 tokens × 128 expertos y 8192 tokens × 256 expertos, con K=1024 y N=512.
- Consumo desde Python mediante la librería `kernels` y Triton.
- No incluye generación de texto, razonamiento, visión, tool calling ni capacidad multilingüe propia: es una pieza de infraestructura.

## Casos de uso

- Serving de modelos MoE en producción: el modo de inferencia reduce el coste de la operación grouped-GEMM, que en un MoE supone la mayor parte del tiempo de cómputo por token, lo que se traduce en menor latencia por token en despliegues como DeepSeek-V3 o Qwen3-MoE.
- Entrenamiento o ajuste fino de MoE: el modo de entrenamiento con forward y backward integrados evita lanzar kernels separados, con hasta 305,5 veces de mejora medida frente a eager en el caso de 256 expertos.
- Integración en pipelines con `torch.compile`: el modo `fullgraph=True` permite capturar el grafo completo sin fragmentar la compilación, útil cuando el flujo de entrenamiento o inferencia está ya envuelto en torch.compile.
- Investigación sobre escalado de expertos: los benchmarks cubren 128 y 256 expertos, de modo que el kernel sirve para experimentos de enrutamiento y número de expertos sin recalcular operaciones de bajo nivel.
- Prototipado de arquitecturas MoE propias: el kernel es independiente de los pesos y se puede usar en modelos MoE nuevos mientras se respeten las dimensiones K=1024 y N=512 o se parametrice el kernel.
- Benchmarking de hardware alternativo: como la referencia está medida en una GPU de consumo profesional como la L4, sirve para comparar el rendimiento de grouped-GEMM en GPUs de gama de inferencia frente a GPU de datacenter.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre NVIDIA L4, `bfloat16`, Cold-HBM y vaciado de L2 de 256 MB:

| Workload | Eager | Inference | Compile (`fullgraph`) | Training (fwd+bwd) |
|---|---:|---:|---:|---:|
| `qwen3_moe_128e_M8192` (8192×128e, K=1024, N=512) | 5.940 ms | 0.955 ms (6,2x) | 0.952 ms (6,2x) | 2.174 ms (153,4x) |
| `deepseek_ergo_256e_M8192` (8192×256e, K=1024, N=512) | 11.908 ms | 1.632 ms (7,3x) | 1.633 ms (7,3x) | 4.065 ms (305,5x) |

Advertencia: la fila de entrenamiento compara el modo forward+backward del kernel frente a un baseline eager cuyo alcance exacto no queda detallado en la información disponible; las cifras de 153,4x y 305,5x deben interpretarse con esa cautela. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de modelo, porque no es un modelo.

## Requisitos de hardware

- GPU medidas: NVIDIA L4, con `bfloat16`.
- No hay requisitos de VRAM propios de un modelo; la memoria consumida depende del tamaño de las matrices de entrada y de los pesos del MoE sobre el que se invoque el kernel.
- GPU recomendadas: no disponible. Los datos solo cubren L4; no se reportan pruebas en A100, H100 ni RTX 4090.
- Uso en GPU de consumo: no disponible; no se publican mediciones fuera de L4.
- Opciones de despliegue: carga desde la librería `kernels` de Hugging Face y uso desde Python con Triton; no se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: los valores de latencia de la tabla anterior son el único dato disponible (0,955 ms y 1,632 ms en inferencia para los dos workloads de referencia).

## Comparativa con modelos similares

| Aspecto | Este kernel | Grouped-GEMM de Megatron-LM | Kernels Triton MoE de vLLM |
|---|---|---|---|
| Tipo | Kernel Triton fusionado | Implementación CUDA | Kernels Triton |
| Inferencia | Sí | Parcial/entrenamiento | Sí |
| Backward | Sí, en el mismo kernel | Sí | no disponible |
| `torch.compile(fullgraph)` | Sí | no disponible | no disponible |
| Licencia | no disponible | según proyecto | según proyecto |
| Benchmark publicado en esta ficha | L4, `bfloat16` | no aplica | no aplica |

Los datos comparativos de terceros no están en la información proporcionada; la comparación se limita a la presencia o ausencia de modos de ejecución.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no tiene contexto, no soporta idiomas y no puede usarse para tareas de NLP.
- No se declara licencia. Antes de usar el kernel en producción o en un producto comercial hay que verificar la licencia con el autor.
- Cero descargas y cero likes en el momento de la consulta: el código no ha sido validado por la comunidad.
- El repositorio se creó y actualizó el mismo día (2026-12-29), sin historial de mantenimiento ni soporte documentado.
- Resultados medidos solo en una arquitectura (NVIDIA L4) y en dos configuraciones concretas; no hay datos de pureza numérica, tolerancia frente a eager ni comportamiento en otras GPU.
- Las cifras de entrenamiento (153,4x y 305,5x) deben verificarse, dado que el baseline eager contra el que se comparan no está descrito en detalle.
- El kernel asume dimensiones concretas en los benchmarks (K=1024, N=512); no se documenta la generalidad para otras formas.
- No se publican pruebas de estabilidad ni advertencias sobre sesgos o alucinaciones, porque no aplican a un kernel.

## Enlaces

- Hugging Face: https://huggingface.co/thinkpadganesh/fused-moe-grouped-gemm
- Repositorio de la herramienta constructora: https://github.com/gan3sh500/kernel-factory
