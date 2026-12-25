# WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-all

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y unos 3.000 millones activos por token, desarrollado por Qwen. Esta ficha corresponde al artefacto de cuantización Q8_0 publicado por WaveCut para NInfer-all, un fork del motor de inferencia NInfer. El modelo combina 40 capas (30 Gated DeltaNet y 10 de atención dispersa QSA), 256 expertos enrutados por capa con ocho activos más un experto compartido, una torre de visión y un bloque MTP (multi-token prediction) para decodificación especulativa.

El artefacto conserva los bloques ggml del GGUF de Unsloth byte a byte y los multiplica en el propio motor, en lugar de convertir los tensores a otro formato. Solo funciona en NInfer-all: las compilaciones estándar de NInfer rechazan el archivo porque la familia de modelos y los formatos `gguf_*` únicamente existen en el fork. Con más de 20.000 descargas y un repositorio de 39,4 GB, es una pieza relevante para quien quiera ejecutar el modelo en GPU de consumo como la RTX 3090 o la RTX A6000.

La publicación incluye una actualización del bloque MTP (7 de diciembre de 2026) con los pesos que Qwen publicó ese día, tomados del GGUF actualizado de Unsloth (revisión `400b9113`), además de la torre de visión en BF16 y una cabeza de propuestas destinada a la decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas (30 Gated DeltaNet + 10 atención dispersa QSA), 256 expertos enrutados por capa, 8 expertos activos más 1 compartido, torre de visión y bloque MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | ~3.000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 en expertos enrutados, expertos compartidos, proyecciones y cabeza de salida; BF16 en routers, indexador, torre de visión y bloque MTP; FP32/BF16 en controles GDN y normas |
| Idiomas soportados | no disponible (el ranking de la cabeza de propuestas incluye 1.024 tokens rusos frecuentes) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF / NInfer v3 (librería `ninfer`) |
| Tamano del repositorio | 39,4 GB |
| Modelo base | unsloth/Qwen4-35B-A3B-GGUF |
| Motor compatible | Solo NInfer-all (commit `e626020593` o posterior) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La arquitectura es una mezcla de expertos híbrida de 40 capas: 30 capas Gated DeltaNet (atención lineal recurrente) y 10 capas de atención dispersa QSA. Cada capa dispone de 256 expertos enrutados, de los que se activan ocho por token más un experto compartido, lo que eleva el coste computacional a unos 3B parámetros activos frente a 35B totales. El modelo incorpora además una tabla de embeddings de n-gramas con hash, una torre de visión y un bloque MTP de predicción multi-token con su propia cabeza de propuestas (131.072 filas de la cabeza de salida en bloques Q8_0).

El artefacto de WaveCut es una cuantización Q8_0 del GGUF de Unsloth: mantiene los bloques ggml de cada tensor sin modificarlos y deja que NInfer-all realice las multiplicaciones en su sitio. Los expertos enrutados se almacenan en orden expert-major, de modo que cada experto ocupa un rango contiguo de bytes. Los routers, el indexador, la torre de visión (0,9 GB en BF16) y el bloque MTP se conservan en BF16. La tabla de n-gramas no está incluida: el componente `ngram` referencia su propia publicación, con hash SHA-256 de las filas `3d2a20b5…`. No se dispone de información sobre el corpus de entrenamiento, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto con razonamiento y modo de pensamiento extendido (bloque MTP de predicción multi-token).
- Procesamiento de imágenes y vídeo (pipeline image-text-to-text con torre de visión en BF16 y preprocesadores de imagen y vídeo).
- Decodificación especulativa mediante la cabeza de propuestas del bloque MTP, que verifica los borradores con la cabeza de salida completa.
- Capacidades multilingües: no verificadas; la cabeza de propuestas incluye 1.024 tokens rusos frecuentes como indicio de cobertura en ese idioma.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Aprovechamiento de expertos dispersos (8 de 256 activos por token), lo que reduce el coste por token frente a un modelo denso de 35B.

## Casos de uso

- Inferencia local en GPU de consumo: el artefacto está pensado para RTX 3090 y RTX A6000, con expertos Q8_0 que caben en 24-48 GB de VRAM y solo 3B parámetros activos por token, lo que permite ejecutar un modelo de 35B en un único equipo.
- Descripción de imágenes y vídeo en local: la torre de visión en BF16 permite tareas de image-text-to-text sin depender de servicios en la nube, útil para etiquetado automático de archivos multimedia.
- Cuantización reproducible en pipelines de I+D: al conservar los bloques ggml byte a byte, sirve como referencia para comparar la precisión de Q8_0 frente a formatos alternativos sin alterar el tensor original.
- Decodificación especulativa en entornos con GPU limitada: la cabeza de propuestas de 131.072 filas permite reducir la latencia de generación de tokens manteniendo una verificación exacta con la cabeza completa.
- Despliegue en contenedor: la imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal y Volta) permite desplegar el modelo en infraestructura containerizada con NInfer-all.
- Prototipado de aplicaciones multimodales en CUDA antiguas: la variante CUDA 12.9 faculta a GPUs Volta y Pascal para ejecutar un MoE de 35B Q8_0 pese a no tener accesos nativos a tensor cores de nueva generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 39,4 GB, una cifra consistente con el peso Q8_0 de un modelo de 35B (cerca de 8 bits por parámetro más la torre de visión).
- GPU recomendadas por el autor: RTX 3090 (24 GB) y RTX A6000 (48 GB).
- En RTX 3090 probablemente requiera descarga de expertos a memoria RAM (offload) según el tamaño del contexto y del caché de expertos; el autor menciona un caché de contexto de disco y perfiles de expertos, lo que sugiere un modo de ejecución con offloading.
- En RTX A6000 (48 GB) el artefacto completo podría residir en VRAM, aunque la información proporcionada no detalla la distribución exacta.
- Motores de despliegue: exclusivamente NInfer-all (librería `ninfer`, formato v3). No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (Q8_0, NInfer-all) | 35B / ~3B | no disponible | Apache 2.0 | Hugging Face, motor NInfer-all |
| unsloth/Qwen4-35B-A3B-GGUF | no disponible (mismo modelo) | no disponible | Apache 2.0 | Hugging Face, formato GGUF estándar |
| Qwen4-35B-A3B (pesos originales de Qwen) | 35B / ~3B | no disponible | Apache 2.0 | Hugging Face (repositorio Qwen) |
| Modelos MoE similares de otros fabricantes | no disponible | no disponible | no disponible | no disponible |

El artefacto de WaveCut no cambia los parámetros ni el contexto respecto a las versiones base; su diferencia es el formato NInfer v3 y la conservación literal de los bloques Q8_0, lo que lo hace incompatible con el GGUF estándar de Unsloth pero potencialmente más rápido en NInfer-all. No se dispone de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en NInfer-all: las compilaciones estándar de NInfer rechazan el archivo; requiere el commit `e626020593` o posterior.
- La tabla de n-gramas no está incluida en este repositorio y debe descargarse como artefacto separado (`WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all`).
- Los archivos descargados antes del 7 de diciembre de 2026 tienen el bloque MTP antiguo y deben volver a descargarse.
- Si se reutiliza un caché de contexto de disco o un perfil de expertos generado con versiones anteriores del archivo, este se invalida.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Qwen y de la cuantización de Unsloth.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- No hay datos sobre el contexto máximo soportado ni sobre calidad multilingüe; la documentación no permite afirmar su comportamiento fuera de inglés o ruso.
- No hay benchmarks publicados; cualquier evaluación de rendimiento debe hacerse por cuenta propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-all
- Tabla de n-gramas: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- Modelo base (GGUF de Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del bloque MTP en Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Commit específico del motor: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
