# Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit

## Resumen

`Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit` es una cuantización de 4 bits del modelo multimodal de embeddings `ibm-granite/granite-embedding-748m-vision-r2` de IBM, convertida y publicada por Xylolabs para su uso con la librería `mlx-vlm` sobre silicio de Apple. El modelo original está diseñado para recuperación de documentos e imágenes: genera representaciones vectoriales (embeddings) tanto de texto como de páginas renderizadas, permitiendo búsqueda semántica y retrieval sobre corpus documentales mixtos.

La relevancia de esta variante radica en su formato: redistribuye el modelo base de aproximadamente 748 millones de parámetros en 1.022 GB de pesos MLX cuantizados a 4 bits en formato afín con grupo de 64, manteniendo el encoder de visión SigLIP2, los embeddings de posición y las capas de normalización en BF16. Según la model card, frente al modelo en BF16 el coseno medio de los embeddings se mantiene en 0.989 para texto y 0.983 para imagen, con un 100 % de acierto top-1 en el conjunto de evaluación del autor.

Su interés práctico es que permite ejecutar un encoder de retrieval multimodal de gama alta en portátiles y equipos de sobremesa con Apple Silicon, sin GPU dedicada, y exponerlo como endpoint compatible con la API de OpenAI (`/v1/embeddings`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `modernvbertr2_granite_naflex_qformer`: encoder de texto tipo ModernBERT/ModernVBERT con Q-Former conector y encoder de visión SigLIP2 |
| Parametros totales | 748 millones (tamaño nominal del modelo base; el recuento de parámetros del repo figura como "sin verificar") |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, afín, grupo de 64 (vocabulario/MLX); el encoder de visión, embeddings de posición y norms permanecen en BF16 |
| Idiomas soportados | no disponible (la model card menciona 18 consultas multilingües en la evaluación, sin listar idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 1.022 GB en disco; tamaño del repo 1.1 GB |

## Arquitectura y entrenamiento

El modelo base `granite-embedding-748m-vision-r2` emplea una arquitectura híbrida texto-visión compuesta por un encoder de texto ModernVBERT-style (variante de ModernBERT adaptada a tareas de visión-documento), un encoder de visión SigLIP2 que procesa las páginas o imágenes y un conector Q-Former que alinea las representaciones visuales con el espacio de embeddings textual. La salida puede utilizarse en dos modos: un embedding único por documento (CLS, 768 dimensiones en el caso descrito) y un embedding multi-vector (128 dimensiones por token, evaluado con MaxSim al estilo ColBERT).

La conversión realizada por Xylolabs aplica cuantización afín de 4 bits con tamaño de grupo 64 únicamente al encoder de texto, al conector Q-Former y a las matrices de proyección; el encoder de visión SigLIP2 se mantiene intacto en BF16 para preservar la calidad de las representaciones de imagen. No se ha publicado en la información disponible información sobre el dataset de entrenamiento, el número de tokens o si el modelo base utilizó RLHF o DPO; la model card remite a la ficha de `ibm-granite/granite-embedding-748m-vision-r2` para esos detalles.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y similitud coseno.
- Generación de embeddings de imagen y de páginas de documento renderizadas mediante el encoder SigLIP2.
- Representaciones multi-vector (tipo ColBERT) puntuables con MaxSim, además del embedding único CLS.
- Tareas de feature extraction y document retrieval multimodal (texto-texto, texto-imagen, imagen-imagen).
- Soporte de entrada multilingüe: la evaluación del autor cubre 18 consultas multilingües, aunque no se detallan los idiomas.
- Servido como endpoint compatible con OpenAI `/v1/embeddings` mediante `mlx_vlm.server`.
- No es un modelo generativo: no produce texto, no tiene tool calling ni capacidades de agente.

## Casos de uso

- Búsqueda semántica sobre documentación interna: indexar páginas escaneadas y ficheros de texto con embeddings de 768 dimensiones y recuperar los fragmentos relevantes mediante similitud coseno, aprovechando que el modelo procesa imagen y texto en el mismo espacio vectorial.
- RAG sobre corpus mixtos (PDF, presentaciones, correos): combinar embeddings de texto (CLS) para fragmentos largos y multi-vector (MaxSim) para reordenar los candidatos recuperados, reduciendo falsos positivos en bases documentales grandes.
- Clasificación y deduplicación de documentos: calcular embeddings de un lote de páginas y agrupar por distancia coseno para detectar duplicados o clasificar por temática sin entrenar un modelo específico.
- Búsqueda visual de documentos sin OCR: el encoder SigLIP2 permite indexar directamente la página renderizada, lo que resulta útil con tablas, gráficos o formularios donde el OCR introduce ruido.
- Asistente local en portátil Mac para búsqueda en ficheros personales: con 1.022 GB de pesos en MLX 4-bit se puede mantener el índice y ejecutar consultas en un MacBook con Apple Silicon sin GPU dedicada.
- Motor de embeddings para pipelines de análisis financiero o legal: consultas como "¿cuánto creció el ingreso en el tercer trimestre?" (ejemplo de la model card) se resuelven puntuando páginas de informes trimestrales renderizadas contra la consulta en texto.
- Servicio de embeddings en infraestructura de desarrollo: exponer `/v1/embeddings` con `mlx_vlm.server` para pruebas de integración en entornos con silicio de Apple.

## Benchmarks y rendimiento

Se han publicado métricas de fidelidad frente al modelo BF16 en Apple M4 con `mlx-vlm` 0.8.5, sobre 18 consultas multilingües, 18 documentos de texto y 12 páginas renderizadas (embeddings CLS de 768 dimensiones y ColBERT multi-vector de 128 dimensiones):

| Cuantizacion | Tamano | Text cos | Image cos | Text top-1 | MaxSim top-1 | MaxSim MAE |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1.187 GB | 0.999876 | 0.999849 | 100.0% | 100.0% | 0.0085 |
| Xylolabs MLX 6-bit | 1.104 GB | 0.999223 | 0.998960 | 100.0% | 100.0% | 0.0271 |
| Xylolabs MLX 5-bit | 1.063 GB | 0.997098 | 0.996270 | 100.0% | 100.0% | 0.0504 |
| Xylolabs MLX 4-bit | 1.022 GB | 0.989382 | 0.982670 | 100.0% | 100.0% | 0.1061 |

No se han publicado en la información disponible resultados de benchmarks estándar de retrieval (ViDoRe, MTEB) para esta cuantización concreta; la model card remite a la ficha del modelo base de IBM para la evaluación ViDoRe.

## Requisitos de hardware

- Tamaño de pesos: 1.022 GB en cuantización 4-bit MLX; el repo completo ocupa 1.1 GB.
- VRAM/memoria unificada estimada para inferencia: del orden de 2-3 GB considerando pesos, activaciones y el encoder de visión en BF16 (estimación orientativa; no publicada por el autor).
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4), ya que el formato MLX solo se ejecuta en ese ecosistema. La model card reporta mediciones en Apple M4.
- Encaje en GPU de consumo: no aplica a GPUs NVIDIA/AMD por el formato MLX; para NVIDIA sería necesario usar el modelo base de IBM o cuantizaciones GGUF/otras.
- Opciones de despliegue: `mlx-vlm` (carga directa y `python -m mlx_vlm.server --embedding-model ...` para endpoint compatible con OpenAI `/v1/embeddings`); el fork referenciado `Neywa-Labs/mlx-vlm` y la guía de Model Zoo de Xylolabs.
- Latencia y throughput: no disponibles de forma numérica; solo se indica que las mediciones se realizaron en Apple M4 con `mlx-vlm` 0.8.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / Tamano | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs granite-embedding-748m-vision-r2 MLX 4-bit | 748 M | no disponible | 4-bit MLX, 1.022 GB | Apache 2.0 | Apple Silicon (MLX) |
| Xylolabs granite-embedding-748m-vision-r2 MLX 8-bit | 748 M | no disponible | 8-bit MLX, 1.187 GB | Apache 2.0 | Apple Silicon (MLX) |
| ibm-granite/granite-embedding-748m-vision-r2 | 748 M | no disponible | BF16 (no cuantizado) | Apache 2.0 | PyTorch / GPU |
| Nomic / BGE-M3 / ColBERT (alternativas de embedding textual) | no disponible en la fuente | no disponible | no disponible | no disponible | multi-plataforma |

La principal diferencia frente al modelo base es el formato y el tamaño (1.022 GB frente a los pesos BF16) junto con la pérdida de fidelidad asociada (coseno 0.989 en texto, 0.983 en imagen, MaxSim MAE 0.1061). Para comparativas con otros modelos de embedding multimodal habría que consultar la ficha del modelo base de IBM.

## Limitaciones y advertencias

- El formato MLX solo funciona en Apple Silicon; no es directo usarlo en servidores con GPUs NVIDIA u otros aceleradores.
- La cuantización a 4 bits introduce degradación medible: el error MAE de MaxSim sube a 0.1061 frente a 0.0085 en 8-bit, lo que puede afectar al reordenamiento fino en colecciones muy densas.
- La evaluación de fidelidad se realizó sobre un conjunto reducido (18 consultas, 18 documentos de texto y 12 páginas); el 100 % top-1 no debe extrapolarse a corpus grandes.
- Es un modelo de embeddings, no generativo: puede alucinar o producir falsos positivos en retrieval, pero no genera texto ni respuestas.
- Sesgos conocidos: no disponible; no se ha publicado información sobre sesgos del modelo base ni de la cuantización.
- Idiomas soportados: no disponible de forma explícita; la evaluación menciona consultas multilingües sin listar los idiomas cubiertos.
- Longitud de contexto: no disponible; puede afectar a la indexación de documentos largos y habrá que consultar la ficha del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero quedarán obligaciones de atribución y reproducción de la licencia y del NOTICE.
- El recuento de parámetros del repositorio figura como no verificado; no se debe inferir memoria o tamaño a partir de él.
- La model card pide seguir las instrucciones del autor para el arranque; los fragmentos de código y endpoints citados proceden de la card y deben validarse contra la versión instalada de `mlx-vlm`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/granite-embedding-748m-vision-r2-mlx-4bit/
- Librería `mlx-vlm` (fork referenciado): https://github.com/Neywa-Labs/mlx-vlm
- Variables 8-bit: https://huggingface.co/Xylolabs/granite-embedding-748m-vision-r2-MLX-8bit
- Métricas completas: BENCHMARKS.md y accuracy-by-size.csv dentro del repositorio
- Licencia: LICENSE del repositorio (Apache 2.0)
