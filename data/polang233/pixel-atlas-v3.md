# polang233/pixel-atlas-v3

## Resumen

Pixel Atlas V3 es un codificador de texto bilingüe (inglés y chino simplificado) desarrollado por polang233 como componente opcional del proyecto Pixel Atlas, una herramienta de búsqueda de sprites pixel-art. El modelo adapta IBM Granite Embedding 97M Multilingual R2 (commit `d0638e6`) para proyectar consultas textuales en el espacio de imagen de 256 dimensiones de TinyCLIP PixelArt (tomaarsen), permitiendo recuperación por similitud coseno sobre un catálogo de 1.409.404 sprites del dataset Angais/pixel-art-atlas-1.4m.

La relevancia del modelo reside en su enfoque práctico: se distribuye como bundle ONNX INT8 de 124,1 MB en cinco ficheros, diseñado para ejecutarse íntegramente en el navegador del usuario sin servidor de inferencia. El modelo base es un transformer de 97 millones de parámetros con contexto de secuencia truncado a 64 tokens en la ruta de evaluación. La licencia Apache 2.0 facilita su reutilización comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder basado en IBM Granite Embedding 97M Multilingual R2 (ModernBERT) |
| Parametros totales | ~97 millones (heredados del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 64 tokens en la ruta de evaluación (eje de secuencia dinámico en el grafo ONNX) |
| Tipos de cuantizacion | INT8 (bundle web de 124,1 MB; `model.int8.onnx` de 98.814.229 bytes) |
| Idiomas soportados | Inglés (en) y chino simplificado (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8) para despliegue web; tokenizer en `tokenizer.json` y `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo parte de IBM Granite Embedding 97M Multilingual R2 (commit `d0638e6`), un encoder transformer de 97M de parámetros con arquitectura ModernBERT, y lo adapta para alinear consultas bilingües con el espacio de imagen de 256 dimensiones de TinyCLIP PixelArt (tomaarsen). La salida es un vector unitario float32 de forma `[batch, 256]` bajo el nombre `embedding`, apto para producto escalar contra vectores de imagen normalizados del mismo espacio TinyCLIP. El prefijo de consulta es vacío.

El entrenamiento de V3 se realizó sobre pares de descripción inglés-chino para 729.600 IDs de imagen fuente distintos (631.090 añadidos respecto a la versión previa), con 728.733 descripciones inglesas únicas. La mayoría de las traducciones al chino se compusieron a partir de fragmentos fuente revisados con renderizado dependiente del contexto. Una revisión textual de 500 pares aleatorios detectó 12 errores claros y 55 problemas menores. Tras una fase de aumentación semántica, el modelo recibió 1.500 actualizaciones de ranking de imagen. Los tests emplearon la misma galería original entre versiones. El informe de experimento (`ROUND3.md`) documenta controles emparejados, exclusiones y evaluación.

## Capacidades

- Codificación de texto bilingüe inglés-chino en vectores de 256 dimensiones normalizados.
- Recuperación texto-imagen por similitud coseno sobre un catálogo de 1.409.404 sprites pixel-art.
- Ejecución en navegador mediante ONNX Runtime Web con cuantización INT8.
- Inferencia en CPU sin GPU (proveedor `CPUExecutionProvider` en el ejemplo de uso).
- Integración con el pipeline de Pixel Atlas: modo Pure V3 con similitud coseno exacta sobre la galería completa y modos combinados con vocabulario bilingüe integrado.
- No dispone de generación de texto, tool calling, capacidades de agente ni razonamiento multi-paso: es exclusivamente un encoder de embeddings.

## Casos de uso

- Búsqueda de sprites en aplicaciones web pixel-art: el bundle INT8 de 124,1 MB se carga en el navegador del usuario y codifica consultas como "glowing ore" o "发光的矿石" para recuperar imágenes del catálogo por similitud coseno, sin necesidad de backend.
- Herramientas de autoría de videojuegos indie: un editor de assets puede integrar el encoder para que los artistas localicen sprites existentes por descripción textual en inglés o chino antes de crear nuevos.
- Sistemas de recomendación de assets visuales: los vectores de 256 dimensiones permiten indexar y agrupar sprites por cercanía semántica en bases vectoriales ligeras.
- Clasificación y etiquetado asistido de catálogos de sprites: dado un sprite, se puede buscar su descripción textual más cercana en el espacio compartido para generar etiquetas candidatas.
- Investigación en recuperación multimodal de bajo coste: el modelo sirve como baseline reproducible (con checksums verificados y generación de índice semántico documentada) para experimentos de text-to-image retrieval en dominios de arte pixelado.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con ONNX INT8, puede correr en dispositivos sin GPU o en contenedores pequeños, útil para demos y prototipos.
- Búsqueda multilingüe en catálogos bilingües: permite que usuarios que escriben en chino recuperen sprites etiquetados en inglés y viceversa, gracias al alineamiento de ambos idiomas en el mismo espacio vectorial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una métrica de precisión de primer resultado (first-result accuracy) basada en coincidencia de etiqueta de sujeto original, pero no incluye cifras numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el bundle INT8 de 124,1 MB está pensado para ejecución en CPU (ONNX Runtime `CPUExecutionProvider`).
- GPU recomendadas: no aplica para el despliegue objetivo; cualquier GPU con soporte ONNX Runtime podría usarse, pero no es requisito.
- Cabe en cualquier equipo consumer: el tamaño de 124,1 MB en disco y la inferencia en CPU lo hacen viable en portátiles, navegadores y dispositivos de gama baja.
- Opciones de despliegue: ONNX Runtime (Python y Web), script auxiliar `pipeline/training/infer.py` y CLI `cli/pixel-atlas.mjs` del repositorio fuente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pixel Atlas V3 (polang233) | ~97M | 64 tokens (evaluación) | Text-to-image retrieval (pixel-art, en/zh) | Apache 2.0 | Hugging Face + bundle ONNX |
| IBM Granite Embedding 97M Multilingual R2 | 97M | no disponible | Embeddings de texto multilingües | Apache 2.0 | Hugging Face |
| TinyCLIP PixelArt (tomaarsen) | 39M | no disponible | Embeddings de imagen pixel-art (espacio 256d) | no disponible | Hugging Face |

Pixel Atlas V3 se distingue de Granite Embedding R2 por estar adaptado específicamente al espacio de imagen de TinyCLIP PixelArt y por distribuirse como bundle ONNX INT8 para navegador. Frente a TinyCLIP PixelArt, que codifica imágenes, V3 codifica texto en el mismo espacio, siendo complementarios en el pipeline de recuperación.

## Limitaciones y advertencias

- Sesgos conocidos: las traducciones al chino se compusieron mayoritariamente a partir de fragmentos fuente revisados con renderizado dependiente del contexto; una revisión de 500 pares aleatorios encontró 12 errores claros y 55 problemas menores.
- Riesgo de alucinación: al ser un encoder de embeddings, no genera texto; el riesgo se traslada a falsos positivos en la recuperación cuando etiquetas de sujetos relacionados pero distintos coinciden o cuando la etiqueta exacta no refleja color o acción solicitados.
- Limitaciones de contexto: la ruta de evaluación trunca y rellena a 64 tokens; consultas más largas pueden perder información.
- Limitaciones de idioma: solo inglés y chino simplificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial; el modelo base Granite Embedding R2 también es Apache 2.0.
- Caveats para producción: las traducciones al chino del dataset completo (1.409.404 IDs) son candidatas generadas por máquina con estados `candidate`, `needs_review` y `withheld`, sin revisión humana ítem por ítem; las etiquetas inglesas de origen pueden discrepar del sprite renderizado. La reproducción exacta de pesos requiere los mismos snapshots upstream, shards de traducción, checkpoints previos y holdouts. El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/polang233/pixel-atlas-v3
- Repositorio GitHub: https://github.com/polang233/pixel-atlas
- Informe de experimento Round 3: https://github.com/polang233/pixel-atlas/blob/main/pipeline/training/ROUND3.md
- Script de inferencia: https://github.com/polang233/pixel-atlas/blob/main/pipeline/training/infer.py
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2
- Commit fijado del modelo base: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2/commit/d0638e6c9b1f30388df3fd3187951b547c422883
- TinyCLIP PixelArt: https://huggingface.co/tomaarsen/TinyCLIP-39M-PixelArt
- Dataset: https://huggingface.co/datasets/Angais/pixel-art-atlas-1.4m
