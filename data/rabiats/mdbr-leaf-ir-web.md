# RabiatS/mdbr-leaf-ir-web

## Resumen

`RabiatS/mdbr-leaf-ir-web` es una réplica recortada del modelo de recuperación de información LEAF IR de MongoDB Research, empaquetada para su ejecución en el navegador mediante transformers.js y ONNX. El repositorio no entrena ni modifica los pesos: reproduce fielmente un commit concreto del modelo base `MongoDB/mdbr-leaf-ir` conservando únicamente los ficheros que necesita una demo web concreta (búsqueda semántica de LEAF en `rabiatsadiq.com/lab`).

El modelo original pertenece a la familia LEAF (Lightweight Embedding and Aggregation Framework) de MongoDB Research, con arquitectura BERT y un pipeline de `sentence-similarity` / `feature-extraction`, orientado a generar embeddings densos para búsqueda semántica y filtrado de documentos. La versión subida por RabiatS mantiene los pesos sin cambios, lo que la hace útil para desarrolladores que quieran incrustar un encoder ligero de recuperación en frontend o en entornos edge sin depender del servidor de MongoDB.

Su relevancia radica en dos puntos: primero, demostrar un caso real de despliegue de LEAF IR 100 % cliente (sin backend), útil para prototipos de RAG y búsqueda vectorial en el navegador; segundo, servir como snapshot reproducible ante cambios o retiradas del modelo original, algo habitual en el ecosistema Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) |
| Parametros totales | No disponible en la informacion proporcionada |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | ONNX (pesos exportados para transformers.js; cuantizacion concreta no disponible) |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (para transformers.js) |

## Arquitectura y entrenamiento

El repositorio es una copia binaria de `MongoDB/mdbr-leaf-ir` en un commit concreto (`4262131b32c3182bd06e67e92ae69d7bd66e0c5c`), por lo que la arquitectura y el entrenamiento corresponden íntegramente al modelo original de MongoDB Research. Los tags de Hugging Face identifican la arquitectura como `bert` y el pipeline como `feature-extraction` y `sentence-similarity`, coherente con un encoder bi-direccional empleado para producir embeddings de frases y documentos.

No se proporciona información en la model card sobre número de tokens de entrenamiento, composición del dataset ni sobre si hubo ajuste con RLHF, DPO o contrastive learning. Los pesos se han exportado a ONNX y se sirven con la librería `transformers.js`, manteniendo el modelo base como referencia de linaje (`base_model: MongoDB/mdbr-leaf-ir`, `base_model:quantized: MongoDB/mdbr-leaf-ir`).

## Capacidades

- Generación de embeddings densos para oraciones y documentos (feature-extraction).
- Similitud semántica entre textos (sentence-similarity).
- Recuperación de información y búsqueda semántica sobre corpus textuales.
- Ejecución en navegador mediante transformers.js + ONNX, sin backend.
- Compatible con pipelines RAG ligeros y búsqueda vectorial en cliente.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no documentado.
- Capacidades de agentes o multi-step reasoning: no documentado.
- Capacidades especiales (thinking mode, visión, audio): no documentado.

## Casos de uso

- Búsqueda semántica en una web estática: la demo de `rabiatsadiq.com/lab` carga los ficheros ONNX directamente en el navegador del visitante; el modelo codifica consultas y pasajes sin enviar datos a ningún servidor, lo que encaja en escenarios con requisitos de privacidad.
- Prototipos de RAG completamente en cliente: combinando el encoder con un índice vectorial en IndexedDB o WASM, se pueden construir asistentes documentales que funcionen sin backend ni claves de API.
- Filtrado y deduplicación de contenido en el navegador: computar embeddings de notas, favoritos o feeds y agruparlos por similitud semántica, útil para apps como lectores RSS o gestores de marcadores.
- Búsqueda dentro de documentación técnica empaquetada en una SPA: indexar manuales, changelogs o guías de usuario en tiempo de build y consultarlos luego en cliente sin coste de inferencia en servidor.
- Autocompletado y recomendación de contenido relacionado en blogs: calcular embeddings de artículos previamente y mostrar los más cercanos al que el usuario está leyendo, todo en el navegador.
- Arranque rápido de pipelines de similitud semántica sin GPU: el formato ONNX + transformers.js permite desplegar el encoder en CPU y en node/browser en el primer minuto, útil para validar prototipos antes de migrar a un servicio vectorial productivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada (el repositorio ocupa 0.0 GB según Hugging Face, lo que sugiere pesos pequeños y compatibles con ejecución en CPU/WASM).
- GPU recomendadas: no aplica de forma obligatoria; el despliegue principal documentado es CPU vía transformers.js/WASM en navegador.
- Cabe en consumer GPU: sí, siempre que el encoder sea de tamaño BERT-base o similar; no se han publicado cifras exactas.
- Opciones de despliegue: transformers.js (navegador y Node.js), ONNX Runtime Web / Node, y por compatibilidad con el modelo base podría usarse también vLLM/TGI-like si se reexporta a safetensors, aunque no se documenta en esta ficha.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RabiatS/mdbr-leaf-ir-web (este) | BERT, ONNX para transformers.js | No disponible | No disponible | Apache 2.0 | Hugging Face, con 9 descargas y 0 likes |
| MongoDB/mdbr-leaf-ir | BERT (LEAF IR) | No disponible | No disponible | Apache 2.0 | Hugging Face, modelo base oficial |
| Otros encoders para similares tareas (p. ej. familia MiniLM o Vespa/LEAF) | No analizados en la información disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base del que deriva este repositorio; no se ha dispuesto de datos de otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un mirror de un commit concreto: no incorpora las mejoras ni correcciones que MongoDB pueda publicar aguas abajo en `MongoDB/mdbr-leaf-ir`.
- El recorte de ficheros ("trimmed to the files that ... loads in the browser") puede haber eliminado configuración, tokenizer o metadatos que otros pipelines necesitan; conviene revisar la demo de origen antes de reutilizarlo.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios, pero no exime de cumplir obligaciones de redistribución.
- No hay documentación sobre sesgos, idiomas cubiertos ni comportamiento en dominios fuera del corpus de entrenamiento de LEAF IR.
- Riesgo de alucinación: al ser un modelo de embeddings, no genera texto, pero la búsqueda semántica puede devolver documentos poco relevantes si el dominio se aleja del pre-entrenamiento.
- La información de idiomas y contexto no está publicada en esta ficha; el desarrollador debe verificar en la model card del modelo base antes de usarlo en producción multilingüe.
- El modelo está empaquetado para transformers.js/ONNX; usarlo con otros frameworks (vLLM, TGI) requiere convertir o reexportar pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RabiatS/mdbr-leaf-ir-web
- Modelo base: https://huggingface.co/MongoDB/mdbr-leaf-ir
- Demo web (búsqueda LEAF en navegador): https://www.rabiatsadiq.com/lab/leaf-search/
- Perfil del autor de la demo: https://www.rabiatsadiq.com/lab/
