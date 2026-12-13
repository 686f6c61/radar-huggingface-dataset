# strangelab/clap-htsat-unfused-fp16-storage

## Resumen

CLAP (Contrastive Language-Audio Pretraining) es un modelo de embeddings conjuntos audio-texto desarrollado originalmente por LAION. Permite buscar fragmentos de audio mediante descripciones textuales comparando el embedding de un texto con los embeddings de las grabaciones, dentro de un espacio vectorial compartido. La variante aquí presentada, `strangelab/clap-htsat-unfused-fp16-storage`, es una conversión del modelo base `laion/clap-htsat-unfused` que reduce el peso de los pesos almacenados de 614,5 MB a 311,3 MB mediante almacenamiento en FP16 de la mayoría de matrices.

El modelo conserva los dos codificadores (audio y texto) y está pensado para despliegue en CPU con bajo coste de almacenamiento y transferencia. Según el autor, la compactación no degrada la recuperación: en una prueba sobre 128 grabaciones de Clotho con 640 descripciones humanas, las 640 consultas devolvieron el mismo primer resultado de audio que el modelo original, y no se perdió recall top-1 ni top-5 en ninguna de las cuatro combinaciones de consulta e índice.

Es relevante para pipelines de búsqueda semántica de audio donde el coste de descarga y el espacio en disco importan, y como sustituto directo del modelo de referencia sin cambios en el código de inferencia. Cuenta con 153.543.196 parámetros y un repositorio de 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLAP (HTSAT audio encoder + text encoder, contraste audio-texto) |
| Parametros totales | 153.543.196 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 10 s a 48 kHz en las pruebas del autor) |
| Tipos de cuantizacion | almacenamiento FP16 en la mayoria de matrices; posiciones, proyecciones y tensores de escala conservan la precision original; el loader de CPU probado computa en float32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es una conversión de precision del CLAP original de LAION, que combina un codificador de audio HTSAT con un codificador de texto y se entrena con un objetivo contrastivo para alinear ambos modalidades en un espacio de embeddings comun. Esta variante no reentrena ni modifica la arquitectura: aplica almacenamiento FP16 a la mayoria de las matrices de pesos y mantiene en la precision de origen los tensores sensibles (posiciones, proyecciones y escalas). El autor no documenta detalles adicionales sobre datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF o DPO, por lo que esos datos no están disponibles en la información proporcionada.

La innovación técnica principal es la compactación de pesos sin pérdida observable en recuperación: el test del autor sobre Clotho reporta 640/640 coincidencias en el primer resultado y ausencia de pérdida de recall top-1 y top-5 en ambas direcciones de recuperación (texto a audio y audio a texto), usando similitud coseno sobre vectores normalizados. El flujo probado emplea Transformers 4.44.2 y Torch 2.3.1, con el modelo cargado en modo evaluación y computo en float32 en CPU.

## Capacidades

- Extracción de embeddings de audio y de texto en un espacio compartido.
- Búsqueda de audio mediante consultas en lenguaje natural (texto a audio).
- Recuperación inversa: dada una grabación, encontrar descripciones o audios similares (audio a texto y audio a audio).
- Similitud coseno sobre vectores normalizados para ranking de resultados.
- Inferencia en CPU con el loader probado por el autor.
- Compatible con el pipeline `feature-extraction` de Transformers y con la API `ClapModel`/`ClapProcessor`.
- Integración directa en la aplicación Semantic Audio Search mediante la variable `CLAP_MODEL`.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio generativo.

## Casos de uso

- Búsqueda semántica de efectos de sonido: indexar una biblioteca de samples y recuperar clips a partir de descripciones como "lluvia sobre cristal", comparando el embedding del texto con los embeddings de cada audio.
- Catalogación de archivos de audio: generar embeddings de una fonoteca y agrupar o etiquetar grabaciones por similitud semántica sin transcripción manual.
- Detección de duplicados y near-duplicates: comparar embeddings de grabaciones para identificar clips repetidos o versiones ligeramente distintas dentro de un catálogo.
- Búsqueda en archivos de podcast o radio: dividir el audio en fragmentos y permitir consultas textuales sobre el contenido sonoro (ambiente, música, voces) para localizar segmentos.
- Sistemas de recomendación de audio: usar la similitud entre embeddings para sugerir grabaciones relacionadas a partir de una consulta o de un clip de referencia.
- Despliegue en entornos con recursos limitados: al almacenar 311,3 MB de pesos frente a 614,5 MB del original, encaja en contenedores, funciones serverless o máquinas CPU sin GPU dedicada para servicios de búsqueda de baja concurrencia.
- Moderación o clasificación de audio por similitud: comparar embeddings de clips entrantes contra un conjunto de referencia etiquetado para filtrar contenido por proximidad semántica.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Descarga de pesos (MB) | 311,3 |
| Descarga de pesos del modelo de referencia (MB) | 614,5 |
| Consultas de texto que devuelven el mismo primer audio que el original | 640 / 640 |
| Perdida de recall top-1 y top-5 (ambas direcciones, cuatro combinaciones consulta/indice) | ninguna |

Conjunto de evaluacion: subconjunto de Clotho, primeros diez segundos de 128 grabaciones, con 640 descripciones humanas.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el autor probó el modelo en CPU con cómputo en float32.
- GPU recomendadas: no disponibles; cualquier GPU con memoria suficiente para cargar los pesos en float32 (del orden de 600 MB) sería válida, aunque no se documentan pruebas.
- Cabe en GPU de consumo: sí, por tamaño de pesos, aunque el caso de uso objetivo es CPU.
- Opciones de despliegue: Transformers (versión probada 4.44.2 con Torch 2.3.1), integración en la aplicación Semantic Audio Search. No se documenta soporte específico de vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strangelab/clap-htsat-unfused-fp16-storage | 153.543.196 | no disponible | 640/640 coincidencias top-1 frente al original en Clotho | apache-2.0 | Hugging Face |
| laion/clap-htsat-unfused (original) | mismo orden (no disponible exacto) | no disponible | referencia del test anterior | apache-2.0 | Hugging Face |
| Otros modelos CLAP de la familia LAION | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- La evaluación se limita a un subconjunto de Clotho (128 grabaciones, primeros diez segundos), por lo que no garantiza el mismo comportamiento en otros dominios de audio ni en grabaciones más largas.
- El modelo no genera texto ni responde preguntas: solo produce embeddings; cualquier aplicación de búsqueda requiere un índice vectorial externo.
- No se documentan sesgos conocidos, pero al derivar de un modelo entrenado con datos no especificados, pueden heredarse sesgos del dataset original.
- Riesgo de alucinación no aplica en el sentido generativo, pero la recuperación por similitud puede devolver resultados semánticamente próximos pero incorrectos.
- Idiomas soportados no disponibles; el comportamiento multilingüe del codificador de texto no está documentado en esta ficha.
- Licencia apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `laion/clap-htsat-unfused`.
- El loader probado computa en float32, lo que anula parte del ahorro de memoria de los pesos FP16 en tiempo de ejecución; el ahorro principal es de almacenamiento y descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/clap-htsat-unfused-fp16-storage
- Modelo base: https://huggingface.co/laion/clap-htsat-unfused
- Revision concreta del modelo base citada por el autor: https://huggingface.co/laion/clap-htsat-unfused/tree/8fa0f1c6d0433df6e97c127f64b2a1d6c0dcda8a
- Aplicacion Semantic Audio Search: https://github.com/TaaroBravo/semantic-audio-search
- Datos de evaluacion Clotho: https://zenodo.org/records/4783391
- Mediciones y limitaciones del autor: https://huggingface.co/strangelab/clap-htsat-unfused-fp16-storage/blob/eaf82ed279461fc81cf5ce9e0da01c946ca705e4/README.md
