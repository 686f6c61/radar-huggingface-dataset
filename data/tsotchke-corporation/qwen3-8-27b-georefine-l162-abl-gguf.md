# Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-L162-abl-GGUF

## Resumen

Qwen3.8-27B-GeoRefine-L162-abl-GGUF es una cuantización mixta en formato GGUF del modelo huihui-ai/Huihui-Qwen3.8-27B-abliterated, a su vez derivado del Qwen/Qwen3.8-27B original. Lo publica Tsotchke-Corporation bajo licencia Apache 2.0 y está orientado a inferencia local con llama.cpp, Ollama y LM Studio. El artefacto tiene 27.320.697.856 parámetros de pesos completos según los metadatos del Hub y un tamaño de repositorio de 16,2 GB.

La transformación aplicada, denominada GeoRefine L162, emplea un suelo de cuantización Q4_K con K/V de atención y alpha/beta de SSM en Q8_0, y embeddings de tokens y capa de salida en Q6_K. El propio autor lo marca explícitamente como experimental y sin certificar: la identidad del artefacto está verificada, pero la calidad conductual, la certificación SAE y la cualificación en tiempo de ejecución figuran como no probadas.

Su relevancia es acotada pero concreta: ofrece una variante sin censura (abliterated) de un modelo de 27B en un único archivo GGUF de 16,2 GB, ejecutable en GPUs de consumo de 24 GB. No obstante, la ausencia de evaluaciones de capacidades publicadas obliga a tratarlo como material de experimentación, no como base para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con componentes SSM (según la transformación declarada: atención K/V y SSM alpha/beta) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: F32 (360 tensores), Q4_K (351), Q8_0 (128), Q5_K (25), Q6_K (2) |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3, 866 tensores, alineación de 32 bytes |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, con 27,3 mil millones de parámetros. La model card menciona explícitamente componentes SSM junto con atención K/V, lo que apunta a una arquitectura híbrida transformer-SSM; no se detalla la proporción de capas de cada tipo ni la longitud de contexto nativa. La variante abliterated procede de huihui-ai/Huihui-Qwen3.8-27B-abliterated, que elimina la dirección de rechazo mediante intervención sobre los pesos.

La cuantización GeoRefine L162 se calibró con una matriz de importancia (imatrix) del Qwen3.8-27B original, con SHA-256 `0405bcb3...`, reutilizada para el modelo abliterated en la versión v1. El autor indica que existe una imatrix fresca del modelo padre en v2, pero este artefacto usa la calibración v1. La cabecera GGUF conserva `general.file_type = 7` (Q8_0), valor heredado que no describe la mezcla final de tensores; la corrección del nombre de archivo no modifica ese campo. No se han publicado datos sobre número de tokens de entrenamiento, composición del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino, con soporte multilingüe declarado en las etiquetas.
- Razonamiento y resolución de problemas, según las etiquetas `reasoning` del repositorio.
- Programación y generación de código, según la etiqueta `coding`.
- Modo sin censura (abliterated): el modelo padre elimina la dirección de rechazo, lo que reduce las negativas a peticiones.
- Compatibilidad con endpoints y con el ecosistema llama.cpp, Ollama y LM Studio.
- No se declara soporte de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Experimentación con cuantizaciones mixtas personalizadas: el artefacto permite comparar el esquema L162 (Q4_K con K/V y SSM en Q8_0) frente a cuantizaciones estándar Q4_K_M, verificando la identidad mediante `verify_artifact.py` y midiendo perplejidad en tareas propias.
- Inferencia local en GPU de consumo: con 16,2 GB de pesos, cabe en tarjetas de 24 GB y permite ejecutar un modelo de 27B sin conexión a servicios en la nube, útil para prototipado y pruebas de privacidad.
- Investigación sobre alineación y rechazo: al ser una variante abliterated, sirve para estudiar el efecto de la ablación en la distribución de respuestas y en la tasa de negativas, comparando con el Qwen3.8-27B original.
- Generación de código en entornos aislados: para equipos que necesitan un asistente de programación offline en inglés o chino, con la advertencia de que no hay evaluación de calidad publicada.
- Evaluación de pipelines de cuantización: el repositorio incluye manifiesto, recibos de identidad y script de verificación, lo que lo convierte en un caso de estudio para reproducibilidad de artefactos GGUF.
- Chat conversacional multilingüe en inglés y chino: uso en aplicaciones de escritorio con LM Studio u Ollama para conversaciones generales, siempre que se acepte la ausencia de certificación conductual.
- Docencia y formación: ilustra el proceso completo de derivación (base → abliterated → cuantización mixta), con trazabilidad de revisiones y hashes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que la única comprobación numérica es una prueba de aritmética en CPU con un solo prompt, descrita como control de sanidad y no como evaluación de capacidades.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,2 GB solo para los pesos, más overhead de contexto y caché K/V; con contexto largo se recomienda al menos 20-24 GB.
- GPU recomendadas: RTX 3090, RTX 4090, RTX 5090, A6000, L40S o A100/H100 para mayor margen de contexto y concurrencia.
- Cabe en GPU de consumo de 24 GB (RTX 3090/4090) en cuantización Q4_K; en tarjetas de 16 GB no cabe completo y requeriría offload a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el repositorio declara compatibilidad con endpoints.
- Latencia y throughput: no disponibles. La colección Selenite del mismo autor menciona 48+ tok/s en 1× 24 GB con MTP=3 para otros artefactos, pero no para este.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| Qwen3.8-27B-GeoRefine-L162-abl (este) | 27,3B | no disponible | Apache 2.0 | GGUF mixto | Experimental, sin certificar |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27,3B | no disponible | Apache 2.0 | safetensors (padre) | Variante abliterated de referencia |
| Qwen/Qwen3.8-27B | 27,3B | no disponible | Apache 2.0 | safetensors | Modelo base oficial |
| Cuantizaciones Q4_K_M estándar de Qwen3.8-27B | 27,3B | no disponible | Apache 2.0 | GGUF | Receta estándar de llama.cpp |

La diferencia principal frente al padre es el formato: este artefacto es una cuantización mixta con calibración heredada, no un modelo nuevo. Frente a una cuantización Q4_K_M estándar, el esquema L162 sube K/V de atención y alpha/beta de SSM a Q8_0, lo que puede mejorar la fidelidad en esas capas a costa de tamaño.

## Limitaciones y advertencias

- Estado experimental y no certificado: calidad conductual, certificación SAE y cualificación en tiempo de ejecución figuran como no probadas.
- Calibración con imatrix del modelo original, no del abliterated: puede introducir desajustes en las capas afectadas por la ablación.
- Cabecera GGUF heredada con `general.file_type = 7` (Q8_0), que no refleja la mezcla real de tensores y puede confundir a herramientas que la lean.
- La variante abliterated reduce los rechazos, lo que implica mayor riesgo de generar contenido inapropiado o dañino; requiere filtros y políticas de uso en producción.
- Riesgo de alucinación no cuantificado: no hay evaluaciones publicadas de fidelidad factual.
- Soporte de idiomas limitado a inglés y chino según las etiquetas; el rendimiento en castellano no está documentado.
- Longitud de contexto no disponible; no se debe asumir la del modelo base sin verificar la configuración.
- Licencia Apache 2.0 permite uso comercial, pero el estado sin certificar desaconseja desplegarlo en producción sin evaluación propia.
- El repositorio no incluye los archivos grandes de vocabulario del tokenizador; el tokenizador va embebido en los metadatos GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/Tsotchke-Corporation/Qwen3.8-27B-GeoRefine-L162-abl-GGUF
- Modelo padre abliterated: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Colección Selenite-Qwen3.8-27B: https://huggingface.co/collections/Tsotchke-Corporation/selenite-qwen38-27b-6b2183548286e6dede91dad6
- Colección Selenite-Qwen4-35B-A3B: https://huggingface.co/collections/Tsotchke-Corporation/selenite-qwen4-35b-a3b-6b21835578928de6f579d9d7
- Colección Selenite Clear: https://huggingface.co/collections/Tsotchke-Corporation/selenite-clear-bit-exact-lossless-6b218353034ac9b7321ed056
- Colección Selenite Facet: https://huggingface.co/collections/Tsotchke-Corporation/selenite-facet-certified-lossless-6b2183537564a803f36f1af0
