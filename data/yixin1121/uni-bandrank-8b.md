# yixin1121/Uni-BandRank-8B

## Resumen

Uni-BandRank-8B es un reranker multimodal de vídeo desarrollado por yixin1121 (Yixin Qin y colaboradores) a partir de Qwen/Qwen3-VL-8B-Instruct. Su función es puntuar pares (consulta, vídeo) en una única pasada hacia delante de tipo pointwise, con coste de inferencia O(N), devolviendo una relevancia calibrada en [0, 1] mediante sigmoid(logit("yes") − logit("no")). Resuelve el problema de la reordenación de candidatos en recuperación de vídeo textual y multimodal, donde el coste cuadrático de los modelos cross-encoder limita su uso en producción.

El modelo se entrena en dos fases: un preentrenamiento pointwise multidominio con 689K grupos de consultas (4,8M de pares consulta-vídeo) y un postentrenamiento BandRank con ListMLE anclado en intervalos sobre 30.234 listas de ranking graduadas. Con 8.767.123.696 parámetros, pesa 17,5 GB en el repositorio y conserva la arquitectura y la ventana de contexto de su modelo base.

Es relevante ahora porque combina la calidad de reordenación de un cross-encoder de 8B con la eficiencia de un puntuador pointwise, y porque sus puntuaciones son transferibles entre consultas, lo que permite fijar umbrales globales sin recalibrar por consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje de tipo Qwen3-VL (Qwen3VLForConditionalGeneration), con torre de lenguaje de 36 capas y proyector vision-lenguaje visual.merger |
| Parametros totales | 8.767.123.696 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el autor publica pesos en bfloat16 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); el autor menciona pesos bfloat16 independientes tras fusionar LoRA |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct |
| Tarea (pipeline) | video-text-to-text / reranking multimodal |
| Entrada de vídeo | Hasta 64 fotogramas a 2,0 fps, con transcripcion ASR opcional |
| Biblioteca | transformers |

## Arquitectura y entrenamiento

Arquitectura derivada de Qwen3-VL-8B-Instruct: un modelo vision-lenguaje multimodal que procesa conjuntamente texto y fotogramas de vídeo y emite un logit binario para "yes" y "no". El autor adapta mediante LoRA (r = 32, α = 64) tanto el proyector visual (`visual.merger`) como las 36 capas de atención y MLP de la torre de lenguaje, y después fusiona los adaptadores en pesos bfloat16 estándar, de modo que en inferencia no se necesitan adaptadores adicionales.

El entrenamiento tiene dos fases. La primera, preentrenamiento pointwise multidominio con entropía cruzada binaria, usa 689K grupos de consultas (4,8M de pares; se entrenan 512K grupos / 3,6M de pares) que mezclan 387K grupos de conjuntos abiertos (web general, noticias y eventos, instruccional, acción, cine) con 301K grupos propietarios (dramas y series largas, clips de película y vídeo corto). Cada grupo contiene un positivo y seis negativos minados duros o del mismo dominio, con lr = 1e-4. La segunda fase, BandRank post-training, aplica ListMLE anclado en intervalos sobre 30.234 listas de cuatro niveles (187.860 pares; 15.009 listas texto-a-vídeo y 15.225 listas bidireccionales vídeo-a-etiqueta/texto; distribución de grados 0 a 3: 84.718 / 30.480 / 31.373 / 41.289). Se entrena 2 épocas con lr = 1e-5 y list_size = 8, combinando L = L_ListMLE + L_Anchor con bandas de probabilidad [0, 0,4], [0,4, 0,6], [0,6, 0,8] y [0,8, 1,0] y β = 1,0. Esta función ancla las puntuaciones a una escala [0, 1] compartida entre consultas, lo que hace que los umbrales de relevancia sean transferibles.

## Capacidades

- Reordenación de candidatos (consulta textual, vídeo) en una sola pasada hacia delante, con salida de relevancia calibrada en [0, 1] vía sigmoid(logit("yes") − logit("no")).
- Recuperación bidireccional: texto-a-vídeo y vídeo-a-etiqueta o vídeo-a-texto.
- Procesamiento multimodal con muestreo de hasta 64 fotogramas a 2,0 fps y soporte opcional de transcripción ASR como texto adicional.
- Puntuación pointwise con coste O(N), apta para reordenar listas de Top-100 sin relleno por pares.
- Transferencia de umbrales entre consultas gracias a la calibración anclada por bandas de BandRank.
- Uso de `logits_to_keep=1` para aprovechar únicamente el logit final, reduciendo memoria en la decodificación.
- No se documentan en la información disponible capacidades de generación libre, tool calling ni razonamiento agéntico orientadas a uso general; el modelo está especializado en puntuación de relevancia.

## Casos de uso

- Reordenación de resultados en buscadores de vídeo: tras una primera fase de recuperación densa con un encoder de 2B (por ejemplo, Qwen3-VL-Embedding-2B), se reordenan los Top-100 candidatos con Uni-BandRank-8B; su coste O(N) permite puntuar la lista completa sin el coste cuadrático de un cross-encoder clásico.
- Filtrado por umbral en catálogos de plataformas de vídeo: gracias a la calibración por bandas, se puede fijar un umbral global (por ejemplo, 0,6) para descartar resultados irrelevantes sin recalibrar por consulta.
- Búsqueda de material de archivo en televisión y agencias: consultas en lenguaje natural sobre noticias y eventos para localizar clips concretos en grandes fondos catalogados.
- Indexación de contenido dramático y de serie: el modelo se entrenó específicamente con episodios largos de drama y series, por lo que es adecuado para segmentar y recuperar escenas a partir de descripciones argumentales.
- Búsqueda instruccional y educativa: recuperación de vídeos de tutoriales y pasos de cocina (YouCook2) a partir de acciones descritas en texto.
- Etiquetado automático y enriquecimiento de metadatos: la modalidad vídeo-a-etiqueta permite alinear un vídeo con etiquetas o descripciones generadas por un VLM, útil para pipelines de catalogación automática.
- Recomendación y personalización: puntuar candidatos recuperados frente a la preferencia del usuario en una fase de reordenación de baja latencia para resultados en tiempo real.
- Validación en entornos de CI/offline: al ser pesos safetensors estándar de transformers con licencia Apache 2.0, se puede integrar en pipelines de evaluación de calidad de ranking.

## Benchmarks y rendimiento

Resultados en MMEB-v2 Video Retrieval (`VID_RET`), Hit@1 / R@1 en porcentaje, sobre los mismos Top-100 candidatos de primera fase generados con Qwen3-VL-Embedding-2B:

| Modelo | Tamano | MSR-VTT | MSVD | DiDeMo | YouCook2 | VATEX | Media |
|---|---|---|---|---|---|---|---|
| Qwen3-VL-Embedding-2B (1a fase) | 2B | 54,2 | 74,2 | 58,0 | 33,8 | 49,1 | 53,9 |
| Qwen3-VL-Reranker-2B | 2B | 54,2 | 74,9 | 64,2 | 37,9 | 51,9 | 56,6 |
| Qwen3-VL-Reranker-8B | 8B | 56,0 | 76,3 | 69,4 | 44,9 | 58,6 | 61,0 |
| Uni-BandRank-8B | 8B | 60,0 | 77,6 | 79,9 | 44,5 | 59,9 | 64,4 |

Uni-BandRank-8B mejora la media de Qwen3-VL-Reranker-8B en 3,4 puntos (64,4 frente a 61,0), con la mayor diferencia en DiDeMo (+10,5 puntos) y ligera inferioridad en YouCook2 (44,5 frente a 44,9). No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K), ya que el modelo está especializado en reordenación.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: los pesos ocupan uno 17,5 GB, por lo que se requiere aproximadamente 18-20 GB sin contar la memoria de activaciones de vídeo; con 64 fotogramas la memoria de activaciones puede añadir varios GB.
- GPU recomendadas: una RTX 4090 (24 GB) puede servir en bfloat16 con lotes pequeños; para manejar el Top-100 de forma batching recomenda-se A100 (40/80 GB), H100 o L40S.
- En GPU de consumo: cabe en RTX 4090 y RTX 3090 (24 GB) en bfloat16 con lotes reducidos; en tarjetas de 16 GB sería necesario cuantizar (no se han publicado pesos cuantizados oficiales).
- Despliegue: transformers con `Qwen3VLForConditionalGeneration`, `flash_attention_2` y `device_map="cuda"`; compatible con endpoints compatibles según los metadatos; no se documentan instrucciones específicas para vLLM, llama.cpp u Ollama, y llama.cpp requeriría conversión a GGUF no publicada.
- Latencia y throughput: no disponibles en la información proporcionada; según la arquitectura, el coste por candidato es una pasada hacia delante y el coste total crece linealmente con N, pero no hay medidas publicadas.
- Entrada de vídeo: hasta 64 fotogramas a 2,0 fps por candidato, lo que domina el uso de memoria en listas largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento VID_RET (media) | Licencia | Disposicion |
|---|---|---|---|---|---|
| Uni-BandRank-8B | 8,8B | No disponible | 64,4 | Apache 2.0 | Hugging Face (yixin1121/Uni-BandRank-8B) |
| Qwen3-VL-Reranker-8B | 8B | No disponible | 61,0 | Apache 2.0 (según metadatos de Qwen) | Qwen en Hugging Face |
| Qwen3-VL-Reranker-2B | 2B | No disponible | 56,6 | Apache 2.0 (según metadatos de Qwen) | Qwen en Hugging Face |
| Qwen3-VL-Embedding-2B | 2B | No disponible | 53,9 | Apache 2.0 (según metadatos de Qwen) | Qwen en Hugging Face |

En eficiencia, los modelos de 2B tienen la mitad de tamaño y una latencia potencialmente menor, pero pierden 7,8 y 10,5 puntos de media respectivamente. Frente al reranker de 8B de la misma familia, Uni-BandRank-8B añade la calibración entre consultas como ventaja operativa a costa de estar so-ajustado a la tarea de ranking.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; al entrenarse en parte con datos propietarios de dramas y vídeo corto, su comportamiento puede estar so-representado para esos dominios.
- Riesgo de alucinación: reducido por diseño, ya que el modelo solo emite "yes"/"no" para puntuar; sin embargo, una puntuación alta no garantiza relevancia, y los umbrales deben validarse en el dominio propio.
- Idiomas: no se especifican los idiomas soportados; aunque el base soporta varios, el entrenamiento de ranking puede priorizar inglés y contenido con ASR en inglés.
- Contexto: no se indica la longitud máxima de contexto; las consultas largas o transcripciones extensas pueden truncarse.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del base Qwen3-VL-8B-Instruct, que conviene revisar; además, los datos propietarios de entrenamiento no se distribuyen.
- Peso y despliegue: 17,5 GB de repositorio y sin cuantizaciones oficiales dificultan la ejecución en hardware modesto.
- Madurez: 0 descargas y 0 likes en el momento de la consulta, creado el mismo día (2026-12-28); el modelo es muy reciente y carece de validación externa.
- Procesamiento de vídeo: la configuración de 64 fotogramas a 2,0 fps no sirve para clips más largos sin estrategia de muestreo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yixin1121/Uni-BandRank-8B
- Artículo (arXiv 2612.36574): https://arxiv.org/abs/2612.36574v1
- Repositorio GitHub BandRank: https://github.com/qyx1121/BandRank
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
