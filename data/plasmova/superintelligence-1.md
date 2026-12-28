# plasmova/Superintelligence-1

## Resumen

Superintelligence-1 es un modelo de lenguaje de 72,9 millones de parámetros desarrollado por el usuario plasmova y publicado en Hugging Face el 25 de diciembre de 2026. Se presenta como un modelo de razonamiento de texto orientado a tareas matemáticas y científicas, entrenado con 20.000 millones de tokens según la model card, y forma parte de un ecosistema denominado Superintelligence alojado en GitHub bajo la cuenta CyberTofue.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors, con código personalizado (`custom_code`) y pipeline de `text-generation`. Su interés principal radica en su tamaño reducido: con 72,9 M de parámetros ocupa 0,6 GB en el repositorio, lo que permite ejecutarlo en hardware muy modesto, incluso en CPU o en GPUs de consumo con poca VRAM.

No obstante, las afirmaciones de la model card sobre superar a modelos de miles de millones de parámetros deben contrastarse con los propios resultados declarados por el autor, que en varios benchmarks se sitúan por debajo del azar en tareas de opción múltiple con cuatro alternativas (ARC-Challenge: 27,3; HellaSwag: 31,79). La ficha recoge esos datos tal cual y señala estas discrepancias en la sección de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo decoder con código personalizado (detalles de capas y atención no disponibles) |
| Parametros totales | 72.903.680 (72,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`transformers`, `custom_code`) |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un modelo transformer de tipo decoder con código personalizado, pero la model card no detalla el número de capas, la dimensión del modelo, el tipo de atención ni si emplea técnicas como decodificación especulativa o atención lineal. Tampoco se especifica la fase de alineación: no hay mención a RLHF, DPO ni SFT, por lo que dichos datos deben considerarse no disponibles.

El autor declara un entrenamiento con 20.000 millones de tokens, frente a los cientos de miles de millones que suelen usar los modelos pequeños actuales, y presenta el modelo como el primero de la familia Superintelligence. Los metadatos del Hub confirman el tamaño de 72,9 M de parámetros y el repositorio de 0,6 GB. La etiqueta `reasoning_lm` y el nombre del modelo sugieren un enfoque hacia el razonamiento, aunque no se documentan los datos de entrenamiento concretos ni su composición.

## Capacidades

- Generación de texto conversacional y continuaciones de texto en inglés.
- Razonamiento matemático elemental: la model card reporta resultados en GSM8K, MATH-500, ARC, SciQ, WinoGrande, HellaSwag y PIQA.
- Evaluación con estrategias de muestreo múltiple: `maj@8`, `pass@8` y `pass@1` se reportan para GSM8K y MATH-500.
- Razonamiento científico básico de opción múltiple (SciQ con 79,40 de accuracy).
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso explícito: no disponible.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento o "thinking mode": la model card no lo menciona, por lo que no se confirma.

## Casos de uso

- Prototipado de modelos de lenguaje en hardware de consumo: al ocupar 0,6 GB en safetensors y contar con 72,9 M de parámetros, puede ejecutarse en una RTX 4060 o incluso en CPU para experimentar con pipelines de generación de texto y evaluación con `lm-eval` sin gran inversión.
- Investigación sobre eficiencia en entrenamiento: el modelo declara 20.000 millones de tokens de entrenamiento, por lo que sirve como referencia para estudiar qué rendimiento se obtiene con presupuestos de cómputo reducidos en tareas de razonamiento.
- Evaluación comparativa de modelos pequeños: sus resultados en GSM8K, ARC, SciQ o HellaSwag lo convierten en una línea base útil para comparar contra otros modelos sub-100 M en pipelines de benchmark reproducibles.
- Clasificación y respuesta a preguntas científicas de opción múltiple: el 79,40 de accuracy en SciQ sugiere cierta utilidad en preguntas factuales de ciencias a nivel escolar, siempre con validación humana.
- Generación de texto en inglés para tareas de baja complejidad: continuaciones, resúmenes breves o generación de texto conversacional en inglés en entornos con recursos limitados.
- Educación y demos interactivas: al ser pequeño y de descarga rápida (0,6 GB), permite publicar demos en Spaces o web ligera para ilustrar conceptos de modelos de razonamiento, aunque no se recomienda para producción sin validación.
- Integración en pipelines de `transformers` con código personalizado: los tags `custom_code` indican que requiere `trust_remote_code`, útil para estudiar implementaciones propias de arquitectura dentro de la librería.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el `model-index` de la model card son los siguientes, todos con `verified: false` y en configuración 0-shot:

| Benchmark | Metrica | Valor declarado |
|---|---|---|
| GSM8K (test) | pass@1 | 18,95 |
| GSM8K (test) | maj@8 | 23,58 |
| MATH-500 (test) | pass@1 | 4,00 |
| MATH-500 (test) | maj@8 | 7,20 |
| MATH-500 (test) | pass@8 | 19,00 |
| ARC-Challenge (test) | acc_norm (lm-eval) | 27,30 |
| ARC-Easy (test) | acc (lm-eval) | 47,52 |
| SciQ (test) | acc (lm-eval) | 79,40 |
| WinoGrande (validation) | acc (lm-eval) | 50,91 |
| HellaSwag (validation) | acc_norm (lm-eval) | 31,79 |
| PIQA (validation) | acc_norm (lm-eval) | 57,73 |
| PIQA (validation) | acc (lm-eval) | 58,71 |

La model card afirma comparaciones con Gemma 1 2B, TinyLlama 1.1B, Qwen1.5 0.5B, Falcon 7B, Llama-2 7B, LLaMA-1 13B, LaMDA 137B, GPT-3 175B, BLOOM 1.7B y Pythia 1B, pero no se incluyen en la información proporcionada los valores numéricos de esos modelos como para reproducir la comparación. No se han publicado en la información disponible resultados de los comparadores citados.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 72,9 M de parámetros, en fp32 ocuparía unos 0,3 GB de pesos; en fp16, aproximadamente 0,15 GB. Los metadatos no detallan cuantizaciones disponibles, aunque un modelo de este tamaño cabe en cualquier GPU de consumo con margen amplio.
- GPU recomendadas: cualquier GPU con más de 1-2 GB de VRAM, incluidas RTX 3060, RTX 4060, RTX 4090, A100, H100 y GPUs integradas modernas. También es viable en CPU.
- Cabe en GPU de consumo: sí, en todas las GPUs de consumo recientes (y en gran parte de las antiguas).
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es el método documentado (el tag `custom_code` implica que la arquitectura no es nativa). No se indican versiones GGUF ni soporte explícito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado en la información disponible los números de los modelos comparados, por lo que la tabla se limita a los datos verificables de parámetros y disponibilidad. Las filas de rendimiento de los comparadores quedan como no disponibles.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Superintelligence-1 | 72,9 M | No disponible | Apache 2.0 | Hugging Face `plasmova/Superintelligence-1` |
| TinyLlama 1.1B | 1.100 M | No disponible | No disponible en esta ficha | Citado por la model card |
| Qwen1.5 0.5B | 500 M | No disponible | No disponible en esta ficha | Citado por la model card |
| Gemini 1.2B | 2.000 M | No disponible | No disponible en esta ficha | Citado por la model card |

Las comparaciones de rendimiento que hace la model card frente a GPT-3 175B, LaMDA 137B, Llama-2 13B, BLOOM 1.7B o Pythia 1B no vienen acompañadas de tablas numéricas en la información disponible, por lo que no se pueden reproducir en esta ficha.

## Limitaciones y advertencias

- Resultados declarados por el autor con `verified: false`: ninguna de las métricas del `model-index` ha sido verificada de forma independiente.
- Los puntajes en tareas de opción múltiple son bajos en varios casos: ARC-Challenge 27,30 y HellaSwag 31,79 están por debajo o cerca del azar (25 %) en tareas de cuatro opciones; PIQA 58,71 es solo ligeramente superior al azar (50 %). Esto sugiere que el modelo no es fiable como sistema de razonamiento general.
- El GSM8K de 18,95 % y el MATH-500 de 4,00 % en pass@1 implican que el razonamiento matemático es muy limitado en una sola pasada.
- El nombre comercial "Superintelligence" y las afirmaciones de "SOTA frontier" no están respaldadas por los propios números de la model card, que el autor publica sin verificación externa; conviene tratar las afirmaciones de marketing con escepticismo.
- Idioma limitado al inglés: no hay evidencia de capacidades multilingües, y los benchmarks reportados son en inglés.
- Longitud de contexto desconocida, lo que dificulta planificar casos de uso conversacionales multi-turno.
- Licencia Apache 2.0: permite uso comercial y modificación, pero `custom_code` exige `trust_remote_code=True`, lo que implica ejecutar código arbitrario del repositorio. Conviene auditar el código antes de desplegarlo en producción.
- No se han publicado datos de sesgos, mitigaciones de seguridad ni fase de alineación (RLHF/DPO), por lo que el riesgo de alucinación y de salidas inapropiadas no está documentado.
- No hay cuantizaciones publicadas ni soporte confirmado en motores de inferencia optimizados (vLLM, llama.cpp, Ollama), lo que limita su uso en despliegues de producción convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/plasmova/Superintelligence-1
- Repositorio GitHub citado en la model card: https://github.com/CyberTofue/Superintelligence-1
- Logotipo del proyecto: https://raw.githubusercontent.com/CyberTofue/Superintelligence-1/master/assets/logo.svg
- Gráfica de GSM8K: https://raw.githubusercontent.com/CyberTofue/Superintelligence-1/master/assets/bench-gsm8k.png
- Gráfica de benchmarks de ciencia y matemáticas: https://raw.githubusercontent.com/CyberTofue/Superintelligence-1/master/assets/bench-science.png
