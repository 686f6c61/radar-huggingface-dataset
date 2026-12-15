# WaveCut/Qwen4-35B-A3B-Q8_0-NInfer.all

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, desarrollado por Qwen. Esta ficha corresponde a un artefacto NInfer v3 publicado por WaveCut a partir de la cuantización Q8_0 de Unsloth (`unsloth/Qwen4-35B-A3B-GGUF`), orientado a inferencia local en GPUs de gama alta para consumidores y estaciones de trabajo (RTX 3090, RTX A6000).

El modelo combina 40 capas: 30 capas de Gated DeltaNet y 10 capas de atención dispersa (QSA), con 256 expertos enrutados por capa, ocho activos más un experto compartido por token. Incorpora además un tower de visión, un bloque MTP (multi-token prediction) para decodificación especulativa y una tabla de embeddings de n-gramas con hash. El pipeline declarado es `image-text-to-text`, por lo que cubre tanto texto como imagen.

La relevancia de este artefacto es de nicho: no es un GGUF estándar, sino un formato propio que solo ejecuta NInfer-all (fork de NInfer), con los bloques ggml preservados byte a byte y multiplicados en sitio por el motor. El repositorio ocupa 117,8 GB y acumula más de 16.000 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas (30 Gated DeltaNet + 10 atención dispersa QSA), 256 expertos enrutados por capa, 8 activos + 1 compartido, con tower de visión, bloque MTP y embeddings de n-gramas con hash |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | ~3B (aproximadamente 3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (expertos, proyecciones, cabezal de salida), BF16 (routers, indexador, normas, controles GDN, tower de visión), FP32 (algunos controles) |
| Idiomas soportados | no disponible (la tabla de n-gramas incluye 1.024 tokens rusos frecuentes, lo que sugiere soporte multilingüe, pero no se detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefacto NInfer v3 (bloques ggml Q8_0 preservados byte a byte); no es GGUF estándar ni safetensors |

## Arquitectura y entrenamiento

La arquitectura es un MoE híbrido de 40 capas que alterna 30 capas de Gated DeltaNet (un mecanismo de atención lineal recurrente) con 10 capas de atención dispersa QSA. Cada capa dispone de 256 expertos enrutados, de los cuales se activan ocho más un experto compartido por token, lo que da unos 3.000 millones de parámetros activos sobre 35.000 millones totales. El modelo incluye un tower de visión (0,9 GB en BF16, con preprocesadores de imagen y vídeo), un bloque MTP para decodificación especulativa con su cabezal de propuestas (131.072 filas del cabezal de salida) y una tabla de embeddings de n-gramas con hash publicada por separado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable en este artefacto es la preservación exacta de los bloques ggml del GGUF original: el motor NInfer-all multiplica los bloques en sitio en lugar de descomprimirlos, y los expertos están almacenados en orden expert-major para que cada experto sea un rango contiguo de bytes. El bloque MTP se actualizó el 7 de diciembre de 2026 con los pesos publicados por Qwen ese día; el resto de pesos permanece idéntico byte a byte.

## Capacidades

- Generación de texto y razonamiento en el marco de un modelo MoE de 35B con ~3B activos.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con tower de visión incluido en el artefacto.
- Decodificación especulativa mediante el bloque MTP y su cabezal de propuestas de 131.072 filas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no detalladas; la tabla de n-gramas incluye 1.024 tokens rusos frecuentes.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Atención lineal (Gated DeltaNet) en 30 de las 40 capas, orientada a eficiencia en contextos largos.

## Casos de uso

- Inferencia local en estaciones de trabajo con RTX A6000 o RTX 3090: el artefacto está etiquetado explícitamente para estas GPUs y el formato NInfer-all permite ejecutar el MoE Q8_0 sin descomprimir los bloques ggml, reduciendo la huella de memoria frente a una carga en BF16.
- Asistentes multimodales de imagen y texto: el tower de visión incluido (0,9 GB en BF16) permite describir imágenes, responder preguntas sobre capturas o extraer información de documentos escaneados en un flujo local.
- Generación de texto con decodificación especulativa: el bloque MTP y el cabezal de propuestas de 131.072 filas permiten acelerar la generación mediante borradores verificados por el cabezal completo, útil en aplicaciones interactivas con latencia sensible.
- Procesamiento de contextos largos con atención lineal: las 30 capas de Gated DeltaNet reducen el coste cuadrático de la atención, adecuado para resúmenes de documentos extensos o conversaciones multi-turno prolongadas.
- Investigación en arquitecturas MoE híbridas: el artefacto expone routers en BF16, controles GDN en BF16/FP32 y expertos en Q8_0, lo que facilita estudiar el enrutamiento y el comportamiento de los expertos sin perder precisión en los componentes críticos.
- Despliegue en entornos con presupuesto de VRAM ajustado: al activar solo ~3B parámetros por token, el modelo cabe en GPUs de 24 GB en cuantizaciones Q8_0 si el motor gestiona los expertos bajo demanda, según la orientación del autor hacia RTX 3090 y RTX A6000.
- Experimentación con tablas de n-gramas: la tabla publicada por separado (con hash SHA-256 de las filas) permite sustituir o recomponer el componente de n-gramas para ajustar el modelo a dominios con vocabulario frecuente específico, como el ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 117,8 GB, pero el artefacto está pensado para ejecutarse en GPUs de 24 GB (RTX 3090) y 48 GB (RTX A6000) según las etiquetas del autor, lo que implica que el motor carga los expertos bajo demanda en lugar de residentes en memoria.
- GPU recomendadas: RTX 3090 (24 GB) y RTX A6000 (48 GB), citadas en las etiquetas del artefacto.
- Cabe en consumer GPU: sí, en RTX 3090 según el autor; no se detallan otras consumer GPU.
- Opciones de despliegue: exclusivamente NInfer-all (fork de `iamwavecut/ninfer-all`, rama `master`), desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Las builds estándar de NInfer rechazan el archivo; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este artefacto, NInfer v3) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Solo NInfer-all | Incluye visión, MTP y n-gramas; formato propietario |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face, ecosistema estándar | Pesos originales, sin cuantizar |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF estándar, llama.cpp y derivados | Base de este artefacto; cuantización Q8_0 estándar |

La comparativa se limita a las variantes del mismo modelo base, ya que no se han proporcionado datos de benchmarks ni de modelos alternativos de la misma categoría. No disponible información sobre rendimiento relativo frente a otros MoE de tamaño similar.

## Limitaciones y advertencias

- El artefacto solo funciona en NInfer-all; las builds estándar de NInfer lo rechazan. Requiere el commit `e626020593` o posterior y la release correspondiente.
- No es un GGUF estándar: no puede cargarse en llama.cpp, Ollama, vLLM ni TGI.
- El bloque MTP se actualizó el 7 de diciembre de 2026; las descargas anteriores contienen el bloque antiguo y deben repetirse. Además, la caché de contexto en disco y los perfiles de expertos grabados con el archivo anterior dejan de ser válidos.
- La tabla de n-gramas no está incluida en el repositorio; debe descargarse por separado (`WaveCut/Qwen4-35B-A3B-ngram-table-NInfer.all`). Sin ella, el componente `ngram` no puede resolverse.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; como todo LLM, puede generar contenido incorrecto con apariencia plausible.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no se especifican la longitud máxima de contexto ni los idiomas soportados; la presencia de tokens rusos en la tabla de propuestas sugiere sesgo hacia ese idioma en la decodificación especulativa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el artefacto deben cumplir las condiciones de atribución de la licencia.
- El autor solicita patrocinio para costear el alquiler de GPUs; no es una limitación técnica, pero afecta a la sostenibilidad del proyecto.
- Los pesos están cuantizados a Q8_0 en la mayoría de componentes; los routers y el indexador se mantienen en BF16, pero puede haber pérdida de precisión frente a los pesos originales.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer.all
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Tabla de n-gramas: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer.all
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Commit del bloque MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- NInfer original: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
