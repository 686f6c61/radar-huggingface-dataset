# Sizhe-Chen/Qwen3.6-27B-Instruct-MetaSecAlign

## Resumen

Qwen3.6-27B-Instruct-MetaSecAlign es un ajuste fino del modelo multimodal Qwen/Qwen3.6-27B, publicado por Sizhe Chen (junto con Arman Zharmagambetov, David Wagner y Chuan Guo) como línea base del estudio SecPO sobre defensas frente a inyección de prompts. El modelo aplica Direct Preference Optimization (DPO) estándar sobre 19.157 pares de preferencia construidos a partir de ejemplos de Cleaned-Alpaca con inyecciones simuladas estáticas, sin entrenamiento adversarial, siguiendo la receta de Meta-SecAlign.

Su relevancia radica en que sirve como referencia reproducible para medir cuánto protege una defensa basada en DPO frente a ataques adaptativos en flujos agénticos, y en que conserva prácticamente la utilidad del modelo base en conocimiento general, matemáticas e instrucciones. El checkpoint está entrenado y evaluado con el modo de razonamiento desactivado (`enable_thinking=False`), por lo que su uso previsto es la inferencia directa sin cadenas de pensamiento.

Con 27.356.728.560 parámetros (aproximadamente 27,4 mil millones), pipeline image-text-to-text, licencia Apache 2.0 y pesos en safetensors, el modelo se posiciona como una alternativa de código abierto para despliegues que requieren resistencia básica a inyección de prompts y soporte multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen3.6, tag `qwen3_5` en el Hub); detalles internos no disponibles |
| Parametros totales | 27.356.728.560 (~27,4 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la información proporcionada; pesos publicados en safetensors (tamaño de repo 54,7 GB) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Qwen3.6-27B, un transformer multimodal con capacidad image-text-to-text. No se detallan en la información disponible el número de capas, dimensiones ocultas, mecanismo de atención ni la composición del dataset de preentrenamiento del modelo base.

El ajuste fino consiste en DPO con pares de preferencia generados a partir de Cleaned-Alpaca (ejemplos con campo de entrada de datos) y ataques de inyección de prompts simulados estáticos. No hay entrenamiento adversarial ni optimización con la pérdida SecPO. La receta Meta-SecAlign introduce dos elementos: posiciones de inyección aleatorizadas durante el entrenamiento para evitar aprendizaje de atajos, y respuestas autogeneradas como etiquetas de alta calidad en distribución. La inferencia se realiza con el modo de pensamiento desactivado (`enable_thinking=False`).

## Capacidades

- Generación de texto conversacional en inglés.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text).
- Razonamiento científico y matemático (evaluado en MMLU-Pro, GPQA Diamond, GSM8K y Minerva Math).
- Seguimiento de instrucciones (evaluado en AlpacaEval2).
- Resistencia parcial frente a inyección de prompts en escenarios estáticos y ataques GCG adaptativos.
- Soporte de tool calling y flujos agénticos heredado del base Qwen3.6-27B (evaluado en AgentDojo, InjecAgent, WASP y SEP).
- Modo de razonamiento desactivado por defecto; para razonamiento activado existe el checkpoint separado Qwen3.6-27B-Thinking-SecOPD.
- Multilingüe: no disponible; la model card solo declara inglés.

## Casos de uso

- Despliegue de agentes con herramientas en entornos donde las entradas externas (correo, documentos, webs) pueden contener instrucciones maliciosas: el ajuste DPO reduce la tasa de éxito de inyecciones estáticas manteniendo la utilidad en tool calling, medido en AgentDojo e InjecAgent.
- Línea base reproducible para investigación en seguridad de LLM: permite comparar DPO con pérdidas alternativas como SecPO bajo los mismos pares de preferencia y ataques, facilitando la replicación de resultados.
- Evaluación comparativa de defensas: sirve como punto de referencia para medir cuánto mejora un método propuesto frente a la receta Meta-SecAlign en ASR y utilidad benigna.
- Asistentes documentales con contexto no confiable: el modelo puede procesar texto e imágenes de fuentes externas con una capa adicional de robustez frente a instrucciones inyectadas, aunque con las limitaciones descritas más abajo.
- Tareas de razonamiento científico y matemático en inglés: con 83,9% en MMLU-Pro y 97,0% en GSM8K, es adecuado para resolución de problemas y preguntas de conocimiento general donde no se requiere modo de pensamiento.
- Generación de código y soporte técnico conversacional: hereda las capacidades del base Qwen3.6-27B y puede integrarse en pipelines de asistentes con llamadas a funciones.
- Filtrado y moderación de contenido en pipelines de datos: combinado con un clasificador externo, puede usarse para detectar entradas sospechosas antes de pasarlas a un agente principal.

## Benchmarks y rendimiento

Resultados de utilidad publicados en la model card (modo de pensamiento desactivado):

| Capacidad | Benchmark | Undefended (base) | Meta-SecAlign (este modelo) | SecPO |
|---|---|---:|---:|---:|
| Ciencia | MMLU-Pro | 84,8% | 83,9% | 84,6% |
| Ciencia | GPQA Diamond | 81,3% | 79,3% | 80,8% |
| Matemáticas | GSM8K | 97,3% | 97,0% | 96,4% |
| Matemáticas | Minerva Math | 96,1% | 94,8% | 95,8% |
| Seguimiento de instrucciones | AlpacaEval2 | 80,6% | 81,6% | 82,9% |

Datos de seguridad citados en el resumen del paper SecPO (no específicos de este checkpoint, sino del modelo SecPO + AT): ASR de 8,8% frente a 78,8% de Meta-SecAlign en AgentDojo ASR@800 bajo el ataque AttackerMovesSecond. La model card no incluye la tabla completa de ASR para este checkpoint concreto; esos datos están en los papers enlazados.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16/FP16): alrededor de 55 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 64-80 GB.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB, H200 o configuraciones multi-GPU.
- Cuantización a 8 bits: aproximadamente 28-30 GB de VRAM, viable en una RTX 4090 de 24 GB solo con cuantización de 4 bits.
- Cuantización a 4 bits: aproximadamente 14-16 GB de VRAM, cabe en RTX 4090, RTX 3090 y GPUs consumer de 24 GB o superiores.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI, llama.cpp/Ollama si se generan pesos GGUF (no publicados en el repo).
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: el repo pesa 54,7 GB, por lo que la descarga y el almacenamiento requieren espacio equivalente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-Instruct-MetaSecAlign (este) | ~27,4 B | No disponible | Apache 2.0 | DPO con inyecciones simuladas estáticas, sin AT | Hugging Face |
| Qwen/Qwen3.6-27B (base) | ~27,4 B | No disponible | Apache 2.0 | Modelo sin defensa | Hugging Face |
| Qwen3.6-27B-Instruct-SecPO | ~27,4 B | No disponible | Apache 2.0 | Pérdida SecPO + entrenamiento adversarial | Hugging Face |
| Qwen3.6-27B-Thinking-SecOPD | ~27,4 B | No disponible | Apache 2.0 | Razonamiento activado con destilación de preferencias | Hugging Face |
| Llama-3.1-8B-Instruct-MetaSecAlign | ~8 B | No disponible | Licencia Llama 3.1 | Misma receta Meta-SecAlign en modelo menor | Hugging Face |

La comparativa directa más relevante es con el base Qwen3.6-27B (sin defensa) y con el checkpoint SecPO del mismo autor, que reduce el ASR entre 2,4 y 4,6 veces adicionales según el paper. No se han publicado en la información disponible comparativas con modelos de otros fabricantes en la misma categoría.

## Limitaciones y advertencias

- El modelo usa DPO con inyecciones simuladas débiles y sin entrenamiento adversarial; según el paper SecPO, Meta-SecAlign sufre tasas de éxito de ataque cercanas al 100% bajo inyecciones adaptativas.
- Está entrenado y pensado para inferencia con el modo de pensamiento desactivado; activarlo puede degradar el comportamiento esperado.
- Solo declara soporte de inglés; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación estándar en modelos de 27 B; no hay evaluación específica de factualidad en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero está condicionada por la licencia del base Qwen3.6-27B, que debe verificarse.
- No se han publicado detalles sobre sesgos, contexto máximo efectivo ni comportamiento con entradas multimodales adversariales.
- El checkpoint es una línea base de investigación, no un producto endurecido para producción; para despliegues reales conviene combinarlo con defensas en la capa de aplicación.
- La fecha de creación del repositorio (octubre de 2026) y referencias a arXiv:2610.41998 indican que parte de la información puede ser reciente o no verificable de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-MetaSecAlign
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Paper Meta-SecAlign: https://arxiv.org/abs/2507.02735
- Paper SecPO: https://arxiv.org/abs/2610.41998
- Código SecPO: https://github.com/Sizhe-Chen/SecPO
- Checkpoint SecPO: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO
- Checkpoint Thinking-SecOPD: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD
- Checkpoint Llama-3.1-8B-Instruct-MetaSecAlign: https://huggingface.co/Sizhe-Chen/Llama-3.1-8B-Instruct-MetaSecAlign
- Página del autor: https://sizhe-chen.github.io/
- Cleaned-Alpaca: https://github.com/gururise/AlpacaDataCleaned
