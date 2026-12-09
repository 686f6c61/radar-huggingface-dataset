# Walkowicz/kairos-phronesis-2.0-mini

## Resumen

Kairos Phronesis 2.0 Mini es un modelo de decisión multimodal bilingüe (inglés y portugués de Brasil) desarrollado por Walkowicz, afinado a partir de LiquidAI/d1-2B. Su propósito no es la generación de texto libre, sino la toma de decisiones estructuradas en un solo paso (single-pass), con capacidad de abstención activa cuando la información es insuficiente. Se distribuye principalmente en formato GGUF para inferencia local mediante llama.cpp, y su arquitectura hereda el mecanismo de atención tipo set-attention de la familia D1 de Liquid AI, con una ventana de contexto de 128K tokens.

El modelo se entrena mediante una combinación de SFT sobre logits de ranura (slot_logits SFT), aprendizaje por refuerzo con GRPO y verificación (RLVR) sobre una política de decisión, y una calibración de temperatura por bucket sobre datos reservados. Esta combinación busca que el modelo emita decisiones calibradas (ECE de 0,0175 según la model card) y que se abstenga de responder en lugar de alucinar cuando no dispone de evidencia suficiente.

Con 1.728.801.600 parámetros reales en safetensors (la model card lo etiqueta como 1.92B), es un modelo pequeño orientado a despliegue en edge y entornos con recursos limitados. Su relevancia actual radica en la combinación de multimodalidad, contexto largo, abstención calibrada y un pipeline de evaluación propio (DecisionBench, Gauntlet 2.0) que el autor publica junto al modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con set-attention (System One), heredada de LiquidAI/d1-2B |
| Parámetros totales | 1.728.801.600 (safetensors); etiquetado como 1.92B en la model card |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantización | GGUF Q5_K_M (recomendada); otras no disponibles |
| Idiomas soportados | Inglés (en) y portugués de Brasil (pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el repo base |
| Pipeline | image-text-to-text (multimodal) |
| Modelo base | LiquidAI/d1-2B |
| Tamaño del repo | 5.1 GB |
| Descargas | 1701 |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/d1-2B, un transformer con mecanismo de set-attention (denominado System One en la model card) y 128K de contexto. Sobre esa base, el autor aplica un ajuste fino supervisado sobre logits de ranura (slot_logits SFT), lo que sugiere que la salida se estructura como una selección entre opciones predefinidas en lugar de texto libre. Posteriormente aplica GRPO con verificación por reglas (RLVR) sobre una política de decisión, y finalmente una calibración de temperatura por bucket sobre un conjunto reservado (held-out).

El entrenamiento se realizó con una composición bilingüe equilibrada al 50% inglés / 50% portugués de Brasil, con un esquema de zero-leakage según la model card. La innovación destacable es la combinación de abstención activa (el modelo puede declinar responder) con calibración explícita de probabilidades, lo que lo diferencia de los ajustes finos convencionales orientados solo a precisión. No se detalla el número exacto de tokens de entrenamiento ni la composición completa del dataset en la información disponible.

## Capacidades

- Toma de decisiones estructurada en un solo paso (single-pass), orientada a seleccionar entre opciones.
- Abstención activa: puede declinar emitir una decisión cuando la evidencia es insuficiente, con calibración de confianza (ECE 0,0175 según la model card).
- Multimodalidad de entrada: pipeline image-text-to-text, admite imágenes junto a texto.
- Bilingüe nativo inglés y portugués de Brasil, con entrenamiento equilibrado al 50%.
- Contexto largo de 128K tokens para decisiones sobre documentos extensos.
- Calibración de probabilidades por bucket, útil para umbrales de confianza en producción.
- No se documenta soporte explícito de tool calling ni de razonamiento multi-paso en la información disponible.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Triaje de tickets de soporte: el modelo clasifica y decide la categoría o la acción a tomar sobre un ticket, con abstención cuando la información es ambigua, gracias a su calibración y a la ventana de 128K para hilos largos.
- Moderación de contenido con abstención: decide si un contenido infringe políticas y se abstiene en casos límite, reduciendo falsos positivos (la model card reporta FP=0 en la prueba de abstención del Gauntlet 2.0).
- Enrutamiento de consultas en un asistente: selecciona la herramienta o el departamento adecuado a partir de texto e imagen adjunta, en un solo paso y con baja latencia (p50 de 75,9 ms según la model card).
- Análisis de documentos con imagen: recibe una captura o escaneo junto a una pregunta y decide la respuesta entre opciones, útil en verificación de formularios o recibos.
- Despliegue en edge o local: al ser un GGUF Q5_K_M de ~2B, puede ejecutarse en portátiles y dispositivos con recursos limitados mediante llama.cpp, sin depender de la nube.
- Atención al cliente en portugués de Brasil: al ser bilingüe nativo con entrenamiento equilibrado, puede gestionar decisiones de escalado o clasificación en ese idioma sin degradación frente al inglés.
- Evaluación de riesgo en pipelines automatizados: emite una decisión calibrada con umbral de confianza, integrándose en flujos donde la abstención debe derivar a revisión humana.

## Benchmarks y rendimiento

Datos reportados en la model card del autor:

| Benchmark | Resultado | Referencia base |
|---|---|---|
| 14-Task DI Public Probe | 71,41 | Base 71,73 |
| 5-Task (subset) | 61,68 | No disponible |
| Unseen (tareas no vistas) | 59,31 | No disponible |
| Hanno DecisionBench (23.900 filas) | 76,92% | No disponible |
| 43-Task Macro | 70,16% | Frozen 68,91% |
| Gauntlet 2.0 (80 casos) | 97,50% | Base 75,00% |
| Gauntlet Twins | 7/7 | No disponible |
| Gauntlet Abstain | 14/14 (FP=0) | No disponible |
| Held-Out | 91,67% | No disponible |
| Calibración ECE | 0,0175 | No disponible |
| Latencia p50 | 75,9 ms | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los resultados anteriores provienen de evaluaciones propias del autor y deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada: en torno a 1,5-2 GB para el GGUF Q5_K_M de un modelo de ~2B parámetros; el repo completo ocupa 5,1 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050 en adelante); en A100/H100 sobra capacidad y se puede ejecutar en CPU sin problema.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer modernas, e incluso en CPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, cuantización realizada con llama.cpp-dory), y por extensión Ollama o servidores compatibles con llama.cpp. No se documenta soporte de vLLM o TGI en la información disponible.
- Latencia: p50 de 75,9 ms reportado en la model card (condiciones de medición no detalladas). No se dispone de cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Kairos Phronesis 2.0 Mini | 1,73B (etiquetado 1.92B) | 128K | Apache 2.0 | Decisión multimodal bilingüe con abstención |
| LiquidAI/d1-2B (base) | ~1,92B | 128K | No disponible en la información | Modelo base multimodal |
| Qwen2-VL-2B | ~2B | 32K (aprox.) | Apache 2.0 | Multimodal generalista |
| SmolVLM-2B | ~2B | No disponible | Apache 2.0 | Multimodal generalista para edge |

La comparativa con modelos generalistas es aproximada: Kairos Phronesis está especializado en decisión estructurada y abstención, no en generación libre, por lo que las métricas de benchmarks estándar no son directamente comparables. No se dispone de datos de rendimiento de los alternativos en las mismas pruebas del autor.

## Limitaciones y advertencias

- Especializado en decisión entre opciones: no está pensado como modelo generativo general; su uso fuera de ese dominio puede degradar la calidad.
- Idiomas limitados a inglés y portugués de Brasil; no se documenta soporte de castellano.
- Los benchmarks son propios del autor (DecisionBench, Gauntlet 2.0) y no han sido verificados de forma independiente.
- Riesgo de alucinación reducido por la abstención calibrada, pero no eliminado; la calibración se midió sobre datos reservados del propio autor.
- El pipeline image-text-to-text implica que la calidad multimodal depende del modelo base; no se detallan resoluciones ni tipos de imagen soportados.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base LiquidAI/d1-2B, cuya licencia no se detalla en la información disponible.
- El modelo tiene pocas descargas (1701) y cero likes, lo que sugiere una validación comunitaria escasa.
- No se documenta soporte de tool calling ni de agentes multi-paso, por lo que no debe asumirse en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-mini
- GGUF Q5_K_M: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-mini/blob/main/kairos-phronesis-2.0-mini.Q5_K_M.gguf
- BENCHMARK.md (referenciado en la model card): https://huggingface.co/Walkowicz/kairos-phronesis-2.0-mini/blob/main/BENCHMARK.md
- DATASET_CARD.md (referenciado en la model card): https://huggingface.co/Walkowicz/kairos-phronesis-2.0-mini/blob/main/DATASET_CARD.md
- Modelo base LiquidAI/d1-2B: https://huggingface.co/LiquidAI/d1-2B
