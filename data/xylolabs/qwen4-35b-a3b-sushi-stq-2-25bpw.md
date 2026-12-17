# Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-2.25bpw es una cuantización extrema de 2,25 bits por peso (bpw) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por Xylolabs mediante su método Sushi STQ (formato PAIR1/SPEC1). El paquete incluye el backbone de lenguaje, la torre de visión (`model-trunk.safetensors`), un drafter MTP (`mtp-0.safetensors`) y una tabla n-gram por capas en BF16 (`ngram-00000..00010.safetensors`), pensada para inferencia en Apple Silicon con memoria unificada de 16-24 GB.

El modelo base Qwen4-35B-A3B es un MoE de la serie Qwen4 con arquitectura híbrida de atención lineal y atención dispersa, ventana de contexto nativa de 1.000.000 de tokens y capacidades de agente de largo horizonte. Esta cuantización reduce los pesos residentes en GPU a 12,106 GiB y los shards de expertos enrutados a 9,215 GB, a cambio de una degradación medible frente a BF16 (KL media de 0,130726 y acuerdo top-1 del 83,91 % en WikiText-2).

Su relevancia actual radica en que permite ejecutar un MoE de 35B parámetros totales en equipos de consumo con memoria unificada limitada, a costa de una pérdida de fidelidad sustancial que debe evaluarse antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (atención lineal + atención dispersa) con torre de visión y drafter MTP; formato de cuantización Sushi STQ (PAIR1/SPEC1) |
| Parametros totales | 35B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | A3B (aproximadamente 3B activos, según el nombre del modelo base) |
| Longitud de contexto | 1.000.000 de tokens (nativa en el modelo base Qwen4) |
| Tipos de cuantizacion | 2,25 bpw (STQ); la familia Xylolabs publica también variantes de 3 bpw y 4 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (shards de pesos GPU, shards de expertos enrutados, tabla n-gram BF16 y drafter MTP) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE construida sobre una combinación de atención lineal y atención dispersa, diseñada para reducir la huella de la caché KV y acelerar la inferencia en secuencias largas, lo que permite una ventana nativa de 1.000.000 de tokens. Incorpora además embeddings n-gram para mejorar la calidad del modelo sin coste adicional de cómputo ni de memoria del acelerador. El paquete cuantizado conserva el backbone de lenguaje, la torre de visión, un drafter MTP para decodificación especulativa y once shards de tabla n-gram en BF16 (`ngram-00000..00010`), de los cuales los diez primeros son ficheros upstream sin modificar.

La cuantización Sushi STQ a 2,25 bpw separa los pesos residentes en GPU (12,106 GiB) de los shards de expertos enrutados (9,215 GB), que se transmiten en streaming durante la inferencia. El autor no documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. La evaluación de fidelidad se realizó frente a BF16 en WikiText-2, conversación y texto reservado, con métricas de divergencia KL y acuerdo top-1.

## Capacidades

- Generación de texto conversacional multi-turno, con el pipeline declarado `image-text-to-text`.
- Procesamiento de imagen y texto combinados gracias a la torre de visión incluida en `model-trunk.safetensors`.
- Razonamiento de largo horizonte y capacidades agénticas heredadas del modelo base Qwen4, orientadas a tareas sostenidas de knowledge work.
- Generación de código, incluidos entregables visuales y creativos como interfaces frontend, según la documentación del modelo base.
- Ventana de contexto nativa de hasta 1.000.000 de tokens en el modelo base, con caché reducida por la atención lineal.
- Decodificación especulativa mediante el drafter MTP incluido en el paquete.
- Tabla n-gram por capas en BF16 para mejorar la predicción de tokens sin coste de cómputo adicional.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para esta cuantización.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistencia conversacional local en Apple Silicon: el paquete está pensado para equipos con 16-24 GB de memoria unificada, con 12,1 GiB de pesos en GPU y 40,6 GiB de tabla n-gram en streaming, lo que permite desplegar un asistente multimodal sin GPU dedicada.
- Análisis de documentos e imágenes en local: la torre de visión y la ventana de contexto de 1.000.000 de tokens del modelo base permiten procesar capturas, diagramas o páginas escaneadas junto con texto extenso en un mismo prompt.
- Prototipado de agentes de largo horizonte: las capacidades agénticas de Qwen4 y el drafter MTP facilitan iteraciones de decodificación especulativa en flujos de múltiples pasos, siempre que se acepte la degradación de fidelidad de la cuantización.
- Generación de código en entornos con memoria restringida: útil para autocompletado y generación de fragmentos en portátiles Apple Silicon, con la advertencia de que el acuerdo top-1 baja al 80,66 % en texto reservado.
- Evaluación comparativa de cuantizaciones: el paquete publica métricas KL y top-1 frente a BF16 y frente a las variantes de 3 bpw y 4 bpw, lo que lo convierte en un punto de referencia para estudiar el compromiso entre tamaño y calidad.
- Investigación sobre formatos de cuantización extrema: el formato STQ PAIR1/SPEC1 con separación de expertos enrutados y tabla n-gram en BF16 es un caso de estudio para técnicas de compresión por debajo de 4,5 bpw.
- Despliegue en macOS con `sushi serve`: el flujo documentado permite servir el modelo localmente tras descargar y verificar los shards n-gram upstream con `shasum -a 256`.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente a BF16 (divergencia KL y acuerdo top-1) para tres cuantizaciones de la misma familia:

| Pack | Pesos GPU | Shards enrutados | KL media | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---:|---|---|---|
| Xylolabs 4bpw | 18,671 GiB | 16,263 GB | 0,044292 | 0,053673 / 90,27 % | 0,025427 / 92,50 % | 0,053775 / 88,80 % |
| Xylolabs 3bpw | 14,919 GiB | 12,235 GB | 0,072025 | 0,089854 / 87,72 % | 0,042563 / 90,48 % | 0,083656 / 86,00 % |
| Xylolabs 2.25bpw | 12,106 GiB | 9,215 GB | 0,130726 | 0,161252 / 83,91 % | 0,084552 / 87,54 % | 0,146374 / 80,66 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 12,106 GiB de pesos residentes en GPU más 9,215 GB de shards de expertos enrutados en streaming; el repositorio completo y los shards n-gram upstream suman 50,25 GiB en disco, con 40,6 GiB de tabla n-gram transmitida en streaming.
- Hardware objetivo declarado: Apple Silicon con 16-24 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el flujo de ejecución documentado requiere `sushi` (`beamivalice/sushi`) sobre macOS con Apple Silicon.
- Cabe en GPU de consumo: no hay datos para GPUs NVIDIA; el objetivo declarado son equipos Apple Silicon de 16-24 GB.
- Opciones de despliegue: `sushi serve` en macOS Apple Silicon. El modelo base Qwen4-35B-A3B es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero esta cuantización STQ no documenta soporte en esos motores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Fidelidad frente a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen4-35B-A3B-Sushi-STQ-2.25bpw | 35B totales / A3B activos | 1.000.000 tokens (modelo base) | KL media 0,130726; top-1 83,91 % WikiText-2 | apache-2.0 | Hugging Face, 145 descargas |
| Xylolabs Qwen4-35B-A3B-Sushi-STQ-3bpw | 35B totales / A3B activos | 1.000.000 tokens (modelo base) | KL media 0,072025; top-1 87,72 % WikiText-2 | apache-2.0 | Hugging Face |
| Xylolabs Qwen4-35B-A3B-Sushi-STQ-4bpw | 35B totales / A3B activos | 1.000.000 tokens (modelo base) | KL media 0,044292; top-1 90,27 % WikiText-2 | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / A3B activos | 1.000.000 tokens | Referencia | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks estándar ni de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,25 bpw está marcada por el autor como destinada a entornos con memoria limitada y por debajo de 4,5 bpw; la degradación es sustancial: KL media de 0,130726 frente a 0,044292 en la variante de 4 bpw, y acuerdo top-1 del 80,66 % en texto reservado.
- Requiere el runtime `sushi` (`beamivalice/sushi`) con soporte Qwen4 STQ PAIR1/SPEC1 sobre macOS Apple Silicon; no se documenta compatibilidad con vLLM, SGLang, llama.cpp, Ollama o TGI para esta cuantización.
- Los shards `ngram-00000..00009` no están incluidos en el repositorio: deben descargarse del modelo base en la revisión `e45bb9529f2e6c3f4c2c91984926a3e1619f296d`, renombrarse y verificarse con `ngram-upstream.sha256`.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no cuantificado en la información disponible; la divergencia KL frente a BF16 sugiere mayor probabilidad de desviaciones en la generación.
- Idiomas soportados: no disponible.
- Licencia apache-2.0, permisiva para uso comercial, heredada del modelo base; deben respetarse los avisos del repositorio upstream.
- La tabla n-gram en BF16 (40,6 GiB) se transmite en streaming, por lo que el rendimiento real dependerá del almacenamiento y del ancho de banda de memoria del equipo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3 bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Variante 4 bpw: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-4bpw
- Runtime sushi: https://github.com/beamivalice/sushi
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-2.25bpw/blob/main/BENCHMARKS.md
