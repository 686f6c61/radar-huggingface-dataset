# XingjianZhangDev/ProofKV-scorer

## Resumen

ProofKV-scorer es el componente de puntuación de evidencias del método ProofKV, presentado en el artículo *ProofKV: Compiling Complete Evidence Chains into Reusable KV Memory for Structured-Evidence QA* (Findings of EACL 2027) por Xingjian Zhang (Carnegie Mellon University). No es un modelo generativo, sino un cross-encoder de 12 capas y 384 dimensiones ocultas (unos 33 millones de parámetros) inicializado desde `microsoft/MiniLM-L12-H384-uncased`, con tres cabezas: una de inicio y otra de fin que puntúan un span frente a la pregunta, y una cabeza de enlace de nueve clases que puntúa un par ordenado de spans (ocho etiquetas de relación más `none`).

El problema que resuelve es la selección de evidencia en QA multi-salto sobre documentos largos: ProofKV lee un documento una sola vez para construir un índice de evidencias reutilizable, compone cadenas de evidencia específicas para cada pregunta con este scorer y solo hace prefilling del decodificador sobre las cadenas que caben en un presupuesto de bytes de KV-cache. Es relevante porque permite reducir el coste de contexto largo en decodificadores de 7B a 14B sin reentrenar el modelo generativo, manteniendo una ruta de vuelta al contexto completo mediante un enrutador por margen.

El repositorio (0,3 GB) incluye dos checkpoints: `proofkv_scorer_final` (interpolación de las etapas v3b y v8, con peso 0,90 en la última) y `proofkv_scorer_musique_replay_v6` (etapa de replay sobre MuSiQue). El modelo está orientado exclusivamente a inglés y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder transformer de 12 capas, 384 dimensiones ocultas (MiniLM-L12-H384-uncased) con tres cabezas: start, end y link de 9 clases |
| Parametros totales | Aproximadamente 33 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Longitud máxima de entrada en entrenamiento: 320 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `encoder/model.safetensors` (encoder) y `heads.pt` (cabezas); tokenizer incluido en `tokenizer/` |
| Pipeline | `text-ranking` |
| Modelo base | `microsoft/MiniLM-L12-H384-uncased` |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El scorer es un cross-encoder basado en MiniLM-L12-H384-uncased: 12 capas de transformer con 384 dimensiones ocultas, sobre el que se añaden tres cabezas. Las cabezas de inicio y fin puntúan un span candidato frente a la pregunta, mientras que la cabeza de enlace puntúa un par ordenado de spans con nueve posibles etiquetas (ocho relaciones tipadas más `none`). Esta combinación permite construir cadenas de evidencia ordenadas, no solo seleccionar fragmentos aislados.

El entrenamiento se realizó en una secuencia de etapas de replay usando los splits de entrenamiento de HotpotQA, 2WikiMultiHopQA y MuSiQue, junto con cadenas de evidencia generadas. Cada etapa emplea AdamW con tasa de aprendizaje 2e-5, weight decay 0,01, tamaño de lote 48, clipping de gradiente 1,0 y longitud máxima de entrada de 320 tokens. La pérdida de cada cabeza suma a su pérdida de clasificación un término de evidencia positiva (peso 0,5), un término de presupuesto (0,05) y un término de calibración (0,2). La última etapa del checkpoint final vio 730.723 decisiones de entrenamiento procedentes de 8.000 ejemplos de HotpotQA, 4.000 de 2WikiMultiHopQA, 4.000 de MuSiQue y 4.000 generados (una época, 3.807 pasos, semilla 307). La etapa de replay sobre MuSiQue vio 922.211 decisiones de 4.000 HotpotQA, 4.000 2WikiMultiHopQA, 8.000 MuSiQue y 4.000 generados (una época, 9.607 pasos, semilla 101). El peso de interpolación y la política de selección se eligieron sobre validación de HotpotQA y desarrollo de MuSiQue; el checkpoint de replay se evaluó una única vez sobre las 500 preguntas de test reservadas de MuSiQue.

## Capacidades

- Puntuación de spans candidatos frente a una pregunta mediante cabezas de inicio y fin.
- Puntuación de relaciones tipadas entre pares ordenados de spans (ocho etiquetas de enlace más `none`), lo que permite componer cadenas de evidencia multi-salto.
- Selección de evidencia bajo restricción de presupuesto (término de presupuesto en la pérdida), pensada para ajustar cadenas a un límite de bytes de KV-cache.
- Clasificación calibrada (término de calibración en la pérdida), útil para enrutar entre usar la cadena comprimida o el contexto completo.
- Soporte para QA multi-salto y QA documental en inglés, evaluado con HotpotQA, 2WikiMultiHopQA, MuSiQue y las versiones LongBench de estos conjuntos más Qasper y MultiFieldQA-en.
- No es un modelo generativo: no produce texto, no tiene tool calling, ni modo de razonamiento, ni capacidades multimodales o de audio.

## Casos de uso

- Compresión de contexto en QA multi-salto: en un pipeline con un decodificador de 7B a 14B, el scorer selecciona las cadenas de evidencia relevantes para cada pregunta y el decodificador solo hace prefilling sobre ellas, reduciendo el coste de atención sobre documentos largos.
- Construcción de índices de evidencia reutilizables: ProofKV lee el documento una vez y lo convierte en un índice de evidencias; el scorer puntúa consultas sucesivas sobre ese índice sin releer el documento, útil en escenarios con muchas preguntas sobre la misma colección.
- Enrutamiento por margen en producción: cuando la puntuación de la cadena seleccionada no supera un margen, el sistema puede recurrir al contexto completo; el término de calibración del scorer facilita esa decisión y mantiene una ruta de vuelta a la evidencia original.
- Evaluación de sistemas de recuperación y selección: el checkpoint `proofkv_scorer_musique_replay_v6` está pensado para el test reservado de MuSiQue y sus análisis (descomposición de brechas, recuperación iterativa), útil como referencia en investigación sobre selección de evidencia.
- Reproducción de resultados académicos: los archivos coinciden con los de la página de releases de GitHub y el repositorio incluye `analysis/verify_release.py` para comprobar los digests SHA-256, lo que permite validar la reproducibilidad del artículo.
- Integración en pipelines de QA documental con distractores: el artículo evalúa contextos empaquetados con distractores relacionados e intervenciones de enlace igualadas por bytes, por lo que el scorer puede usarse para filtrar distractores antes de la generación.
- Investigación en compresión de KV-cache: el scorer sirve como componente en experimentos de comparación de compresores y de transferencia entre decodificadores (Qwen2.5-14B y modelos de 7B a 14B).

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card menciona que el artículo evalúa los checkpoints en una suite de cinco tareas, transferencia con Qwen2.5-14B, contextos empaquetados con distractores, intervenciones de enlace igualadas por bytes, comparación de compresores, enrutamiento, serving y transferencia de decodificador, así como en el test reservado de MuSiQue, pero no incluye las cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: con unos 33 millones de parámetros en precisión completa (fp32), el modelo ocupa aproximadamente 130 MB de pesos; en fp16, unos 66 MB. El tamaño del repositorio (0,3 GB) incluye dos checkpoints, tokenizer y metadatos.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente para el scorer; el artículo lo usa junto a decodificadores de 7B a 14B, que sí requieren GPU de gama alta (A100, H100 o similares).
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU para lotes pequeños.
- Opciones de despliegue: el paquete `proofkv` del repositorio de GitHub carga los checkpoints con `TypedRelationScorer.load_checkpoint`; la descarga se hace con `huggingface_hub.snapshot_download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La longitud máxima de entrada de 320 tokens limita el coste por decisión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProofKV-scorer | ~33M | 320 tokens de entrada | Ranking de spans y enlaces de evidencia (cross-encoder) | MIT | Hugging Face y GitHub |
| `microsoft/MiniLM-L12-H384-uncased` | ~33M | 512 tokens | Codificador de frases (embeddings) | MIT | Hugging Face |
| Cross-encoders de ranking tipo MiniLM (p. ej. ms-marco-MiniLM) | ~22M-33M | 512 tokens | Ranking de pasajes | MIT/Apache-2.0 según variante | Hugging Face |

La diferencia principal frente a los cross-encoders de ranking de pasajes es que ProofKV-scorer no puntúa pasajes completos, sino spans y pares ordenados de spans con etiquetas de relación, lo que le permite construir cadenas de evidencia multi-salto en lugar de una lista plana de fragmentos. Frente a su modelo base, añade las tres cabezas entrenadas y la pérdida con términos de presupuesto y calibración. No se dispone de comparativas numéricas publicadas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni evaluado en otros idiomas.
- Longitud máxima de entrada de 320 tokens, muy inferior a la de los modelos de contexto largo; el documento se procesa por fragmentos y el índice de evidencias se construye fuera del scorer.
- No es un modelo generativo: no puede responder preguntas por sí mismo, solo puntuar evidencia para un decodificador externo.
- Riesgo de selección errónea de evidencia: si el scorer elige una cadena incompleta o incorrecta, el decodificador generará sobre evidencia insuficiente; el artículo propone un enrutador por margen para mitigarlo, pero el sistema desplegado debe implementar esa salvaguarda.
- El checkpoint `proofkv_scorer_final` se eligió con peso de interpolación y política de selección ajustados sobre validación de HotpotQA y desarrollo de MuSiQue, lo que puede introducir sesgo hacia esos conjuntos; el checkpoint de replay se evaluó una sola vez en el test reservado de MuSiQue.
- Uso previsto declarado: reproducción del artículo e investigación sobre selección de evidencia y construcción de memoria KV; no se documentan garantías para uso comercial en producción más allá de la licencia MIT.
- Los pesos se distribuyen como `encoder/model.safetensors` y `heads.pt`; la carga requiere el paquete `proofkv`, no es compatible directamente con servidores de inferencia estándar de Hugging Face.
- Los digests SHA-256 publicados permiten verificar la integridad de los archivos, pero no se documenta ningún proceso de auditoría de sesgos ni de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/XingjianZhangDev/ProofKV-scorer
- Código en GitHub: https://github.com/XingjianZhang-dev/ProofKV
- Registros de resultados (dataset): https://huggingface.co/datasets/XingjianZhangDev/ProofKV
- Artículo (PDF): https://github.com/XingjianZhang-dev/ProofKV/blob/main/paper/proofkv_eacl2027.pdf
- arXiv: https://arxiv.org/abs/2612.14415
- Releases (archivos idénticos a los checkpoints): https://github.com/XingjianZhang-dev/ProofKV/releases/tag/v1.0.0
- Modelo base: https://huggingface.co/microsoft/MiniLM-L12-H384-uncased
