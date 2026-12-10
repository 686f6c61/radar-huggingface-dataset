# trishtan/selective-scan-triton-source

## Resumen

`selective-scan-triton-source` es el repositorio fuente de un conjunto de kernels escritos en Triton que implementan el *selective scan* de Mamba v1 y una convolución causal depthwise (`causal_conv1d`), junto con un módulo `Mamba` completo que actúa como reemplazo directo del de `mamba_ssm`. Lo desarrolla el usuario `trishtan` y se publica bajo licencia Apache-2.0. No es un modelo de lenguaje: es infraestructura de inferencia para arquitecturas de espacio de estados (SSM), por lo que su relevancia está en el rendimiento y la portabilidad, no en capacidades generativas.

El problema que resuelve es la dependencia de kernels CUDA compilados específicamente para cada combinación de PyTorch y CUDA, algo que complica el despliegue en Windows y en entornos heterogéneos. Al estar escrito en Triton puro, no requiere toolkit de CUDA ni compilador de C++: usa `triton` en Linux y `triton-windows` en Windows. Según la model card, reproduce los resultados de `mamba_ssm` y carga sus *state dicts* sin cambios.

El dato más destacado es de rendimiento: en el modelo de mejora de voz RE-USE de NVIDIA (30 bloques Mamba bidireccionales tiempo-frecuencia, 120 escaneos por fragmento de 5 s), el kernel es 1,7 veces más rápido que los kernels CUDA de `mamba_ssm` (182 ms frente a 310 ms por fragmento en una RTX 4070), con la misma precisión. Es solo *forward*: no hay pasada hacia atrás ni entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernels Triton para selective scan (SSM tipo Mamba v1) y conv1d causal depthwise; modulo `Mamba` completo |
| Parametros totales | no disponible (no es un modelo con pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo que use los kernels) |
| Tipos de cuantizacion | no disponible; soporta precision fp32, fp16 y bf16 en entradas, con estado y aritmetica en fp32 |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache-2.0 |
| Formato de pesos | no aplica; se distribuye como codigo fuente y como kernel de Kernel Hub (`torch-noarch` con variante `torch-cuda`) |

## Arquitectura y entrenamiento

El paquete implementa dos kernels fusionados. El primero es el *selective scan* de Mamba v1, que para cada canal `d` y estado `n` calcula `delta' = softplus(delta + delta_bias)`, actualiza el estado `h_t = exp(delta'_t * A) * h_{t-1} + delta'_t * B_t * u_t`, proyecta la salida `y_t = sum_n C_t[n] * h_t[n] + D * u_t` y aplica la compuerta `out_t = y_t * silu(z_t)`. Todo ocurre en una sola pasada de kernel: cada programa mantiene el estado `(N, BLOCK_D)` en registros y lee cada elemento de entrada una única vez, sin escribir el estado en memoria de GPU (en RE-USE eso supondría 660 MB por escaneo). Además integra la proyección de bajo rango `dt_proj` con su sesgo y softplus, admite escaneos inversos (`reverse=True`) para Mamba bidireccional sin copias invertidas, soporta entradas con *strides* arbitrarios en layouts `(batch, dim, L)` y `(batch, L, dim)`, y permite precisión mixta.

El segundo kernel es la convolución causal depthwise del bloque Mamba, con sesgo y SiLU fusionados, modo inverso y los mismos layouts con *strides*. Sobre ambos se construye el módulo `Mamba` completo (`in_proj` → conv+SiLU fusionada → `x_proj` → scan fusionado con `dt_proj`, sesgo, softplus, D y compuerta → `out_proj`), sin transposiciones ni copias intermedias de activaciones. No hay datos de entrenamiento porque no es un modelo entrenado; el proyecto es un artefacto de ingeniería de kernels, validado contra los kernels CUDA de referencia de `mamba_ssm`.

## Capacidades

- Ejecución de *selective scan* de Mamba v1 con resultados equivalentes a `mamba_ssm` (diferencias dentro del margen de error de los propios kernels CUDA frente a la referencia).
- Convolución causal depthwise 1D con sesgo y SiLU fusionados.
- Carga directa de *state dicts* entrenados con `mamba_ssm.Mamba` mediante un *shim* de módulo, sin renombrar parámetros.
- Mamba bidireccional sin copias de tensores invertidos gracias al modo `reverse=True`.
- Soporte de entradas con *strides* arbitrarios y vistas de las mitades `x` y `z` de `in_proj` sin `.contiguous()`.
- Precisión mixta: entradas fp32, fp16 o bf16 con estado y aritmética en fp32 y dtype de salida seleccionable.
- Ejecución en Windows sin compilador de C++ ni toolkit de CUDA.
- Solo inferencia: no hay pasada hacia atrás ni soporte de entrenamiento.
- No incluye *tool calling*, agentes, capacidades multilingües ni visión; no aplica.

## Casos de uso

- Despliegue de modelos SSM en Windows: equipos de desarrollo que trabajan con Mamba y necesitan ejecutar inferencia en estaciones Windows sin configurar el toolkit de CUDA ni compilar extensiones C++, usando `triton-windows`.
- Aceleración de pipelines de mejora de voz: el caso medido en la model card (RE-USE de NVIDIA) se beneficia de 182 ms por fragmento de 5 s frente a 310 ms, lo que reduce la latencia en procesamiento casi en tiempo real.
- Sustitución transparente en código existente: proyectos que hacen `from mamba_ssm import Mamba` pueden registrar el *shim* y cargar sus checkpoints sin modificar el modelo, útil para migraciones graduales.
- Modelos Mamba bidireccionales: arquitecturas que combinan escaneos hacia delante y hacia atrás pueden usar `reverse=True` y evitar las copias `.flip()` que duplican memoria y tiempo.
- Investigación en arquitecturas SSM: permite experimentar con variantes de Mamba sin depender de wheels ligados a una pareja PyTorch/CUDA concreta, lo que simplifica la reproducibilidad.
- Integración vía Kernel Hub: distribución como kernel `torch-noarch` con variante `torch-cuda`, cargable con `kernels.get_local_kernel` en Linux y Windows, adecuada para entornos con restricciones de compilación.
- Prototipado de modelos de audio o series temporales largas: el estado en registros y la lectura única de entradas reducen el tráfico de memoria en secuencias largas, escenario típico de SSM.

## Benchmarks y rendimiento

| Escenario | Kernel | Tiempo por fragmento (5 s) | Hardware |
|---|---|---|---|
| RE-USE (30 bloques Mamba bidireccionales, 120 escaneos) | `selective_scan_triton` | 182 ms | RTX 4070 (Ada, sm_89) |
| RE-USE (30 bloques Mamba bidireccionales, 120 escaneos) | `mamba_ssm` (CUDA) | 310 ms | RTX 4070 (Ada, sm_89) |

La model card indica que la precisión es la misma en ambos casos y que las salidas coinciden con los kernels CUDA de `mamba_ssm` dentro de su propio error frente a la referencia. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no es un modelo de lenguaje.

## Requisitos de hardware

- GPU NVIDIA con CUDA; los kernels se desarrollaron y midieron en una RTX 4070 (Ada, sm_89).
- PyTorch ≥ 2.4 con CUDA y Triton; en Windows, `triton-windows<3.8`.
- VRAM: no disponible de forma genérica; depende del modelo que use los kernels. El ahorro clave es no materializar el estado en memoria de GPU (660 MB por escaneo en RE-USE).
- Cabe en GPU de consumo: sí, se validó en una RTX 4070; no hay datos publicados para otras GPU de consumo ni para A100/H100.
- Opciones de despliegue: uso desde código fuente (`PYTHONPATH`) o vía Kernel Hub con `kernels.get_kernel` / `kernels.get_local_kernel`; el build genera un kernel `torch-noarch` con variante `torch-cuda`.
- Latencia y throughput: 182 ms por fragmento de 5 s en RE-USE sobre RTX 4070; no hay más cifras publicadas.

## Comparativa con modelos similares

| Proyecto | Tipo | Portabilidad Windows | Rendimiento (RE-USE, RTX 4070) | Licencia | Estado |
|---|---|---|---|---|---|
| `selective-scan-triton-source` | Kernels Triton | Si, sin compilador | 182 ms por fragmento | Apache-2.0 | Fuente publicada; Kernel Hub pendiente de aprobacion |
| `mamba_ssm` (kernels CUDA) | Kernels CUDA | Requiere toolchain CUDA/C++ | 310 ms por fragmento | Apache-2.0 (segun el proyecto original) | Referencia estable |
| `causal-conv1d` | Kernel CUDA para conv1d | Requiere toolchain CUDA/C++ | no disponible | Apache-2.0 (segun el proyecto original) | Referencia estable |

La comparación se limita a los kernels de referencia que el propio proyecto cita; no hay datos de otros proyectos Triton equivalentes en la información disponible.

## Limitaciones y advertencias

- Solo inferencia: no existe pasada hacia atrás, por lo que no sirve para entrenar ni para *fine-tuning*.
- La publicación en Kernel Hub está pendiente de aprobación del editor; hasta entonces hay que usarlo desde código fuente.
- `get_kernel` puede exigir `trust_remote_code=True` para editores que no están en la lista de confianza del Hub, lo que implica ejecutar código de terceros.
- Requiere GPU NVIDIA; no hay soporte documentado para ROCm, Apple Silicon ni CPU.
- El rendimiento medido se limita a una RTX 4070 y al modelo RE-USE; no hay datos para otras GPU ni otras cargas.
- El *shim* de `mamba_ssm` reemplaza el módulo completo en `sys.modules`, lo que puede romper otras importaciones de ese paquete si el código las necesita.
- Las diferencias numéricas frente a los kernels CUDA de `mamba_ssm` son pequeñas pero existen; conviene validar en cada caso de uso sensible a la precisión.
- No hay información sobre sesgos ni alucinaciones porque no es un modelo generativo.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto no ofrece garantías ni soporte; la model card no documenta mantenimiento a largo plazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/trishtan/selective-scan-triton-source
- Triton: https://github.com/triton-lang/triton
- Paper de Mamba referenciado (arXiv:2312.00752): https://arxiv.org/abs/2312.00752
- Referencia arXiv:2603.02641 citada en los tags: https://arxiv.org/abs/2603.02641
