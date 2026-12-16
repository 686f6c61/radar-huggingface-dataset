# Zesearch/Zevo-Medicine-L2

## Resumen

Zevo-Medicine-L2 es un modelo de lenguaje especializado en medicina desarrollado por Zesearch mediante un proceso de "evolucion autonoma de modelos" en nivel de autonomia L2. Se trata de un fine-tuning por SFT (supervised fine-tuning) del modelo base Qwen/Qwen2.5-7B, con aproximadamente 7.615 millones de parametros y pesos completos en formato safetensors. El modelo esta disenado para tareas de generacion de texto en el dominio medico, con respuestas conversacionales en ingles.

La relevancia del modelo radica en su enfoque metodologico: el autor lo presenta como un experimento de evolucion autonoma donde el sistema Zevo selecciona datos de entrenamiento y detalles de ejecucion, mientras que el metodo de entrenamiento (SFT) y el modelo base (Qwen2.5-7B) son especificados por el usuario. El checkpoint publicado es el seleccionado por validacion de la iteracion 2, no necesariamente el ultimo entrenado. La licencia Apache 2.0 y el formato estandar de transformers facilitan su integracion en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen2.5-7B, un transformer decoder-only de 7.615 millones de parametros. El entrenamiento se realizo mediante SFT (supervised fine-tuning) sobre el modelo base, en un proceso denominado "evolucion autonoma" en nivel L2, donde Zevo selecciona los datos de entrenamiento y los detalles de ejecucion. El checkpoint publicado corresponde a la iteracion 2, seleccionada por validacion; los resultados de test se evaluaron de forma independiente y no se usaron para la seleccion del checkpoint.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas adicionales como RLHF o DPO. El modelo se distribuye con pesos completos de inferencia, tokenizer, ficheros de configuracion y metadatos de evaluacion; se excluyen el estado del optimizador y los logs internos de ejecucion.

## Capacidades

- Generacion de texto conversacional en el dominio medico, con soporte de chat template.
- Razonamiento clinico y respuesta a preguntas medicas (MedQA-US, MedMCQA, PubMedQA, MMLU-Med).
- Comprension de texto medico y evaluacion de conocimiento especializado (CareQA, MedExQA, HEAD-QA-en).
- Capacidad de responder en formato conversacional multi-turno mediante el chat template incluido.
- Soporte de generacion determinista (`do_sample=False`) y muestreo, segun configuracion del usuario.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- **Investigacion en evolucion autonoma de modelos**: el modelo sirve como caso de estudio reproducible para analizar como un sistema autonomo selecciona datos y metodos de entrenamiento en un dominio concreto (medicina), con journal de ejecucion publico disponible en la consola de Zevo.
- **Evaluacion comparativa de fine-tuning medico**: investigadores pueden usar los resultados publicados (MedQA-US 67,09 %, PubMedQA 72,20 %, MMLU-Med 76,38 %) como referencia para comparar sus propios fine-tunings sobre Qwen2.5-7B en el mismo dominio.
- **Asistente conversacional de apoyo a la formacion medica**: el modelo puede gestionar conversaciones multi-turno sobre conceptos clinicos y responder preguntas de tipo examen, util como herramienta de estudio para estudiantes de medicina en ingles.
- **Generacion de respuestas a preguntas de comprension de literatura biomedica**: con puntuaciones de 72,20 % en PubMedQA, el modelo es adecuado para tareas de question answering sobre abstracts y articulos cientificos en el ambito de la salud.
- **Prototipado de sistemas de triaje informativo**: integrado via transformers con `device_map="auto"`, puede desplegarse en entornos de investigacion para generar respuestas preliminares a consultas medicas, siempre con supervision humana y sin sustituir juicio profesional.
- **Benchmarking de pipelines de evaluacion medica**: los metadatos de evaluacion incluidos en el repositorio permiten reproducir el protocolo de evaluacion del autor y validar pipelines propios de evaluacion en dominios clinicos.

## Benchmarks y rendimiento

Los resultados publicados en la model card son porcentajes; los promedios de suite ponderan igual cada benchmark dentro de su split. Validacion y test usan conjuntos distintos y no son intercambiables.

| Metrica | Valor (%) |
|---|---:|
| Promedio suite validacion | 57,94 |
| Promedio suite test | 68,11 |
| Baseline inicial Test (comparacion del paper) | 58,41 |
| Human Ref. Test (comparacion del paper) | 65,19 |

### Benchmarks de validacion

| Benchmark | Valor (%) |
|---|---:|
| CareQA | 71,48 |
| MedExQA | 72,87 |
| MedXpertQA-Text | 14,67 |
| HEAD-QA-en | 72,73 |

### Benchmarks de test

| Benchmark | Valor (%) |
|---|---:|
| MedQA-US | 67,09 |
| MedMCQA | 56,79 |
| PubMedQA | 72,20 |
| MMLU-Med | 76,38 |

Nota: el baseline y la referencia humana (Human Ref.) siguen las tablas del paper; los baselines compartidos se promedian entre sus evaluaciones de referencia. Human Ref. denota un checkpoint de referencia entrenado por humanos, no precision humana, y las comparaciones pueden implicar modelos base distintos.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con pesos completos en fp16/bf16, aproximadamente 15 GB de VRAM (7.615 M parametros x 2 bytes). En cuantizacion de 8 bits, en torno a 8 GB; en 4 bits, en torno a 4-5 GB (estimaciones orientativas, no publicadas por el autor).
- **GPU recomendadas**: A100 40 GB, H100, L40S o similares para inferencia en fp16 con margen de contexto. En consumer, RTX 4090 (24 GB) permite cargar el modelo en fp16; RTX 3090 (24 GB) tambien. GPUs de 8-12 GB requieren cuantizacion.
- **Formato de despliegue**: compatible con transformers (`AutoModelForCausalLM`), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles. No se documenta soporte explicito de llama.cpp, Ollama o vLLM en la informacion disponible, aunque al ser un modelo Qwen2.5-7B estandar es probable que herramientas derivadas funcionen.
- **Latencia y throughput**: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Zevo-Medicine-L2 | 7.615 M | no disponible | Apache 2.0 | Fine-tuning medico via evolucion autonoma (SFT) |
| Qwen/Qwen2.5-7B (base) | 7.615 M | no disponible en esta ficha | Apache 2.0 | Modelo generalista base |
| Human Ref. (paper) | no disponible | no disponible | no disponible | Checkpoint de referencia entrenado por humanos (65,19 % test) |
| Baseline inicial (paper) | no disponible | no disponible | no disponible | Baseline de comparacion del paper (58,41 % test) |

El modelo supera al baseline inicial del paper en el promedio de test (68,11 % frente a 58,41 %) y a la referencia humana entrenada (65,19 %), segun los datos de la model card. No se dispone de comparativas con otros modelos medicos de 7B (como Meditron o BioMistral) en la informacion proporcionada.

## Limitaciones y advertencias

- **Uso previsto restringido**: el modelo se publica para investigacion en evolucion autonoma de modelos; no esta validado para uso clinico ni como sustituto del juicio medico profesional.
- **Riesgo de alucinacion**: la model card advierte explicitamente de que las salidas pueden ser incorrectas o sesgadas; no se garantiza fiabilidad en entradas arbitrarias.
- **Idioma limitado**: solo soporta ingles (`language: en`), lo que restringe su uso en entornos hispanohablantes sin traduccion previa.
- **Rendimiento desigual**: MedXpertQA-Text obtiene solo 14,67 % en validacion, muy por debajo del resto de benchmarks, lo que indica debilidad en tareas de razonamiento clinico complejo.
- **Seleccion de checkpoint**: el checkpoint publicado es el seleccionado por validacion, no necesariamente el mejor en test ni el ultimo entrenado; los resultados de test no se usaron para seleccionarlo.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el uso queda sujeto tambien a la licencia del modelo base Qwen/Qwen2.5-7B.
- **Datos de entrenamiento no transparentes**: no se detalla la composicion del dataset ni el numero de tokens, lo que dificulta auditar sesgos o cobertura.
- **Sin soporte documentado de herramientas**: no se documenta tool calling, agentes ni multimodalidad; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Medicine-L2
- Paper: https://arxiv.org/pdf/2612.22933
- Run publico en Zevo Console: https://console.zevoai.dev/runs/9ab7df31-cdb9-4b23-96e0-a35a523c0282?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion Medicine: https://huggingface.co/collections/Zesearch/zevo-medicine-6b14a9ed8661322c18331034
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
