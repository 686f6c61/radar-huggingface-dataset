# Walkowicz/kairos-phronesis-2.0-nano

## Resumen

Kairos Phronesis 2.0 Nano es un modelo de decisión bilingüe (inglés y portugués de Brasil) de 1.078 millones de parámetros, desarrollado por Walkowicz como un fine-tune de IFM/K2-Horizon-0.9B. Su propósito no es la generación de texto abierta, sino la toma de decisiones calibrada en un único paso ("system-one"): dado un conjunto de opciones, el modelo selecciona una respuesta y, cuando corresponde, se abstiene de responder. Se distribuye en formato GGUF para su uso con llama.cpp y Ollama.

El modelo se entrena mediante SFT con alineación contrastiva de logits de opción (solo en la parte de completación) seguido de GRPO con RLVR verificado por ejecución y reglas. La model card reporta mejoras sustanciales sobre el modelo base: 48,19 en el Decision Index Public Probe de 14 tareas (frente a 24,57), 58,84 % en Hanno DecisionBench (frente a 43,26 %) y 60,00 % en Gauntlet 2.0 de 80 casos bilingües. Es relevante porque propone un enfoque de modelo pequeño, calibrado y con abstención activa para tareas de decisión estructurada, un nicho distinto al de los LLM generativos convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de IFM/K2-Horizon-0.9B); detalles internos no disponibles |
| Parametros totales | 1.078.285.824 (~1,08 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles en la informacion proporcionada) |
| Idiomas soportados | Ingles (EN) y portugues de Brasil (PT-BR), reparto 50/50 en entrenamiento |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 5,1 GB; probablemente incluye varias cuantizaciones) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint IFM/K2-Horizon-0.9B y se especializa mediante un pipeline de tres etapas descritas en la model card: alineación contrastiva de logits de opción en una sola pasada, SFT con pérdida calculada solo sobre la completación (completion-only SFT) y GRPO con RLVR verificado por ejecución y por reglas. El entrenamiento es "zero-distillation" y mantiene un reparto equilibrado del 50,0 % en inglés y 50,0 % en portugués de Brasil.

La innovación principal es el enfoque de "decision model" o "system-one": en lugar de generar texto libre, el modelo evalúa opciones y produce una decisión calibrada, con capacidad de abstención activa cuando la confianza es baja. La model card reporta métricas de calibración (ECE de 0,0467 en el conjunto de calibración y 0,1117 en Hanno DecisionBench) y una latencia de 57,7 ms a temperatura T=0,9. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni detalles internos de la arquitectura del modelo base.

## Capacidades

- Toma de decisiones sobre opciones múltiples en una sola pasada, con salida estructurada (88 % de JSON válido en Gauntlet 2.0).
- Abstención activa: el modelo puede declinar responder (6/14 casos de abstención en Gauntlet 2.0).
- Calibración de confianza, con métricas ECE y NLL reportadas.
- Razonamiento de un solo paso ("system-one"), orientado a decisión rápida más que a cadenas de pensamiento largas.
- Bilingüe inglés y portugués de Brasil.
- Consistencia ante pares de casos ("twins"): 5/7 en Gauntlet 2.0.
- Integración con llama.cpp y Ollama mediante GGUF.
- No se menciona soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Enrutamiento y clasificación de decisiones en pipelines: el modelo puede elegir entre opciones predefinidas (categorías, acciones, etiquetas) en una sola pasada con latencia de decenas de milisegundos, adecuado para servicios de alta concurrencia.
- Sistemas de abstención en producción: gracias a su capacidad de abstención activa y calibración, puede integrarse como filtro que derive casos inciertos a revisión humana en lugar de forzar una respuesta.
- Atención al cliente en portugués de Brasil: clasificación de intenciones y selección de respuestas o acciones entre opciones cerradas, con soporte bilingüe EN/PT-BR.
- Validación de decisiones en flujos de negocio: evaluación de opciones con salida JSON (88 % válido) para integrarse en sistemas que consumen respuestas estructuradas.
- Evaluación comparativa de modelos de decisión: útil como referencia pequeña y calibrada en investigación sobre RLVR, GRPO y alineación contrastiva de logits.
- Despliegue en entornos con recursos limitados: con ~1,08 B de parámetros en GGUF, puede ejecutarse en CPU o GPU de consumo para tareas de decisión embebidas.
- Moderación o triaje de contenido: selección entre categorías de acción (aprobar, rechazar, escalar) con umbral de confianza calibrado.

## Benchmarks y rendimiento

| Benchmark | Resultado | Modelo base | Diferencia |
|---|---|---|---|
| Decision Index Public Probe (14 tareas) | 48,19 | 24,57 | +23,62 |
| Decision Index, 5 tareas | 39,53 | No disponible | No disponible |
| Decision Index, casos no vistos | 34,20 | No disponible | No disponible |
| Hanno DecisionBench | 58,84 % | 43,26 % | +15,58 pp |
| Gauntlet 2.0 (80 casos) | 60,00 % | No disponible | No disponible |
| Gauntlet 2.0, JSON válido | 88 % | No disponible | No disponible |
| Gauntlet 2.0, twins | 5/7 | No disponible | No disponible |
| Gauntlet 2.0, abstención | 6/14 | No disponible | No disponible |
| Hanno DecisionBench, ECE | 0,1117 | No disponible | No disponible |
| Hanno DecisionBench, NLL | 1,4431 | No disponible | No disponible |
| Calibración ECE (conjunto de calibración) | 0,0467 | No disponible | No disponible |
| Latencia (T=0,9) | 57,7 ms | No disponible | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: para un modelo de ~1,08 B de parámetros en GGUF, las cuantizaciones de 4 bits ocupan aproximadamente 0,6-0,8 GB y las de 8 bits alrededor de 1,1-1,3 GB; el repo completo ocupa 5,1 GB por incluir varias variantes.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM es suficiente; también es viable en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3050, RTX 4060, RTX 4090 o integradas con memoria compartida, y en equipos sin GPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp y Ollama (mencionados en los tags); también compatible con endpoints estándar de Hugging Face (tag endpoints_compatible).
- Latencia y throughput: la model card reporta 57,7 ms de latencia a T=0,9; no se especifica el hardware de medición ni el throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos Phronesis 2.0 Nano | ~1,08 B | No disponible | Decision model calibrado, EN/PT-BR | Apache 2.0 | GGUF en Hugging Face |
| IFM/K2-Horizon-0.9B (base) | ~0,9 B | No disponible | LLM generativo base | No disponible | Hugging Face |
| Alternativas de decision model de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en decisión sobre opciones; no es un LLM generativo general y su rendimiento en tareas de texto abierto, código o matemáticas no está documentado.
- Solo soporta inglés y portugués de Brasil; no hay soporte declarado de castellano ni de otros idiomas.
- La longitud de contexto no está disponible, lo que impide planificar su uso en conversaciones o documentos largos.
- Riesgo de alucinación no evaluado en la información disponible; la abstención activa mitiga parcialmente la confianza excesiva, pero no la elimina.
- Las métricas de benchmarks proceden de la propia model card y de conjuntos propios (Decision Index, Hanno DecisionBench, Gauntlet 2.0), sin comparación con benchmarks estándar ni verificación independiente.
- La latencia reportada (57,7 ms) no indica el hardware utilizado, por lo que no es directamente extrapolable.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base IFM/K2-Horizon-0.9B, cuya licencia no está disponible en la información proporcionada.
- El repo tiene 0 likes y 2.470 descargas en el momento de la consulta; el ecosistema de validación externa es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-nano
- Benchmarks detallados: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-nano/blob/main/BENCHMARK.md
- Modelo base: https://huggingface.co/IFM/K2-Horizon-0.9B
