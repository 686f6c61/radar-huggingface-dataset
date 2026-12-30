# thinkpadganesh/fused-mla-qk-rope

## Resumen

`fused-mla-qk-rope` es un repositorio de kernels publicado por el usuario `thinkpadganesh` en Hugging Face bajo la librería `kernels`. No es un modelo de lenguaje con pesos entrenados, sino una implementación en Triton de un kernel fusionado para el cálculo de RoPE desacoplado sobre Q y K junto con su concatenación, orientado a la arquitectura MLA (Multi-head Latent Attention) empleada en modelos como DeepSeek-V3, DeepSeek-R1 y Kimi-K2.

El repositorio ofrece tres modos de ejecución: inferencia, entrenamiento (paso hacia delante y hacia atrás) y compatibilidad con `torch.compile(fullgraph=True)`. Se construye con la herramienta `kernel-factory` del propio autor y publica benchmarks en una NVIDIA L4 con `bfloat16` y vaciado de caché L2 (Cold-HBM, 256 MB).

Su relevancia es acotada pero específica: en modelos con MLA, la operación de RoPE desacoplado y concatenación de Q/K es un cuello de botella frecuente en decodificación autoregresiva. La model card reporta mejoras de hasta 6,6x en inferencia y 11,1x en entrenamiento para el caso de decodificación con batch 1. El repositorio no incluye pesos, tokenizador ni información de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernel Triton fusionado para RoPE desacoplado + concatenacion en MLA (no es un modelo con pesos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo que consuma el kernel) |
| Tipos de cuantizacion | no disponible (los benchmarks usan `bfloat16`) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de codigo, libreria `kernels`) |

## Arquitectura y entrenamiento

Se trata de un kernel escrito en Triton y distribuido mediante la librería `kernels` de Hugging Face. Implementa en una sola pasada la aplicación de RoPE desacoplado sobre las componentes Q y K y la concatenación de sus tensores, operación que en MLA se ejecuta antes de la atención. El kernel expone tres modos: inferencia optimizada, entrenamiento con paso hacia delante y paso hacia atrás, y un modo compatible con `torch.compile(fullgraph=True)`.

No hay datos de entrenamiento, dataset, RLHF ni proceso de ajuste, porque no es un modelo entrenado. La innovación técnica se limita a la fusión de operaciones y a la gestión de memoria del kernel; el repositorio se genera con `kernel-factory` y cita como modelos objetivo DeepSeek-V3, DeepSeek-R1 y Kimi-K2.

## Capacidades

- Ejecución de RoPE desacoplado y concatenación de Q/K en una sola llamada de kernel.
- Modo inferencia con mejoras de 1,8x (prefill, L=2048) y 6,6x (decode, B=1) frente a la versión eager.
- Modo entrenamiento con soporte de paso hacia delante y hacia atrás (1,4x en prefill y 11,1x en decode).
- Compatibilidad con `torch.compile(fullgraph=True)`.
- Escrito en Triton con integración en PyTorch; orientado a GPUs NVIDIA.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento, no soporta tool calling ni agentes.

## Casos de uso

- Acelerar la inferencia de modelos con MLA: integrar el kernel en el pipeline de atención de DeepSeek-V3 o Kimi-K2 para reducir el coste de la operación de RoPE + concatenación en decodificación.
- Servir modelos MLA en producción con `vLLM` o motores personalizados: sustituir la implementación eager por el kernel fusionado en la ruta de decodificación batch 1, donde la mejora reportada es de 6,6x.
- Entrenamiento o ajuste fino de modelos MLA: usar el modo `Training (fwd+bwd)` para acelerar la fase de atención durante el fine-tuning, con 11,1x en decodificación corta.
- Compilación de grafos completos: emplear el modo `fullgraph` como parte de pipelines compilados con `torch.compile` para evitar cortes de grafo en la atención.
- Investigación en kernel engineering: servir como referencia reproducible para estudiar técnicas de fusión de kernels Triton en operaciones de atención.
- Benchmarking comparativo: utilizar las celdas de `kernel-factory` para evaluar mejoras de otros kernels similares bajo la misma metodología (Cold-HBM, L4, 256 MB L2 flush).

## Benchmarks y rendimiento

Resultados publicados en la model card (NVIDIA L4, `bfloat16`, Cold-HBM con vaciado de L2 de 256 MB):

| Workload | Eager | Inference | Compile (fullgraph) | Training (fwd+bwd) | Peak BW |
|---|---:|---:|---:|---:|---:|
| `deepseek_v32_L2048_H32` (1×2048×32×(128+64)) | 0.832 ms | 0.468 ms (1.8x) | 0.468 ms (1.8x) | 1.877 ms (1.4x) | 65.9% |
| `deepseek_v32_decode_B1` (1×1×32×(128+64)) | 0.047 ms | 0.0072 ms (6.6x) | 0.0072 ms (6.6x) | 0.0338 ms (11.1x) | 2.1% |

No se han publicado comparativas con otros kernels (por ejemplo, FlashAttention) ni resultados de modelos en benchmarks de lenguaje como MMLU o HumanEval, puesto que el repositorio no es un modelo.

## Requisitos de hardware

- GPU NVIDIA con soporte Triton; los benchmarks se han medido en una NVIDIA L4.
- Memoria: no aplica un cálculo de pesos; el consumo depende del modelo MLA que use el kernel (no disponible).
- Compatible con GPUs consumer NVIDIA siempre que soporten Triton y `bfloat16` (por ejemplo, RTX 30/40/50); no se detalla una lista concreta.
- Despliegue: se distribuye a través de la librería `kernels` de Hugging Face y se integra en PyTorch; no se documenta soporte de `vLLM`, `llama.cpp` u Ollama.
- Latencia y throughput: ver tabla de benchmarks (0,0072 ms en decode con batch 1 y 0,468 ms en prefill L=2048 con L4).

## Comparativa con modelos similares

| Repositorio | Tipo | GPU de referencia | Mejora reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `fused-mla-qk-rope` | Kernel Triton (RoPE MLA) | NVIDIA L4 | Hasta 6,6x inferencia / 11,1x training | no disponible | Hugging Face |
| Alternativas de kernels MLA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la información proporcionada repositorios comparables con los que contrastar resultados.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene pesos, tokenizador ni capacidad de generar texto.
- Solo se han publicado benchmarks en una NVIDIA L4; el rendimiento en A100, H100 u otras GPUs no está verificado.
- La licencia no está declarada, lo que impide confirmar el uso comercial.
- El repositorio tiene 0 descargas y 0 likes; su mantenimiento y soporte comunitario son inexistentes a la fecha de la ficha.
- Los benchmarks usan `bfloat16` exclusivamente; no hay datos en `float16` ni en cuantización.
- La generación del kernel depende de `kernel-factory`, una herramienta del mismo autor que no se ha auditado.
- El modo `Compile (fullgraph)` solo se ha verificado con los workloads publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thinkpadganesh/fused-mla-qk-rope
- Herramienta `kernel-factory`: https://github.com/gan3sh500/kernel-factory
