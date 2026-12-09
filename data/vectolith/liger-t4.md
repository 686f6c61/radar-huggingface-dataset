# vectolith/liger-t4

## Resumen

liger-t4 es un modulo unico de kernels Triton que porta tres operaciones de Liger-Kernel (fused linear cross-entropy, RMSNorm y SwiGLU) con el objetivo declarado de funcionar en GPUs NVIDIA Turing, en concreto la T4 (sm75). No es un modelo de lenguaje: es una libreria de kernels de computo publicada en Hugging Face bajo la libreria `kernels`, orientada a acelerar el entrenamiento y la inferencia de transformers que usan esas primitivas.

El autor, vectolith, lo ha construido a partir de Liger-Kernel v0.6.5 de LinkedIn (licencia BSD-2-Clause), inlinando los modulos de operaciones y sustituyendo las dependencias internas por shims locales. La relevancia practica es que Liger-Kernel esta pensado principalmente para arquitecturas Ampere y posteriores; un port enfocado a sm75 cubriria el parque de T4, muy extendido en entornos de bajo coste y en Colab.

La advertencia central de la model card es que el paquete **no ha sido validado en hardware sm75**: se ensamblo y probo en una maquina sin GPU ni CUDA, verificando unicamente la importacion del modulo y la equivalencia de las rutas de referencia en PyTorch puro. La correccion de los kernels Triton en T4 solo queda demostrada tras ejecutar el notebook `t4_validate.ipynb` en una T4 real. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernels Triton (no es un modelo neuronal; no aplica transformer/MoE/SSM) |
| Parametros totales | no disponible (no es un modelo con pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible; el codigo contempla rutas fp16 y bf16, con fp16 como dtype practico en Turing |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | BSD-2-Clause |
| Formato de pesos | no disponible (no hay pesos; se distribuye codigo Python y manifiesto `build.toml` con `backends = ["triton"]`, noarch) |

## Arquitectura y entrenamiento

El paquete contiene tres kernels escritos en Triton, cada uno con su ruta de referencia en PyTorch puro exportada para pruebas. El primero, `liger_fused_linear_cross_entropy(weight, x, target, ...)`, fusiona la ultima capa lineal con la cross-entropy calculando los logits por trozos, de modo que nunca se materializa el tensor completo `[B*S, 151936]`; los gradientes se acumulan en `x.grad` y `weight.grad`. El segundo, `LigerRMSNorm(hidden_size, eps)` y su funcion `liger_rms_norm(x, weight, eps)`, implementa RMSNorm con soporte de autograd y modos de casting `llama`, `gemma` y `none`. El tercero, `liger_swiglu(a, b)`, calcula el forward `silu(a) * b` junto con su backward en Triton.

El codigo procede del tag v0.6.5 de linkedin/Liger-Kernel (BSD-2-Clause): el port inlina `ops/utils.py`, `ops/cross_entropy.py`, `ops/fused_linear_cross_entropy.py`, `ops/rms_norm.py` y `ops/swiglu.py`, reemplaza los imports de `liger_kernel.utils` por shims locales (`infer_device`, `is_npu_available`) y conserva las ramas NPU/XPU como codigo muerto. `ops/utils.py` incluye una porcion derivada de Unsloth bajo Apache-2.0, documentada en `NOTICE`; el codigo upstream sigue siendo BSD-2-Clause y no se relicencia como Apache-2.0.

No hay build CUDA ni receta Nix: kernel-builder requiere Nix y un host con GPU para producir y testear variantes, y ninguno de los dos estaba disponible, por lo que se distribuye unicamente el layout Triton (noarch) y se omite `kernel-builder build`. No se compilo nada. No se proporcionan datos de entrenamiento porque no aplica.

## Capacidades

- Fusion de la capa lineal final con cross-entropy sin materializar la matriz de logits completa, con calculo por trozos.
- RMSNorm con autograd y modos de casting compatibles con Llama y Gemma.
- SwiGLU forward y backward en Triton.
- API publica en un unico modulo (`kernel.py`), sin extension CUDA, importable como `from kernel import LigerRMSNorm, liger_swiglu, liger_fused_linear_cross_entropy`.
- Suite de tests con pytest (`test_kernels.py`) con nivel CPU ejecutable en cualquier maquina y nivel GPU que se omite sin CUDA.
- Notebook de validacion `t4_validate.ipynb` para ejecutar los tres kernels en una T4 en fp16 e imprimir error absoluto maximo y memoria pico ahorrada.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues: no es un modelo generativo.

## Casos de uso

- Entrenamiento de modelos de lenguaje con vocabulario grande: el kernel de fused linear cross-entropy evita materializar `[B*S, 151936]` logits, lo que reduce la memoria pico en el paso de calculo de la perdida; util en ajuste fino de modelos con cabezal de vocabulario amplio sobre T4.
- Ajuste fino en GPUs T4 de bajo coste: al estar orientado a sm75, permite usar las primitivas de Liger en instancias T4 de cloud o en Colab, donde las variantes oficiales de Liger estan menos optimizadas.
- Sustitucion de RMSNorm en inferencia o entrenamiento de arquitecturas Llama y Gemma: el kernel con modos de casting `llama`/`gemma`/`none` se integra donde el modelo use esa normalizacion.
- Aceleracion de la MLP en transformers con SwiGLU: el forward y backward en Triton sustituyen la implementacion compuesta de silu y multiplicacion, reduciendo lanzamientos de kernels.
- Validacion de kernels en pipelines de CI: la suite pytest con nivel CPU permite verificar la equivalencia de las rutas de referencia sin GPU, y el notebook cubre la validacion en hardware real antes de desplegar.
- Base para portar otras operaciones de Liger-Kernel a Turing: la estructura de modulo unico con shims locales sirve de plantilla para anadir kernels adicionales manteniendo la licencia BSD-2-Clause.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el notebook `t4_validate.ipynb` mide error absoluto maximo y memoria pico ahorrada en una T4 real, pero no incluye cifras. Tampoco se aportan datos de latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del tensor de entrada y del tamano de lote, no del paquete en si.
- GPU objetivo: NVIDIA Turing sm75, en concreto T4. Turing no dispone de tensor cores bf16, por lo que fp16 es el dtype practico.
- El paquete no ha sido validado en ninguna GPU; solo se comprobo su importacion y las rutas de referencia en una maquina sin CUDA (2 vCPU / 4 GB).
- Despliegue: se usa como modulo Python con `pip install triton pytest`; no requiere compilacion CUDA ni Nix.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Proyecto | Tipo | Objetivo de hardware | Licencia | Estado de validacion |
|---|---|---|---|---|
| vectolith/liger-t4 | Port Triton de 3 ops de Liger | Turing sm75 (T4) | BSD-2-Clause | No validado en sm75 |
| linkedin/Liger-Kernel (v0.6.5) | Suite original de kernels Triton | Ampere y posteriores | BSD-2-Clause | Validado por upstream |
| Unsloth (porcion en `ops/utils.py`) | Kernels y optimizaciones de entrenamiento | Multiples GPUs | Apache-2.0 (solo esa porcion) | Validado por upstream |

## Limitaciones y advertencias

- El paquete no ha sido validado en sm75: no se ha lanzado ningun kernel Triton en una T4. La correccion en Turing solo queda demostrada tras ejecutar `t4_validate.ipynb` en ese hardware.
- Solo se ha intentado la ruta fp16; bf16 funciona en upstream pero no se ha probado aqui, y Turing carece de tensor cores bf16.
- No hay build CUDA ni receta Nix; se distribuye unicamente el layout Triton noarch y no se compilo nada.
- Las ramas NPU/XPU se conservan como codigo muerto.
- El repositorio tiene 0 descargas y 0 likes, sin historial de uso en produccion.
- La licencia BSD-2-Clause permite uso comercial, pero la porcion derivada de Unsloth esta bajo Apache-2.0 y asi se documenta en `NOTICE`; hay que respetar ambas atribuciones.
- No aplican sesgos, alucinacion ni limitaciones de idioma porque no es un modelo de lenguaje; el riesgo es de correccion numerica y de regresion frente a las rutas de referencia de PyTorch.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vectolith/liger-t4
- Liger-Kernel upstream: https://github.com/linkedin/Liger-Kernel
- Unsloth (porcion Apache-2.0 referenciada en `NOTICE`): no disponible en la informacion proporcionada
