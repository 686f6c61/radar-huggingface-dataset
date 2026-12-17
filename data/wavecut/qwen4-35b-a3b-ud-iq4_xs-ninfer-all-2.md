# WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mixture of experts (MoE) desarrollado por Qwen (Alibaba), con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Esta ficha corresponde a un artefacto cuantizado publicado por el usuario WaveCut: una conversión del GGUF UD-IQ4_XS de Unsloth a un formato propietario llamado NInfer v3, pensado para ejecutarse únicamente en el motor NInfer-all (un fork de NInfer mantenido por el propio autor). El modelo es multimodal (image-text-to-text) e incluye torre de visión, bloque MTP (multi-token prediction) y una arquitectura híbrida con capas Gated DeltaNet y atención dispersa.

El interés de este artefacto no está en el modelo base (que es una cuantización estándar de Qwen4-35B-A3B), sino en la optimización de memoria: mantiene los bloques ggml de cada tensor byte a byte y re-cuantiza únicamente las matrices de hyper-connection a Q8_0, permitiendo inferencia de un MoE de 35B en una GPU consumer como la RTX 3090. Es relevante porque demuestra una vía práctica de ejecutar modelos MoE grandes con cuantización mixta y decodificación especulativa (MTP) en hardware de gama alta consumer, aunque con la restricción importante de que solo funciona con un motor concreto y no con llama.cpp, vLLM u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas (30 Gated DeltaNet + 10 sparse attention QSA), 256 expertos enrutados por capa, 8 activos + 1 experto compartido, embedding de n-gramas hasheado, torre de visión y bloque MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | ~3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (gate/up de expertos), Q4_K (down de expertos), Q8_0 (expertos compartidos, proyecciones QSA, salida GDN, hyper-connection), Q5_K (query/key/value/gate GDN, tabla de tokens, matrices MTP), Q6_K (cabeza de salida, cabeza de propuesta), BF16 (routers, indexer, torre de visión, controles GDN), FP32 (normas, A_log, dt_bias) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato NInfer v3, compatible solo con el motor NInfer-all) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE de 40 capas con dos tipos de capa: 30 capas Gated DeltaNet (un mecanismo de atención lineal/SSM híbrido) y 10 capas de sparse attention denominadas QSA. Cada capa contiene 256 expertos enrutados, de los cuales se activan 8 más un experto compartido por token, lo que da lugar a unos 3B de parámetros activos sobre 35B totales. Adicionalmente incorpora un embedding de n-gramas hasheado, una torre de visión para entrada de imagen y vídeo, y un bloque MTP (multi-token prediction) con su propia cabeza de propuesta para decodificación especulativa.

El artefacto de WaveCut es una conversión del GGUF UD-IQ4_XS de Unsloth. La conversión preserva los bloques ggml de cada tensor byte a byte, salvo las matrices de hyper-connection que el GGUF almacena como Q6_K o Q5_K y que aquí se re-cuantizan a Q8_0. La cabeza de propuesta del bloque MTP se construye a partir de 131.072 filas de la cabeza de salida en sus bloques Q6_K, correspondientes a los tokens más frecuentes del corpus de ranking del repositorio (incluidos 1.024 tokens rusos frecuentes). El bloque MTP se actualizó el 7 de diciembre de 2026 con los pesos publicados por Qwen ese día (commit `e45bb952`), tomados del GGUF actualizado de Unsloth (revisión `400b9113`). No se dispone de información sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) propio de la familia Qwen.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), gracias a la torre de visión incluida en el artefacto (mmproj-BF16, 0,9 GB).
- Decodificación especulativa mediante el bloque MTP y su cabeza de propuesta, que acelera la generación al proponer varios tokens por paso.
- Capacidades de código y matemáticas heredadas del modelo base Qwen4-35B-A3B (no se detallan resultados concretos en la información disponible).
- Soporte multilingüe: la información del repositorio no lista idiomas, pero la cabeza de propuesta incluye 1.024 tokens rusos frecuentes, lo que sugiere cobertura al menos de inglés y ruso.
- Ejecución optimizada para GPU consumer (etiqueta rtx-3090) mediante cuantización mixta por tensor.
- No se menciona soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Inferencia local de un MoE de 35B en una RTX 3090: el artefacto está diseñado y probado para NInfer-all en una RTX 3090, lo que permite ejecutar un modelo de 35B parámetros totales (3B activos) en una GPU consumer de 24 GB gracias a la cuantización mixta IQ4_XS/Q4_K/Q8_0.
- Decodificación especulativa con MTP: el bloque MTP incluido permite generar varios tokens por paso de verificación, reduciendo la latencia en tareas de generación larga como resúmenes o traducción.
- Procesamiento de documentos con imagen: la torre de visión integrada permite tareas de image-text-to-text como descripción de capturas, extracción de texto de imágenes o respuesta a preguntas sobre figuras, ejecutándose en local.
- Experimentación con arquitecturas híbridas Gated DeltaNet + sparse attention: útil para investigadores que quieran evaluar el comportamiento de capas SSM/lineales frente a atención dispersa en un MoE real.
- Evaluación de cuantización mixta por tensor: el artefacto preserva los bloques ggml originales y re-cuantiza solo las hyper-connections, lo que sirve como referencia para estudiar el impacto de la cuantización selectiva en calidad y memoria.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con NInfer-all (incluida imagen Docker `ghcr.io/iamwavecut/ninfer-all`), el modelo puede usarse en escenarios donde los datos no pueden salir de la máquina.
- Benchmarking de motores de inferencia: útil para comparar el rendimiento de NInfer-all frente a llama.cpp o vLLM con el mismo modelo base en GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 43,3 GB en disco, pero la cuantización mixta IQ4_XS/Q4_K con expertos activos de 3B está pensada para caber en una RTX 3090 (24 GB) según la etiqueta `rtx-3090` del autor; no se proporciona una cifra exacta de VRAM en uso.
- GPU recomendadas: RTX 3090 (referencia del autor); no se mencionan A100, H100 ni otras GPU en la información disponible.
- Cabe en GPU consumer: sí, al menos en RTX 3090 según el diseño del artefacto.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer de iamwavecut), desde sus releases en GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan el archivo, y no es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base, Unsloth GGUF) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (unsloth/Qwen4-35B-A3B-GGUF) | GGUF estándar, ejecutable en llama.cpp y motores compatibles |
| WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (este repo) | Solo NInfer-all; incluye torre de visión y MTP actualizado |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) | Pesos originales en safetensors, sin cuantizar |

No se dispone de datos de benchmarks para comparar el rendimiento entre estas variantes.

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo solo funciona con NInfer-all (rama `master` de iamwavecut/ninfer-all), desde el commit `e626020593`; las builds estándar de NInfer lo rechazan y no es compatible con llama.cpp, vLLM, Ollama ni TGI.
- La cuantización IQ4_XS/Q4_K introduce pérdida de precisión frente a los pesos originales en BF16; no se han publicado evaluaciones de calidad tras la cuantización.
- El bloque MTP se actualizó el 7 de diciembre de 2026; los archivos descargados antes contienen el bloque antiguo y deben volver a descargarse. Además, el ID de artefacto es nuevo, por lo que las cachés de contexto en disco o los perfiles de expertos grabados con el archivo anterior se reinician.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas para este artefacto.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no listados oficialmente; la presencia de 1.024 tokens rusos frecuentes en la cabeza de propuesta sugiere cobertura parcial de ruso, pero no se garantiza.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los pesos derivados deben cumplir también las condiciones de la licencia del modelo original Qwen4-35B-A3B.
- El autor solicita patrocinio para costear las GPU de pruebas; el mantenimiento del fork NInfer-all depende de un único desarrollador, lo que supone un riesgo de continuidad para producción.
- No se proporciona información sobre longitud de contexto, latencia ni throughput, lo que dificulta planificar despliegues en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del bloque MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- NInfer (motor upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork compatible): https://github.com/iamwavecut/ninfer-all
- Commit mínimo de NInfer-all: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Build compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor: https://selit.ski/#contact
