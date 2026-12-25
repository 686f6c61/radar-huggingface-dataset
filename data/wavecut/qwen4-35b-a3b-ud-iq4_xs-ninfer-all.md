# WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer.all

## Resumen

Qwen4-35B-A3B-UD-IQ4_XS-NInfer.all es un artefacto cuantizado en formato GGUF del modelo Qwen4-35B-A3B de Qwen (Alibaba), preparado por WaveCut para su motor de inferencia NInfer-all, un fork del proyecto NInfer. El modelo base es una arquitectura de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con unos 3.000 millones activos por token, que combina 30 capas Gated DeltaNet con 10 capas de atención dispersa (QSA), una torre de visión y un bloque MTP (Multi-Token Prediction). Esta cuantización dinámica de Unsloth (UD-IQ4_XS) reduce el repositorio a 21,6 GB, lo que permite ejecutar el modelo en GPUs de consumo como la RTX 3090.

La relevancia de esta ficha radica en que no se trata de un GGUF estándar: el artefacto está empaquetado específicamente para NInfer-all y las builds estándar de NInfer lo rechazan. Incluye la torre de visión en BF16, el bloque MTP actualizado el 7 de diciembre de 2026 y mantiene los bloques ggml de cada tensor byte a byte (salvo las matrices de hiperconexión, requantizadas a Q8_0). Con más de 128.000 descargas, es un ejemplo de cuantización de precisión mixta orientada a maximizar el rendimiento en hardware de gama alta de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet + 10 atención dispersa QSA), 256 expertos enrutados por capa, 8 activos + 1 compartido, torre de visión, bloque MTP, embedding de n-gramas con hashing |
| Parametros totales | ~35B |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla de precisión: IQ4_XS (gate/up de expertos), Q4_K (down de expertos), Q8_0 (expertos compartidos, proyecciones QSA, salida GDN), Q5_K (q/k/v/z GDN, token table, MTP), Q6_K (output head, proposal head), BF16 (routers, torre de visión, normas), FP32 (controles GDN) |
| Idiomas soportados | no disponible (el ranking del proposal head incluye 1.024 tokens frecuentes en ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (motor NInfer v3, requiere NInfer-all) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una MoE de 40 capas con 256 expertos enrutados por capa, de los que se activan 8 más un experto compartido por token, lo que da unos 3B de parámetros activos sobre 35B totales. La arquitectura combina 30 capas Gated DeltaNet (una alternativa lineal a la atención clásica) con 10 capas de atención dispersa QSA, e incorpora un embedding de n-gramas con hashing, una torre de visión para entrada de imagen y vídeo, y un bloque MTP con cabeza de propuesta para decodificación especulativa. Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada.

La innovación principal de este artefacto es la cuantización de precisión mixta por tipo de tensor: los expertos enrutados usan IQ4_XS en gate/up y Q4_K en down (organizados expert-major, de modo que cada experto ocupa un rango contiguo de bytes), mientras que las proyecciones sensibles (QSA, expertos compartidos, GDN) se mantienen en Q8_0/Q5_K y los routers en BF16. El bloque MTP se tomó de la revisión `400b9113` de Unsloth, correspondiente a la actualización de pesos publicada por Qwen el 7 de diciembre de 2026 (commit `e45bb952`). Las matrices de hiperconexión se requantizaron de Q6_K a Q8_0 con el redondeo de referencia de ggml; el resto de bloques se conserva byte a byte respecto al GGUF original.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think) mediante el bloque MTP del modelo base.
- Comprensión de imagen y vídeo (pipeline image-text-to-text) gracias a la torre de visión en BF16 incluida en el artefacto (0,9 GB).
- Decodificación especulativa nativa: el bloque MTP y su proposal head (131.072 filas del output head en Q6_K, con 1.024 tokens rusos frecuentes en el ranking) aceleran la generación.
- Generación de código y matemáticas (capacidades esperadas del modelo base Qwen4, sin benchmarks disponibles en esta ficha).
- Soporte multilingüe: no disponible como lista explícita; el ranking del proposal head sugiere énfasis en inglés y ruso.
- Ejecución optimizada para GPUs de consumo mediante cuantización mixta y motor NInfer-all.

## Casos de uso

- Inferencia local en RTX 3090: el artefacto está etiquetado para RTX 3090 y ocupa 21,6 GB, lo que permite ejecutar un modelo MoE de 35B en una GPU de 24 GB con cuantización IQ4_XS.
- Asistentes multimodales en escritorio: la torre de visión integrada permite describir imágenes y vídeos en local sin depender de APIs externas.
- Decodificación especulativa para latencia baja: el bloque MTP con proposal head acelera la generación en tareas interactivas de chat y autocompletado.
- Procesamiento de documentos con imagen: extracción de información de capturas, formularios o diagramas en pipelines de oficina con contexto largo (longitud exacta no disponible).
- Experimentación con arquitecturas híbridas SSM/atención: las 30 capas Gated DeltaNet y 10 QSA lo convierten en banco de pruebas para investigar eficiencia de atención lineal frente a atención clásica.
- Despliegue en contenedores CUDA: la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta) permite servir el modelo en entornos GPU gestionados sin compilar el motor.
- Evaluación de cuantización de precisión mixta: útil para comparar la calidad de IQ4_XS/Q4_K en expertos frente a Q8_0 en proyecciones sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~21,6 GB de pesos (tamaño del repo); el bloque MTP y la torre de visión van incluidos, por lo que se recomienda una GPU de 24 GB o más para dejar margen a la caché KV y al contexto.
- GPU recomendadas: RTX 3090 (etiqueta explícita del autor, 24 GB) es el objetivo principal; funcionan también GPUs de 24 GB o superiores como RTX 4090 o A100/H100 con holgura.
- GPUs Pascal y Volta: soportadas mediante la imagen Docker con CUDA 12.9.
- Opciones de despliegue: exclusivamente NInfer-all (fork `iamwavecut/ninfer-all`, commit `e626020593` o posterior) con imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`. Las builds estándar de NInfer, llama.cpp, vLLM, Ollama o TGI no soportan este formato/arquitectura según la model card.
- Latencia y throughput: no disponibles; el bloque MTP está diseñado para decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Motor | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-UD-IQ4_XS-NInfer.all (este) | ~35B totales / ~3B activos | no disponible | Apache 2.0 | NInfer-all | GGUF en HF, 21,6 GB |
| unsloth/Qwen4-35B-A3B-GGUF (base) | ~35B / ~3B activos | no disponible | Apache 2.0 | llama.cpp y compatibles GGUF | GGUF en HF |
| Qwen/Qwen4-35B-A3B (original) | ~35B / ~3B activos | no disponible | Apache 2.0 | transformers, vLLM | pesos originales en HF |

No hay datos de benchmarks para establecer comparativas de rendimiento; la diferencia entre este artefacto y el GGUF de Unsloth es el empaquetado NInfer v3 (bloques conservados, torre de visión y MTP integrados), no el modelo subyacente.

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona con NInfer-all (fork de iamwavecut); las builds estándar de NInfer y otros motores GGUF lo rechazan.
- Actualización del bloque MTP (7 de diciembre de 2026): los archivos descargados antes tienen el bloque antiguo y deben volver a descargarse; la caché de contexto en disco y los perfiles de expertos previos quedan invalidados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4 puede tener términos adicionales no detallados aquí; revisar la licencia del modelo original.
- Riesgo de alucinación inherente a modelos generativos; no hay benchmarks publicados que permitan acotarlo.
- Idiomas: no hay lista oficial; el ranking del proposal head incluye tokens rusos, con posible sesgo hacia inglés y ruso en la decodificación especulativa.
- Hardware: pensado para RTX 3090; en GPUs con menos de 24 GB la cuantización IQ4_XS puede no caber una vez añadida la caché KV y el contexto.
- Sesgos: no disponibles en la información proporcionada.
- Longitud de contexto máxima no documentada: no puede planificarse para tareas de contexto muy largo sin verificarla en el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer.all
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del bloque MTP (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit mínimo de NInfer-all: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Contacto del autor (patrocinio): https://selit.ski/#contact
