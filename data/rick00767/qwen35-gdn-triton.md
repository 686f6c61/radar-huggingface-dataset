# rick00767/qwen35-gdn-triton

## Resumen

`rick00767/qwen35-gdn-triton` es un paquete de kernels Triton para CUDA, empaquetado para la librería `kernels` de Hugging Face, que implementa las capas específicas de la arquitectura Qwen3.5: `Qwen3_5GatedDeltaNet`, `RMSNormZeroCentered` y `RMSNormGated`. No es un modelo de lenguaje, sino una biblioteca de operadores de bajo nivel destinada a acelerar la inferencia de los modelos Qwen3.5 (0.8B, 2B, 4B, 9B y 27B) sin compilación de ABI de C++/CUDA.

El problema que resuelve es la falta de kernels portables para Gated Delta Net en GPUs NVIDIA de consumo y en herramientas recientes: las alternativas existentes (`ggml-org/ggml-gated-delta-net`, `Atlas-Inference/gdn`, `kernels-community/fla`) están limitadas a Apple Silicon Metal, a DGX Spark (`sm_121`), a AMD Strix Halo (`gfx1151`) o fallan en GPUs Ampere de consumo (`sm_86`) y en entornos con PyTorch/CUDA recientes, lo que obliga a caer a bucles de referencia en PyTorch puro con unas 1.907 lanzamientos de kernel por token decodificado.

Al estar empaquetado como kernel Triton `universal = true` (`torch-universal`), funciona sobre Ampere (`sm_80`, `sm_86`), Ada (`sm_89`), Hopper (`sm_90`) y Blackwell (`sm_100+`) sin recompilación. El autor reporta 85-107 tok/s en una RTX 3050 mediante un decodificador con CUDA Graph de un solo replay.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernel library (Triton CUDA) para capas de Qwen3.5; no es un modelo con parámetros |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (depende del modelo Qwen3.5 anfitrión) |
| Tipos de cuantizacion | No aplica al kernel; compatible con FP16, BF16 y FP32; el autor menciona composición con `GgufLinear` |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | no aplica (paquete de kernels Python/Triton, librería `kernels`) |

## Arquitectura y entrenamiento

El repositorio contiene kernels Triton escritos a mano que fusionan operaciones de las capas `Qwen3_5GatedDeltaNet`, `RMSNormZeroCentered` y `RMSNormGated` de Qwen3.5. En el modo decode (`T=1`), implementa un GEMV de 4 vías perezoso para `in_proj` (`nn.Linear`), un kernel de un solo pase para el desplazamiento in-place de `conv_state` y SiLU, y un mega-kernel fusionado que combina normalización L2 de Q y K, gating con decaimiento exponencial y softplus, actualización recurrente del estado in-place y `RMSNormGated(o, z)` en registros. En prefill (`T>1`), usa una inversa de Neumann triangular en bloques de 64×64 en SRAM, eliminando `cuSOLVER` `linalg_solve_triangular`, más un chunk scan anclado a SRAM. Tambien incluye `_rmsnorm_zero_centered_kernel` (varianza FP32 en un pase con escalado `(1.0 + weight)`) y `_rmsnorm_gated_kernel` (RMSNorm en FP32 con multiplicación por puerta SiLU).

No hay entrenamiento asociado: es un proyecto de optimización de inferencia. El autor indica compatibilidad con la librería `kernels` mediante `LocalLayerRepository`/`LayerRepository`, `Mode.INFERENCE` y `use_kernel_mapping`, lo que permite sustituir la implementación de referencia de `transformers` (5.27+) por estos kernels en GPUs NVIDIA. Incluye 30 tests de paridad numérica en FP16/BF16/FP32, con cabezas agrupadas `HK != HV`, longitudes de secuencia arbitrarias (`T=17, 64, 130, 256`), continuidad de estado cacheado y exportación de `CUDAGraphDecoder`.

## Capacidades

- Aceleración de inferencia de Qwen3.5 (0.8B, 2B, 4B, 9B, 27B) mediante kernels Triton portables sobre GPUs NVIDIA Ampere, Ada, Hopper y Blackwell.
- Compatibilidad multiplataforma de toolchain: funciona con versiones recientes de PyTorch/CUDA (el autor cita `torch 2.16+cu132`) donde los kernels binarios precompilados fallan.
- Decode optimizado para `T=1` con GEMV fusionado, conv state in-place y un mega-kernel que integra Q/K norm, gating, actualización de estado recurrente y `RMSNormGated`.
- Prefill optimizado para `T>1` con inversa de Neumann en bloques de 64×64 en SRAM y chunk scan anclado a SRAM.
- Compatibilidad con `GgufLinear` para composición con rutas cuantizadas.
- Decodificación mediante `CUDAGraphDecoder` con un solo replay CUDA Graph para reducir overhead de lanzamiento.
- Suite de verificación con 30 tests de paridad numérica (`pytest -v tests/test_qwen35_gdn.py`).
- No es un modelo generativo: no tiene capacidades de texto, código, matemáticas, visión, tool calling ni razonamiento propias.

## Casos de uso

- Acelerar el decode de Qwen3.5 en GPUs de consumo: en una RTX 3050 (`sm_86`), el autor reporta 85-107 tok/s usando `CUDAGraphDecoder`, frente a la ejecución de referencia en PyTorch con aproximadamente 1.907 lanzamientos de kernel por token.
- Despliegue de Qwen3.5 en servidores con GPUs Ampere (A10, A100), Ada (L40S, RTX 4090) y Hopper (H100) sin recompilar kernels binarios ni resolver dependencias de ABI CUDA.
- Integración en pipelines de inferencia que usan `transformers` 5.27+ con `use_kernels=True`, sustituyendo la implementación de referencia de Gated Delta Net por kernels Triton.
- Evaluación de rendimiento en entornos heterogéneos: permite comparar el modelo Qwen3.5 en Ampere, Ada, Hopper y Blackwell con el mismo paquete de kernels, lo que facilita benchmarks reproducibles.
- Experimentación académica con arquitecturas Gated Delta Net: el paquete puede servir como base para probar variantes de chunking, cuantización o decodificación con CUDA Graph.
- Combinación con cuantización GGUF: al componerse con `GgufLinear`, el kernel se integra en pipelines de inferencia cuantizada de Qwen3.5.
- Desarrollo local en equipos sin GPU de datos center: la naturaleza Triton universal reduce la fricción de pruebas en estaciones con GPUs de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor menciona un dato operativo concreto en el texto del repositorio: 85-107 tok/s en una RTX 3050 con `CUDAGraphDecoder`. No se han publicado tablas comparativas con MMLU, HumanEval, GSM8K ni métricas estándar de modelos de lenguaje, ya que este repositorio no contiene un modelo entrenado.

## Requisitos de hardware

- VRAM para inferencia: no aplica al kernel en sí; depende del modelo Qwen3.5 anfitrión (0.8B, 2B, 4B, 9B, 27B) y de la precisión (FP16/BF16/FP32).
- GPUs compatibles según el autor: Ampere (`sm_80`, `sm_86`), Ada (`sm_89`), Hopper (`sm_90`) y Blackwell (`sm_100+`).
- GPUs de consumo: sí, el autor cita explícitamente las RTX 3050 (`sm_86`) y menciona compatibilidad general Ampere; no se detalla soporte para tarjetas más antiguas (Turing, Pascal).
- Despliegue: mediante la librería `kernels` de Hugging Face con `LocalLayerRepository` o `LayerRepository`, `use_kernel_mapping` y `kernelize(..., mode=Mode.INFERENCE, device="cuda")`.
- Latencia y throughput: 85-107 tok/s reportado en RTX 3050 con CUDA Graph; no se dispone de datos adicionales.
- Requisito de toolchain: PyTorch 2.x con CUDA y Trenio; el autor menciona que las alternativas binarias fallan en `torch 2.16+cu132`, contexto en el que este paquete sí funciona.

## Comparativa con modelos similares

| Paquete | Objetivo / capa | Plataforma objetivo | Licencia | Estado |
|---|---|---|---|---|
| `rick00767/qwen35-gdn-triton` | `Qwen3_5GatedDeltaNet`, `RMSNormZeroCentered`, `RMSNormGated` de Qwen3.5 | NVIDIA Ampere/Ada/Hopper/Blackwell, universal Triton | Apache 2.0 | Disponible en Hub |
| `ggml-org/ggml-gated-delta-net` | Gated Delta Net para inferencia GGML | Apple Silicon Metal (`mps`) exclusivamente | no disponible | Disponible |
| `ggml-org/ggml-norm` | Normalizaciones para inferencia GGML | Apple Silicon Metal (`mps`) exclusivamente | no disponible | Disponible |
| `Atlas-Inference/gdn` | Gated Delta Net | DGX Spark (`sm_121`) y AMD Strix Halo (`gfx1151`) | no disponible | Disponible |
| `kernels-community/fla` y `mamba-ssm` | Kernels binarios para arquitecturas recurrentes | Dependiente de toolchain; el autor reporta fallos en `torch 2.16+cu132` y `sm_86` | no disponible | Disponible con problemas de resolución |

La principal diferencia de `qwen35-gdn-triton` es su portabilidad: no requiere compilación C++/CUDA específica de la plataforma y cubre GPUs NVIDIA de consumo y de centro de datos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni realiza razonamiento. Aporta únicamente kernels de inferencia para Qwen3.5.
- Alcance restringido: implementa solo las capas `Qwen3_5GatedDeltaNet`, `RMSNormZeroCentered` y `RMSNormGated`; no cubre el resto de operaciones del transformer.
- Dependencia de Qwen3.5 y `transformers` 5.27+: los kernels asumen las interfaces de esas versiones; cambios en la API de capas pueden requerir actualizaciones.
- Compatibilidad de GPU limitada a las familias indicadas por el autor (Ampere, Ada, Hopper, Blackwell); no se garantiza soporte para Turing, Pascal ni GPUs AMD fuera de Strix Halo.
- Los datos de throughput (85-107 tok/s) proceden de una única configuración (RTX 3050, Qwen3.5-0.8B en FP16); no hay benchmarks publicados en otras GPUs ni en modelos Qwen3.5 de mayor tamaño.
- No se declara el número de descargas ni de likes; la disponibilidad del repositorio puede depender de su mantenimiento por un único autor.
- Licencia Apache 2.0 del paquete de kernels; el usuario debe verificar además la licencia del modelo Qwen3.5 subyacente al aplicarlo.
- No hay información sobre idiomas, sesgos ni alucinaciones porque el paquete no contiene pesos de un modelo.
- El README muestra un uso con `LocalLayerRepository`; para cargar desde el Hub es necesario sustituirlo por `LayerRepository(repo_id=..., revision=...)`, lo que puede requerir ajustes en entornos de producción.

## Enlaces

- Hugging Face: https://huggingface.co/rick00767/qwen35-gdn-triton
- Documentación de la librería `kernels`: https://huggingface.co/docs/kernels
- Repositorio `ggml-org/ggml-gated-delta-net`: https://huggingface.co/ggml-org/ggml-gated-delta-net
- Repositorio `ggml-org/ggml-norm`: https://huggingface.co/ggml-org/ggml-norm
- Repositorio `Atlas-Inference/gdn`: https://huggingface.co/Atlas-Inference/gdn
- Repositorio `kernels-community/fla`: https://huggingface.co/kernels-community/fla
- Repositorio `mamba-ssm`: https://huggingface.co/mamba-ssm
- Modelo Qwen3.5-0.8B referenciado en el ejemplo: https://huggingface.co/Qwen/Qwen3.5-0.8B
