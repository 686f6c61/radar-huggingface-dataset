# yhna/fuselse-kernel

## Resumen

FuseLSE es un kernel CUDA para el calculo de logsumexp por filas en float32, empaquetado para la libreria `kernels` de Hugging Face bajo el identificador `yhna/fuselse-kernel`. No es un modelo de lenguaje: es un componente de bajo nivel que acelera una operacion ubicua en el entrenamiento y la inferencia de transformers, donde el logsumexp aparece en la softmax de atencion y en las perdidas sobre vocabularios grandes. El autor del paquete es el usuario `yhna`, mientras que el kernel original procede de los autores del paper asociado, alojado en el repositorio `lingyunyao/fuselse`.

El problema que resuelve es el coste de memoria de la implementacion convencional, que hace dos pasadas sobre los datos: una para calcular el maximo y otra para sumar las exponenciales. FuseLSE fusiona ambas en una sola pasada mediante la identidad por pares `max(x, y) + log(1 + exp(min - max))`, aplicada primero a nivel de hilo, luego a nivel de warp y finalmente a nivel de bloque. En regimen limitado por memoria, esto reduce a la mitad el trafico de lectura.

La relevancia es practica: en la forma medida `(B, N) = (512, 128256)` sobre una H100, el kernel logra 0.0889 ms frente a 0.5807 ms de `torch.logsumexp` en modo eager, un factor de 6.53x. El repositorio tiene un tamano de 0.0 GB, 5 descargas y 0 likes, y fue creado el 7 de diciembre de 2026. Solo incluye el kernel float32; las variantes de entrada FP16 e entera Q16.16 del proyecto original no estan empaquetadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernel CUDA (reduccion por filas con fusion de max y suma de exponenciales); no es una red neuronal |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible; solo se empaqueta el kernel float32 (las variantes FP16 y Q16.16 del upstream no estan incluidas) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT, copyright 2026 de los autores de FuseLSE |
| Formato de pesos | no disponible (no aplica); el paquete contiene una compilacion para PyTorch 2.14 con CUDA 13.0 en x86_64 Linux, bajo `build/` |

## Arquitectura y entrenamiento

No hay entrenamiento ni pesos: se trata de codigo CUDA. El kernel implementa una reduccion por filas con la identidad de fusion log-sum-exp por pares. Cada hilo acumula sus elementos en un logsumexp corriente; despues, los warps y el bloque combinan sus resultados parciales con la misma identidad. Esto evita la segunda pasada de la implementacion clasica, que primero calcula el maximo y luego la suma de exponenciales. El paper lo describe como "kernel fusion at the memory wall", complementado con aritmetica entera "at the compute wall" para las variantes no empaquetadas.

El paquete es una reempaquetado del codigo upstream `fused_fp32_kernel.cu` (commit `5a4d912`), con dos cambios: se sustituye `<torch/extension.h>` por `<torch/all.h>` y el modulo pybind11 se reemplaza por registro de operadores Torch. El wrapper de autograd es el `autograd.py` original sin modificar. La compilacion usa la misma bandera `--use_fast_math` que el proyecto de referencia. Las operaciones incluyen implementaciones fake, por lo que funcionan bajo `torch.compile(fullgraph=True)`.

## Capacidades

- Calculo de logsumexp por filas sobre tensores float32 contiguos en CUDA, con la firma `onepass_lse_float(x)` para la ruta rapida y `onepass_lse_float_robust(x)` con manejo IEEE de NaN e infinitos.
- Reemplazo directo de `torch.logsumexp` con autograd mediante `logsumexp(x, dim=-1, keepdim=False)`, que usa el kernel robusto para tensores float32 CUDA reducidos sobre la ultima dimension y delega en `torch.logsumexp` en cualquier otro caso.
- Retropropagacion implementada como `onepass_lse_float_backward(grad, x, lse)`, que calcula `grad * exp(x - lse)` reutilizando la salida guardada del forward.
- Compatibilidad con `torch.compile(fullgraph=True)` gracias a las implementaciones fake de los operadores.
- No ofrece tool calling, agentes, capacidades multilingues ni generacion de texto: es una primitiva numerica.

## Casos de uso

- Inferencia de modelos con vocabulario grande: en la softmax de atencion y en el calculo de probabilidades sobre logits de forma `(B, 128256)`, el kernel reduce el tiempo de la operacion de 0.5807 ms a 0.0889 ms en H100, lo que se traduce en un ahorro apreciable cuando se repite en cada capa y cada paso de decodificacion.
- Entrenamiento de transformers con perdida sobre vocabulario completo: el ahorro de ancho de banda en la reduccion de logits alivia la presion sobre HBM en el paso backward, donde el kernel de retropropagacion reutiliza la salida del forward.
- Sustitucion directa en codigo PyTorch existente: al exponer `logsumexp` con autograd y semantica identica a `torch.logsumexp`, se puede integrar cambiando una llamada, sin reescribir el grafo.
- Pipelines compilados con `torch.compile`: las implementaciones fake permiten capturar el grafo completo sin romper la compilacion, util en despliegues que ya usan `fullgraph=True`.
- Calculo de metricas y normalizaciones en investigación: cualquier rutina que reduzca matrices float32 por filas (normalizacion de log-probabilidades, particiones de mezclas, calculo de entropia) se beneficia del modo de una sola pasada.
- Prototipado de kernels en el ecosistema `kernels`: sirve como referencia de como reempaquetar un kernel CUDA de un paper con registro de operadores Torch y cargarlo con `get_local_kernel`.

## Benchmarks y rendimiento

Medido en H100 80GB con forma `(B, N) = (512, 128256)`, entradas float32 `U(-100, 0)`, eventos CUDA alrededor de 100 llamadas tras calentamiento, media de 3 ejecuciones y tiempo de compilacion excluido. Los numeros provienen de una reproduccion independiente de la Tabla 6 del paper, que coincidio con la fila de H100 del paper dentro del 0.6%.

| Metodo | ms | Aceleracion de FuseLSE |
|---|---:|---:|
| FuseLSE `onepass_lse_float` | 0.0889 | — |
| `torch.compile(torch.logsumexp)` | 0.1636 | 1.84x |
| JAX/XLA `jax.nn.logsumexp` | 0.1851 | 2.08x |
| `torch.logsumexp` eager | 0.5807 | 6.53x |

El error absoluto maximo frente a `torch.logsumexp` es de 9.5e-06.

## Requisitos de hardware

- GPU NVIDIA con soporte CUDA; la medicion de referencia se hizo en una H100 80GB.
- Entorno de compilacion: PyTorch 2.14 con CUDA 13.0 sobre x86_64 Linux; la compilacion incluida en `build/` esta ligada a esa combinacion.
- VRAM: no aplica como requisito del kernel en si; el consumo depende del tensor de entrada. Para la forma medida `(512, 128256)` en float32, la entrada ocupa aproximadamente 262 MB.
- No cabe ni deja de caber en GPU de consumo en el sentido habitual: cualquier GPU CUDA compatible con la version de PyTorch y CUDA indicada puede ejecutarlo, pero no hay mediciones publicadas en RTX 4090 u otras tarjetas consumer.
- Despliegue: no se carga con `kernels.get_kernel` porque es un repositorio de modelo plano, no de tipo `kernel`. Debe descargarse con `snapshot_download` y cargarse con `get_local_kernel` (probado con `kernels` 0.19.1).
- Latencia y throughput: 0.0889 ms por llamada en la forma indicada sobre H100; no hay datos para otros tamanos ni otras GPU.

## Comparativa con modelos similares

| Implementacion | Enfoque | Pasadas sobre memoria | Tiempo (H100, forma medida) | Licencia |
|---|---|---:|---:|---|
| FuseLSE `onepass_lse_float` | Kernel CUDA fusionado | 1 | 0.0889 ms | MIT |
| `torch.compile(torch.logsumexp)` | Grafo compilado de PyTorch | no disponible | 0.1636 ms | BSD-3 (PyTorch) |
| JAX/XLA `jax.nn.logsumexp` | Compilacion XLA | no disponible | 0.1851 ms | Apache 2.0 (JAX) |
| `torch.logsumexp` eager | Implementacion de referencia | 2 | 0.5807 ms | BSD-3 (PyTorch) |

## Limitaciones y advertencias

- Solo se empaqueta el kernel float32; las variantes de entrada FP16 y Q16.16 del proyecto upstream no estan incluidas, lo que limita su uso en inferencia de precision reducida.
- `onepass_lse_float` asume entradas finitas; para NaN e infinitos hay que usar `onepass_lse_float_robust`, con un coste no documentado en el README.
- La compilacion incluida esta atada a PyTorch 2.14, CUDA 13.0 y x86_64 Linux; otros entornos requeriran recompilar el codigo fuente.
- No es cargable con `kernels.get_kernel`; el flujo de carga requiere `get_local_kernel` y descarga manual del snapshot.
- El repositorio tiene 5 descargas y 0 likes, sin senales de adopcion ni mantenimiento por parte de terceros; el empaquetado es de un usuario distinto al de los autores del paper.
- La licencia MIT permite uso comercial, pero el copyright corresponde a los autores de FuseLSE y el empaquetado anade los cambios descritos; conviene conservar el aviso de licencia al redistribuir.
- No hay resultados de benchmarks fuera de la forma `(512, 128256)` en H100, ni datos de latencia en otras GPU, por lo que la extrapolacion a otros tamanos de lote o vocabulario no esta respaldada por mediciones publicadas.
- Al ser una primitiva numerica, no tiene sesgos de lenguaje ni riesgo de alucinacion, pero un error de integracion (por ejemplo, usar la ruta no robusta con logits que contengan `-inf` de mascaras de atencion) puede propagar NaN silenciosamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yhna/fuselse-kernel
- Paper: https://arxiv.org/abs/2610.33647
- Codigo upstream: https://github.com/lingyunyao/fuselse (commit `5a4d912`)
