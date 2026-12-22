# wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-K3.5

## Resumen

Qwen4-35B-A3B-FITQ2-K3.5 es una cuantización del modelo Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de Qwen con capacidad de entrada imagen-texto, publicada por el usuario wrldsuksgo2mars. El modelo base cuenta con unos 25.900 millones de parámetros (25.885.837.025 según los metadatos del Hub) y una arquitectura MoE con 40 capas de expertos enrutados y 256 expertos por capa, además de una capa MTP (multi-token prediction).

La particularidad de esta versión es el esquema de cuantización FITQ 2.0, que codifica los expertos enrutados a 3,5 bits por peso con un único código (`fq3p5`) y mantiene el núcleo denso y el `lm_head` en un código FITQ 2.0 `fq6`. El resultado son 10 ficheros safetensors con un total de 39,32 GB.

Es relevante ahora porque explora la compresión extrema de MoE para reducir el coste de memoria de un modelo de 35B a ~3,5 bpw, aunque con una limitación crítica: requiere el cargador FITQ 2.0 de CuteAFD y no es compatible con Transformers, vLLM ni otros runtimes estándar. El propio autor advierte de que la fidelidad del motor no se ha medido y que la ficha no hace ninguna afirmación de calidad.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con 40 capas de expertos enrutados, 256 expertos por capa, capa MTP y torre de visión |
| Parámetros totales | 25.885.837.025 (metadatos del Hub; el nombre indica 35B-A3B) |
| Parámetros activos | No disponible (el nombre indica A3B, ~3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FITQ 2.0: `fq3p5` (3,5 bpw) en expertos enrutados; `fq6` en núcleo denso y `lm_head`; resto de tensores sin cuantizar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (la del modelo base Qwen4-35B-A3B) |
| Formato de pesos | safetensors (10 ficheros, 39,32 GB) + `fitq_manifest.json` y `cuteafd.json` |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen con 40 capas de expertos enrutados, 256 expertos por capa (matrices gate/up/down) y una capa MTP adicional, más una torre de visión que lo habilita para tareas image-text-to-text. La cuantización FITQ 2.0 codifica 31.488 matrices de expertos enrutados con el código `fq3p5` a 3,500000 bits por peso, mientras que las 260 matrices lineales del núcleo denso y el `lm_head` usan el código `fq6`. La torre de visión, los embeddings, los routers, las normas y otros 996 tensores pequeños se conservan tal cual en el modelo fuente, igual que las 128 tablas PLE (per-layer n-gram embedding). Cada matriz cuantizada lleva signos de entrada (±1) y escalas de fila en FP32 con una rotación de anchura 128.

El proceso de cuantización se realizó con la herramienta MCQ de cuteafd (commit `5e86ad74`) y el codificador FITQ 2.0 de tpurtell/GPTQModel (commit `7ea496ae`), partiendo del modelo fuente en BF16 (`Qwen/Qwen4-35B-A3B@c93e56b88723044caa5fb44d752795e41f7a0cc8`). La calibración usó el dataset `wrldsuksgo2mars/agentic-quant-panel-v3` (commit `e3ac6ee6`): 1.426 registros agénticos (1.135.459 tokens), 250 registros de paquete estándar (512.000 tokens) y 12 documentos largos completos (251.341 tokens), en total 1.898.800 tokens. Cada capa se calibró con las activaciones del modelo original y se aplicó el contrato de covarianza `fp32-products-k128-fp64-sum-fp32-storage-v1`. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento (heredadas del modelo base Qwen4-35B-A3B).
- Capacidad image-text-to-text: el pipeline declarado es image-text-to-text y la torre de visión se conserva sin cuantizar.
- Soporte de mezcla de expertos con 256 expertos por capa en 40 capas, más capa MTP.
- Capacidades multilingües: no disponible (los idiomas no están declarados en la ficha).
- Tool calling / function calling: no disponible explícitamente en la información proporcionada; el dataset de calibración es agéntico, pero la ficha no declara soporte.
- Modo de razonamiento con etiquetas think: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Evaluación de esquemas de cuantización extrema en MoE: este repositorio sirve para estudiar el impacto de FITQ 2.0 a 3,5 bpw sobre un MoE de 40 capas y 256 expertos, comparando con los hermanos de 3 bpw y 4 bpw del mismo encode.
- Investigación en compresión de pesos: el fichero `per-module-errors.csv` permite analizar el error de cuantización por módulo y validar el contrato de covarianza `fp32-products-k128-fp64-sum-fp32-storage-v1`.
- Desarrollo de runtimes alternativos: al requerir el cargador FITQ 2.0 de CuteAFD, es un caso de prueba para integrar formatos empaquetados en safetensors con manifiesto (`fitq_manifest.json`) y addendum de paquete (`cuteafd.json`).
- Despliegue con huella de memoria reducida: con 39,32 GB de pesos en 10 safetensors, permite cargar un MoE de ~25,9B parámetros en entornos donde el modelo en BF16 no cabe, siempre que se use CuteAFD.
- Reproducción de pipelines de calibración agéntica: el dataset `agentic-quant-panel-v3` y los commits documentados permiten reproducir el encode con MCQ y GPTQModel.
- Benchmarking de fidelidad de motor: dado que el autor indica que la fidelidad no está medida, el modelo es un candidato para medir degradación de calidad frente al modelo base en tareas de visión-lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la fidelidad del motor no se ha medido y que la ficha no hace ninguna afirmación de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: ~39,32 GB solo para los pesos en disco; el pico en memoria depende de la implementación del cargador FITQ 2.0 y del contexto, no disponible.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de pesos, se requiere una GPU con al menos ~40 GB de memoria (por ejemplo, A100 40/80 GB o H100), aunque no está confirmado por el autor.
- ¿Cabe en consumer GPU? No disponible; con 39,32 GB de pesos no cabe en GPUs de consumo de 24 GB sin mecanismos adicionales no documentados.
- Opciones de despliegue: exclusivamente CuteAFD con su cargador FITQ 2.0. Transformers, vLLM y otros runtimes no pueden cargar este repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ2-K3.5 | 25,9B (MoE 35B-A3B) | No disponible | FITQ 2.0, 3,5 bpw | Apache 2.0 | Solo con CuteAFD |
| Qwen4-35B-A3B-FITQ2-3bpw | No disponible | No disponible | FITQ 2.0, 3 bpw | Apache 2.0 | Solo con CuteAFD |
| Qwen4-35B-A3B-FITQ2-4bpw | No disponible | No disponible | FITQ 2.0, 4 bpw | Apache 2.0 | Solo con CuteAFD |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (BF16) | No disponible | BF16 | Apache 2.0 | Runtimes estándar (Transformers, vLLM) |

Los tres hermanos FITQ 2.0 provienen del mismo encode y difieren únicamente en los bits por peso (3, 3,5 y 4 bpw). El modelo base en BF16 es la referencia de calidad, pero no hay datos de benchmarks publicados para comparar.

## Limitaciones y advertencias

- Compatibilidad restringida: solo carga con el cargador FITQ 2.0 de CuteAFD; Transformers, vLLM y otros runtimes no son compatibles.
- Fidelidad no medida: el autor declara que no hay afirmación de calidad y que la fidelidad del motor no se ha medido.
- Riesgo de degradación por cuantización: 3,5 bpw en expertos enrutados es una compresión agresiva; el impacto real en tareas de razonamiento, código o visión no está cuantificado.
- Sesgos conocidos: no disponible; no se documentan sesgos del modelo base ni de la cuantización.
- Riesgo de alucinación: no disponible; no hay evaluación publicada.
- Idiomas soportados: no declarados en la ficha; no se puede confirmar cobertura multilingüe.
- Licencia: Apache 2.0 del modelo base; el repositorio solo cambia la codificación de pesos, por lo que las restricciones son las de Qwen4-35B-A3B.
- Repositorio con muy baja tracción (16 descargas, 0 likes) y creado en diciembre de 2026; conviene verificar la integridad de los ficheros antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-K3.5
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/LICENSE
- Hermano 3 bpw: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-3bpw
- Hermano 4 bpw: https://huggingface.co/wrldsuksgo2mars/Qwen4-35B-A3B-FITQ2-4bpw
- Dataset de calibración: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v3
- CuteAFD: https://github.com/tpurtell/cuteafd
- GPTQModel (fork con FITQ 2.0): https://github.com/tpurtell/GPTQModel
