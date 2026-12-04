# SusanHill/zils-mini-rl1

## Resumen

zils-mini-rl1 es un ajuste fino mediante LoRA sobre un modelo de decisión denominado "d3-mini soup", construido como promedio uniforme de dos checkpoints previos: joamCriff123/zils-mini-m1124a y malkolm777/zils-mini-m24-teacher-mlp. Lo publica el usuario SusanHill en Hugging Face bajo licencia Apache-2.0. El modelo tiene 4.539.265.536 parámetros (aproximadamente 4,54 mil millones) según los pesos en safetensors, y el repositorio ocupa 9,1 GB.

El modelo está especializado en tareas de decisión y clasificación (etiquetado de sentimiento, emoción, ironía, sarcasmo, inferencia de lenguaje natural, respuesta a preguntas, razonamiento aritmético básico y clasificación de intenciones), según la composición del dataset de entrenamiento descrito en la model card. Se distribuye con código personalizado (tag custom_code) y arquitectura declarada como qwen3_5, lo que sugiere una variante de la familia Qwen 3.5.

La relevancia del modelo es limitada y muy específica: se trata de un checkpoint de investigación con 21 descargas y sin métricas publicadas, orientado a experimentos de destilación de probabilidades de un modelo profesor (vllm-sr/d3-ultra) sobre datos de decisión. No está pensado como modelo de propósito general ni como sustituto de un LLM conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tag del repositorio); transformer denso, detalles no disponibles |
| Parametros totales | 4.539.265.536 (4,54 mil millones) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | joamCriff123/zils-mini-m1124a y malkolm777/zils-mini-m24-teacher-mlp (promedio uniforme) |
| Dataset de entrenamiento | zils-ai/zils-relay-answers (50k filas) más conjunto suplementario de 15k filas de fuentes públicas |
| Metodo de ajuste | LoRA sobre el modelo promediado, destilación de probabilidades del profesor vllm-sr/d3-ultra |
| Tamano del repositorio | 9,1 GB |
| Descargas | 21 |
| Fecha de creacion | 2026-12-02 |

## Arquitectura y entrenamiento

La arquitectura declarada es qwen3_5, un transformer denso de aproximadamente 4,54 mil millones de parámetros. El modelo no es un entrenamiento desde cero: parte de un "soup" (promedio uniforme de pesos) de dos checkpoints de la misma familia, zils-mini-m1124a y zils-mini-m24-teacher-mlp, ambos Apache-2.0. Sobre ese cuerpo promediado se aplica un ajuste fino LoRA.

El entrenamiento combina dos fuentes. Por un lado, 50.000 filas del dataset zils-ai/zils-relay-answers, cuyos objetivos son las probabilidades del modelo profesor vllm-sr/d3-ultra (destilación de distribución completa, no solo etiquetas duras). Por otro, un conjunto suplementario de 15.000 filas con ítems públicos de decisión de partición de entrenamiento: Glaive, SIQA, PIQA, CSQA, GSM8K, BIG-bench, emoción, ironía, sarcasmo, sentimiento, MNLI, ANLI, RTE, STS-B, 20 Newsgroups, Banking77, QNLI y CLINC. La model card advierte que los objetivos de ese conjunto suplementario mezclan las probabilidades del propio soup de partida con etiquetas gold, lo que introduce una componente de auto-destilación.

No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, modos de razonamiento explícitos) ni detalles sobre el número total de tokens vistos, la composición exacta por fuente o la existencia de fases de RLHF o DPO. La model card tampoco especifica la configuración del LoRA (rango, alpha, módulos objetivo) ni la longitud de contexto nativa.

## Capacidades

- Clasificación y decisión sobre texto: sentimiento, emoción, ironía, sarcasmo, inferencia de lenguaje natural (MNLI, ANLI, RTE), paráfrasis y similitud semántica (STS-B).
- Respuesta a preguntas de sentido común y physical reasoning (SIQA, PIQA, CSQA).
- Razonamiento aritmético elemental, por la inclusión de GSM8K en el conjunto de entrenamiento.
- Clasificación de intenciones y temas: Banking77, CLINC, 20 Newsgroups.
- Tareas de formato de examen o decisión múltiple, según la mención a los conjuntos zils-ai/base-exam-seed.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles; el modelo está orientado a decisión, no a planificación.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Clasificación de sentimiento y emoción en reseñas o tickets: el ajuste incluye datos de sentimiento, emoción, ironía y sarcasmo, por lo que puede emplearse como clasificador de una sola pasada sobre textos cortos en un pipeline de análisis de opinión.
- Moderación de tono y detección de sarcasmo en comunidades: los conjuntos de ironía y sarcasmo permiten usar el modelo para marcar mensajes potencialmente conflictivos antes de la revisión humana.
- Enrutado de intenciones en asistentes conversacionales: con datos de Banking77 y CLINC en el entrenamiento, es adecuado para clasificar la intención de un usuario y derivar la consulta al flujo correspondiente.
- Inferencia de lenguaje natural para verificación de hechos simples: los datos de MNLI, ANLI y RTE lo hacen utilizable como componente de entailment en pipelines de validación de afirmaciones.
- Respuesta a preguntas de opción múltiple en entornos educativos: la inclusión de CSQA, SIQA, PIQA y semillas de examen permite usarlo como evaluador o solucionador de preguntas de cultura general y sentido común.
- Razonamiento aritmético básico en asistentes financieros o educativos: GSM8K en el conjunto de entrenamiento lo habilita para problemas de varios pasos de aritmética elemental, siempre con verificación posterior.
- Clasificación temática de documentos: 20 Newsgroups permite usarlo para etiquetar corpus de noticias o documentación interna por categoría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que 400 de las 714 filas semilla de los conjuntos zils-ai/base-exam-seed-v1, v2 y v3 aparecen en los datos de entrenamiento, por lo que las puntuaciones sobre esas filas no son resultados held-out y no deben presentarse como benchmark válido.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9 GB solo para pesos (4,54 mil millones de parámetros × 2 bytes), más caché KV y overhead; en la práctica, entre 10 y 12 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 5 GB para pesos; en 4 bits, alrededor de 3 GB, aunque el repositorio no publica pesos cuantizados y habría que generarlos.
- GPU recomendadas para FP16: NVIDIA A100, H100, L40S o RTX 4090 (24 GB). Cabe en GPUs de consumo con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080) en FP16 con contexto moderado.
- GPU de consumo en 4 bits: viable en tarjetas con 6-8 GB de VRAM, como RTX 3050 o RTX 4060, siempre que se cuantice el modelo.
- Opciones de despliegue: vLLM y TGI para servir en FP16; llama.cpp u Ollama si se convierte a GGUF; transformers con trust_remote_code por el tag custom_code. No se confirman integraciones oficiales.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| zils-mini-rl1 | 4,54 mil millones | no disponible | Apache-2.0 | Decisión y clasificación por destilación | Hugging Face, 21 descargas |
| Qwen2.5-3B / Qwen3-4B | 3-4 mil millones | 32k-128k según variante | Apache-2.0 | LLM generalista | Amplia, muy extendida |
| Phi-3-mini / Phi-3.5-mini | 3,8 mil millones | 128k | MIT | LLM generalista con foco en razonamiento | Amplia, muy extendida |
| DeBERTa-v3-large | 435 millones | 512 tokens | MIT | Clasificación NLU (MNLI, RTE, SST-2) | Amplia |

La comparación directa es difícil porque zils-mini-rl1 no publica métricas ni contexto. Frente a un LLM generalista del mismo tamaño, su ventaja potencial está en la especialización en tareas de decisión; frente a un encoder como DeBERTa-v3-large, es mucho más grande y probablemente más caro de servir para clasificación pura, sin evidencia publicada de que compense esa diferencia.

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas, lo que desaconseja su adopción en producción sin evaluación propia.
- Contaminación de datos confirmada: 400 de 714 filas semilla de los conjuntos de examen aparecen en el entrenamiento; cualquier puntuación sobre esos conjuntos está inflada.
- Auto-destilación parcial: parte de los objetivos del conjunto suplementario provienen de las probabilidades del propio modelo de partida, lo que puede reforzar sesgos y errores preexistentes en lugar de corregirlos.
- Idiomas no declarados: no se especifica qué lenguas cubre; el uso en castellano no está garantizado.
- Contexto desconocido: la model card no indica la longitud de contexto nativa, lo que impide planificar conversaciones largas o documentos extensos.
- Licencias de las fuentes: aunque el modelo es Apache-2.0, los datos zils-relay-answers provienen de múltiples fuentes públicas con licencias propias; conviene revisar la card de ese dataset antes de un uso comercial.
- Código personalizado: el tag custom_code implica que la carga requiere trust_remote_code y revisión del código incluido en el repositorio antes de ejecutarlo.
- Riesgo de alucinación y sesgos: no evaluado ni documentado; al ser un modelo de decisión ajustado sobre datos mixtos, puede heredar sesgos de los conjuntos de origen (Glaive, BIG-bench, 20 Newsgroups, etc.).
- Madurez: 21 descargas, 0 likes y sin pipeline declarado; es un artefacto de investigación, no un modelo mantenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SusanHill/zils-mini-rl1
- Modelo base 1: https://huggingface.co/joamCriff123/zils-mini-m1124a
- Modelo base 2: https://huggingface.co/malkolm777/zils-mini-m24-teacher-mlp
- Dataset de destilación: https://huggingface.co/datasets/zils-ai/zils-relay-answers
- Conjuntos semilla de examen: https://huggingface.co/datasets/zils-ai/base-exam-seed-v1 (y v2, v3)
- Modelo profesor citado (vllm-sr/d3-ultra): no disponible como enlace verificado
- Paper, blog o demo: no disponibles
