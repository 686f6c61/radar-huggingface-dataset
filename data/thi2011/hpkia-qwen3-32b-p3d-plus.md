# Thi2011/HPKIA-Qwen3-32B-p3d-plus

## Resumen

HPKIA-Qwen3-32B-p3d-plus es un cartucho binario en formato HPKIA (perfil p3d_plus, kd_steps=0) generado a partir de la cuantización Q8_0 de Qwen3-32B, el modelo denso de 32 mil millones de parámetros desarrollado por Alibaba Qwen. No se trata de un modelo nuevo entrenado desde cero, sino de una compresión con pérdida del checkpoint original: el autor reporta una reducción de 34,8 GB (GGUF Q8_0) a 10,76 GB manteniendo métricas de calidad medidas sobre un conjunto limitado de benchmarks. El formato emplea técnicas de cuantización con componentes RVQ (residual vector quantization) y FWHT (transformada de Walsh-Hadamard rápida), según las etiquetas del repositorio.

La relevancia de esta ficha es doble. Por un lado, documenta un experimento de compresión agresiva (ratio aproximado de 3,2:1 frente al Q8_0) que aspira a ejecutar un modelo de 32B en GPUs de 16 a 24 GB con una ventana de contexto de 8192 tokens. Por otro, conviene subrayar que el repositorio tiene cero descargas y cero likes en el momento de la consulta, que la model card está mayoritariamente en portugués y que las cifras de rendimiento proceden exclusivamente del autor, sin validación independiente.

El modelo base, Qwen3-32B, es un transformer denso con soporte de modo de razonamiento (etiquetas think), tool calling y capacidades multilingües amplias; sin embargo, esta ficha solo puede afirmar lo que la model card del cartucho documenta explícitamente, y todo lo demás se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-32B); cartucho binario HPKIA con cuantizacion RVQ + FWHT |
| Parametros totales | 32 mil millones (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens (max_seq usado en las pruebas de VRAM y RULER-8K) |
| Tipos de cuantizacion | Perfil p3d_plus sobre Q8_0; cartucho HPKIA de 10,76 GB |
| Idiomas soportados | No disponible en la model card del cartucho |
| Licencia | Apache 2.0 |
| Formato de pesos | Cartucho binario HPKIA (.hpkia); requiere runtime HPKIA v2.0 o v3.0 |

## Arquitectura y entrenamiento

El cartucho no incorpora entrenamiento propio: se genera a partir de Qwen3-32B-Q8_0.gguf mediante el pipeline HPKIA, que según las etiquetas del repositorio combina cuantización por vectores residuales (RVQ) y transformada rápida de Walsh-Hadamard (FWHT). El perfil p3d_plus se generó con kd_steps=0, es decir, sin pasos de destilación o ajuste posterior a la compresión, lo que implica que la calidad depende enteramente del algoritmo de cuantización y de la calibración implícita del perfil.

La arquitectura subyacente es la de Qwen3-32B: un transformer denso con atención estándar, sin mezcla de expertos. La model card no detalla la composición del dataset de entrenamiento original, el número de tokens, ni si hubo fases de RLHF o DPO; esos datos corresponden a la documentación oficial de Qwen y no se reproducen aquí. La innovación técnica destacable de este repositorio es el propio formato HPKIA y su runtime, que incluye un backend Triton para decodificación y un modo de chat nativo en la versión 3.0.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3-32B; la model card no detalla capacidades específicas más allá de los benchmarks medidos.
- Generación de código: validada con HumanEval al 75,61% (124 de 164) según el autor.
- Razonamiento matemático: validado con GSM8K al 78,00% (78 de 100) según el autor.
- Manejo de contexto largo: RULER-8K al 100% (12 de 12) en las tareas multi_key y var_track reportadas.
- Tool calling y modo de razonamiento: no documentados en la model card del cartucho; se heredarían del modelo base, pero no hay confirmación en este repositorio.
- Capacidades multilingües: no disponibles en la documentación del cartucho.
- Ejecución en GPUs de 16 a 24 GB mediante el runtime HPKIA, con prefill y decode medidos en una NVIDIA L4.

## Casos de uso

- Despliegue de un modelo de 32B en GPUs de gama media: con 14,15 GB de VRAM asignada a max_seq=8192 y KV en BF16, el cartucho cabe en tarjetas de 16 GB (por ejemplo, RTX 4080 o A4000) y de 24 GB (L4, RTX 4090), lo que permite servir un modelo de esta escala sin clústeres multi-GPU.
- Asistencia de código en estaciones de trabajo: el 75,61% en HumanEval sugiere utilidad para autocompletado y generación de funciones, integrándolo en editores o pipelines de revisión con el runtime HPKIA.
- Resolución de problemas matemáticos de varios pasos: el 78% en GSM8K lo hace viable para tutores automáticos o verificación de cálculos, aunque con reservas por el tamaño reducido de la muestra evaluada.
- Procesamiento de documentos con contexto medio: la ventana de 8192 tokens y el 100% en RULER-8K permiten resumir contratos, informes o hilos de correo de hasta unas decenas de páginas en una sola pasada.
- Prototipado e investigación en compresión de modelos: el repositorio sirve como referencia para estudiar el impacto de RVQ + FWHT sobre un Q8_0, comparando métricas antes y después de la compresión.
- Inferencia en entornos con restricciones de memoria: el tamaño de 10,76 GB del cartucho facilita almacenarlo y moverlo en nodos con disco o VRAM limitados, frente a los 34,8 GB del GGUF original.
- Evaluación de pipelines de cuantización: útil para equipos que quieran reproducir el formato HPKIA y medir latencia (TTFT de 1,176 s con prefill de 435,31 tok/s en L4) antes de adoptarlo en producción.

## Benchmarks y rendimiento

| Benchmark | Resultado | Muestra | Fuente |
|---|---|---|---|
| HumanEval | 75,61% | 124 / 164 | Autor (bench_l4.json) |
| GSM8K | 78,00% | 78 / 100 | Autor (bench_l4.json) |
| RULER-8K | 100,0% | 12 / 12 (multi_key + var_track) | Autor (bench_l4.json) |

Métricas de ejecución en NVIDIA L4 24 GB reportadas por el autor:

| Métrica | Valor |
|---|---|
| VRAM asignada (max_seq=8192, KV BF16) | 14.154,71 MB |
| VRAM libre en L4 | 5.553,12 MB |
| Prefill (512 tokens, Full) | 435,31 tok/s |
| TTFT | 1,176 s |
| Chunk512 CosSim | 0,999929 |
| Decode (Triton L4, 8K BF16) | 9,91 tok/s |

No se han publicado resultados de benchmarks independientes en la información disponible; todas las cifras proceden del autor y las muestras de evaluación son pequeñas (100 a 164 ítems), por lo que la incertidumbre estadística es alta.

## Requisitos de hardware

- VRAM estimada: 14,15 GB con max_seq=8192 y KV en BF16, según medición del autor en una NVIDIA L4.
- GPUs compatibles según el autor: tarjetas de 16 GB a 24 GB (L4, RTX 4080, RTX 4090, A4000, A5000).
- Cabe en GPU de consumo: sí, en modelos con 16 GB o más de VRAM, siempre que se use el runtime HPKIA.
- Opciones de despliegue: HPKIA v3.0 Native (hpkia / hpkia-worker-v3) o HPKIA v2.0 (python -m engine.v2_triton chat). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que el formato es propietario del proyecto.
- Latencia y throughput: TTFT de 1,176 s y prefill de 435,31 tok/s en L4; decode de 9,91 tok/s en la misma GPU con contexto de 8K. No hay datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| HPKIA-Qwen3-32B-p3d-plus | 32B (denso) | 8192 (probado) | Apache 2.0 | Cartucho HPKIA | Repositorio con 0 descargas |
| Qwen/Qwen3-32B (original) | 32B (denso) | No disponible en esta ficha | Apache 2.0 | Safetensors / GGUF | Ampliamente disponible |
| Qwen3-32B-Q8_0.gguf (origen del cartucho) | 32B (denso) | No disponible en esta ficha | Apache 2.0 | GGUF | Disponible vía ecosistema GGUF |

La comparación se limita al linaje directo del cartucho porque la model card no ofrece referencias a otros modelos comprimidos. No se dispone de datos de benchmarks del Qwen3-32B original en esta información para contrastar la pérdida de calidad introducida por la compresión.

## Limitaciones y advertencias

- Validación exclusivamente del autor: cero descargas y cero likes; no hay revisión independiente de las métricas ni del formato.
- Muestras de benchmark pequeñas: 164 ítems en HumanEval, 100 en GSM8K y 12 en RULER-8K, insuficientes para conclusiones robustas en producción.
- Formato propietario: el cartucho .hpkia solo se ejecuta con el runtime HPKIA del autor; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y añade dependencia de un proyecto único.
- Compresión con pérdida: la reducción de 34,8 GB a 10,76 GB (ratio 3,2:1) implica degradación respecto al Q8_0; el perfil se generó con kd_steps=0, sin ajuste posterior.
- Contexto limitado a 8192 tokens en las pruebas; no se documenta soporte de ventanas mayores.
- Idiomas no especificados en la model card; no se puede garantizar el comportamiento multilingüe del modelo base tras la compresión.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no hay evaluación específica de factualidad en este repositorio.
- Sesgos: no documentados por el autor; se heredarían los del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y de validación externa desaconseja su adopción en producción sin una evaluación propia.
- Documentación parcial en portugués y con secciones incompletas; algunos campos (pipeline, idiomas) figuran como no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Thi2011/HPKIA-Qwen3-32B-p3d-plus
- Repositorio oficial del runtime HPKIA: https://github.com/thiag02011/HPKIA
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
