# prithivMLmods/MD2HTML-rewriter-v1-GGUF

## Resumen

MD2HTML-rewriter-v1-GGUF es la distribucion en formato GGUF del modelo MD2HTML-rewriter-v1, un fine-tune de Qwen/Qwen3.5-4B (4.326.350.848 parametros) desarrollado por wesjos y cuantizado por prithivMLmods. Su tarea es concreta: re-renderizar una pregunta de usuario junto con una respuesta de asistente en texto plano a una unica tarjeta HTML semantica (`<div class="ai-view">…</div>`), preservando hechos, numeros, formulas, tablas, listas y codigo, sin anadir CSS ni alterar el contenido.

El modelo se entrena sobre aproximadamente 2.610 pares estratificados en chino e ingles `(user_prompt, assistant_answer, html)` mediante SFT de parametros completos (60 pasos) y una etapa posterior de LoRA GRPO (`r=16`, `α=32`, fusionada desde el paso 350) con dos recompensas StartLux-Decision-v1.1-9B orientadas a retencion de informacion y estetica visual renderizada. Mantiene intacta la torre de vision de Qwen3.5-4B (297 tensores, omitiendo los 15 tensores `mtp.*`) y un `chat_template.jinja` que fija `enable_thinking=False` por defecto.

La relevancia practica esta en el reparto: los GGUF incluyen Multi-Token Prediction (MTP) como extension del formato que integra decodificacion especulativa en los propios pesos, sin necesidad de un modelo draft separado. Con cuantizaciones de 2,02 GB a 8,67 GB, el modelo cabe en GPU de consumo y permite generar HTML limpio en local para pipelines de renderizado de respuestas de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B, `Qwen3_5ForConditionalGeneration`), con torre de vision intacta y cabezas MTP |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q4_0, Q4_1, Q4_K_M, Q4_K_S, Q4_K_XL |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards BF16 Safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y conserva su torre de vision (297 tensores) mientras descarta los 15 tensores `mtp.*` del checkpoint base. Se distribuye como checkpoint BF16 Safetensors en 3 shards y se convierte a GGUF bajo la arquitectura `qwen35` para `llama.cpp`. El `chat_template.jinja` personalizado desactiva el modo de razonamiento por defecto (`enable_thinking=False`) y formatea los turnos finales de usuario y asistente en etiquetas `<user_prompt>` y `<assistant_answer>`.

El entrenamiento combina SFT de parametros completos durante 60 pasos sobre aproximadamente 2.610 pares estratificados en ingles y chino, seguido de LoRA GRPO (`r=16`, `α=32`, fusionado desde el paso 350) con dos recompensas StartLux-Decision-v1.1-9B: una mide retencion de informacion y otra la estetica visual del HTML renderizado. La innovacion tecnica destacada es el soporte MTP en los GGUF: las cabezas de prediccion multi-token se integran en los pesos para acelerar la inferencia local mediante decodificacion especulativa sin modelo draft externo.

## Capacidades

- Generacion de HTML semantico a partir de una pregunta y una respuesta en texto plano, envuelto en `<div class="ai-view">…</div>`.
- Preservacion de hechos, numeros, formulas, tablas, listas y bloques de codigo sin anadir CSS ni modificar el contenido.
- Generacion de texto y reescritura de contenido estructurado (markdown a HTML).
- Decodificacion especulativa integrada via MTP en los ficheros GGUF.
- Soporte multilingue limitado a ingles y chino.
- Modo de razonamiento desactivado por defecto en la plantilla de chat (etiquetas think desactivadas).
- Torre de vision heredada de Qwen3.5-4B, aunque la tarea declarada es texto a HTML.

## Casos de uso

- Renderizado de respuestas de asistentes de IA: el modelo convierte una respuesta en texto plano o markdown en una tarjeta HTML semantica lista para insertar en una interfaz web, manteniendo tablas, listas y formulas intactas.
- Generacion de documentacion tecnica: a partir de una pregunta y una explicacion, produce HTML estructurado con bloques de codigo y tablas para wikis o portales internos.
- Pipelines de chat con salida HTML: integrado en un backend de atencion al cliente que necesita mostrar respuestas formateadas sin que el LLM principal genere HTML directamente.
- Conversion de contenido educativo: transforma explicaciones con formulas y listas en HTML renderizable para plataformas de e-learning.
- Post-procesado en local con privacidad: al caber en GPU de consumo con cuantizaciones de 2-3 GB, permite generar HTML en equipos sin conexion o con datos sensibles.
- Evaluacion de calidad de renderizado: la etapa GRPO con recompensas visuales lo hace util como generador de referencia en estudios de formato HTML valido (16/16 en validacion greedy).

## Benchmarks y rendimiento

| Metrica | Baseline | Tras GRPO |
|---|---|---|
| Puntuacion normalizada (split de validacion de 16 prompts, muestreo) | 1.400 | 1.440 (ganancia no estadisticamente significativa) |
| Validez de formato HTML greedy | 15/16 | 16/16 |
| Puntuacion greedy | 6.267/8 | 6.249/8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,02-2,84 GB con cuantizaciones IQ3/Q4; 8,67 GB en BF16.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM para cuantizaciones IQ3/IQ4; RTX 3060, RTX 4060, RTX 4090 para BF16 o Q4_K_XL.
- Cabe en GPU consumer: si, desde GPUs de 4 GB con cuantizacion IQ3_XXS.
- Opciones de despliegue: `llama.cpp` (`llama-cli`, `llama-server`), Ollama, text-generation-inference y Transformers (`Qwen3_5ForConditionalGeneration`).
- Latencia y throughput: no disponibles; la decodificacion especulativa MTP deberia reducir la latencia frente a inferencia estandar, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MD2HTML-rewriter-v1-GGUF | 4,33B | No disponible | Markdown/texto a HTML | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.5-4B (base) | ~4B | No disponible | Generacion general | No disponible en la informacion | HF |
| Modelos de reescritura HTML genericos | No disponible | No disponible | Conversion de formato | Variable | No disponible |

La comparativa con alternativas especificas de reescritura markdown a HTML no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: entrenado solo con datos en ingles y chino; el comportamiento en otros idiomas no esta documentado.
- Riesgo de alucinacion: la tarea exige preservar hechos y numeros, pero no hay evaluacion independiente de fidelidad fuera del split de validacion de 16 prompts.
- La ganancia del GRPO no es estadisticamente significativa en puntuacion normalizada; la mejora principal es la validez de formato HTML greedy.
- Longitud de contexto no documentada; el rendimiento con respuestas muy largas o tablas extensas no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse.
- El modelo genera HTML sin CSS; cualquier estilo debe aportarse desde la aplicacion consumidora.
- El modo de razonamiento esta desactivado por defecto; activarlo puede alterar el formato de salida esperado.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/MD2HTML-rewriter-v1-GGUF
- Modelo base: https://huggingface.co/wesjos/MD2HTML-rewriter-v1
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
