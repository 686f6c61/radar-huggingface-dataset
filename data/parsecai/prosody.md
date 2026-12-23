# parsecai/prosody

## Resumen
Prosody es un adaptador LoRA PEFT de codigo abierto publicado por parsecai sobre el modelo base `google/gemma-4-26B-A4B-it` (26.000 millones de parametros totales, 4.000 millones activos, arquitectura MoE). Su proposito es escribir y reescribir comunicaciones de negocio en prosa natural con apariencia humana, preservando nombres, cifras, afirmaciones y citas textuales, con el canal de razonamiento nativo de Gemma 4 activado ("etiquetas think").

El adaptador tiene un rango LoRA de 32 y `lora_alpha` de 58, ocupa 141,9 MiB en `adapter_model.safetensors` y aplica LoRA sobre la atencion y el MLP denso del modelo de lenguaje, excluyendo la torre de vision. Se distribuye bajo licencia Apache-2.0, heredando los terminos del modelo base, y esta pensado para generacion y reescritura de una sola pasada en correos en frio, prospeccion en LinkedIn, copy web y de producto, respuestas en comunidad y humanizacion de borradores.

Su relevancia actual radica en que aborda un problema especifico de produccion: conseguir texto que supere detectores de contenido generado por IA sin perder fidelidad factual, un equilibrio dificil de lograr con modelos generalistas. El autor publica los resultados de benchmark y las salidas completas para verificacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT sobre transformer MoE (modelo base Gemma 4) |
| Parametros totales | 26.000 millones (modelo base); adaptador de 141,9 MiB |
| Parametros activos | 4.000 millones (modelo base, MoE) |
| Longitud de contexto | No disponible de forma explicita; el ejemplo de despliegue usa `--max-model-len 6144` |
| Tipos de cuantizacion | No disponible (el adaptador se sirve en `bfloat16` segun los ejemplos) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (hereda los terminos del modelo base) |
| Formato de pesos | `adapter_model.safetensors` (PEFT LoRA); el modelo base se carga por separado desde Hugging Face |

## Arquitectura y entrenamiento
Prosody no es un modelo completo sino un adaptador LoRA de rango 32 con `lora_alpha` de 58 (escala por defecto 1,0) y `lora_dropout` de 0,0. Los modulos objetivo son las proyecciones de atencion del modelo de lenguaje (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y el MLP denso (`gate_proj`, `up_proj`, `down_proj`); la torre de vision queda excluida. El modelo base es un transformer MoE con 26.000 millones de parametros totales y 4.000 millones activos, cargado en `bfloat16`.

El adaptador opera con el canal de razonamiento nativo de Gemma 4 activado (`enable_thinking=True`). La configuracion de muestreo recomendada es `temperature` 0,80, `top_p` 0,92 y `repetition_penalty` 1,05, con un margen de 1024 a 1536 tokens en `max_tokens` para que el canal de razonamiento se complete. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades
- Generacion de texto en prosa natural orientada a comunicacion de negocio.
- Reescritura y humanizacion de borradores en una sola pasada.
- Preservacion de fidelidad factual: nombres, cifras, afirmaciones y citas textuales.
- Modo de razonamiento nativo de Gemma 4 activable mediante `enable_thinking`.
- Formato de chat compatible con la API de OpenAI a traves de vLLM.
- Generacion y reescritura en multiples formatos: correo en frio, LinkedIn, copy web, comentarios sociales y blog.
- Capacidad multilingue limitada al ingles segun los metadatos.
- No se documentan soporte de tool calling, uso de agentes ni capacidades de vision en el adaptador (la torre de vision queda excluida del entrenamiento LoRA).

## Casos de uso
- Correos en frio de ventas B2B: el adaptador genera correos personalizados de una sola pasada con el canal de razonamiento activado, manteniendo nombres y datos del prospecto; en el benchmark alcanza un 95% de veredicto humano en Pangram 4.1 sobre 20 correos retenidos.
- Humanizacion de borradores generados por otros modelos: se toma un texto producido por un LLM y se reescribe en una sola pasada, conservando el 97% de unidades factuales y el 100% de citas segun `factalign.py`.
- Prospeccion en LinkedIn: genera mensajes de contacto y seguimiento con calidad editorial completa (100% en la auditoria `BIZ-125` sobre 12 muestras).
- Copy web y de producto: redacta textos de pagina y producto con una tasa de calidad limpia del 83,3% en la auditoria `BIZ-125`.
- Respuestas en comunidad y redes sociales: genera comentarios y respuestas con tono humano (86,7% de calidad limpia en la auditoria).
- Redaccion de entradas de blog: produce borradores de blog con un 76,7% de calidad limpia, util como primer borrador para edicion humana.
- Integracion en pipelines de contenido: el despliegue con vLLM y la API compatible con OpenAI permiten insertar el adaptador en flujos automatizados de generacion de comunicaciones.

## Benchmarks y rendimiento

Correos en frio B2B retenidos (n = 20, Pangram 4.1 en vivo):

| Modelo | Pangram 4.1 Human Written | Tasa | Puntuacion humana media | Marcados como IA |
|---|---:|---:|---:|---:|
| Prosody | 19 / 20 | 95,0% | 99,4% | 0 / 20 |
| Claude Haiku 5.5 | 0 / 20 | 0,0% | no disponible | 20 / 20 |
| GPT-6 Luna | 0 / 20 | 0,0% | no disponible | 20 / 20 |
| Qwen 3.6 35B-A3B | 0 / 20 | 0,0% | no disponible | 20 / 20 |

Humanizacion de borradores e integridad factual (n = 30, Pangram 4.1 en vivo + `factalign.py`):

| Modelo | Pangram 4.1 Human Written | Tasa | Puntuacion humana media | Unidades conservadas (`factalign.py`) | Citas conservadas (`factalign.py`) |
|---|---:|---:|---:|---:|---:|
| Prosody | 27 / 30 | 90,0% | 93,6% | 97,0% (32 / 33) | 100,0% |
| GPT-6.2 Astra | 1 / 30 | 3,3% | no disponible | no disponible | no disponible |
| Claude Opus 5.5 | 0 / 30 | 0,0% | no disponible | no disponible | no disponible |
| Gemini 4 Neon | 0 / 30 | 0,0% | no disponible | no disponible | no disponible |
| Qwen 3.8 27B | 0 / 30 | 0,0% | no disponible | no disponible | no disponible |

Calidad y fiabilidad:
- Auditoria de calidad de escritura de negocio (`BIZ-125`, evaluacion editorial ciega en 5 formatos): 85,6% de calidad limpia global (107 / 125); LinkedIn 100% (12/12), correo en frio 89,5% (34/38), comentarios sociales 86,7% (13/15), copy web 83,3% (25/30), blog 76,7% (23/30), con una tasa de alucinacion del 3,2% (4/125).
- Fiabilidad (suite de evaluacion de 665 prompts): 0 salidas vacias y 0 truncamientos de longitud en los 665 prompts.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo base de 26.000 millones de parametros en `bfloat16` requiere aproximadamente 52 GB de pesos, mas memoria para contexto y cache KV; el ejemplo de despliegue usa una unica GPU de 80 GB con `--gpu-memory-utilization 0.88`.
- GPU recomendadas: A100 80 GB o H100 80 GB para el despliegue documentado.
- GPU de consumo: no cabe en GPU de consumo con 24 GB o menos en `bfloat16` sin cuantizacion; no se documentan opciones de cuantizacion para este adaptador.
- Opciones de despliegue: vLLM (recomendado, con `--enable-lora`, `--max-lora-rank 32`, `--lora-modules prosody=parsecai/prosody`, `--reasoning-parser gemma4` y `--max-model-len 6144`) o `transformers` + `peft` con `device_map="auto"`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pangram 4.1 (correos en frio) | Pangram 4.1 (humanizacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Prosody (sobre Gemma 4 26B-A4B) | 26B totales / 4B activos | no disponible (ejemplo con 6144) | 95,0% (19/20) | 90,0% (27/30) | Apache-2.0 | Hugging Face, adaptador PEFT |
| Claude Haiku 5.5 | no disponible | no disponible | 0,0% (0/20) | no disponible | propietaria | API |
| GPT-6 Luna | no disponible | no disponible | 0,0% (0/20) | no disponible | propietaria | API |
| Qwen 3.6 35B-A3B | 35B totales / 3B activos | no disponible | 0,0% (0/20) | no disponible | no disponible | Hugging Face |
| Claude Opus 5.5 | no disponible | no disponible | no disponible | 0,0% (0/30) | propietaria | API |
| Gemini 4 Neon | no disponible | no disponible | no disponible | 0,0% (0/30) | propietaria | API |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: la auditoria `BIZ-125` reporta una tasa de alucinacion del 3,2% (4 de 125 muestras), por lo que la revision humana sigue siendo recomendable en comunicaciones sensibles.
- Idioma: el adaptador solo esta entrenado para ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no se declara de forma explicita; el ejemplo de despliegue limita `--max-model-len` a 6144, y se recomienda reservar 1024 a 1536 tokens adicionales para el canal de razonamiento.
- Licencia: Apache-2.0, pero hereda los terminos del modelo base `google/gemma-4-26B-A4B-it`, que deben revisarse antes de uso comercial.
- Efectividad frente a detectores: los resultados de Pangram 4.1 corresponden a una version concreta del detector y a conjuntos de evaluacion concretos; el rendimiento puede variar con otras versiones o dominios.
- El adaptador excluye la torre de vision, por lo que no aporta mejoras en tareas multimodales.
- No se documentan cuantizaciones del adaptador ni rendimiento en GPU de consumo.

## Enlaces
- Hugging Face: https://huggingface.co/parsecai/prosody
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Pagina del proyecto y benchmark en vivo: https://parseclab.ai/prosody/
- Salidas del benchmark: `prosody-benchmark.json` (en el repositorio de Hugging Face)
- Herramienta de auditoria factual: https://github.com/zwang-devv/humanizer-fact-audit
- Paper citado: https://arxiv.org/abs/2611.00359
- Detector Pangram: https://www.pangram.com/
