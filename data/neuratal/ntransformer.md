# Neuratal/ntransformer

## Resumen
NTransformer v2.2.1 es un motor de entrenamiento e inferencia para modelos de lenguaje de tipo decoder-only desarrollado por Neuratal (https://neuratal.com), implementado en PyTorch y Triton con soporte nativo de FP8. No se trata de un modelo preentrenado con pesos publicados, sino de un framework completo de entrenamiento e inferencia optimizado para hardware modesto, que incluye kernels propios, entrenamiento en FP8, MoE con Grouped GEMM y decodificacion acelerada mediante CUDA Graphs. El autor lo describe como un motor "ultra-rapido y transparente" capaz de entrenar y ejecutar modelos en una unica GPU para portatiles RTX 4060 con 7.625 GiB de VRAM util.

El repositorio de Hugging Face ocupa 0,0 GB y no contiene pesos: la distribucion se realiza a traves del codigo fuente en GitHub (github.com/Neuratal/NTransformer) bajo licencia Apache-2.0. La version actual reporta 574 tests superados, 3 omitidos y 0 fallos. El proyecto agrupa arquitecturas Dense, MoE Sparse/Coarse y la arquitectura llamada Frontier (Gated DeltaNet + mHC), con maximos publicados de 40 861 tok/s en un modelo Dense de 149 M y 1 140 tok/s en decodificacion con CUDA Graphs sobre una RTX 4060 Laptop de 8 GB.

Es relevante para desarrolladores e investigadores que quieran reproducir entrenamientos completos desde cero con presupuesto de hardware reducido: el propio autor publico un modelo MoE de 205 M de parametros (10 M activos) entrenado en 20 horas sobre esa misma GPU portatil, bajo licencia CC0-1.0. La ficha describe el framework y sus componentes; los pesos de los modelos entrenados con el se publican por separado (por ejemplo, en Neuratal/yuki-nos1-205m-a10m-base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer, con variantes Dense, MoE (sparse y coarse) y Frontier (Gated DeltaNet + mHC); atencion con GQA, RoPE, atencion flash y flex |
| Parametros totales | No disponible (framework sin pesos publicados; los modelos de ejemplo cubren de 75 M a 1,8 B) |
| Parametros activos | No disponible (variantes MoE con top-1 y top-4; ejemplos: 1 B A100 M, 280 M A28 M, 1,8 B A200 M) |
| Longitud de contexto | No disponible (el vocabulario del NTokenizer es configurable; se usan V=32K y V=262K en entrenamientos Dense) |
| Tipos de cuantizacion | FP8 E4M3 en entrenamiento e inferencia; BF16; optimizadores de bajo coste MiniAdamW e INT8 AdamW; no se documenta cuantizacion GGUF |
| Idiomas soportados | Ingles y turco (etiquetas en y tr); no disponible para el resto |
| Licencia | Apache-2.0 para el framework (NTokenizer bajo CC-BY-SA-4.0) |
| Formato de pesos | No disponible (el framework no incluye pesos preentrenados; los checkpoints publicados aparte usan formatos de PyTorch) |

## Arquitectura y entrenamiento
El motor implementa un transformer decoder-only modular con atencion GQA, RoPE, SwiGLU y RMSNorm, sobre el que se encienden y apagan variantes con flags. Incluye mecanismos como Gated Attention, Canon, QK-Norm y Value Residual (la mejora G1QKV deja la validacion en 8.3909 nats contra 8.5575), y la arquitectura Frontier combina Gated DeltaNet (con inversion de Schur ponderada por WY, 0,808 ms por capa frente a 5,797 ms, 7,17x) con mHC. Para MoE hay Grouped GEMM, un kernel Fused MoE con epilogue de actualizacion en registro que elimina 4,76 GB por paso y reduce en 1 008 lanzamientos sobre MoE 1 B, y la variante Coarse High-Active con FP8SwiGLU y pad_to=16 sin copias.

El entrenamiento se ha optimizado con kernels Triton propios: Cut Cross-Entropy v2 (17,16 ms frente a 37,59 ms, 2,19x y 100 MiB menos de VRAM), MiniAdamW (266,5 GB/s frente a 122,5 GB/s, 2,18x) e INT8 AdamW. El optimizador Muon en BF16 fragmentado (PE(4)) reduce un 50 % la VRAM del optimizador y mejora la perdida de validacion en 0,4557 nats frente a MiniAdamW a igual tiempo de reloj. Se usa entrenamiento en FP8 E4M3 nativo con Tensor Cores sm_89+ (116,2 TF frente a 45,3 TF en BF16) y decodificacion con CUDA Graphs (0,88 ms/token, GEMV fusionado M=1 de 5,33x). No se documenta en la informacion disponible ninguna fase de RLHF o DPO.

## Capacidades
- Generacion de texto autorregresiva en arquitecturas Dense, MoE y Frontier.
- Entrenamiento desde cero de modelos de lenguaje con optimizadores y kernels de bajo consumo de memoria.
- Mixture of Experts con enrutamiento top-1 y top-4, hasta 64 expertos y 1,8 B de parametros totales en 8 GB de VRAM.
- Inferencia acelerada con CUDA Graphs y atencion flash/flex.
- Soporte de ventana de contexto y vocabularios de hasta 262K tokens via NTokenizer.
- Compatibilidad con gradiente sin checkpointing en MoE de 1 B (ahorro de 6,40 a 4,90 GiB).
- Capacidades multilingues limitadas a ingles y turco segun las etiquetas del repositorio.
- No se documentan tool calling, function calling, capacidades de agentes, vision ni audio en la informacion disponible.

## Casos de uso
- Investigacion academica con presupuesto reducido: permite entrenar modelos Dense de 75 M a 500 M y MoE de 280 M activos sobre una RTX 4060 Laptop, con registros completos de optimizacion y curvas de validacion (~24 h para 2,98 B de tokens en un Dense de 149 M).
- Reproducibilidad de experimentos de arquitectura: los flags de Gated Attention, QK-Norm, Value Residual, Muon o Gated DeltaNet permiten comparar variantes con el mismo pipeline y los 574 tests del repositorio.
- Formacion tecnica sobre kernels Triton: el codigo incluye implementaciones de Cut Cross-Entropy, MiniAdamW y Fused MoE con metricas de rendimiento publicadas que sirven como material de estudio.
- Generacion de texto local y privada: los checkpoints publicados aparte (por ejemplo, Yuki 205M-A10M) caben en 2,75 GiB de VRAM y pueden ejecutarse sin conexion en una GPU de consumo.
- Entrenamiento de modelos multilingues en turco e ingles: las etiquetas del repositorio cubren ambos idiomas y el corpus de ejemplo (6,31 B de tokens CC0/public-domain) esta documentado.
- Prototipado de arquitecturas hibridas: Gated DeltaNet con inversion de Schur y mHC permite experimentar con alternativas a la atencion cuadratica a velocidades de un portatil.
- Descarga y despliegue de modelos pequenos para automatizacion: NTokenizer con vocabulario de 262K reduce el coste de tokenizacion en tareas de dominio especifico.

## Benchmarks y rendimiento
Las cifras disponibles son de rendimiento del motor, no de calidad de tareas estandar (MMLU, HumanEval, GSM8K no se publican).

| Escenario | Antes | v2.2.1 | Mejora | VRAM |
|---|---:|---:|---:|---:|
| Pico FP8 E4M3 (sm_89+) | 45,3 TF (BF16) | 116,2 TF | 2,56x | no disponible |
| Dense 500M | 378,4 ms | 243,5 ms (16,8k tok/s) | 1,55x | 4,48 GiB |
| Dense 300M / 200M / 150M / 75M FP8 | v2.1 BF16 | 25,0k / 35,3k / 42,7k / 76,9k tok/s | 1,33x-1,47x | 3,33 / 2,32 / 1,95 / 1,22 GiB |
| MoE 1B A100M sin checkpointing | 321,1 ms | 137,2 ms (29,8k tok/s) | 2,34x | 4,90 GiB |
| MoE 280M A28M | 88,3 ms | 49,8 ms (82,2k tok/s) | 1,77x | 1,68 GiB |
| MoE 1,8B A200M (64 expertos, top-4) | OOM en 8 GB | 10,3k tok/s | nuevo | 5,49 GiB |
| Decodificacion CUDA Graph (75M / 280M) | 933 / 732 tok/s | 1 140,6 / 1 132,7 tok/s | 1,22x / 1,55x | 0,88 ms/tok |
| Dense 149,0M 24 h (V=32K, L=13) | no disponible | 40 861 tok/s, 22,5 h, 2,98 B tokens | no disponible | no disponible |
| Dense 141,1M 24 h (V=262K, L=11) | no disponible | 36 842 tok/s, 23,6 h | no disponible | 3,61 GiB |

Perdida de validacion publicada: 8,3909 nats con G1(headwise) + QK-Norm + ValueResidual frente a 8,5575 sin ellos; Muon PE(4) 8,8536 frente a MiniAdamW 9,3093. No hay resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia: configurable; los modelos Dense de 75 M a 500 M ocupan entre 1,22 y 4,48 GiB para entrenamiento FP8, y el MoE de 1,8 B cabe en 5,49 GiB; la decodificacion CUDA Graph consume 0,88 ms por token en modelos de 75 M y 280 M.
- GPU recomendadas: cualquier GPU con sm_89 o superior para FP8 nativo (por ejemplo, RTX 4060/4090, L40S, H100); en GPUs anteriores el motor funciona en BF16 con menor rendimiento.
- Cabe en GPU de consumo: si; el entorno de referencia es una RTX 4060 Laptop de 7,625 GiB de VRAM util con 8 GB nominates; soporta modelos de hasta 1,8 B en MoE.
- Opciones de despliegue: el proyecto es PyTorch + Triton con CUDA Graphs; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: hasta 1 140 tok/s en decodificacion (75M), 40 861 tok/s en entrenamiento (149M) y 82 200 tok/s en MoE de 280M, medidos en TPU de portatil, torch 2.15.0+cu132 y Triton 3.9.0.
- Tensiones termicas: los resultados se obtuvieron bajo "heat-soak" a 80 grados, lo que indica ejecucion sostenida.

## Comparativa con modelos similares

| Aspecto | NTransformer v2.2.1 | Megatron-LM | DeepSpeed |
|---|---|---|---|
| Tipo | Motor de entrenamiento e inferencia PyTorch/Triton con FP8 y MoE | Framework de entrenamiento distribuido NVIDIA | Framework de entrenamiento e inferencia optimizado |
| Escala objetivo | Una GPU de consumo (8 GB) | Multi-GPU y clusters | Multi-GPU y clusters |
| FP8 nativo | Si, con kernels Triton propios y fusión FP8SwiGLU | Si | Parcial |
| MoE | Sparse y coarse, Grouped GEMM, Fused MoE | Si | Si |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Pesos preentrenados | No incluidos (checkpoints aparte, por ejemplo Yuki 205M-A10M) | No aplica | No aplica |
| Reproducibilidad en portatil | Documentada con 574 tests y registros | No documentada para 8 GB | No documentada para 8 GB |

No se dispone de comparativas de calidad de tareas frente a modelos preentrenados de referencia; el foco del proyecto es el coste de entrenamiento por token y el uso de VRAM.

## Limitaciones y advertencias
- No es un modelo de lenguaje utilizable directamente: el repositorio no contiene pesos preentrenados y el README advierte explicitamente de ello; los modelos entrenados se publican en otros repositorios.
- La calidad del modelo dependera enteramente del conjunto de datos y del presupuesto de entrenamiento; las cifras de perdida publicadas (8,3909 nats) no equivalen a resultados de tareas estandar.
- Riesgo de alucinacion: al no haber RLHF ni evaluaciones de seguridad documentadas, los modelos entrenados con el framework pueden alucinar y no incorporan salvaguardas de alineacion.
- Idiomas: el soporte declarado se limita a ingles y turco; no se documenta un rendimiento en otros idiomas.
- Compatibilidad de hardware: las optimizaciones FP8 requieren GPUs sm_89 o superiores; en otras arquitecturas el rendimiento cae al de BF16.
- Licencia: el framework es Apache-2.0, pero NTokenizer usa CC-BY-SA-4.0, lo que impone obligaciones de atribucion y comparticion en los modelos entrenados con ese tokenizador.
- Adopcion temprana: el proyecto tiene 0 descargas y 1 "like" en Hugging Face; la version 2.2.1 se creo el 19 de noviembre de 2026 y se actualizo el 28 de diciembre de 2026, por lo que la madurez del ecosistema es baja.
- Los numeros de throughput corresponden a un unico entorno (RTX 4060 Laptop, torch 2.15.0+cu132, Triton 3.9.0) y no deben extrapolarse sin validacion propia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Neuratal/ntransformer
- GitHub del proyecto: https://github.com/Neuratal/NTransformer
- Release v2.2.1: https://github.com/Neuratal/NTransformer/releases/tag/v2.2.1
- Registro de optimizacion: https://github.com/Neuratal/NTransformer/blob/v2.2.1/OPTIMIZATION_LOG.md
- Informe de optimizacion: https://github.com/Neuratal/NTransformer/blob/v2.2.1/benchmarks/OPTIMIZATION_REPORT.md
- Comparativa: https://github.com/Neuratal/NTransformer/blob/v2.2.1/docs/comparison.md
- Modelo entrenado con el framework (Yuki Base 205M-A10M): https://huggingface.co/Neuratal/yuki-nos1-205m-a10m-base
- Sitio del autor: https://neuratal.com
