# strangelab/byline-9b-humanizer-GGUF

## Resumen

Byline-9B Humanizer GGUF es la versión cuantizada del modelo Byline-9B Humanizer desarrollado por strangelab, un modelo de 8.953.803.264 parámetros (aproximadamente 9B) especializado en reescritura de texto: convierte borradores generados por IA o notas factuales en prosa en inglés que se lee como escrita por una persona. Está construido sobre Qwen/Qwen3.5-9B y distribuido bajo licencia Apache 2.0.

El modelo aborda un problema concreto: el estilo "AI slop" (transiciones sintéticas, clichés, ritmo uniforme) y la pérdida de hechos al reescribir. Su propuesta diferencial es la preservación estricta de hechos, números, fechas, porcentajes, nombres, citas y saltos de párrafo, con verificación explícita en las cuantizaciones Q4_K_M y Q8_0 sobre 20 casos no vistos, incluidos 6 documentos largos de 640 a 1.020 palabras.

Esta ficha cubre la variante GGUF, pensada para ejecución local en llama.cpp, Ollama y LM Studio. Se ofrece en dos cuantizaciones: Q4_K_M (5,68 GB, recomendada) y Q8_0 (9,53 GB, casi sin pérdida). El modelo está orientado exclusivamente al inglés y requiere desactivar el modo de razonamiento (etiquetas think) en la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos usan `-c 4096` y `num_ctx 8192` |
| Tipos de cuantizacion | Q4_K_M (5,68 GB) y Q8_0 (9,53 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento. Se sabe que el modelo deriva de Qwen/Qwen3.5-9B (arquitectura transformer) y que la variante publicada aquí es una cuantización del modelo base strangelab/byline-9b-humanizer en BF16. El autor no especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación declarada es de comportamiento, no de arquitectura: el modelo está ajustado para reescritura con preservación factual y ritmo humano, con métricas propias de evaluación (Slop Index, tasa de errores graves, preservación de literales). La model card indica que la cuantización mantiene estabilidad en prompts largos: 0/20 cambios de script o idioma, 0/20 caracteres Unicode invisibles y 35/35 cadenas literales requeridas preservadas en Q4_K_M y Q8_0. Se recomienda desactivar el modo de razonamiento (`--reasoning-budget 0` o `--think=false`).

## Capacidades

- Reescritura de borradores generados por IA hacia prosa natural en inglés ("humanizer", "anti-slop").
- Conversión de notas factuales a prosa ("notes-to-prose").
- Transferencia de estilo y variación de cadencia y longitud de frase.
- Preservación de hechos, números, fechas, porcentajes, unidades, nombres, organizaciones, citas, salvedades, excepciones y saltos de párrafo.
- Generación de texto conversacional en inglés.
- Ejecución local con API compatible con OpenAI mediante `llama-server`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni matemáticas avanzadas.

## Casos de uso

- Reescritura de borradores de IA en local: se pasa un texto generado por un LLM y el modelo lo reescribe con ritmo humano, útil para editores que quieren evitar el estilo sintético sin enviar contenido a la nube.
- Conversión de notas a prosa periodística o documental: a partir de viñetas factuales, el modelo produce párrafos manteniendo cada cifra, fecha y nombre, adecuado para informes y notas de prensa.
- Edición de textos técnicos con preservación de literales: gracias a la verificación de 35/35 cadenas literales en Q4_K_M y Q8_0, sirve para reescribir documentación donde términos y cifras no pueden alterarse.
- Pipeline de publicación con API local: `llama-server` expone una API compatible con OpenAI en el puerto 8080, lo que permite integrar la reescritura en flujos editoriales automatizados.
- Procesamiento por lotes en estaciones de trabajo: con Q4_K_M (5,68 GB) cabe en GPUs de 8 GB o en Macs con Apple Silicon, lo que permite reescribir lotes de documentos sin infraestructura dedicada.
- Corrección de estilo en documentación de producto: el modelo elimina transiciones sintéticas y relleno, manteniendo salvedades y excepciones, útil para manuales y guías.
- Prototipado de herramientas de escritura: al ejecutarse en Ollama o LM Studio, se puede probar en local una función de reescritura antes de integrarla en un producto.

## Benchmarks y rendimiento

Los datos publicados son comparaciones internas del autor (formato victorias-derrotas-empates) entre el modelo BF16 original y alternativas, no benchmarks estándar como MMLU o HumanEval:

| Comparacion | Resultado global | Voz humana | Errores graves | Notes-to-prose | Slop Index |
|---|---|---|---|---|---|
| Vs. abacusai/Smaug-Humanizer (12B) | 88-4-0 (95,7%) | 93-0 | 22 vs 79 (-72%) | 16-0 | no disponible |
| Vs. abhisheke203/cadence-9b (9B) | 77-12-0 (86,5%) | 92-0 | 26 vs 52 (-50%) | 16-0 (0 vs 11 graves) | 2,88 vs 3,65 |
| Vs. Qwen/Qwen3.5-9B base | 69-15-0 (82,1%) | 87-3 | 26 vs 31 | no disponible | 2,88 vs 11,29 (-75%) |

Datos de cuantización (20 casos no vistos, incluidos 6 documentos de 640-1.020 palabras):

| Fichero | Tamano | RAM/VRAM | Deriva de script | Literales conservados | Numeros OK | Layout OK |
|---|---|---|---|---|---|---|
| Q4_K_M | 5,68 GB | ~7-8 GB | 0/20 | 35/35 (100%) | 95,0% | 94,4% |
| Q8_0 | 9,53 GB | ~11-12 GB | 0/20 | 35/35 (100%) | 90,0% | 94,4% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~7-8 GB para Q4_K_M y ~11-12 GB para Q8_0.
- Cabe en GPUs de consumo de 8 GB o más (por ejemplo, RTX 3060/4060 de 8 GB con Q4_K_M) y en Macs con Apple Silicon.
- GPU profesionales (A100, H100) no son necesarias para estas cuantizaciones; el modelo está pensado para ejecución local.
- Despliegue: llama.cpp (`llama-cli`, `llama-server` con API compatible con OpenAI), Ollama (`ollama run --think=false hf.co/strangelab/byline-9b-humanizer-GGUF:Q4_K_M`) y LM Studio.
- Parámetros de muestreo recomendados: temperatura 0,70, top-p 0,95, min-p 0,05, repeat-penalty 1,02, contexto 8192 en Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (segun autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Byline-9B Humanizer | 9B | no disponible | Referencia; Slop Index 2,88 | Apache 2.0 | GGUF en HF |
| abacusai/Smaug-Humanizer | 12B | no disponible | Pierde 88-4-0 frente a Byline | no disponible | HF |
| abhisheke203/cadence-9b | 9B | no disponible | Pierde 77-12-0; Slop Index 3,65 | no disponible | HF |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | Pierde 69-15-0; Slop Index 11,29 | no disponible | HF |

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta capacidad multilingüe.
- Requiere desactivar el modo de razonamiento (etiquetas think); con razonamiento activo el comportamiento no está validado.
- Diseñado para reescritura, no como modelo generalista: no se documentan tool calling, agentes, visión ni matemáticas.
- Riesgo de alucinación: aunque el autor reporta preservación de literales, la generación de prosa libre puede introducir detalles no presentes en la fuente; conviene revisar la salida en contextos críticos.
- Las métricas de rendimiento son evaluaciones internas del autor, no benchmarks independientes.
- La longitud de contexto real no está documentada; los ejemplos usan 4096 y 8192 tokens.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones heredadas del modelo base Qwen/Qwen3.5-9B para uso comercial.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación de la comunidad.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/strangelab/byline-9b-humanizer-GGUF
- Modelo base (BF16): https://huggingface.co/strangelab/byline-9b-humanizer
- Modelo original de referencia: Qwen/Qwen3.5-9B (enlace no incluido en la model card)
