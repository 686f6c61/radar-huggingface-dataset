# WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer.all

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) multimodal desarrollado por Qwen (Alibaba), con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. Esta ficha describe el artefacto publicado por WaveCut, una conversión del GGUF UD-Q4_K_M de Unsloth al formato del motor NInfer v3 (concretamente a la bifurcación NInfer-all), pensada para ejecutarse en GPU de consumo y estaciones de trabajo como la RTX 3090 o la RTX A6000.

El interés de esta publicación radica en que preserva los bloques de cuantización ggml del GGUF original byte a byte (con la excepción de las matrices de hiperconexión del bloque MTP, requantizadas de Q5_K a Q8_0) y añade el bloque MTP actualizado el 7 de diciembre de 2026, lo que habilita decodificación especulativa con borradores propios del modelo. Incluye la torre de visión en BF16 (0,9 GB) y la cabeza de propuesta, lo que permite inferencia image-text-to-text.

Es relevante ahora porque demuestra que un MoE de 35B con visión y MTP puede desplegarse en una sola GPU de 24-48 GB mediante cuantización mixta agresiva, aunque con la restricción importante de que solo funciona en NInfer-all, no en NInfer estándar ni en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) híbrida: 40 capas (30 Gated DeltaNet + 10 atención dispersa QSA), 256 expertos enrutados y 1 compartido, más torre de visión y bloque MTP |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | ~3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: Q4_K, Q5_K, Q6_K, IQ4_XS, Q8_0, BF16/FP32 (según tensor); el GGUF base es UD-Q4_K_M |
| Idiomas soportados | no disponible (la cabeza de propuesta incluye 1.024 tokens rusos frecuentes, lo que sugiere cobertura multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (formato propio de NInfer v3, librería `ninfer`) |
| Tamano del repositorio | 74,1 GB |
| Pipeline | image-text-to-text |
| Modelo base | unsloth/Qwen4-35B-A3B-GGUF (revisión 400b9113) |
| Descargas / likes | 35.487 / 5 |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE híbrido con 40 capas: 30 capas de Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de atención dispersa QSA (Qwen Sparse Attention). Cada capa MoE dispone de 256 expertos enrutados más un experto compartido, con 8 expertos enrutados activos por token, lo que da unos 3B de parámetros activos sobre 35B totales. El modelo incorpora además un embedding de n-gramas con hash, una torre de visión y un bloque MTP (Multi-Token Prediction) con su cabeza de propuesta.

En esta conversión concreta, los expertos enrutados conservan los bloques ggml del GGUF original con un tipo por capa y proyección: gate y up en Q4_K (24 capas), Q5_K (8) e IQ4_XS (8); down en Q5_K (32) y Q6_K (8), con disposición expert-major para que cada experto sea un rango contiguo de bytes. Los expertos compartidos, las proyecciones de las capas QSA (con indexador BF16) y las proyecciones de las capas Gated DeltaNet están en Q8_0; los routers en BF16 (valores F32 del GGUF representables exactamente en BF16). La torre de visión es el `mmproj-BF16.gguf` de Unsloth (0,9 GB). El bloque MTP corresponde al bloque 40 actualizado el 7 de diciembre de 2026, con matrices Q5_K, indexador y router en BF16 y matrices de hiperconexión y mezclador final requantizadas a Q8_0. La cabeza de propuesta usa 131.072 filas de la cabeza de salida en sus bloques Q8_0.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es la decodificación especulativa mediante el bloque MTP: los borradores se proyectan a través de la cabeza de propuesta y la cabeza completa verifica cada borrador.

## Capacidades

- Generación de texto y razonamiento en un MoE de 35B con ~3B activos.
- Comprensión de imagen y vídeo (pipeline image-text-to-text, torre de visión BF16 con preprocesadores de imagen y vídeo).
- Decodificación especulativa mediante bloque MTP y cabeza de propuesta, con verificación por la cabeza completa.
- Generación de código y matemáticas: no disponible como dato explícito, pero es esperable en la familia Qwen4; no confirmado en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la cabeza de propuesta incluye 1.024 tokens rusos frecuentes, lo que indica al menos cobertura de ruso además de inglés.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.
- Embedding de n-gramas con hash como componente del modelo (la tabla n-gram no está incluida en este archivo; el componente `ngram` del modelo nombra su tabla).

## Casos de uso

- Inferencia multimodal en estación de trabajo: ejecutar un MoE de 35B con visión en una RTX 3090 (24 GB) o RTX A6000 (48 GB) usando NInfer-all, aprovechando la cuantización mixta Q4_K/Q5_K/Q8_0 para reducir la huella de memoria manteniendo los routers en BF16.
- Decodificación especulativa de baja latencia: usar el bloque MTP y la cabeza de propuesta para generar varios tokens por paso y verificar con la cabeza completa, reduciendo la latencia en generación interactiva.
- Procesamiento de documentos con imagen: extraer y resumir información de capturas, escaneos o vídeos mediante la torre de visión BF16 incluida en el artefacto.
- Investigación sobre cuantización mixta: servir como referencia reproducible de cuantización por tensor (Q4_K, Q5_K, Q6_K, IQ4_XS, Q8_0) y de disposición expert-major para estudiar el impacto en calidad y throughput.
- Prototipado de asistentes multilingües: la inclusión de tokens rusos frecuentes en la cabeza de propuesta sugiere uso en escenarios con ruso e inglés, aunque la cobertura completa de idiomas no está documentada.
- Evaluación de motores de inferencia alternativos: comparar NInfer-all frente a llama.cpp o vLLM en un mismo modelo base cuantizado, midiendo latencia y calidad con y sin MTP.
- Despliegue en contenedor: usar la imagen `ghcr.io/iamwavecut/ninfer-all` para reproducir el entorno de ejecución en CI o en un servidor dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 74,1 GB, pero el artefacto está pensado para RTX 3090 (24 GB) y RTX A6000 (48 GB) según las etiquetas del autor; la cuantización mixta Q4_K/Q5_K reduce la huella respecto al BF16. No se proporciona una cifra exacta de VRAM en inferencia.
- GPU recomendadas: RTX 3090 (24 GB) y RTX A6000 (48 GB) aparecen explícitamente en las etiquetas; no se mencionan A100, H100 ni otras.
- Cabe en GPU de consumo: sí, al menos en RTX 3090 según el autor; no se detallan otras consumer GPU.
- Opciones de despliegue: exclusivamente NInfer-all (bifurcación de iamwavecut/ninfer), desde releases de GitHub (build compatible 2026-12-17.4) o imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer estándar rechaza el archivo; llama.cpp, Ollama, vLLM y TGI no están soportados según la información disponible.
- Latencia y throughput: no disponibles. La decodificación especulativa con MTP está habilitada, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este artefacto, NInfer-all) | 35B | ~3B | no disponible | Apache 2.0 | GGUF para NInfer-all |
| Qwen4-35B-A3B (original Qwen) | 35B | ~3B | no disponible | Apache 2.0 | Pesos originales en Hugging Face |
| Qwen4-35B-A3B-GGUF (Unsloth UD-Q4_K_M) | 35B | ~3B | no disponible | Apache 2.0 | GGUF para llama.cpp y derivados |
| Qwen4-35B-A3B (NInfer v3 estándar) | 35B | ~3B | no disponible | Apache 2.0 | No soporta este archivo |

La diferencia clave frente al GGUF de Unsloth es el formato de motor: este artefacto solo funciona en NInfer-all y añade el bloque MTP actualizado y la cabeza de propuesta para decodificación especulativa. Frente a los pesos originales de Qwen, ofrece cuantización mixta y torre de visión integrada. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Restricción de motor: el archivo solo funciona en NInfer-all; NInfer estándar lo rechaza y no hay soporte documentado en llama.cpp, Ollama, vLLM ni TGI. Esto limita la portabilidad y el ecosistema disponible.
- Licencia Apache 2.0: permite uso comercial, pero el artefacto depende de una bifurcación mantenida por un particular con financiación inestable (el autor solicita patrocinadores).
- Bloque MTP actualizado el 7 de diciembre de 2026: los archivos descargados antes tienen el bloque antiguo y deben descargarse de nuevo; además, la caché de contexto en disco y los perfiles de expertos registrados con el archivo anterior se invalidan.
- La tabla de n-gramas no está incluida en el archivo; el componente `ngram` del modelo nombra su tabla, lo que puede afectar a funcionalidades que dependan de ella.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; al ser una cuantización Q4_K/Q5_K, es esperable cierta pérdida de calidad frente a BF16, aunque no se cuantifica.
- Idiomas soportados no documentados; la presencia de tokens rusos en la cabeza de propuesta no garantiza cobertura completa.
- Longitud de contexto no disponible, lo que impide planificar cargas de contexto largo.
- Benchmarks no publicados: no hay evidencia cuantitativa de rendimiento en esta ficha.
- El repositorio ocupa 74,1 GB, muy por encima de la VRAM de una RTX 3090; el despliegue requiere seleccionar o cargar solo los componentes necesarios según el motor.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer.all
- GGUF base de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del bloque MTP en Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- NInfer (motor original): https://github.com/Neroued/ninfer
- NInfer-all (bifurcación): https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit mínimo de NInfer-all: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor para patrocinio: https://selit.ski/#contact
