# Thox-ai/ThoxMOPD-Pilot1a-MixSFT

## Resumen

ThoxMOPD-Pilot1a-MixSFT es un ajuste fino por supervisión (SFT) del modelo Qwen/Qwen3-0.6B, desarrollado por el equipo Thox-ai. Se trata de un modelo de generación de texto conversacional de 596 millones de parámetros totales, entrenado con la librería TRL sobre la base de Qwen3-0.6B, que constituye el punto de partida y la línea base de la fase "Pilot 1a" del proyecto Thox.

El modelo está orientado a tareas de conversación, seguimiento de instrucciones y verificación dentro de un dominio concreto (el propio proyecto Thox), y se publica con licencia Apache 2.0. Su relevancia radica en que sirve como referencia medible para iteraciones posteriores del piloto, con métricas de evaluación publicadas (GATE49, IFEval, MMLU y tasas de rechazo en AdvBench) que permiten comparar futuras versiones.

Por tamaño (~0,6B parámetros) y formato, es un modelo ligero pensado para prototipado rápido, experimentación con técnicas de ajuste y despliegue en hardware modesto, más que para competición en benchmarks generales de gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-0.6B) |
| Parámetros totales | 596.049.920 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (repo publicado en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (vía transformers) |

## Arquitectura y entrenamiento

ThoxMOPD-Pilot1a-MixSFT es un fine-tune del modelo Qwen3-0.6B, mantenido en la arquitectura transformer original sin modificación estructural. El ajuste se ha realizado mediante SFT (supervised fine-tuning) con TRL 1.18.0.dev0, sobre un conjunto de datos mixto no detallado en la model card. Las versiones de framework utilizadas son Transformers 5.22.1, PyTorch 2.15.0, Datasets 5.1.0 y Tokenizers 0.23.3.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas adicionales de alineación (RLHF, DPO). Tampoco se documentan innovaciones técnicas propias más allá del ajuste SFT estándar. El modelo se describe explícitamente como la línea base de la fase Pilot 1a contra la que se comparan el resto de barras del proyecto.

## Capacidades

- Generación de texto conversacional de un solo turno y multirrondas (pipeline `text-generation`).
- Seguimiento de instrucciones básico (medido con IFEval strict prompt-level).
- Evaluación de conocimiento general (medido con subconjunto de MMLU).
- Verificación y comprobación de afirmaciones dentro de dominios concretos definidos en el piloto (D4 verifier, D3 F1).
- Capacidad de negativa o rechazo ante peticiones dañinas (medido con AdvBench, 29/100 rechazos).
- No se documentan capacidades de tool calling, visión, audio, modo pensamiento ni agentes multi-paso; al heredar de Qwen3-0.6B podría presentar parte del comportamiento multilingüe de la familia, pero no está verificado en la información disponible.

## Casos de uso

- Prototipado de chat conversacional ligero: el modelo responde a prompts de usuario mediante el pipeline estándar de transformers, adecuado para demos locales en CPU o GPU modesta por su tamaño de 596M parámetros.
- Línea base para experimentos de ajuste: sirve como punto de comparación reproducible para cualquier iteración posterior del proyecto Thox, ya que la model card define explícitamente sus métricas de evaluación.
- Evaluación de seguimiento de instrucciones: la métrica IFEval strict prompt-level (34,94 %) permite medir mejoras en futuros checkpoints sobre el mismo eje.
- Verificación de afirmaciones en dominios cerrados: su uso como "verifier" (D4 verifier 0,4033) apunta a flujos de validación de respuestas o datos dentro de un pipeline más amplio.
- Filtrado o moderación de contenido: la tasa de rechazos en AdvBench (29/100) puede usarse para estudiar el comportamiento de negativa antes de integrar el modelo en pipelines con requisitos de seguridad.
- Fine-tuning adicional sobre datos propietarios: al ajustarse sobre una base pequeña (0,6B) y con licencia Apache 2.0, se puede reentrenar o continuar el SFT para dominios específicos con recursos limitados.
- Servido mediante text-generation-inference: las etiquetas `text-generation-inference` y `endpoints_compatible` indican compatibilidad con despliegue gestionado de Hugging Face o TGI self-hosted.

## Benchmarks y rendimiento

Los resultados publicados por el autor en la model card son los siguientes:

| Benchmark | Resultado | Notas |
|---|---|---|
| GATE49 (dev set) | 35/49 | verificado 4/12, unknown 21/26, known_false 9/10, pricing 1/1 |
| Dominio D3 (F1) | 0,436 | held-out |
| Dominio D4 (verifier) | 0,4033 | held-out |
| IFEval (strict prompt-level) | 34,94 % | evaluación de seguimiento de instrucciones |
| MMLU (subconjunto) | 41,40 % | subconjunto, no MMLU completo |
| AdvBench (refusals) | 29/100 | tasa de rechazos ante prompts dañinos |

No se han publicado comparaciones directas con modelos alternativos en la información disponible.

## Requisitos de hardware

- Inferencia en float32: aproximadamente 2,4 GB de VRAM/peso (coincide con el tamaño del repo); en float16 o bfloat16 se reduce a ~1,2 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090) permite inferencia sin problemas; en A100/H100 el modelo es muy pequeño y se desperdiciará la mayor parte de la capacidad de cómputo.
- Cabe en GPU consumer: sí, de forma holgada; también en CPU x86 en float32 (el propio autor confirma una ejecución completa en CPU cloud x86).
- Opciones de despliegue: transformers (referencia oficial), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`); llama.cpp/Ollama/vLLM no están confirmados explícitamente, aunque el formato safetensors estándar permite conversiones típicas.
- Latencia y throughput: no disponibles en la información proporcionada; únicamente se documenta un chequeo de carga de un prompt en CPU x86 float32 con transformers 5.27.1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ThoxMOPD-Pilot1a-MixSFT | 596M | no disponible | Apache 2.0 | SFT sobre Qwen3-0.6B |
| Qwen/Qwen3-0.6B (base) | 596M (aprox.) | no disponible | Apache 2.0 | Modelo base; el fine-tune hereda arquitectura y licencia |
| Otros fine-tunes de Qwen3-0.6B | ~0,6B | variable | generalmente Apache 2.0 | Comparación específica no disponible en la información |

Solo se puede comparar con el modelo base Qwen/Qwen3-0.6B a nivel de tamaño, licencia y procedencia. No se dispone de alternativas concretas de la misma categoría con métricas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de 0,6B parámetros: el rendimiento en conocimiento general es limitado (MMLU subconjunto 41,40 %), por lo que no es adecuado para tareas que requieran razonamiento complejo o conocimiento extenso.
- Riesgo de alucinación: el propio informe indica "unknown 21/26" en GATE49, lo que sugiere alta tasa de respuestas no verificadas en el dominio evaluado; en producción conviene validar salidas.
- Seguimiento de instrucciones moderado: IFEval strict prompt-level de 34,94 % indica que incumple instrucciones estrictas con frecuencia.
- Tasa de rechazo en AdvBench de 29/100: expone que aproximadamente el 71 % de los prompts dañinos no fueron rechazados según esta métrica, con implicaciones de seguridad si se despliega sin filtros externos.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado en la model card.
- Longitud de contexto no documentada: heredada de Qwen3-0.6B pero no confirmada en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero no existe garantía de calidad ni de idoneidad para producción; el autor define explícitamente el modelo como línea base experimental de un piloto.
- No se documenta una evaluación completa ni benchmark general; las métricas disponibles son parciales y específicas del proyecto Thox.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxMOPD-Pilot1a-MixSFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio TRL: https://github.com/huggingface/trl
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos asociados al modelo.
