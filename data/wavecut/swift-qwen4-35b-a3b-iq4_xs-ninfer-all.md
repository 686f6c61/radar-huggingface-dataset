# WaveCut/Swift-Qwen4-35B-A3B-IQ4_XS-NInfer-all

## Resumen

Swift-Qwen4-35B-A3B-IQ4_XS-NInfer-all es un artefacto cuantizado en formato GGUF (IQ4_XS) del modelo Swift Qwen4-35B-A3B de UkisAI, un fine-tune de Qwen4-35B-A3B entrenado para razonar con menos tokens ("efficient-thinking"). Lo publica WaveCut como artefacto específico para NInfer-all, un fork de NInfer que añade soporte para esta familia de modelos y sus formatos `gguf_*`.

El modelo subyacente es un mixture of experts (MoE) de 35B parámetros totales con unos 3B activos por token, 40 capas (30 Gated DeltaNet y 10 de atención dispersa), 256 expertos enrutados por capa (8 activos más un experto compartido), embedding de n-gramas con hash, torre de visión y bloque MTP para decodificación especulativa. El artefacto ocupa 21.638.727.424 bytes (20,15 GiB) y está pensado para ejecutarse en GPUs de consumo como la RTX 4090.

Su relevancia radica en que combina un MoE grande con cuantización agresiva (IQ4_XS en expertos enrutados, Q8_0 en proyecciones de atención, Q6_K/Q5_K en cabeza de salida) y un modo de razonamiento acortado: según UkisAI, genera entre un 21% y un 54% menos de tokens en mediana respecto a Qwen4-35B-A3B en ocho benchmarks. Además, el artefacto solo funciona con NInfer-all, no con NInfer estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 capas Gated DeltaNet + 10 capas de atención dispersa (QSA), con bloque MTP y torre de visión |
| Parametros totales | 35B (según nombre del modelo) |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (expertos enrutados gate/up), Q4_K (down), Q8_0 (expertos compartidos, proyecciones QSA, salida GDN, hiperconexiones), Q5_K (query/key/value/gate GDN, tabla de tokens), Q6_K (cabeza de salida, cabeza de propuesta), BF16 (routers, proyecciones PLE, indexador), FP32 (controles GDN, normas, convolución, A_log, dt_bias) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida MoE con dos tipos de capa: 30 capas Gated DeltaNet (un mecanismo de atención lineal recurrente) y 10 capas de atención dispersa (QSA, query-sparse attention). Cada capa MoE dispone de 256 expertos enrutados, de los que se activan 8 por token más un experto compartido. Incluye además un embedding de n-gramas con hash (PLE, probablemente "positional/language embedding" o similar), una torre de visión y un bloque MTP (multi-token prediction) para decodificación especulativa.

El fine-tune Swift de UkisAI se entrenó para reducir la longitud de la cadena de razonamiento manteniendo o mejorando la precisión. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO. El artefacto de WaveCut no reentrena el modelo: reempaqueta los pesos del GGUF original en bloques que NInfer-all multiplica en el sitio, preservando la representación cuantizada de cada componente. Los detalles de cuantización por componente están documentados en la model card (por ejemplo, los 80 matrices "up" de hiperconexión se recuantizan desde Q6_K del GGUF con el redondeo de referencia de ggml).

## Capacidades

- Generación de texto y razonamiento con modo "efficient-thinking" (cadenas de pensamiento más cortas que el modelo Qwen4 base).
- Capacidades de visión: pipeline `image-text-to-text` y torre de visión incluida en el artefacto.
- Razonamiento matemático y de código: los benchmarks reportados por UkisAI incluyen AIME 2026 (95,33%) y LiveCodeBench (72,16%).
- Decodificación especulativa mediante bloque MTP (multi-token prediction) con cabeza de propuesta de 131.072 filas.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: no disponible (el campo de idiomas no está informado).
- Etiquetas think: el modelo base es de razonamiento; la model card menciona "efficient-thinking", pero no se detalla el formato exacto de las etiquetas.

## Casos de uso

- Razonamiento matemático de alta precisión en entornos con presupuesto de tokens limitado: el modo efficient-thinking reduce la longitud de la cadena de pensamiento entre un 21% y un 54%, lo que abarata la inferencia en tareas como resolución de problemas de competición (AIME) manteniendo puntuaciones altas.
- Generación de código asistida en IDE o pipelines de CI/CD: con LiveCodeBench del 72,16% y un MoE de ~3B activos, es adecuado para autocompletado y revisión de código en GPUs de consumo, siempre que se ejecute sobre NInfer-all.
- Análisis de imágenes con descripción textual (image-text-to-text): la torre de visión permite tareas de captioning, VQA o extracción de información de capturas y documentos, aunque no se detallan benchmarks de visión.
- Despliegue local en estación de trabajo con RTX 4090: el artefacto de 20,15 GiB está etiquetado explícitamente para RTX 4090 y usa decodificación especulativa MTP para acelerar la generación (318-323 tok/s con dos borradores según la model card).
- Experimentación en investigación sobre cuantización mixta y motores de inferencia: el artefacto documenta qué componentes se cuantizan a IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0, BF16 y FP32, lo que lo convierte en un caso de estudio reproducible para comparar precisión y velocidad entre formatos.
- Evaluación comparativa de fine-tunes de razonamiento eficiente: permite reproducir en NInfer-all las comparativas de UkisAI frente a Qwen4-35B-A3B (aunque el autor advierte que no ha repetido esos benchmarks en NInfer).

## Benchmarks y rendimiento

Datos reportados por UkisAI para Swift Qwen4-35B-A3B en BF16 con vLLM (no repetidos por WaveCut en NInfer):

| Benchmark | Swift Qwen4-35B-A3B | Qwen4-35B-A3B |
|---|---|---|
| LiveCodeBench | 72,16% | 65,03% |
| AIME 2026 | 95,33% | 94,00% |
| MMLU-Pro | 84,48% | 84,91% |
| GPQA-Diamond (low reasoning effort) | 82,22% | 84,24% |

Reducción de tokens: 21-54% menos tokens en mediana sobre ocho benchmarks, con puntuaciones superiores en siete de ellos.

Rendimiento de decodificación en NInfer-all (según la model card): con dos borradores MTP, los dos archivos comparados decodifican a 318 y 323 tok/s. No se detalla la GPU empleada en esa medición.

## Requisitos de hardware

- VRAM estimada: el artefacto pesa 20,15 GiB; con overhead de contexto y KV cache se recomienda al menos 24 GB de VRAM para ejecución completa en GPU.
- GPU recomendadas: RTX 4090 (etiquetada explícitamente en los tags del modelo); GPUs con 24 GB o más de VRAM.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y modelos equivalentes; no se garantiza en GPUs de 16 GB.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer, rama `master`), disponible en releases de GitHub o como imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer estándar rechaza el archivo porque la familia de modelos y los formatos `gguf_*` solo existen en el fork.
- Latencia y throughput: 318-323 tok/s con dos borradores MTP (medición del autor, GPU no especificada).
- Versión mínima del motor: release 2026-12-15.1 o posterior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Motor | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-IQ4_XS-NInfer-all (este) | 35B totales / ~3B activos | no disponible | Apache 2.0 | NInfer-all | Fine-tune con razonamiento eficiente, cuantización mixta IQ4_XS/Q8_0/Q6_K |
| Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all | 35B totales / ~3B activos | no disponible | Apache 2.0 (según modelo base) | NInfer-all | Mismo tamaño (20,15 GiB), pesos de Qwen sin fine-tune; mismas velocidades de decodificación |
| Qwen4-35B-A3B (BF16) | 35B totales / ~3B activos | no disponible | Apache 2.0 | vLLM, etc. | Modelo base; más tokens de razonamiento y menor puntuación en LiveCodeBench y AIME según UkisAI |

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo solo funciona en NInfer-all (fork de WaveCut), no en NInfer estándar ni en llama.cpp, vLLM u Ollama. Requiere la release 2026-12-15.1 o posterior.
- Idiomas no documentados: el campo de idiomas no está informado, por lo que no se puede garantizar cobertura multilingüe.
- Contexto no documentado: no se especifica la longitud máxima de contexto del modelo ni del artefacto.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o tasa de alucinación; como todo modelo de razonamiento, puede generar cadenas plausibles pero incorrectas.
- Sesgos: no se documentan sesgos conocidos; al ser un fine-tune de Qwen4, hereda los del modelo base, que no se detallan.
- Precisión en tareas de conocimiento general: MMLU-Pro y GPQA-Diamond (low effort) son ligeramente inferiores a Qwen4-35B-A3B (84,48% vs 84,91% y 82,22% vs 84,24%), por lo que en tareas de conocimiento amplio el fine-tune no siempre mejora.
- Benchmarks no reproducidos: las cifras de UkisAI son en BF16 con vLLM; WaveCut no las ha repetido en NInfer, por lo que el rendimiento real del artefacto cuantizado puede diferir.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del fine-tune de UkisAI.
- Proyecto con mantenimiento personal: el autor de NInfer-all financia las GPUs de su bolsillo y busca patrocinadores; el soporte a largo plazo no está garantizado.
- Cero descargas y cero likes en el momento de la ficha: no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Swift-Qwen4-35B-A3B-IQ4_XS-NInfer-all
- Modelo base (GGUF): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Fine-tune Swift Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- NInfer-all releases: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release 2026-12-15.1: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-15.1
- NInfer upstream: https://github.com/Neroued/ninfer
- Artefacto comparable UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Contacto del autor: https://selit.ski/#contact
