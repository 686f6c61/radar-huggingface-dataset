# trishtan/selective-scan-triton-source

## Resumen

`selective-scan-triton-source` es un paquete de kernels en Triton puro desarrollado por el usuario trishtan que implementa el selective scan de Mamba (v1) y la convolución causal depthwise del bloque Mamba, junto con sus pasos de decodificación de un solo token y un módulo `Mamba` listo para usar. No es un modelo de lenguaje entrenado, sino una biblioteca de cómputo (`library_name: kernels`) que reproduce las funciones de `mamba_ssm` y `causal-conv1d` sin requerir compilación de CUDA ni de C++.

El problema que resuelve es la dependencia de los kernels CUDA precompilados de `mamba_ssm`, que obligan a tener toolchain CUDA y wheels ligados a una combinación concreta de PyTorch y CUDA, y que no funcionan en Windows. Estas implementaciones en Triton son portables (Linux con `triton`, Windows con `triton-windows`), cargan sin cambios los state dicts de `mamba_ssm.Mamba` y, según los datos del autor, ejecutan 1,9x más rápido que los kernels CUDA originales en un modelo de mejora de voz con bloques Mamba bidireccionales.

Su relevancia radica en que permite usar arquitecturas de espacio de estados (SSM) en `transformers` (por ejemplo `MambaForCausalLM`) sin la cadena de compilación CUDA, además de servir como referencia legible del algoritmo de scan en Triton. El paquete corresponde a la versión 0.3.0 y es solo de inferencia (forward): no tiene backward pass.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernels Triton para SSM: selective scan de Mamba v1 y convolución causal depthwise (no es un modelo neuronal) |
| Parametros totales | no disponible (los parámetros del modelo Mamba subyacente dependen del checkpoint que se use) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo Mamba que use los kernels) |
| Tipos de cuantizacion | no disponible (soporta entradas fp32, fp16 y bf16 con aritmética interna en fp32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no aplica (biblioteca de kernels; el paquete se construye con kernel-builder como `torch-noarch`, variante `torch-cuda`) |

## Arquitectura y entrenamiento

El paquete no es un modelo entrenado, sino un conjunto de kernels de cómputo. El núcleo es `selective_scan`, que en una sola pasada calcula la recursión del SSM (`h_t = exp(delta' * A) * h_{t-1} + delta' * B_t * u_t`, con `y_t = sum_n C_t[n] * h_t[n] + D * u_t` y puerta opcional `silu(z_t)`), manteniendo el estado `(N, BLOCK_D)` en registros y sin escribirlo en memoria de GPU, lo que según el autor supondría 660 MB por scan en el modelo RE-USE. El kernel también integra la proyección de `dt` (`dt_proj`) con su bias y softplus, scans inversos (`reverse=True`), entradas con strides arbitrarios en layouts `(batch, dim, L)` o `(batch, L, dim)` y precisión mixta con estado en fp32.

Complementariamente, `causal_conv1d` fusiona la convolución causal depthwise con bias y SiLU, y el módulo `Mamba` encadena `in_proj`, conv fusionada, `x_proj`, scan fusionado y `out_proj` sin transposiciones ni copias intermedias. La biblioteca es solo forward y se registra mediante `kernels`/`kernelize` o mediante shims de módulo para que `transformers` sustituya las funciones de `mamba_ssm` y `causal_conv1d`. No hay datos de entrenamiento, dataset ni técnicas de ajuste (RLHF/DPO) porque no se entrena ningún modelo.

## Capacidades

- Ejecución del selective scan de Mamba v1 con resultados equivalentes a `mamba_ssm` dentro del margen de error de los kernels CUDA originales.
- Convolución causal depthwise con bias y SiLU fusionados, con modo inverso.
- Pasos de decodificación de un solo token (`selective_state_update` y `causal_conv1d_update`).
- Soporte de layouts con strides arbitrarios sin copias `.contiguous()`.
- Soporte de fp32, fp16 y bf16 con estado y aritmética en fp32.
- Integración directa con `MambaForCausalLM` de Hugging Face `transformers` y con state dicts de `mamba_ssm.Mamba`.
- Funcionamiento en Linux (`triton`) y Windows (`triton-windows`) sin compilador ni toolkit CUDA.
- No es un modelo generativo: no ofrece tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Inferencia de modelos Mamba en `transformers`: sustituir los kernels CUDA de `mamba_ssm` por estas funciones para ejecutar `MambaForCausalLM` (por ejemplo `state-spaces/mamba-130m-hf`) en entornos donde no se puede compilar CUDA.
- Despliegue en Windows: ejecutar bloques Mamba en estaciones Windows con `triton-windows`, sin necesidad de CUDA toolkit ni compilador C++, algo imposible con los wheels estándar de `mamba_ssm`.
- Modelos de voz y audio con Mamba bidireccional: el autor mide 167 ms por chunk de 5 s frente a 310 ms de `mamba_ssm` en RE-USE, un caso aplicable a pipelines de mejora de voz en tiempo real.
- Investigación sobre SSM: usar el código del scan en Triton como referencia legible del algoritmo, con estado en registros y sin escrituras intermedias a memoria.
- Prototipado rápido de variantes Mamba: el soporte de `reverse=True` y de layouts con strides permite implementar bloques bidireccionales o evitar copias de activaciones en modelos experimentales.
- Portabilidad de kernels a GPU de consumo: las funciones pueden ejecutarse en GPU NVIDIA domésticas (el autor las midió en una RTX 4070) para pruebas y evaluación de modelos Mamba pequeños.

## Benchmarks y rendimiento

| Escenario | selective_scan_triton | mamba_ssm (CUDA) | Hardware |
|---|---|---|---|
| RE-USE, 30 bloques Mamba bidireccionales, 120 scans por chunk de 5 s | 167 ms por chunk | 310 ms por chunk (1,9x más lento) | RTX 4070 |

La exactitud reportada es equivalente a la de los kernels CUDA de `mamba_ssm` dentro de su propio error frente a la referencia. No se han publicado resultados de benchmarks de modelos de lenguaje en la información disponible.

## Requisitos de hardware

- GPU NVIDIA con CUDA; los kernels se desarrollaron y midieron en una RTX 4070 (Ada, sm_89).
- PyTorch ≥ 2.4 con CUDA y Triton (o `triton-windows < 3.8` en Windows).
- Todo indica que caben en GPU de consumo; no se han publicado requisitos de VRAM mínima.
- Opciones de despliegue: paquete `kernels` del Kernel Hub (`get_kernel("trishtan/selective-scan-triton", version=1)`), uso desde fuente con `PYTHONPATH`, y registro de shims para `transformers`.
- Latencia conocida: 167 ms por chunk de 5 s en el modelo RE-USE con una RTX 4070. No se han publicado datos de throughput general.

## Comparativa con modelos similares

| Implementación | Lenguaje | Compilación requerida | Windows | Licencia |
|---|---|---|---|---|
| selective_scan_triton (esta) | Triton | no | sí (`triton-windows`) | Apache-2.0 |
| mamba_ssm (state-spaces) | CUDA | sí (CUDA toolkit, C++) | no documentado | Apache-2.0 |
| causal-conv1d (Tri Dao) | CUDA | sí (wheels por versión de PyTorch/CUDA) | no documentado | no disponible en la información |

La comparativa se limita a las implementaciones de kernels; no hay modelos comparables en la información disponible.

## Limitaciones y advertencias

- Solo inferencia: no implementa backward pass, por lo que no sirve para entrenamiento ni fine-tuning.
- La publicación en el Kernel Hub (`trishtan/selective-scan-triton`, versión 1) estaba pendiente de aprobación en el momento de la model card; hasta entonces hay que usarlo desde fuente.
- Rendimiento medido únicamente en una RTX 4070; no hay datos para otras GPUs ni para sm no Ada.
- Requiere PyTorch ≥ 2.4 con CUDA; no se documenta soporte en CPU.
- El parcheo de `transformers` se hace mediante shims manuales o `kernelize`; no es una integración oficial de la librería.
- Las pruebas de precisión se reportan como equivalentes dentro del error propio de los kernels de `mamba_ssm`; no hay garantía de igualdad bit a bit.
- Para uso comercial, la licencia Apache-2.0 permite el uso, pero conviene revisar las licencias de los checkpoints Mamba que se ejecuten con estos kernels.

## Enlaces

- Hugging Face: https://huggingface.co/trishtan/selective-scan-triton-source
- Kernel Hub (pendiente de aprobación): `trishtan/selective-scan-triton`, versión 1
- Paper Mamba (arxiv:2312.00752): https://arxiv.org/abs/2312.00752
- Paper referenciado en las etiquetas (arxiv:2603.02641): https://arxiv.org/abs/2603.02641
- Triton: https://github.com/triton-lang/triton
- Triton para Windows: https://github.com/triton-lang/triton-windows
