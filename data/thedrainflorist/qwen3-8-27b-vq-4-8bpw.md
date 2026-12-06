# TheDrainFlorist/Qwen3.8-27B-VQ-4.8bpw

## Resumen

Qwen3.8-27B-VQ-4.8bpw es una cuantización vectorial (vector quantization, VQ) del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario TheDrainFlorist para su ejecución en Apple Silicon mediante MLX. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos que comprime el modelo original de aproximadamente 51,7 GiB en bf16 hasta 15,45 GiB, manteniendo el tokenizador, la torre de visión (333 tensores, 0,859 GiB) y el resto de la arquitectura intactos. El objetivo es hacer viable un modelo de gran tamaño en equipos con memoria unificada limitada sin degradar en exceso la fidelidad respecto al profesor bf16.

La relevancia de esta publicación reside en su metodología de evaluación: el autor mide la calidad de la cuantización mediante divergencia KL respecto a las top-64 del profesor bf16 sobre tres corpus (prosa, código y literatura), en lugar de confiar únicamente en la perplejidad. Según sus mediciones, la perplejidad no ordena correctamente estas conversiones, mientras que la KL sí. El resultado es un build que, con 3,3 % más bytes que una cuantización afín de 4 bits, se sitúa un 28 % más cerca del bf16 en KL.

El modelo subyacente es un transformer denso de Qwen con capacidades multimodales (visión) y de generación de texto conversacional. El repositorio incluye un `model.py` autocontenido que implementa el runtime VQ dentro del propio checkpoint, de modo que funciona con `mlx-lm` estándar sin parches. La licencia es Apache 2.0 y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.8), con torre de visión bf16 de 333 tensores (0,859 GiB) |
| Parametros totales | 12.918.033.648 (según safetensors del repo cuantizado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Vector quantization (VQ) a 4,8 bits por peso; se mencionan builds VQ de 3,9 y 4,5 bpw y afines q2, q3, q4, q6 y q8 del mismo autor |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con `model.py` incluido en el repo |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de la familia Qwen, con una torre de visión que se conserva en bf16 en todas las conversiones del autor. Esta publicación no entrena ni afina el modelo: aplica cuantización vectorial (k-means con semilla fija, según la model card) sobre los pesos, agrupando vectores en codebooks en lugar de usar escalas afines por grupo. El runtime VQ se distribuye como `model.py` dentro del checkpoint, de forma que `mlx-lm` estándar puede cargarlo sin modificaciones.

La model card documenta varias revisiones del runtime: una reparación del bundle para eliminar dependencias de un módulo inyectado en el entorno interno del autor, una actualización de kernels (lectura directa de activaciones desde memoria del dispositivo, prefill incremental) y una actualización posterior con kernels para geometrías de codebook grande y subvectores irregulares, con ganancias de hasta 1,46x y 1,34x en prefill en las configuraciones afectadas. También se menciona decodificación especulativa mediante un sidecar MTP (`mtp-head-q6.safetensors`) compatible con un fork de exo, aunque con la advertencia de que, al activarlo, exo sirve peticiones de forma secuencial.

## Capacidades

- Generación de texto conversacional en inglés.
- Procesamiento multimodal de imágenes gracias a la torre de visión bf16 conservada íntegramente.
- Razonamiento y generación de código, evaluados por el autor en su corpus de código público.
- Ejecución en Apple Silicon mediante MLX, con pesos y runtime incluidos en el mismo repositorio.
- Decodificación especulativa opcional (MTP) en despliegues con el fork de exo.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el build ocupa 15,45 GiB y, según la model card, la memoria pico iguala el tamaño en disco, por lo que encaja en equipos de 32 GB o más sin swapping agresivo.
- Asistentes conversacionales en local para desarrollo: permite probar prompts multi-turno en inglés sin depender de APIs externas, con un modelo de 12.900 millones de parámetros y calidad cercana a bf16 según la KL medida.
- Análisis de documentos con imágenes: la torre de visión se mantiene en bf16, de modo que tareas de descripción de imágenes o extracción de información visual conservan la fidelidad del modelo original.
- Evaluación de técnicas de cuantización: el repositorio sirve como referencia reproducible para comparar VQ frente a cuantización afín con la misma instrumentación de KL sobre tres corpus.
- Prototipado de pipelines de código: útil para generar y revisar fragmentos de código en local antes de integrarlos en flujos de CI/CD, aunque sin garantías de tool calling documentadas.
- Investigación en compresión de modelos: el `model.py` autocontenido y el sidecar MTP permiten experimentar con kernels VQ y decodificación especulativa sobre MLX.
- Despliegue en clústeres pequeños de Macs: la model card describe instrucciones multi-Mac con el fork de exo, adecuadas para servir el modelo entre varios nodos.

## Benchmarks y rendimiento

La model card proporciona mediciones de divergencia KL (millinats por token) respecto al profesor bf16, sobre las top-64 cacheadas y 12.288 tokens, en tres corpus. La tabla siguiente reproduce los datos publicados:

| Build | GiB | Prosa | Código | Literatura | Media | Top-1 |
|---|---|---|---|---|---|---|
| VQ-3.9bpw | 12,47 | 140,4 | 39,8 | 581,7 | 254,0 | 86,0 % |
| Afín q4 (del autor) | 14,95 | 67,4 | 23,2 | 314,3 | 135,0 | 90,5 % |
| VQ-4.5bpw | 14,45 | 54,4 | 20,9 | 287,6 | 120,9 | 90,9 % |
| VQ-4.8bpw (este modelo) | 15,45 | 61,2 | 16,5 | 207,3 | 95,0 | 91,1 % |
| Afín q8 (del autor) | 27,48 | 3,2 | 0,6 | 4,9 | 2,9 | 98,5 % |

El autor señala que el daño de la cuantización se concentra en texto literario y que la perplejidad no ordena estos builds correctamente. En la medición antigua (solo prosa, 2.048 tokens) este modelo obtenía 32,8 mnats/token y 90,8 % de acuerdo top-1, frente a 45,8 mnats y 89,8 % del afín q4. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 15,45 GiB en disco y, según la model card, memoria pico equivalente al tamaño en disco en la revisión actual.
- Hardware objetivo: Apple Silicon con MLX; se recomienda un Mac con al menos 32 GB de memoria unificada para dejar margen al sistema y al contexto.
- GPU NVIDIA: no disponible; el formato es MLX y no se distribuyen pesos GGUF ni safetensors para CUDA.
- Opciones de despliegue: `mlx-lm` estándar (sin parches), y el fork de exo (`mtp-stage1`) para decodificación especulativa y despliegue multi-Mac.
- Throughput: no se publican cifras absolutas de tokens por segundo; solo mejoras relativas de prefill de hasta 1,46x y 1,34x en geometrías afectadas por los nuevos kernels.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-VQ-4.8bpw | 12.918 M | no disponible | 95,0 mnats KL medio (3 corpus) | Apache 2.0 | MLX, Apple Silicon |
| Afín q4 del mismo autor | 12.918 M (aprox.) | no disponible | 135,0 mnats KL medio | Apache 2.0 | MLX, Apple Silicon |
| Afín q8 del mismo autor | 12.918 M (aprox.) | no disponible | 2,9 mnats KL medio | Apache 2.0 | MLX, Apple Silicon |
| Qwen3.8-27B bf16 (base) | no disponible | no disponible | referencia (0 mnats) | Apache 2.0 | safetensors |

No se dispone de comparaciones con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de inglés; el rendimiento en castellano no está verificado.
- El daño de la cuantización es notablemente mayor en texto literario (207,3 mnats) que en prosa o código, por lo que no es adecuado para generación creativa de alta fidelidad.
- La perplejidad no es un indicador fiable para elegir entre estos builds; el autor recomienda ordenar por KL.
- El número de parámetros reportado por safetensors (12.918 millones) no coincide con la denominación comercial "27B" del modelo base; conviene verificar la configuración exacta antes de dimensionar el hardware.
- La decodificación especulativa MTP obliga a servir peticiones de forma secuencial en exo, lo que la inhabilita para cargas concurrentes o multiagente.
- El repositorio tiene muy poca tracción (84 descargas, 0 likes) y las revisiones del runtime se han sucedido con correcciones de errores de carga; conviene fijar una revisión concreta en producción.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar también las condiciones del modelo base Qwen3.8-27B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TheDrainFlorist/Qwen3.8-27B-VQ-4.8bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Fork de exo con soporte MTP: https://github.com/noahzelezny/exo
- Herramienta Knurlogic: https://github.com/noahzelezny/Knurlogic
