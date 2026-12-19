# WaveCut/Swift-Qwen4-35B-A3B-IQ4_XS-NInfer-all

## Resumen

Swift-Qwen4-35B-A3B-IQ4_XS-NInfer-all es un artefacto cuantizado en formato GGUF (IQ4_XS) del modelo Swift Qwen4-35B-A3B de UkisAI, preparado específicamente por WaveCut para su fork NInfer-all del motor de inferencia NInfer. El modelo base es un fine-tune de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, entrenado para razonar con cadenas de pensamiento más cortas que el modelo original de Qwen.

La arquitectura conserva la del Qwen4-35B-A3B: 40 capas (30 Gated DeltaNet y 10 de atención dispersa QSA), 256 expertos enrutados con 8 activos más un experto compartido por token, embedding de n-gramas con hash (PLE), torre de visión y un bloque MTP (multi-token prediction) para decodificación especulativa. El artefacto pesa 21,6 GB (20,15 GiB) y está pensado para ejecutarse en una RTX 4090.

Es relevante porque combina un modelo multimodal MoE de 35B con una cuantización mixta agresiva y un motor optimizado para consumidor, ofreciendo un rendimiento de decodificación de unos 318-323 tokens por segundo con dos borradores MTP, según el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas (30 Gated DeltaNet, 10 atención dispersa QSA), 256 expertos enrutados, 8 activos + 1 compartido, bloque MTP, torre de visión, embedding PLE de n-gramas con hash |
| Parametros totales | 35B (aproximado, según nombre del modelo) |
| Parametros activos | ~3B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_XS (expertos enrutados), Q4_K, Q5_K, Q6_K, Q8_0, BF16, FP32 (cuantización mixta por componente) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (formato v3 de NInfer) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 40 capas que alternan dos mecanismos de atención: 30 capas de Gated DeltaNet (una arquitectura de atención lineal con estado recurrente) y 10 capas de atención dispersa QSA (Query Sparse Attention). Cada capa MoE dispone de 256 expertos enrutados, de los que se activan 8 por token más un experto compartido, lo que da lugar a unos 3.000 millones de parámetros activos sobre un total de 35.000 millones. Incluye además un embedding de n-gramas con hash (PLE), una torre de visión para entrada de imagen y un bloque MTP (multi-token prediction) que permite decodificación especulativa.

El fine-tune de UkisAI sobre Qwen4-35B-A3B está orientado a "pensar con menos tokens": según el autor, reduce la longitud de la cadena de pensamiento entre un 21% y un 54% en la mediana sobre ocho benchmarks, con puntuaciones superiores en siete de ellos. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La cuantización mixta del artefacto mantiene bloques IQ4_XS para gate y up de los expertos enrutados, Q4_K para down, Q8_0 para expertos compartidos y proyecciones de atención dispersa, Q5_K/Q8_0 para Gated DeltaNet, Q6_K/Q5_K para la cabeza de salida y la tabla de tokens, y BF16/FP32 para routers, normas, convoluciones y controles GDN.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente (cadenas de razonamiento más cortas que el modelo base).
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión.
- Razonamiento matemático y de código (según los benchmarks reportados por UkisAI para el modelo base: AIME 2026, LiveCodeBench).
- Decodificación especulativa mediante bloque MTP y cabeza de propuesta con 131.072 filas del vocabulario.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo de razonamiento y el MTP son compatibles con flujos agénticos.
- Capacidades especiales: etiquetas think para modo de razonamiento, cuantización mixta por componente, optimización para RTX 4090.

## Casos de uso

- Asistente de razonamiento en local para desarrolladores: el modelo puede ejecutarse en una RTX 4090 con el motor NInfer-all y responder consultas técnicas con cadenas de pensamiento más cortas, reduciendo latencia y coste de tokens frente al Qwen4-35B-A3B original.
- Análisis de imágenes con descripción y razonamiento: la torre de visión permite tareas image-text-to-text como descripción de capturas, extracción de información de diagramas o soporte a flujos de accesibilidad.
- Generación de código asistida en estación de trabajo: con 3B parámetros activos y decodificación especulativa MTP a ~320 tok/s, es adecuado para autocompletado y revisión de código en local sin depender de la nube.
- Razonamiento matemático y resolución de problemas: los benchmarks reportados del fine-tune (AIME 2026 al 95,33% en BF16) lo sitúan como candidato para tutores o validadores de problemas en entornos educativos.
- Prototipado de agentes multi-paso: el bloque MTP y el modo de pensamiento eficiente permiten encadenar pasos de razonamiento con menor coste de tokens, útil en pipelines de agentes experimentales.
- Evaluación e investigación de cuantizaciones mixtas: el artefacto sirve como referencia para estudiar el impacto de IQ4_XS/Q4_K/Q8_0 por componente en un MoE de 35B sobre hardware de consumo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con NInfer-all, es apto para procesar datos sensibles sin salida a servicios externos.

## Benchmarks y rendimiento

Los datos disponibles corresponden a ejecuciones en BF16 con vLLM reportadas por UkisAI para el modelo base Swift Qwen4-35B-A3B, no repetidas en NInfer por el autor del artefacto.

| Benchmark | Swift Qwen4-35B-A3B | Qwen4-35B-A3B |
|---|---|---|
| LiveCodeBench | 72,16% | 65,03% |
| AIME 2026 | 95,33% | 94,00% |
| MMLU-Pro | 84,48% | 84,91% |
| GPQA-Diamond (bajo esfuerzo de razonamiento) | 82,22% | 84,24% |

Reducción de tokens de pensamiento: 21-54% en la mediana sobre ocho benchmarks (según UkisAI). Velocidad de decodificación en NInfer-all con dos borradores MTP: 318 y 323 tok/s para los dos ficheros comparados.

## Requisitos de hardware

- VRAM estimada para inferencia: ~20,15 GiB de pesos en IQ4_XS, más overhead de contexto y KV cache; se recomienda al menos 24 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) es el objetivo declarado por el autor; GPUs con 24 GB o más (RTX 3090, RTX 4090, A6000, A100, H100) son aptas.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 con 24 GB, siempre que el contexto y el overhead no excedan el margen disponible.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut), release 2026-12-17.4 o posterior; imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan este fichero.
- Latencia y throughput estimados: ~318-323 tok/s con dos borradores MTP en el hardware del autor (no especificado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-IQ4_XS-NInfer-all | 35B totales / ~3B activos | No disponible | LiveCodeBench 72,16%, AIME 2026 95,33% (BF16) | Apache-2.0 | GGUF para NInfer-all |
| Qwen4-35B-A3B (UD-IQ4_XS-NInfer-all) | 35B totales / ~3B activos | No disponible | LiveCodeBench 65,03%, AIME 2026 94,00% (BF16) | Apache-2.0 | GGUF para NInfer-all |
| Swift-Qwen4-35B-A3B (BF16 original) | 35B totales / ~3B activos | No disponible | Igual que el fine-tune en BF16 | Apache-2.0 | Safetensors/BF16 en Hugging Face |

El artefacto se diferencia del UD-IQ4_XS de Qwen4-35B-A3B en los pesos de expertos enrutados, proyecciones Gated DeltaNet y de atención dispersa, las 80 matrices up de hiperconexión y la atención del bloque MTP; el resto de componentes (expertos compartidos, routers, cabeza de salida, tabla de tokens, torre de visión, tokenizador y plantilla de chat) son idénticos byte a byte.

## Limitaciones y advertencias

- Solo funciona con NInfer-all: las builds estándar de NInfer rechazan este fichero porque la familia del modelo y los formatos `gguf_*` solo existen en el fork.
- Los benchmarks reportados son del modelo base en BF16 con vLLM, no del artefacto cuantizado en NInfer; el autor no los ha repetido.
- El modelo base muestra puntuaciones inferiores a Qwen4-35B-A3B en MMLU-Pro (84,48% frente a 84,91%) y en GPQA-Diamond con bajo esfuerzo de razonamiento (82,22% frente a 84,24%).
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones específicas de fiabilidad del fine-tune.
- Idiomas soportados no disponibles en la información proporcionada; no se puede confirmar cobertura multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero la dependencia de un fork comunitario (NInfer-all) introduce riesgo de mantenimiento y soporte.
- El autor solicita patrocinio para cubrir el coste de alquiler de GPU, lo que indica que el desarrollo del motor puede no ser sostenible a largo plazo.
- Contexto máximo no disponible; no se puede garantizar el comportamiento en ventanas largas.
- La cuantización IQ4_XS puede degradar la precisión frente a BF16 en tareas sensibles; no hay datos comparativos del artefacto cuantizado.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Swift-Qwen4-35B-A3B-IQ4_XS-NInfer-all
- Modelo base (GGUF): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Modelo base (original): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Artefacto comparativo UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
