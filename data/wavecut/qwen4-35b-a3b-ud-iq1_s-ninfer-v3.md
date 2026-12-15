# WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3

## Resumen

Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3 es un artefacto de cuantización en formato GGUF del modelo Qwen4-35B-A3B, publicado por el usuario WaveCut para su motor de inferencia NInfer-all (un fork de NInfer). El modelo base es un Mixture of Experts (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, desarrollado por Qwen, y esta versión concreta parte del GGUF cuantizado dinámicamente (UD-IQ1_S) que prepara Unsloth.

La relevancia de este artefacto es práctica: permite ejecutar un MoE de 35B con cuantización mixta agresiva (tipos IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, Q4_K, Q5_K, Q8_0 y BF16 según el tensor) en GPUs de consumo como la RTX 3090 o la RTX A6000, manteniendo el bloque MTP (multi-token prediction) para decodificación especulativa y la torre de visión en BF16. El repositorio ocupa 32,4 GB y está etiquetado para la tarea image-text-to-text.

Es importante señalar que este artefacto **solo funciona con NInfer-all**, no con NInfer estándar, y que la versión del bloque MTP se actualizó el 7 de diciembre de 2026 con los pesos publicados por Qwen ese día.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido: 40 capas (30 Gated DeltaNet + 10 sparse attention QSA), 256 expertos enrutados más 1 compartido por capa, embedding de n-gramas con hashing, torre de visión y bloque MTP |
| Parametros totales | 35B |
| Parametros activos | ~3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta por tensor: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, Q4_K, Q5_K, Q8_0, BF16, FP32, IQ4_NL |
| Idiomas soportados | no disponible (el corpus de ranking del proposal head incluye 1.024 tokens frecuentes en ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3; torre de visión en mmproj BF16 de 0,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina dos mecanismos de atención: 30 capas de Gated DeltaNet (un mecanismo de estado lineal con puertas, orientado a eficiencia en secuencias largas) y 10 capas de sparse attention (QSA) con indexador en BF16. Cada capa contiene 256 expertos enrutados, de los que se activan 8 por token, más un experto compartido. Además, el modelo incorpora un embedding de n-gramas con hashing, una torre de visión para entrada de imagen y vídeo, y un bloque MTP (multi-token prediction) con su propia cabeza de propuesta.

En este artefacto concreto, cada tensor conserva los bloques ggml del GGUF de Unsloth byte a byte, con una excepción: las matrices de hiperconexión que el GGUF almacena como Q4_K se recuantizan a Q8_0. Los expertos enrutados se distribuyen por tipo según capa y proyección: gate y up en IQ1_S (24 capas), IQ1_M (8) e IQ2_XXS (8); down en IQ2_XXS (32) e IQ2_XS (8), con disposición expert-major para que cada experto ocupe un rango contiguo de bytes. Los expertos compartidos van en Q5_K, las proyecciones de las capas QSA en Q5_K con indexador BF16, y las capas Gated DeltaNet en Q4_K (query, key, value, gate y output) con proyecciones a y b en Q8_0. Los routers se mantienen en BF16 y los controles GDN, normas, convolución, A_log y dt_bias en BF16/FP32. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación destacable de este artefacto es doble: la cuantización mixta extrema (IQ1_S en las proyecciones gate y up de 24 capas) que reduce el peso a 32,4 GB, y la preservación del bloque MTP con una cabeza de propuesta de 131.072 filas del output head en Q4_K, lo que habilita decodificación especulativa: el bloque MTP propone borradores y el head completo los verifica.

## Capacidades

- Generación de texto y razonamiento multi-turno sobre el modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y vídeo gracias a la torre de visión incluida en BF16 (pipeline image-text-to-text).
- Decodificación especulativa mediante el bloque MTP y su proposal head, con borradores verificados por el output head completo.
- Razonamiento de múltiples pasos y soporte de agentes (inferido de la arquitectura MoE con MTP; no se detalla explícitamente en la model card).
- Capacidades multilingües: no disponibles en la información proporcionada; el corpus de ranking del proposal head incluye tokens frecuentes en ruso.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- **Inferencia local en GPU de consumo con visión**: ejecutar un MoE de 35B con capacidades image-text-to-text en una RTX 3090 o RTX A6000 gracias a los 32,4 GB del artefacto y a la cuantización mixta IQ1_S/IQ2_XXS, ideal para prototipos de análisis de imagen y vídeo sin infraestructura de servidor.
- **Decodificación especulativa de baja latencia**: el bloque MTP con su proposal head de 131.072 filas permite generar borradores que el head completo verifica, reduciendo el coste por token en entornos donde la latencia importa, como asistentes interactivos.
- **Investigación en cuantización extrema**: este artefacto sirve como banco de pruebas para estudiar el impacto de IQ1_S e IQ1_M en las proyecciones gate y up de un MoE, comparando calidad frente a cuantizaciones más conservadoras del mismo modelo base.
- **Despliegue con contexto de caché en disco**: el artefacto está diseñado para NInfer-all, que admite caché de contexto en disco y perfiles de expertos; útil en cargas repetitivas donde mantener el estado entre sesiones ahorra tiempo de prefill.
- **Procesamiento de documentos con imagen y texto**: al combinar torre de visión BF16 y un modelo de lenguaje de 35B, puede usarse para extraer y razonar sobre contenido de capturas, diagramas o vídeos en pipelines locales.
- **Evaluación comparativa de motores de inferencia**: al requerir NInfer-all y no ser compatible con NInfer estándar, es un caso de estudio para medir diferencias de rendimiento entre forks y formatos gguf_* personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 32,4 GB en disco; la VRAM necesaria será del orden de esa cifra más el estado de contexto y la caché KV, no cuantificada en la información disponible.
- GPU recomendadas según las etiquetas del artefacto: RTX 3090 y RTX A6000.
- Cabe en GPU de consumo: sí, según las etiquetas, en RTX 3090 (24 GB) y RTX A6000 (48 GB); en la RTX 3090 requeriría descarga parcial de capas o gestión de memoria fuera de GPU, dato no confirmado en la model card.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer), desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer estándar rechaza el archivo porque la familia de modelos y los formatos `gguf_*` solo existen en NInfer-all. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3 | 35B totales, ~3B activos (MoE) | no disponible | Apache 2.0 | Solo NInfer-all |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales, ~3B activos (MoE) | no disponible | Apache 2.0 (según modelo base) | GGUF estándar, motores compatibles con llama.cpp |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos (MoE) | no disponible | Apache 2.0 | Pesos originales en Hugging Face |

La diferencia clave frente al GGUF de Unsloth y a los pesos originales de Qwen es el formato: este artefacto reorganiza los tensores en el esquema NInfer v3 (expert-major, proposal head separado, torre de visión integrada como mmproj BF16) y solo es consumible por NInfer-all. El rendimiento comparado no está disponible.

## Limitaciones y advertencias

- **Compatibilidad restringida**: el archivo solo funciona con NInfer-all; NInfer estándar lo rechaza. Requiere la release construida a partir del commit `e626020593` o posterior.
- **Cuantización extrema**: IQ1_S e IQ1_M en las proyecciones gate y up de 32 capas implican una pérdida de precisión significativa; no hay datos publicados de degradación de calidad frente al modelo original.
- **Bloque MTP actualizado**: los archivos descargados antes del 7 de diciembre de 2026 contienen el bloque MTP antiguo y deben descargarse de nuevo; el identificador del artefacto es nuevo, por lo que las cachés de contexto en disco y los perfiles de expertos previos no son reutilizables.
- **Riesgo de alucinación**: no evaluado en la información disponible; aplican los riesgos habituales de un modelo de lenguaje de 35B cuantizado agresivamente.
- **Idiomas**: no se especifican los idiomas soportados; el proposal head incluye 1.024 tokens frecuentes en ruso, lo que sugiere sesgo hacia ese idioma en la decodificación especulativa.
- **Licencia**: Apache 2.0 permite uso comercial, pero la dependencia de un fork comunitario (NInfer-all) con financiación solicitada por el autor introduce riesgo de mantenimiento.
- **Sesgos**: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Commit del motor: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Repositorio NInfer (upstream): https://github.com/Neroued/ninfer
- Commit de pesos MTP de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto del autor (patrocinio): https://selit.ski/#contact
