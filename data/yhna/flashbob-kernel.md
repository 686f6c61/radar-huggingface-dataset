# yhna/flashbob-kernel

## Resumen

FlashBoB es un paquete de kernels en Triton que implementa el segundo paso backward (backward-over-backward) exacto para atención softmax con producto escalar escalado. Lo desarrollan Anthony Givans, Michael Crawshaw y Mingrui Liu (MingruiLiu-ML-Lab) y se publica como repositorio de tipo `kernels` en Hugging Face, empaquetado a partir del código del artículo arXiv 2609.24089. No es un modelo de lenguaje: es una pieza de infraestructura de entrenamiento para métodos de segundo orden (productos Hessiano-vector, optimizadores tipo Sophia-H) que necesitan derivadas de segundo orden a través de la atención.

El problema que resuelve es el coste de memoria y tiempo del backward-over-backward: la implementación matemática de PyTorch materializa la matriz de atención N x N, lo que hace inviable el cálculo a partir de ciertas longitudes de secuencia. FlashBoB calcula el resultado de forma exacta sin materializar esa matriz, de modo que la memoria crece de forma lineal con la longitud de secuencia. En la reproducción independiente sobre A100 80 GB con N = 32.768, FlashBoB completa un paso (forward, primer backward y segundo backward) en 604 ms con 4.428 MiB de pico, mientras que la ruta math de PyTorch agota la memoria.

Es relevante ahora porque el entrenamiento con información de segundo orden y los optimizadores tipo Hessiano están ganando tracción, y hasta la fecha faltaba una implementación eficiente y empaquetada del backward-over-backward de la atención que pudiera integrarse en un `torch.autograd.grad` con `create_graph=True`. El paquete es puro Triton, con un único build (`build/torch-cuda`) probado con PyTorch 2.14.1 y CUDA 13.0, y licencia BSD 3-Clause.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kernels Triton para atención softmax (segundo backward exacto, sin materializar la matriz N x N) |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica; soporta secuencias de hasta 32.768 tokens en las pruebas publicadas (memoria lineal) |
| Tipos de cuantizacion | no aplica; entrada en FP16 o BF16 |
| Idiomas soportados | no aplica |
| Licencia | BSD 3-Clause (copyright Anthony Givans, Michael Crawshaw y Mingrui Liu) |
| Formato de pesos | no aplica; build Triton en `build/torch-cuda` |
| Head dim soportada | 32, 64, 128 |
| Layout de entrada | `[B, H, N, D]` (batch, heads, secuencia, dim de cabeza) |
| Variantes de atención | MHA cuadrada, GQA, MQA, ventana deslizante causal |
| Libreria | `kernels` (probado con 0.19.1) |

## Arquitectura y entrenamiento

FlashBoB no es un modelo entrenado, sino un conjunto de kernels de cómputo. Implementa en Triton el backward-over-backward de la atención softmax: dado un grafo de autograd con `create_graph=True`, el segundo `torch.autograd.grad` que calcula productos Hessiano-vector se ejecuta mediante los kernels de FlashBoB en lugar de la ruta matemática de PyTorch. La innovación técnica es de E/S: el kernel evita materializar la matriz de atención N x N y la escribe por bloques, de forma que el pico de memoria crece linealmente con la longitud de secuencia en lugar de cuadráticamente.

La API expuesta es `sdpa_bob(q, k, v, *, is_causal=False, scale=None, window_size=0, q_offset=None, k_offset=0)`, pensada como sustituto directo de `F.scaled_dot_product_attention`. Acepta tensores `[B, H, N, D]` en FP16 o BF16 con dimensión de cabeza 32, 64 o 128, y cubre atención multi-cabeza cuadrada, grouped-query attention, multi-query attention y ventanas causales deslizantes. El paquete es una reempaquetación del repositorio upstream en el commit `9f54dac`, con imports relativos de `bob` y una diferencia: la atención rectangular (longitudes de query y key distintas) recurre siempre al fallback de PyTorch del upstream, porque la ruta rápida de flash-attn añadiría una dependencia no permitida por el Hub.

## Capacidades

- Cálculo exacto del segundo backward de atención softmax, apto para productos Hessiano-vector y optimizadores de segundo orden (Sophia-H y similares).
- Sustituto directo de `F.scaled_dot_product_attention` con `sdpa_bob`, integrable en grafos de autograd existentes.
- Soporte de atención multi-cabeza cuadrada, grouped-query attention (GQA) y multi-query attention (MQA).
- Soporte de máscara causal y ventanas causales deslizantes mediante `is_causal`, `window_size`, `q_offset` y `k_offset`.
- Precisión FP16 y BF16 con dimensión de cabeza 32, 64 y 128.
- Memoria lineal en la longitud de secuencia (sin matriz N x N materializada).
- Compatible con `torch.autograd.grad(..., create_graph=True)` para derivadas de orden superior.
- No incluye generación de texto, visión, audio, tool calling ni capacidades lingüísticas: es infraestructura numérica.

## Casos de uso

- Entrenamiento con optimizadores de segundo orden: integrar `sdpa_bob` en el forward de un transformer para que el segundo backward de la atención se ejecute con los kernels de FlashBoB, habilitando Sophia-H u optimizadores que usan información de curvatura en modelos con atención.
- Cálculo de productos Hessiano-vector para análisis de robustez: estimar la curvatura de la pérdida respecto a los pesos o las activaciones en modelos de atención con secuencias largas, donde la ruta math de PyTorch agota la memoria.
- Ajuste fino con regularización de segundo orden: usar los HVP para penalizaciones de curvatura o sharpness-aware training en modelos de lenguaje, con pico de memoria controlado (4.428 MiB a N = 32.768 en A100 80 GB).
- Investigación en interpretabilidad basada en Hessianos: calcular matrices de influencia o sensibilidad de capas de atención en secuencias de hasta 32.768 tokens sin recurrir a aproximaciones.
- Destilación y compresión consciente de curvatura: emplear el backward-over-backward exacto para estimar la importancia de parámetros en capas de atención durante la poda.
- Benchmarking de kernels de atención: usar la reproducción publicada (A100 80 GB, batch 4, 12 cabezas, head dim 64, causal, BF16) como referencia para comparar implementaciones propias de backward-over-backward.
- Prototipado de métodos de segundo orden en investigación académica: el paquete es puro Triton con un único build, lo que simplifica la instalación en entornos con PyTorch 2.14.1 y CUDA 13.0.

## Benchmarks y rendimiento

Datos medidos en A100 80 GB, forma de la Tabla 1 del artículo: batch 4, 12 cabezas, head dim 64, causal, BF16. Un paso incluye forward, primer backward y segundo backward; mediana de 100 iteraciones. Cifras de una reproducción independiente de la Tabla 1 sobre Modal.

| N | FlashBoB ms | PyTorch math SDPA ms | FlashBoB pico MiB | math pico MiB |
|---:|---:|---:|---:|---:|
| 1.024 | 1,66 | 17,59 | 293 | 2.417 |
| 4.096 | 11,01 | 265,59 | 1.122 | 34.962 |
| 8.192 | 40,30 | out of memory | 1.107 | — |
| 32.768 | 604,06 | out of memory | 4.428 | — |

No se han publicado resultados de benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K) porque no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: depende de la longitud de secuencia; con la forma medida, 293 MiB a N = 1.024, 1.122 MiB a N = 4.096, 1.107 MiB a N = 8.192 y 4.428 MiB a N = 32.768 (batch 4, 12 cabezas, head dim 64, BF16).
- GPU recomendadas: A100 80 GB es la plataforma de referencia de las mediciones; cualquier GPU con soporte de Triton y BF16 debería funcionar, aunque no se publican cifras para otras.
- GPU de consumo: no se han publicado mediciones en RTX 4090 u otras GPU consumer; el pico de memoria medido es bajo, pero la viabilidad depende de la compatibilidad de Triton y de la versión de CUDA.
- Despliegue: no se sirve con vLLM, llama.cpp, Ollama ni TGI; se carga como kernel local con `kernels.get_local_kernel` (probado con `kernels` 0.19.1). No es un repositorio de tipo Kernel Hub, por lo que `kernels.get_kernel` no puede cargarlo.
- Entorno: build único `build/torch-cuda`, probado con PyTorch 2.14.1 y CUDA 13.0; al ser Triton puro, no está atado a una versión concreta de PyTorch o CUDA.
- Latencia y throughput: 1,66 ms por paso a N = 1.024; 11,01 ms a N = 4.096; 40,30 ms a N = 8.192; 604,06 ms a N = 32.768 (A100 80 GB, forma indicada).

## Comparativa con modelos similares

| Implementación | Tipo | Segundo backward exacto | Memoria | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlashBoB | Kernels Triton | Sí, sin matriz N x N | Lineal en N | BSD 3-Clause | Hugging Face (`yhna/flashbob-kernel`) y GitHub upstream |
| PyTorch math SDPA | Implementación de referencia | Sí, materializa N x N | Cuadrática en N; OOM a N = 8.192 en la forma medida | BSD-style | Incluida en PyTorch |
| FlashAttention (upstream) | Kernels CUDA | El backward-over-backward no es su objetivo principal | Lineal en el primer backward | BSD 3-Clause | GitHub y paquetes |
| Kernel Hub de `kernels` | Repositorios de kernels | Depende del kernel | Depende del kernel | Variable | Hugging Face |

No se dispone de comparativas publicadas frente a otras implementaciones específicas de backward-over-backward en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni capacidades multilingües; cualquier uso como modelo sería un error de categoría.
- Solo cubre atención cuadrada, GQA y MQA; la atención rectangular (longitudes de query y key distintas) recurre siempre al fallback de PyTorch del upstream, con el coste de memoria asociado.
- La dimensión de cabeza está restringida a 32, 64 y 128; otras dimensiones no están soportadas.
- Solo FP16 y BF16; no se documenta soporte de FP32 ni de cuantización.
- No es un repositorio de tipo Kernel Hub: `kernels.get_kernel` falla; hay que descargarlo con `snapshot_download` y cargarlo con `get_local_kernel`.
- El paquete se probó con `kernels` 0.19.1, PyTorch 2.14.1 y CUDA 13.0; otras combinaciones no están verificadas.
- Las cifras de rendimiento provienen de una reproducción independiente sobre Modal con A100 80 GB; no se garantizan en otros hardware ni con otras formas de tensor.
- El repositorio tiene 4 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es mínima.
- Licencia BSD 3-Clause: permite uso comercial y modificación con atribución y sin respaldo; requiere conservar el aviso de copyright de Anthony Givans, Michael Crawshaw y Mingrui Liu.
- Al ser kernels numéricos, los fallos se manifiestan como resultados incorrectos o caídas de memoria, no como alucinaciones; conviene validar contra la implementación de referencia en cada caso de uso.

## Enlaces

- Hugging Face: https://huggingface.co/yhna/flashbob-kernel
- Artículo: https://arxiv.org/abs/2609.24089
- Repositorio upstream: https://github.com/MingruiLiu-ML-Lab/FlashBoB (commit `9f54dac`)
- Libreria `kernels`: https://github.com/huggingface/kernels
