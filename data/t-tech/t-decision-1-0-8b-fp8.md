# t-tech/T-Decision-1-0.8B-FP8

## Resumen
T-Decision-1-0.8B-FP8 es la variante cuantizada en FP8 del modelo T-Decision-1-0.8B, desarrollado por t-tech. Se trata de un modelo de decisión especializado en ruso e inglés: recibe un contexto y una o varias preguntas, y devuelve una opción seleccionada, una respuesta sí/no con probabilidad o una puntuación según una rúbrica. Forma parte de una familia de cinco tamaños que comparten exactamente el mismo formato de entrada y salida, lo que facilita sustituir un tamaño por otro sin cambiar el pipeline.

El modelo se construye sobre una arquitectura etiquetada como `qwen3_5` en Hugging Face, con 1.107.265.600 parámetros totales (unos 1,1 mil millones) y pesos en safetensors. Esta versión FP8 reduce el peso del repositorio a 2,4 GB, lo que la hace atractiva para despliegues con VRAM limitada o para servir clasificación y reranking a bajo coste.

Su relevancia actual radica en el enfoque: en lugar de un chat generalista, ofrece una interfaz de decisión unificada (clasificación, reranking, puntuación por rúbrica, sí/no probabilístico) evaluada con un índice propio, el T Decision Index, que agrupa 52 bancos en ruso y 54 en inglés. La licencia Apache 2.0 permite uso comercial sin restricciones de atribución adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer decoder, según tag de Hugging Face) |
| Parametros totales | 1.107.265.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (esta variante); el modelo base se distribuye en safetensors sin cuantizar |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8) |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna más allá del tag `qwen3_5`, que sugiere una base derivada de la familia Qwen 3.5. No se especifica si emplea atención lineal, decodificación especulativa u otras optimizaciones. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Lo que sí se documenta es la metodología de evaluación: el T Decision Index, con 52 bancos en ruso y 54 en inglés, organizados en ocho grupos (conocimiento y razonamiento, lenguaje y contexto, enrutamiento y clasificación, recuperación y relevancia, herramientas y acciones, afecto y postura, juicio y preferencias, y seguridad y política). Esta variante FP8 es una cuantización del modelo base `t-tech/T-Decision-1-0.8B`, sin información pública sobre el proceso de cuantización (calibración, granularidad, etc.).

## Capacidades
- Clasificación de texto en ruso e inglés: selección de una opción entre varias candidatas.
- Reranking de pares contexto-respuesta o consulta-documento.
- Respuestas sí/no con probabilidad asociada.
- Puntuación de respuestas según una rúbrica definida por el usuario.
- Capacidad de visión (según tag `vision` de Hugging Face; no detallada en la model card).
- Formato de entrada y salida unificado entre los cinco tamaños de la familia T-Decision-1.
- Soporte multilingüe limitado a ruso e inglés.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso
- Filtrado y moderación de contenido en ruso: clasificar comentarios o publicaciones en categorías de toxicidad, NSFW o temas sensibles, usando los bancos de evaluación del propio autor como referencia de calibración.
- Reranking en motores de búsqueda rusos: reordenar documentos recuperados por un retriever previo, aprovechando su entrenamiento específico en pares de relevancia (MIRACL Russian, RuBQ).
- Enrutamiento de consultas en asistentes conversacionales: decidir a qué herramienta, departamento o flujo derivar una petición entrante, dado su rendimiento en tareas de clasificación y routing.
- Evaluación automática de respuestas generadas: puntuar salidas de otro LLM contra una rúbrica, útil en pipelines de evaluación de calidad o de RLHF ligero.
- Análisis de sentimiento y postura en redes sociales: clasificar tuits y reseñas (RuSentiTweet, RuReviews, RuStance) para monitorización de marca o análisis de opinión.
- Verificación de afirmaciones médicas o científicas: responder sí/no con probabilidad sobre si una afirmación es correcta, apoyándose en los bancos RuMedBench y RuSciBench.
- Detección de PII y datos sensibles: clasificación token a token (formato BIO) para anonimización previa a almacenamiento.

## Benchmarks y rendimiento
No se han publicado resultados numéricos de benchmarks en la información disponible. La model card describe la existencia del T Decision Index (52 bancos en ruso, 54 en inglés, escala 0-100) y lista las fuentes de cada banco, pero no incluye las puntuaciones obtenidas por este modelo ni por los demás tamaños de la familia.

## Requisitos de hardware
- VRAM estimada para inferencia en FP8: aproximadamente 1,1 GB solo para pesos; con overhead de activaciones y KV cache, entre 2 y 3 GB para contextos moderados.
- Cabe en GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, así como en GPUs de datacenter (A100, H100) con amplio margen.
- Despliegue posible en vLLM (soporte FP8 en GPUs Ada/Hopper), TGI y, con conversión previa a GGUF, en llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| T-Decision-1-0.8B-FP8 | 1,1 B | no disponible | ru, en | Apache 2.0 | Especializado en decisión, clasificación y reranking |
| T-Decision-1-0.8B (base) | 1,1 B | no disponible | ru, en | Apache 2.0 | Misma familia, sin cuantizar |
| Qwen3 0.6B / 1.7B | 0,6-1,7 B | no disponible | multilingüe | Apache 2.0 | Modelos generalistas de la misma familia base |
| BGE-reranker-v2-m3 | ~0,6 B | no disponible | multilingüe | MIT | Reranker específico, sin capacidades de decisión general |

La comparación cuantitativa de rendimiento no está disponible: el autor no publica puntuaciones del T Decision Index ni comparaciones directas con alternativas.

## Limitaciones y advertencias
- Solo soporta ruso e inglés; no se garantiza calidad en otros idiomas.
- La model card advierte explícitamente que el despliegue ético y seguro es responsabilidad del usuario, y que el autor no asume responsabilidad por usos industriales o comerciales.
- Riesgo de alucinación inherente a modelos generativos, aunque su uso como clasificador mitiga parcialmente este problema.
- No se documentan sesgos conocidos ni procesos de mitigación.
- La longitud de contexto no está publicada, lo que dificulta planificar despliegues con entradas largas.
- Al ser una cuantización FP8, puede presentar una ligera degradación de precisión frente al modelo base; no se publican métricas de esa pérdida.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse.

## Enlaces
- Hugging Face: https://huggingface.co/t-tech/T-Decision-1-0.8B-FP8
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-0.8B
- Repositorio de evaluación GOAT: https://github.com/deepvk/goat
- LIBRA (ai-forever): https://github.com/ai-forever/LIBRA
- RuMedBench: https://github.com/sberbank-ai-lab/RuMedBench
- RuBLiMP: https://github.com/RussianNLP/RuBLiMP
- RuCoLA: https://huggingface.co/datasets/RussianNLP/rucola
- MERA: https://mera.a-ai.ru/en/text/tasks/4
- BRIGHTER emotion categories: https://huggingface.co/datasets/brighter-dataset/BRIGHTER-emotion-categories
