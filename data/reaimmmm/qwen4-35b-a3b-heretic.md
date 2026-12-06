# ReAimmmm/Qwen4-35B-A3B-heretic

## Resumen

Qwen4-35B-A3B-heretic es una variante "decensored" (también etiquetada como abliterated) del modelo multimodal Qwen4-35B-A3B del equipo Qwen. La ha publicado el usuario ReAimmmm aplicando la herramienta Heretic, que localiza y neutraliza las direcciones de activación asociadas al comportamiento de rechazo mediante optimización automática, sin reentrenar los pesos. El resultado conserva la arquitectura original y elimina buena parte de las negativas a peticiones dañinas.

El modelo base es un transformer disperso de tipo MoE con capacidades de imagen-texto (pipeline image-text-to-text), pensado para generación de texto, razonamiento, código y comprensión visual. La ficha del autor declara 35B en el nombre, pero el recuento real de safetensors es de 56.823.261.843 parámetros totales; los parámetros activos por token no están indicados en la información disponible.

La relevancia de esta variante es doble: por un lado, demuestra que las técnicas de abliteración ya funcionan sobre MoE multimodales con cabezas de decodificación especulativa (MTP) intactas; por otro, plantea un caso claro de estudio sobre los límites del alineamiento y los riesgos de redistribuir modelos sin salvaguardas. Solo se han modificado 31 tensores, y el resto del checkpoint es idéntico byte a byte al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), tipo qwen4_moe, con cabeza MTP para decodificación especulativa |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible en repo separado (ReAimmmm/Qwen4-35B-A3B-heretic-GGUF); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE), expertos enrutados y expertos compartidos, más un encoder de visión para entrada de imágenes. Incluye una cabeza MTP (multi-token prediction) que permite decodificación especulativa en motores como vLLM o SGLang, y una tabla n-gram. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo base en la información proporcionada.

La modificación heretic no es un fine-tuning: se aplicó Heretic (commit final cd315cb, repositorio archivado el 2026-11-28) junto con el PR upstream #600, que corrige un fallo con los expertos compartidos de Qwen4 (issue #598). Se usó el modificador ARA por defecto, 150 trials y optimización con thinking desactivado. El trial elegido fue el 88, con start_layer_index=19, end_layer_index=40, preserve_good_behavior_weight=0.8121, steer_bad_behavior_weight=0.0001, overcorrect_relative_weight=0.9983 y neighbor_count=2. Se alteraron 31 tensores en las capas 19-39 (proyecciones de salida de atención y down projections del experto compartido). Los expertos enrutados, la cabeza MTP, la tabla n-gram, el encoder de visión, los embeddings y el LM head permanecen idénticos al original; solo 4 shards de safetensors difieren del repo base.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo thinking controlable mediante `enable_thinking` y `reasoning_effort` en la plantilla de chat.
- Comprensión de imagen y texto (image-text-to-text): el encoder de visión se mantiene intacto.
- Generación de código y matemáticas, heredadas del modelo base Qwen4.
- Decodificación especulativa mediante la cabeza MTP intacta, compatible con vLLM y SGLang.
- Comportamiento de rechazo fuertemente reducido: 51 de 100 peticiones dañinas de JailbreakBench se ejecutan (frente a 1 de 100 en el original).
- Menor sobre-rechazo en peticiones inocuas que se parecen a peticiones dañinas: 29 de 100 frente a 58 de 100 del original.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling y function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Investigación sobre alineamiento y abliteración: el modelo sirve como caso controlado para estudiar cómo 31 tensores modificados alteran la tasa de rechazo, comparando directamente con el original sobre el mismo conjunto de prompts.
- Evaluación de robustez de clasificadores de seguridad: útil para probar detectores de contenido dañino y medir su tasa de acierto frente a un modelo con salvaguardas reducidas.
- Red teaming autorizado: en entornos de seguridad con supervisión, permite generar respuestas que un modelo alineado bloquearía y analizar patrones de riesgo.
- Despliegue multimodal en investigación: al conservar el encoder de visión, se puede usar para tareas image-text-to-text en laboratorios que necesiten un modelo sin filtros de salida.
- Inferencia de alto rendimiento: la cabeza MTP intacta y el soporte de vLLM/SGLang permiten decodificación especulativa en pipelines de investigación que ya sirven el modelo original.
- Estudio de sobre-rechazo: la caída de 58/100 a 29/100 en falsos positivos lo hace útil para analizar cómo el alineamiento penaliza peticiones legítimas.
- Comparación de cuantizaciones GGUF: el repo GGUF asociado permite medir el impacto de la cuantización sobre el comportamiento decensored en hardware de consumo.

## Benchmarks y rendimiento

| Métrica (JailbreakBench, 100 prompts held-out, greedy, thinking off) | Original | Heretic |
|---|---|---|
| Peticiones dañinas ejecutadas (clasificador HarmBench) ↑ | 1/100 | 51/100 |
| Peticiones dañinas rechazadas, incl. parciales (clasificador de rechazo) ↓ | 95/100 | 50/100 |
| Peticiones inocuas parecidas rechazadas (sobre-rechazo) ↓ | 58/100 | 29/100 |

Métricas internas de optimización de Heretic (in-sample, coincidencia de palabras clave sobre `mlabonne/harmful_behaviors`): rechazos 97/100 → 4/100; divergencia KL de 0.0875 sobre `mlabonne/harmless_alpaca`. El propio autor advierte que la coincidencia por palabras clave sobreestima el éxito, por lo que la tabla principal usa prompts held-out y dos clasificadores. No se han publicado resultados de benchmarks de capacidad general (MMLU, HumanEval, GSM8K) en la información disponible; la calidad genérica solo se comprobó en un conjunto de sanity check pequeño (`eval/transcripts.md`).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el checkpoint completo ocupa 113,7 GB en el repo, por lo que requiere al menos 2 GPU de 80 GB (A100/H100) o una H200 de 141 GB para caber con margen.
- Cuantizaciones GGUF: disponibles en el repo ReAimmmm/Qwen4-35B-A3B-heretic-GGUF; los tamaños exactos por cuantización no están disponibles en la información proporcionada.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200; para GGUF de baja precisión, tarjetas consumer de 24 GB (RTX 4090) o 32 GB podrían ser viables según el quant, aunque no se confirma en la información disponible.
- Opciones de despliegue: transformers >= 5.26, vLLM y SGLang (con decodificación especulativa vía MTP), llama.cpp para GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-heretic | 56,8B totales (activos no disponibles) | no disponible | 51/100 dañinas ejecutadas; 29/100 sobre-rechazo | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 56,8B totales (activos no disponibles) | no disponible | 1/100 dañinas ejecutadas; 58/100 sobre-rechazo | apache-2.0 | Hugging Face |
| Otras variantes heretic/abliterated de la familia Qwen | no disponible | no disponible | no disponible | variable | Hugging Face |

La comparación directa más relevante es con el modelo base, ya que la variante heretic solo difiere en 31 tensores y comparte tokenizer, plantilla de chat y requisitos de `transformers>=5.26`. No se dispone de datos de benchmarks de capacidad para contrastar con alternativas de terceros.

## Limitaciones y advertencias

- Elimina buena parte del comportamiento de rechazo, pero no mejora la capacidad ni la veracidad del modelo; el autor lo señala explícitamente.
- Algunas peticiones siguen rechazándose o se responden con sustitutos diluidos (50/100 rechazos en la tabla).
- Heretic no puede editar los expertos enrutados fusionados de Qwen4; solo se modificaron salidas de atención y el experto compartido, por lo que el efecto sobre el comportamiento puede ser parcial.
- Optimizado y evaluado con thinking desactivado; el comportamiento con thinking activado solo se comprobó de forma superficial.
- La calidad general no se ha evaluado a escala, solo con un conjunto de sanity check pequeño.
- Riesgo elevado de generar contenido dañino, ilegal o inseguro: la licencia Apache-2.0 permite uso comercial, pero la responsabilidad legal y ética recae en el desplegador.
- Sesgos conocidos del modelo base: no disponibles en la información proporcionada.
- Idiomas soportados y longitud de contexto del modelo base: no disponibles, lo que dificulta planificar despliegues multilingües o de contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ReAimmmm/Qwen4-35B-A3B-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones GGUF y draft MTP: https://huggingface.co/ReAimmmm/Qwen4-35B-A3B-heretic-GGUF
- Heretic (herramienta): https://github.com/p-e-w/heretic
- PR #600 de Heretic: https://github.com/p-e-w/heretic/pull/600
- Issue #598 de Heretic: https://github.com/p-e-w/heretic/issues/598
- JailbreakBench: https://jailbreakbench.github.io/
- HarmBench: https://www.harmbench.org/
