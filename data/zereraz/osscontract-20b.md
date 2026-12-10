# zereraz/osscontract-20b

## Resumen

OSSContract-20B es un adaptador LoRA (PEFT) publicado por el usuario zereraz sobre el modelo base `unsloth/gpt-oss-20b-BF16`, la réplica en BF16 del modelo abierto gpt-oss-20b de OpenAI. No se trata de un modelo entrenado desde cero, sino de un ajuste fino orientado a una tarea muy concreta: la síntesis de JSON estrictamente conforme a esquema, la reconciliación de webhooks multi-evento y la redacción de datos personales (PII). El adaptador se entrenó con una variante de GRPO offline denominada "Halo" y forma parte de la competición White Circle Halo Competition, rama `ft/gpt-oss-20b-contract`.

El modelo hereda del gpt-oss-20b original su arquitectura Mixture-of-Experts con aproximadamente 21 000 millones de parámetros totales y unos 3600 millones activos por token, junto con una ventana de contexto de 131 072 tokens y modo de razonamiento con etiquetas think. Sobre esa base, el adaptador LoRA (r=32) introduce un sesgo hacia salidas estructuradas verificables, lo que lo hace relevante para pipelines de integración donde la validez sintáctica del JSON y la ausencia de fugas de secretos son requisitos de producción.

La relevancia actual del modelo es doble: por un lado, demuestra que el ajuste fino con RL sobre un modelo abierto de 20B puede llevar una métrica compuesta de contrato (JSON válido + claves exactas + campos derivados correctos + cero PII) de 0,6917 a 0,9; por otro, al ser un adaptador LoRA de apenas 0,1 GB, permite desplegar el comportamiento especializado sobre el modelo base sin duplicar los pesos completos. La model card, no obstante, está mayoritariamente sin rellenar fuera del bloque de la competición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (heredada de gpt-oss-20b), ajuste mediante adaptador LoRA (PEFT) |
| Parametros totales | ~21 000 millones (modelo base); el adaptador LoRA ocupa ~0,1 GB |
| Parametros activos | ~3600 millones por token (modelo base MoE) |
| Longitud de contexto | 131 072 tokens (heredada del modelo base) |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; el modelo base admite cuantizaciones estándar (MXFP4 nativa, GGUF, etc.) — no especificado en la model card |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en BF16 safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre gpt-oss-20b, un transformer MoE con mecanismos de attention sinks congelados ("live frozen attention sinks" según la model card). El ajuste se realizó con LoRA de rango 32 y la variante de optimización "Halo offline GRPO", que emplea DAPO, normalización por cuantiles (`quantile_norm`) y una penalización KL de 0,05 respecto al modelo de referencia. El entrenamiento es de tipo offline GRPO, es decir, se generan trayectorias con el modelo y se optimiza la política sobre recompensas calculadas a posteriori, sin interacción en línea con el entorno.

Los datos de entrenamiento se describen como "Firecrawl-grounded", lo que sugiere que las trayectorias y los esquemas de referencia se construyeron a partir de contenido web extraído con Firecrawl. No se detalla el número de tokens, la composición del dataset ni si hubo fases adicionales de SFT o DPO. La innovación destacable es la propia función de recompensa compuesta: la métrica conjunta exige JSON válido, coincidencia exacta de claves de esquema, precisión del 100 % en campos derivados y ausencia total de fugas de PII o secretos, lo que convierte el ajuste en un problema de RL con restricciones duras más que en un simple fine-tuning supervisado.

## Capacidades

- Generación de texto conversacional y razonamiento con modo de pensamiento (etiquetas think), heredado del modelo base.
- Síntesis de JSON estrictamente conforme a un esquema proporcionado, con claves exactas y campos derivados calculados.
- Reconciliación de webhooks multi-evento: interpretación de secuencias de eventos y producción de un estado consolidado.
- Redacción de PII y secretos en las salidas generadas.
- Soporte de tool calling y function calling (capacidad del modelo base gpt-oss-20b).
- Razonamiento multi-paso y uso en flujos de agente (capacidad del modelo base).
- Capacidades multilingües: no disponibles en la model card, aunque el modelo base es multilingüe.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Validación de contratos de API en CI/CD: el adaptador puede generar y verificar payloads JSON contra un esquema OpenAPI antes de desplegar, reduciendo fallos de integración en producción gracias a su entrenamiento específico en validez sintáctica y coincidencia exacta de claves.
- Reconciliación de webhooks de pasarelas de pago: ante secuencias de eventos (creación, actualización, reembolso), el modelo consolida el estado final en un JSON canónico, una tarea para la que fue entrenado explícitamente con eventos múltiples.
- Redacción de PII en logs y trazas: integrado en un pipeline de observabilidad, el modelo reescribe registros eliminando correos, teléfonos y tokens antes de almacenarlos, apoyándose en su recompensa de cero fugas.
- Extracción estructurada de documentación web: usando contenido extraído con Firecrawl como entrada, el modelo produce fichas JSON de producto, precios o especificaciones con campos derivados calculados.
- Generación de esquemas de formularios y validadores: dado un conjunto de requisitos en lenguaje natural, el modelo sintetiza el JSON Schema correspondiente y ejemplos conformes, útil para equipos de frontend y backend.
- Enmascaramiento de secretos en respuestas de soporte: en un chatbot de atención al cliente, el adaptador filtra claves de API y datos personales antes de emitir la respuesta al usuario.
- Automatización de pruebas de contrato: generación de casos de prueba que cubren eventos y esquemas límite, aprovechando el contexto de 131 072 tokens para incluir especificaciones completas en el prompt.

## Benchmarks y rendimiento

| Metrica | Antes del ajuste | Despues del ajuste |
|---|---|---|
| Joint pass (JSON valido + claves exactas + campos derivados + cero PII) | 0,6917 | 0,9 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este adaptador. La única métrica reportada es la compuesta de la competición, que mide el cumplimiento estricto del contrato de salida.

## Requisitos de hardware

- El adaptador LoRA pesa ~0,1 GB, pero requiere cargar el modelo base gpt-oss-20b (~21B parámetros) para inferencia.
- En BF16, el modelo base necesita aproximadamente 42 GB de VRAM; con cuantización MXFP4 nativa o GGUF Q4, el requisito baja a unos 12-16 GB.
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) o RTX 3090 para cuantizaciones de 4-8 bits.
- Cabe en GPU de consumo (RTX 4090, 3090, 4080) si se usa cuantización de 4 bits del modelo base.
- Opciones de despliegue: transformers + PEFT (carga del adaptador), vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama con el modelo base cuantizado (el adaptador requeriría fusión previa), TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSSContract-20B (este) | ~21B totales / ~3,6B activos | 131 072 | LoRA GRPO para JSON estricto y PII | Apache 2.0 | Hugging Face |
| gpt-oss-20b (base) | ~21B totales / ~3,6B activos | 131 072 | Modelo generalista con razonamiento | Apache 2.0 | Hugging Face, Ollama |
| Qwen2.5-Coder-32B | 32B densos | 131 072 | Código y JSON estructurado | Apache 2.0 | Hugging Face |
| Llama-3.3-70B-Instruct | 70B densos | 128 000 | Instrucciones generales | Llama 3.3 Community | Hugging Face |

La comparación directa es limitada: OSSContract-20B es un adaptador especializado, no un modelo generalista, por lo que su ventaja se circunscribe a tareas de contrato JSON y redacción de PII. Frente a Qwen2.5-Coder-32B, ofrece menor tamaño activo (MoE) y contexto equivalente, pero no hay datos públicos que permitan comparar rendimiento en benchmarks estándar.

## Limitaciones y advertencias

- La model card está mayoritariamente sin completar: no hay información sobre sesgos, datos de entrenamiento, hiperparámetros completos ni evaluación estándar.
- El adaptador está especializado en una tarea muy concreta; su uso fuera de JSON estricto, webhooks o redacción de PII puede degradar el comportamiento respecto al modelo base.
- Riesgo de alucinación inherente al modelo base, especialmente en campos derivados cuando el esquema es ambiguo.
- No se documentan los idiomas soportados; el ajuste podría haber reducido el rendimiento multilingüe del base.
- Aunque la licencia es Apache 2.0, el modelo base gpt-oss-20b tiene su propia licencia que debe verificarse para uso comercial.
- El adaptador requiere fusionarse o cargarse junto al modelo base; no es un modelo autónomo.
- No hay garantía de que la métrica de 0,9 se mantenga fuera del conjunto de evaluación de la competición.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zereraz/osscontract-20b
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Paper citado en la model card (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales específicos de este adaptador.
