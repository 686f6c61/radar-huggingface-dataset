# WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer.all

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Qwen (Alibaba), con 35.000 millones de parámetros totales y unos 3.000 millones activos por token. Esta ficha describe el artefacto publicado por WaveCut en Hugging Face, una cuantización dinámica UD-Q4_K_M en formato GGUF empaquetada para el motor de inferencia NInfer-all (un fork de NInfer), orientada a ejecución local en GPU de consumo y estaciones de trabajo como la RTX 3090 o la RTX A6000.

El modelo combina 40 capas híbridas (30 Gated DeltaNet y 10 de atención dispersa conocida como QSA), 256 expertos enrutados por capa más un experto compartido, un bloque de predicción multi-token (MTP) para decodificación especulativa, embeddings de n-gramas con hash y una torre de visión que habilita el pipeline `image-text-to-text`. La cuantización preserva los bloques ggml originales del GGUF de Unsloth y re-cuantiza únicamente las matrices de hiperconexión del bloque MTP a Q8_0.

Su relevancia radica en hacer viable un MoE de 35B con capacidades multimodales en hardware de gama entusiasta, con la contrapartida de depender de un motor concreto y no estándar (NInfer-all), ya que el NInfer de serie rechaza el archivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 30 capas Gated DeltaNet + 10 capas de atención dispersa (QSA), 256 expertos enrutados y un experto compartido, bloque MTP y torre de visión |
| Parametros totales | 35B (según el nombre del modelo) |
| Parametros activos | ~3B por token |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Dinámica mixta (UD-Q4_K_M): Q4_K, Q5_K, Q6_K, IQ4_XS, Q8_0 y BF16 según el tensor; las matrices de hiperconexión del MTP re-cuantizadas a Q8_0 |
| Idiomas soportados | No disponible en la información proporcionada. El head de propuesta incluye 1.024 tokens rusos frecuentes, lo que sugiere cobertura de ruso además de inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3); repositorio de 24,8 GB; incluye `mmproj-BF16.gguf` de 0,9 GB |

## Arquitectura y entrenamiento

El modelo es un MoE de 35B parámetros con 40 capas, de las cuales 30 usan Gated DeltaNet (una variante de atención lineal con estado recurrente) y 10 emplean atención dispersa QSA. Cada capa enruta tokens hacia 256 expertos más un experto compartido, con 8 expertos activos por token, además de un bloque MTP para generación especulativa, un embedding de n-gramas con hash, una torre de visión (preprocesador de imagen y vídeo) y una cabeza de propuesta de 131.072 filas tomadas del output head.

La cuantización de Unsloth asigna un tipo ggml por tensor: gate y up en Q4_K (24 capas), Q5_K (8) e IQ4_XS (8); down en Q5_K (32) y Q6_K (8), con expert-major layout (un experto ocupa un rango contiguo de bytes). Expertos compartidos, cabezas de salida, proyecciones QSA y Gated DeltaNet usan Q8_0, mientras que routers y normas se mantienen en BF16/FP32. El bloque MTP se actualizó el 7 de diciembre de 2026 a partir de la revisión publicada por Qwen (`e45bb952`) y del GGUF de Unsloth (`400b9113`).

Los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. Tampoco se conocen los detalles del procedimiento de entrenamiento específico de Qwen4-35B-A3B.

## Capacidades

- Generación de texto y razonamiento en dominio general.
- Procesamiento multimodal imagen-texto y vídeo-texto mediante la torre de visión y el pipeline `image-text-to-text`.
- Decodificación especulativa con bloque MTP y cabeza de propuesta integrada (en NInfer-all).
- Razonamiento multi-paso con capas híbridas que combinan estado recurrente (DeltaNet) y atención dispersa.
- Capacidades multilingües parciales: el head de propuesta incluye tokens rusos frecuentes; otros idiomas no confirmados.
- El soporte de tool calling, function calling y agentes no está documentado en la información proporcionada.

## Casos de uso

- Inferencia local multimodal en estación de trabajo: ejecutar el modelo con NInfer-all sobre una RTX A6000 o RTX 3090 para tareas de descripción de imagen, VQA y generación texto-imagen en entornos sin conectividad externa.
- Decodificación especulativa acelerada: aprovechar el bloque MTP y la cabeza de propuesta para reducir la latencia de generación en cargas de texto largo.
- Generación de texto de código y documentación: el MoE con ~3B activos ofrece un coste por token contenido para autocompletado en editores con integración de NInfer-all.
- Pipeline de OCR + razonamiento sobre documentos: torre de visión más Gated DeltaNet para resumir capturas, formularios y figuras técnicas servidos vía API local.
- Evaluación de modelos MoE en investigación: comparar cuantizaciones dinámicas (Q4_K/Q5_K/IQ4_XS por tensor) y su impacto en calidad frente a pesos BF16, usando el MTP como banco de pruebas.
- Procesado de vídeo corto: el preprocesador de vídeo incluido permite tareas de etiquetado y resumen de fotogramas en local.
- Servicio interno con Docker: desplegar NInfer-all con `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` en Pascal/Volta) como microservicio de inferencia interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 24,8 GB; para carga en GPU se necesita capacidad suficiente para los pesos cuantizados más KV-cache y estado recurrente, estimación concreta no disponible.
- GPU recomendadas: RTX 3090 y RTX A6000 (mencionadas explícitamente en las etiquetas del modelo); se requiere CUDA 13.4 o 12.9 (Pascal/Volta).
- Cabe en GPU de consumo: sí, en GPUs con 24 GB o más según la información del autor (RTX 3090).
- Opciones de despliegue: NInfer-all, el fork `iamwavecut/ninfer-all` (rama `master`); el NInfer de serie rechaza el archivo. Imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` o `cuda12.9`. No se documenta soporte en llama.cpp, vLLM u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de modelos comparables ni benchmarks que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: el archivo no carga en NInfer upstream ni en los motores GGUF habituales (llama.cpp, Ollama y similares), lo que limita la portabilidad.
- Licencia Apache-2.0 permite uso comercial del artefacto, pero el motor NInfer-all del autor no declara licencia en la información disponible y su mantenimiento depende de fondos personales del autor (solicitud explícita de patrocinadores).
- Riesgo de alucinación propio de los MoE cuantizados a Q4/Q5, no cuantificado en benchmarks disponibles.
- Idiomas no documentados: solo se insinúa soporte parcial de ruso; no hay lista oficial de idiomas.
- Longitud de contexto no especificada: no se debe asumir un contexto largo sin verificar en la documentación de Qwen4-35B-A3B.
- Calidad degradada respecto a los pesos BF16 del modelo base, especialmente en razonamiento numérico y código, al aplicar Q4_K/IQ4_XS en los expertos.
- El bloque MTP se actualizó el 7 de diciembre de 2026; descargas anteriores contienen pesos obsoletos y deben repetirse. Las cachés de disco y perfiles de expertos no son reutilizables entre versiones del artefacto.
- Las capacidades de tool calling y agentes no están documentadas: no asumir soporte sin verificar la model card del base.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer.all
- Modelo base (GGUF de Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Commit de soporte: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- NInfer upstream: https://github.com/Neroued/ninfer
- Commit de actualización del MTP de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto/patrocinio del autor: https://selit.ski/#contact
