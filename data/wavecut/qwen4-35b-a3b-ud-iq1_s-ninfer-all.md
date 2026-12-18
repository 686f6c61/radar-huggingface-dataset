# WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer.all

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, desarrollado por Qwen y distribuido en este repositorio por el usuario WaveCut como artefacto cuantizado de NInfer. El modelo combina 40 capas (30 de Gated DeltaNet y 10 de atención dispersa QSA) con 256 expertos enrutados por capa, de los que se activan ocho más un experto compartido, e incorpora un tower de visión y un bloque MTP para decodificación especulativa.

Este artefacto concreto es una cuantización mixta UD-IQ1_S derivada del GGUF de Unsloth, preparada específicamente para NInfer-all (un fork de NInfer mantenido por el propio autor). No es un modelo original: es un empaquetado de pesos en precisión mixta pensado para ejecutarse en GPUs de consumo como la RTX 3090 o la RTX A6000, con el objetivo de reducir el espacio en disco y la memoria necesaria manteniendo los bloques ggml originales byte a byte (salvo las matrices de hiperconexión, requantizadas de Q4_K a Q8_0).

Su relevancia radica en que permite ejecutar un MoE multimodal de 35B en hardware de gama alta de consumo mediante una cuantización agresiva (IQ1_S/IQ1_M/IQ2_XXS en los expertos enrutados) y un motor de inferencia especializado que incluye decodificación especulativa con el bloque MTP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet + 10 atención dispersa QSA), 256 expertos enrutados por capa, 8 activos + 1 compartido, tower de visión y bloque MTP |
| Parámetros totales | 35B (35.000 millones) |
| Parámetros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, Q4_K, Q5_K, Q8_0, IQ4_NL, BF16, FP32 (según tensor) |
| Idiomas soportados | no disponible (la model card menciona 1.024 tokens rusos frecuentes en el corpus de ranking del proposal head) |
| Licencia | apache-2.0 |
| Formato de pesos | NInfer v3 (basado en GGUF, con bloques ggml preservados; incluye mmproj-BF16 para visión) |
| Tamaño del repositorio | 32,4 GB |
| Librería | ninfer |
| Pipeline | image-text-to-text |
| Modelo base | unsloth/Qwen4-35B-A3B-GGUF |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos híbrida de 40 capas. Treinta de ellas usan Gated DeltaNet (un mecanismo recurrente lineal tipo SSM/atención lineal) y diez usan atención dispersa QSA (Qwen Sparse Attention). Cada capa contiene 256 expertos enrutados, de los que se activan ocho por token junto con un experto compartido, lo que da unos 3.000 millones de parámetros activos sobre un total de 35.000 millones. El modelo incluye además un hashed n-gram embedding, un tower de visión (para entrada image-text-to-text) y un bloque MTP (Multi-Token Prediction) con su propia proposal head para decodificación especulativa.

En cuanto al entrenamiento, la información disponible no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO. La model card sí indica que el bloque MTP fue actualizado por Qwen el 7 de diciembre de 2026 (commit `e45bb9529f` en el repositorio Qwen/Qwen4-35B-A3B), y que este artefacto incorpora esa actualización tomada del GGUF de Unsloth en la revisión `400b9113`. El resto de pesos permanece idéntico byte a byte respecto al GGUF original.

La innovación técnica principal de este artefacto es la preservación de los bloques ggml del GGUF original (un tipo de cuantización por capa y proyección) y la requantización únicamente de las 80 matrices de hiperconexión (up matrices de atención y MLP) de Q4_K a Q8_0 con el redondeo de referencia de ggml. Los expertos enrutados se almacenan en orden expert-major, de modo que cada experto ocupa un rango contiguo de bytes, lo que facilita la carga selectiva. El proposal head usa 131.072 filas de la output head en sus bloques Q4_K, correspondientes a los tokens más frecuentes del corpus de ranking del repositorio.

## Capacidades

- Generación de texto y razonamiento en un modelo MoE de 35B con ~3B activos.
- Procesamiento multimodal image-text-to-text mediante el tower de visión incluido (mmproj-BF16, 0,9 GB) con preprocesadores de imagen y vídeo.
- Decodificación especulativa mediante el bloque MTP y su proposal head, que proyecta borradores a través de las filas más frecuentes de la output head y verifica cada borrador con la head completa.
- Capacidades multilingües: no disponibles de forma explícita; la model card menciona 1.024 tokens rusos frecuentes en el corpus de ranking.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia local de un MoE de 35B en GPU de consumo: el artefacto está diseñado para ejecutarse en RTX 3090 o RTX A6000 con NInfer-all, permitiendo desplegar un modelo de 35B en hardware de gama alta de consumo gracias a la cuantización IQ1_S/IQ2_XXS de los expertos enrutados.
- Procesamiento de documentos con imágenes: al incluir el tower de visión y el pipeline image-text-to-text, el modelo puede realizar OCR, descripción de imágenes o respuesta a preguntas sobre capturas y diagramas en un flujo local.
- Generación de texto asistida por decodificación especulativa: el bloque MTP con proposal head acelera la generación autoregresiva verificando borradores con la head completa, útil en aplicaciones interactivas donde la latencia importa.
- Experimentación en investigación sobre cuantización extrema de MoE: el artefacto sirve como caso de estudio de precisión mixta (IQ1_S a Q8_0) y de preservación de bloques ggml, útil para investigadores que evalúan el impacto de cuantizaciones agresivas en modelos MoE.
- Despliegue en entornos con memoria limitada: el tamaño de 32,4 GB del repositorio y la carga selectiva por experto (expert-major) permiten ejecutar el modelo en GPUs con 24 GB de VRAM mediante offloading parcial de expertos.
- Integración en pipelines de visión por computador: el preprocesador de vídeo incluido permite alimentar el modelo con secuencias de vídeo para tareas de descripción o seguimiento de objetos en entornos locales.
- Evaluación comparativa de motores de inferencia: al requerir NInfer-all (no compatible con NInfer upstream ni con llama.cpp estándar), sirve para comparar el rendimiento del motor fork frente a alternativas en la misma familia de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 32,4 GB en disco; la VRAM necesaria depende de la cuantización y del offloading de expertos. Los tags mencionan RTX 3090 (24 GB) y RTX A6000 (48 GB) como GPUs objetivo, lo que sugiere que cabe en 24 GB con offloading parcial y en 48 GB con mayor holgura.
- GPUs recomendadas: RTX 3090 (24 GB) y RTX A6000 (48 GB) según los tags del repositorio. No se mencionan A100 ni H100 en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 3090 (24 GB) con las estrategias de carga del motor NInfer-all.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer, rama master), desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer upstream rechaza el archivo y llama.cpp estándar no está soportado según la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B totales, ~3B activos | no disponible | apache-2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) | Pesos completos en precisión original; requiere más VRAM |
| Qwen4-35B-A3B-GGUF (Unsloth) | 35B totales, ~3B activos | no disponible | apache-2.0 | Hugging Face (unsloth/Qwen4-35B-A3B-GGUF) | GGUF estándar ejecutable en llama.cpp y motores compatibles |
| Este artefacto (WaveCut NInfer v3) | 35B totales, ~3B activos | no disponible | apache-2.0 | Hugging Face (WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer.all) | Cuantización mixta IQ1_S/IQ2_XXS; solo NInfer-all |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo solo funciona en NInfer-all (fork de iamwavecut/ninfer). NInfer upstream lo rechaza y llama.cpp estándar no está soportado. Esto limita su portabilidad y lo ata a un proyecto mantenido por un único autor.
- Dependencia de un fork personal: el mantenimiento de NInfer-all depende de un desarrollador individual que solicita patrocinadores para cubrir los costes de alquiler de GPU; existe riesgo de discontinuidad.
- Cuantización extrema: los expertos enrutados usan IQ1_S, IQ1_M e IQ2_XXS, lo que puede degradar la calidad respecto a los pesos originales en BF16/FP16. No hay benchmarks publicados que cuantifiquen esa pérdida.
- Versión del bloque MTP: los archivos descargados antes del 7 de diciembre de 2026 contienen el bloque MTP antiguo; es necesario volver a descargar. Las cachés de contexto en disco o perfiles de expertos grabados con la versión anterior deben reiniciarse.
- Idiomas: no se especifican los idiomas soportados; la única referencia es la inclusión de 1.024 tokens rusos frecuentes en el corpus de ranking del proposal head.
- Sesgos y alucinación: no hay información disponible sobre sesgos conocidos ni tasas de alucinación.
- Licencia: apache-2.0, que permite uso comercial, pero la licencia del modelo base (Qwen4-35B-A3B) debe verificarse por separado en su repositorio original.
- Contexto: la longitud de contexto no está documentada en la información disponible, lo que impide planificar aplicaciones que dependan de ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer.all
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- NInfer (upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Release compatible (2026-12-17.4): https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit de NInfer-all: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Commit de actualización del MTP en Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto del autor: https://selit.ski/#contact
