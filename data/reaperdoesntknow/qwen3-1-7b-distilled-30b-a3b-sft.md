# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT

## Resumen

Qwen3-1.7B-Distilled-30B-A3B-SFT es un modelo de lenguaje denso de 1.700 millones de parámetros publicado por el usuario reaperdoesntknow bajo el paraguas de Convergent Intelligence LLC. Se construye en dos fases sobre Qwen3-1.7B: primero una destilación de conocimiento desde el profesor MoE Qwen3-30B-A3B-Instruct-2507 sobre 6.122 muestras de chain-of-thought de dominios STEM, y después un ajuste supervisado sobre datos de instrucción jurídica (Lawyer-Instruct). El objetivo declarado es enseñar primero *cómo razonar* y luego *sobre qué razonar*.

La propuesta técnica más interesante es la función de pérdida de la fase de destilación: una cross-entropy ponderada por región de prueba (55%) combinada con divergencia KL a temperatura 2.0 frente al profesor (45%). Esto penaliza más los errores en la derivación intermedia que los errores en la respuesta final, lo que busca evitar el fallo típico de la destilación estándar: generar pasos plausibles pero incorrectos con el formato correcto.

El resultado es un modelo pequeño, de licencia Apache 2.0, orientado a *edge* y a despliegue sin sobrecarga de enrutamiento MoE, con un enfoque declarado en razonamiento estructurado STEM y análisis jurídico. Es relevante como caso de estudio de pipelines de destilación en dos etapas sobre modelos Qwen3 pequeños, más que como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parámetros totales | 2.031.739.904 (~1,7B) |
| Parámetros activos | No aplica (modelo denso; el profesor MoE tenía ~3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer denso decoder-only, y se entrena en dos etapas secuenciales. La primera etapa realiza destilación de conocimiento desde Qwen3-30B-A3B-Instruct-2507 (MoE, 30B totales, ~3B activos) sobre 6.122 muestras de chain-of-thought STEM agregadas de 12 subconjuntos de 0xZee (física 2.254, álgebra lineal 667, ecuaciones diferenciales 636, electromagnetismo 580, matemáticas 576, ingeniería 574, mecánica clásica 343, mecánica teórica 307, cálculo avanzado 268, física moderna 177, fisiología 114, biología molecular 71) más LogicInference_OA. Split 95/5 con semilla 42 (5.815 train / 307 eval), una época, batch efectivo 8, AdamW con weight decay 0,01, learning rate 1,5e-5 a 1e-6 con cosine y 30 pasos de warmup, gradient clipping 1,0 y precisión bf16.

La innovación principal es la pérdida combinada `L = 0,55 · CE_weighted + 0,45 · KD_KL`. La CE pondera los tokens de la región de derivación (entre `Proof:` y `Final Answer:`) con un peso que decae linealmente de 2,5x a 1,5x, para forzar el aprendizaje del razonamiento y evitar la memorización de plantillas. La KL se calcula con temperatura T=2,0 escalada por T², de modo que el alumno vea el paisaje completo de probabilidades del profesor y no solo su top-1. La segunda etapa aplica SFT con TRL SFTTrainer sobre Alignment-Lab-AI/Lawyer-Instruct (una época, batch efectivo 8 = 2 × 4 de acumulación), con el argumento de que el razonamiento jurídico comparte estructura con el matemático (premisas, encadenamiento lógico, excepciones, argumentación). La información disponible se corta en los hiperparámetros de esta segunda etapa.

## Capacidades

- Generación de texto y razonamiento paso a paso en dominios STEM (física, matemáticas, álgebra lineal, ecuaciones diferenciales, electromagnetismo, ingeniería).
- Producción de derivaciones estructuradas con formato explícito de problema, prueba y respuesta final.
- Razonamiento jurídico básico y respuesta a instrucciones sobre conceptos legales, análisis de casos e interpretación estatutaria, heredado del SFT con Lawyer-Instruct.
- Inferencia lógica formal, gracias al subconjunto LogicInference_OA incluido en la destilación.
- Seguimiento de instrucciones en formato `### Instruction: / ### Response:`.
- Capacidad multilingüe: limitada al inglés según los metadatos del autor.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Tutoría de problemas STEM: el modelo genera derivaciones paso a paso con el formato problema/prueba/respuesta, útil en plataformas educativas que necesitan mostrar el desarrollo intermedio y no solo la solución.
- Generación de explicaciones de física y matemáticas en documentación técnica: puede producir cadenas de razonamiento para artículos o material didáctico donde el coste de una respuesta errónea se mitiga con revisión humana.
- Preprocesado de análisis jurídico: borradores de resúmenes de casos, interpretación de cláusulas y estructuración de argumentos legales a partir de Lawyer-Instruct, adecuado como asistente de primera pasada para revisión por profesionales.
- Clasificación y respuesta a preguntas de ingeniería: al haber sido destilado con 574 muestras de ingeniería, puede responder consultas técnicas acotadas en ese dominio con contexto de razonamiento explícito.
- Prototipado en *edge*: con 1,7B de parámetros y sin enrutamiento MoE, cabe en GPUs de consumo y permite experimentar con pipelines de razonamiento estructurado en local sin infraestructura de servidor.
- Investigación en destilación: sirve como referencia reproducible para estudiar el efecto de la ponderación por región de prueba y de la KL a T=2,0 frente a la destilación estándar, comparándolo con su modelo base Qwen3-1.7B-Distilled-30B-A3B.
- Evaluación de transferencia entre dominios: útil para medir empíricamente si el razonamiento STEM aprendido en la fase 1 mejora el ajuste jurídico de la fase 2, que es la hipótesis central del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,4 GB en bf16/fp16 (2,03B parámetros × 2 bytes) más overhead de KV cache; ~1,8-2,2 GB en cuantización de 8 bits; ~1,0-1,3 GB en 4 bits (estimación a partir del recuento de parámetros, no publicada por el autor).
- GPU recomendadas: cualquier GPU con ≥6 GB de VRAM en bf16; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, L4, A10G, A100 y H100 son válidas para servir el modelo.
- Cabe en GPU de consumo: sí, en RTX 3060/4060/4070/4080/4090 y equivalentes con cuantización de 8 o 4 bits.
- Opciones de despliegue: llama.cpp y Ollama requieren conversión a GGUF (no publicada por el autor); vLLM, TGI y Transformers estándar funcionan con los pesos safetensors del repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B-SFT (este) | 1,7B denso | No disponible | Apache 2.0 | Destilación STEM + SFT jurídico | Hugging Face (735 descargas) |
| Qwen3-1.7B-Distilled-30B-A3B | 1,7B denso | No disponible | Apache 2.0 | Destilación STEM (fase 1, sin SFT) | Hugging Face |
| Qwen3-1.7B (base) | 1,7B denso | No disponible en la información | Apache 2.0 | Modelo base generalista de Qwen | Hugging Face |
| Qwen3-30B-A3B-Instruct-2507 (profesor) | 30B totales / ~3B activos MoE | No disponible en la información | Apache 2.0 | Modelo instructor MoE | Hugging Face |

## Limitaciones y advertencias

- El modelo solo declara inglés; no se documenta cobertura multilingüe y el castellano no está garantizado.
- Riesgo de alucinación en razonamiento STEM y jurídico: la destilación desde un profesor no elimina errores de derivación, y el autor no publica benchmarks que cuantifiquen la tasa de fallo.
- El SFT jurídico puede producir respuestas con apariencia de asesoramiento legal sin validez profesional; no debe usarse como sustituto de revisión por un abogado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3-1.7B y del dataset Lawyer-Instruct, cuyas condiciones conviene verificar por separado.
- No hay información publicada sobre longitud de contexto efectiva, soporte de tool calling ni cuantizaciones oficiales; cualquier uso en producción requiere validación propia.
- El número de descargas (735) y la ausencia de likes sugieren un modelo de nicho con poca validación externa; los resultados deben tratarse como preliminares.
- La model card se interrumpe en los hiperparámetros de la fase 2, por lo que no se documenta el proceso completo de SFT ni métricas de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Modelo base (fase 1): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Modelo intermedio de la fase 1: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-STEM-Proof-Distilled
- Profesor MoE: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset de SFT jurídico: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Documentación de TRL SFTTrainer: https://huggingface.co/docs/trl/en/sft_trainer
- Autor de los datasets STEM: https://huggingface.co/0xZee
