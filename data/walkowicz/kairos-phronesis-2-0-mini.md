# Walkowicz/kairos-phronesis-2.0-mini

## Resumen

Kairos Phronesis 2.0 Mini es un modelo de decisión multimodal bilingüe (inglés y portugués de Brasil) afinado a partir de LiquidAI/d1-2B, un modelo de 1.920 millones de parámetros con arquitectura de atención tipo set y ventana de contexto de 128K. Lo desarrolla el usuario independiente Walkowicz y está publicado bajo licencia Apache 2.0. Su propósito no es la generación de texto libre, sino la toma de decisiones estructuradas en un solo paso (single-pass), con capacidad explícita de abstención activa cuando la evidencia es insuficiente.

El modelo se distribuye principalmente en formato GGUF (cuantización Q5_K_M de 1.200,4 MB) para inferencia local y en el borde, y emplea un enfoque de entrenamiento poco habitual: SFT sobre logits de ranura (slot_logits), refuerzo con GRPO y RLVR sobre una política de decisión, y calibración de temperatura por cubos sobre un conjunto reservado. Esto lo orienta a tareas de clasificación, enrutamiento y decisión bajo incertidumbre más que a conversación abierta.

Es relevante ahora porque propone un patrón de "modelo de decisión" pequeño, calibrado y con abstención medible, que puede ejecutarse en hardware modesto y sustituir a clasificadores ad hoc o a llamadas a modelos grandes en pipelines de enrutamiento y triaje. El autor reporta métricas internas propias (Decision Index, Hanno DecisionBench, Gauntlet 2.0) que no son benchmarks estándar de la comunidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención tipo set (set-attention), "System One", derivada de LiquidAI/d1-2B |
| Parámetros totales | 1.728.801.600 (dato real de safetensors); el autor indica 1,92B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens (según model card) |
| Tipos de cuantización | GGUF Q5_K_M (1.200,4 MB); otras cuantizaciones no disponibles |
| Idiomas soportados | en, pt (portugués de Brasil) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); safetensors en el repositorio base |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/d1-2B, una arquitectura de atención tipo set con ventana de 128K, y se presenta como un modelo "System One" de decisión en un solo paso. El pipeline de entrenamiento combina tres fases: SFT nativo sobre slot_logits (es decir, la cabeza de decisión opera sobre ranuras o slots predefinidos en lugar de generar texto libre), refuerzo con GRPO y RLVR sobre una política de decisión, y una calibración de temperatura por cubos (per-bucket) sobre un conjunto reservado. El autor declara un reparto de datos 50,0% EN / 50,0% PT-BR con "zero-leakage", es decir, sin filtración entre conjuntos de entrenamiento y evaluación.

La innovación principal no está en la arquitectura base sino en el paradigma: el modelo emite decisiones calibradas con probabilidad asociada y puede abstenerse activamente cuando la confianza es baja, en lugar de forzar una respuesta. La calibración reportada (ECE 0,0175) y la latencia mediana (p50 de 75,9 ms) apuntan a un uso en línea dentro de pipelines. No se detallan en la información disponible el número exacto de tokens de entrenamiento ni la composición completa del dataset, más allá de la referencia al DATASET_CARD del autor.

## Capacidades

- Decisión estructurada en un solo paso sobre ranuras predefinidas (slot_logits), orientada a clasificación y enrutamiento.
- Abstención activa: el modelo puede declarar que no decide cuando la evidencia es insuficiente (el autor reporta 14/14 abstenciones correctas con cero falsos positivos en Gauntlet 2.0).
- Calibración de probabilidades por cubo, con ECE reportado de 0,0175.
- Entrada multimodal imagen-texto (pipeline image-text-to-text).
- Bilingüe nativo inglés y portugués de Brasil, con reparto declarado 50/50 en entrenamiento.
- Razonamiento de política de decisión entrenado con GRPO y RLVR.
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta modo de razonamiento extendido (thinking) ni capacidades de audio.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica la consulta entrante en una categoría de cola y se abstiene cuando el texto es ambiguo, derivando a revisión humana; su latencia p50 de 75,9 ms lo hace apto para un paso síncrono en el pipeline.
- Triaje de imágenes en flujos de moderación: al aceptar entrada imagen-texto, puede decidir si una imagen requiere revisión prioritaria o puede procesarse automáticamente, con probabilidad calibrada para fijar umbrales.
- Filtro previo a un LLM grande: actúa como clasificador de decisión barato (1.200 MB en Q5_K_M) que decide si una consulta merece invocar un modelo mayor, reduciendo coste por token en producción.
- Decisión binaria en sistemas de recomendación o scoring: con ranuras de decisión predefinidas, emite una etiqueta y una probabilidad calibrada que puede alimentar directamente reglas de negocio.
- Atención al cliente en portugués de Brasil: su bilingüismo nativo EN/PT-BR permite desplegar el mismo modelo en mercados lusófonos sin un clasificador separado.
- Despliegue en el borde o en dispositivos con recursos limitados: el GGUF Q5_K_M de 1,2 GB cabe en GPUs de consumo y en CPU vía llama.cpp, útil para decidir localmente sin enviar datos a la nube.
- Automatización de decisiones repetitivas con auditoría de incertidumbre: la calibración por cubos permite registrar la confianza de cada decisión y establecer políticas de escalado a humano.

## Benchmarks y rendimiento

Los datos siguientes son métricas internas del autor (Decision Index, Hanno DecisionBench, Gauntlet 2.0), no benchmarks estándar de la comunidad como MMLU o HumanEval, que no se han publicado en la información disponible.

| Evaluación | Resultado | Referencia / base |
|---|---|---|
| Decision Index, sonda pública de 14 tareas | 71,41 | Base 71,73 |
| Decision Index, subconjunto de 5 tareas | 61,68 | no disponible |
| Decision Index, tareas no vistas | 59,31 | no disponible |
| Hanno DecisionBench (23.900 filas) | 76,92% | no disponible |
| Hanno DecisionBench, macro de 43 tareas | 70,16% | Congelado 68,91% |
| Gauntlet 2.0 (80 casos) | 97,50% | Base 75,00% |
| Gauntlet 2.0, pares gemelos | 7/7 | no disponible |
| Gauntlet 2.0, abstención | 14/14 (FP=0) | no disponible |
| Conjunto reservado (holdout) | 91,67% | no disponible |
| ECE de calibración | 0,0175 | no disponible |
| Latencia p50 | 75,9 ms | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en Q5_K_M (pesos de 1,2 GB más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060); en A100/H100 se puede desplegar con lotes grandes para throughput.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más; también en CPU vía llama.cpp.
- Opciones de despliegue: llama.cpp y Ollama para el GGUF; el repositorio se marca como compatible con endpoints. vLLM y TGI no están confirmados para este formato en la información disponible.
- Latencia y throughput: el autor reporta p50 de 75,9 ms por decisión; el throughput agregado no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos Phronesis 2.0 Mini | 1,73B (1,92B declarados) | 128K | Decisión multimodal calibrada con abstención | Apache 2.0 | GGUF en Hugging Face |
| LiquidAI/d1-2B (base) | 1,92B | 128K | Modelo base multimodal | no disponible en la información | Hugging Face |
| Clasificadores BERT pequeños (p. ej. DistilBERT) | ~0,07-0,11B | 512 | Clasificación de texto | Apache 2.0 / MIT | Amplia |
| LLM pequeños generalistas (~2B) | ~2B | 4K-128K | Generación de texto | Variables | Amplia |

La comparación directa con clasificadores BERT no es del todo equivalente: Kairos añade multimodalidad, contexto largo y calibración explícita, pero su evaluación se basa en métricas propietarias del autor, lo que dificulta una comparación objetiva con alternativas de la comunidad. No se dispone de datos de benchmarks estándar para contrastar.

## Limitaciones y advertencias

- Las métricas reportadas (Decision Index, Hanno DecisionBench, Gauntlet 2.0) son definidas por el autor y no han sido verificadas de forma independiente; no son comparables con benchmarks estándar.
- El modelo está diseñado para decisión sobre ranuras, no para generación de texto libre; usarlo como chatbot generalista probablemente dé resultados pobres.
- Solo soporta inglés y portugués de Brasil; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación en la capa de decisión: aunque la abstención está entrenada, los umbrales de confianza deben validarse en el dominio concreto antes de producción.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base LiquidAI/d1-2B debe verificarse por separado en cuanto a sus propios términos.
- El repositorio tiene 0 likes y 1.130 descargas en el momento de la ficha; es un proyecto individual sin validación externa ni mantenimiento garantizado.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en flujos agénticos.
- La calibración por cubos depende del conjunto de calibración del autor; puede degradarse en distribuciones de datos distintas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-mini
- Modelo base LiquidAI/d1-2B: https://huggingface.co/LiquidAI/d1-2B
- BENCHMARK.md (referenciado en la model card): https://huggingface.co/Walkowicz/kairos-phronesis-2.0-mini/blob/main/BENCHMARK.md
- DATASET_CARD.md (referenciado en la model card): https://huggingface.co/Walkowicz/kairos-phronesis-2.0-mini/blob/main/DATASET_CARD.md
- GGUF Q5_K_M: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-mini/blob/main/kairos-phronesis-2.0-mini.Q5_K_M.gguf
- llama.cpp: https://github.com/ggerganov/llama.cpp
