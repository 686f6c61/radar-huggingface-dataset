# p2kalita/adaption_krishna_wisdom

## Resumen

`p2kalita/adaption_krishna_wisdom` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `Qwen/Qwen3.5-4B`, un transformer denso de 4.000 millones de parametros. Lo publica el usuario `p2kalita` y ha sido generado con AutoScientist, la plataforma de entrenamiento de Adaption Labs, sobre un dataset denominado `kRISHNA_wisdom` con 2.646 filas en formato chat.

El adaptador no modifica la arquitectura del modelo base: anade matrices de bajo rango (r=32, alpha=64) en los modulos de atencion y MLP (`k_proj`, `q_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), con lo que el repo ocupa apenas 0,2 GB y los pesos se guardan en FP32. El objetivo declarado es especializar al modelo en respuestas de dominio "wisdom" (crecimiento personal, medicina, familia, carrera, etc.) manteniendo intactas las capacidades generales de Qwen3.5-4B.

Es relevante como ejemplo de flujo de trabajo de adaptacion ligera y reproducible: la model card documenta la configuracion completa de hiperparametros y la distribucion del dataset, lo que facilita auditar el entrenamiento. Su utilidad practica es limitada fuera de ese nicho, y el modelo tiene cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.5-4B) + adaptador LoRA PEFT |
| Parametros totales | No disponible (adaptador LoRA con r=32 sobre un base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | Adaptador guardado en FP32; el base admite las cuantizaciones de Qwen3.5-4B (no detalladas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `other` (heredada del base Qwen3.5-4B; terminos no detallados) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El adaptador se entrena con SFT en formato chat sobre el modelo base Qwen3.5-4B, que es un transformer denso de 4B parametros. Los hiperparametros registrados en la model card son: LoRA con r=32, alpha=64, dropout 0,1, aplicado a `k_proj`, `q_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`; 5 epocas, batch size 8, learning rate 1,5e-4 con scheduler coseno (0,5 ciclos), warmup ratio 0,06, weight decay 0,01, max grad norm 1 y `train_on_inputs=false`. El entrenamiento se hizo en BF16 mixed precision con pesos maestros FP32, y el adaptador se exporta directamente desde esos maestros en FP32 sin cuantizar.

El dataset de entrenamiento tiene 2.646 filas adaptadas con una distribucion de dominios muy sesgada hacia `personal-growth` (23%), `medical` (17%) y `parenting-family` (14%), seguidas de `career-workplace` (8%), `dating` (6%) y `legal` (5%); el resto de categorias (religion, finanzas personales, educacion, cultura, etc.) aparecen con porcentajes entre 0% y 4%. No se documenta el numero de tokens totales, la composicion de prompts/respuestas ni si hubo etapas de RLHF o DPO (el metodo declarado es unicamente SFT). Tampoco se describe ninguna innovacion tecnica adicional mas alla del propio LoRA.

## Capacidades

- Generacion de texto en ingles con el estilo y dominio del dataset `kRISHNA_wisdom` (consejo personal, medicina, familia, carrera).
- Razonamiento general y codigo heredados del modelo base Qwen3.5-4B (no evaluados en la model card).
- Soporte de conversaciones multi-turno en formato chat (`data_format: chat`).
- Capacidad multilingue limitada al ingles segun el campo `language` de la model card.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documenta ninguna capacidad especial adicional.

## Casos de uso

- Asistente de consejo personal en ingles: el adaptador esta especializado en el dominio `personal-growth` (23% del dataset) y puede usarse como chatbot de orientacion con el modelo base Qwen3.5-4B, aplicando el adaptador mediante `merge_and_unload()` para reducir latencia en inferencia.
- Generacion de respuestas de acompanamiento en salud y bienestar: el 17% del dataset cubre `medical`, por lo que el adaptador puede emplearse en prototipos de orientacion no diagnostica, siempre con revision humana y avisos legales.
- Soporte a familias y crianza: el 14% del dataset es `parenting-family`, adecuado para asistentes conversacionales de orientacion educativa en entornos controlados.
- Prototipos de coaching laboral: el 8% de `career-workplace` permite generar borradores de consejo profesional, aunque el volumen de datos es bajo y conviene validar con evaluacion propia.
- Investigacion sobre adaptacion ligera: el repo sirve como referencia reproducible de un pipeline SFT+LoRA con hiperparametros completos y distribucion de datos documentada, util para comparar metodologias de fine-tuning.
- Evaluacion de seguridad de adaptadores: al ser un adaptador pequeno y con dataset sesgado, es un caso de estudio para medir deriva de comportamiento respecto al base en dominios sensibles (medico, legal, religion).
- Generacion de contenido editorial en ingles: el 2% de `writing-editing-communication` permite usarlo como apoyo para borradores, aunque la cobertura es marginal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una evaluacion en un conjunto de test held-out in-distribution y en un test de dominio mas amplio para medir generalizacion, con graficos de `training-metrics.png` y `win-rates.png`, pero no se proporcionan cifras numericas ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador FP32 ocupa ~0,2 GB; el modelo base Qwen3.5-4B en BF16 requiere aproximadamente 8-10 GB de VRAM, y en cuantizacion 4-bit alrededor de 3-4 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: A100, H100 o L40S para inferencia en BF16 con contexto largo; RTX 4090 (24 GB) suficiente para BF16; RTX 3090/4080 (16-24 GB) viables con cuantizacion.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o mas en BF16, y en 8-12 GB con cuantizacion 4-bit del base.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card con `merge_and_unload()`), vLLM, TGI y llama.cpp/Ollama tras convertir el modelo fusionado a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del adaptador para comparar con alternativas. A nivel estructural, se puede contrastar con el propio modelo base y con otros adaptadores LoRA de la misma familia:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `p2kalita/adaption_krishna_wisdom` | LoRA r=32 sobre Qwen3.5-4B | No disponible | Sin benchmarks publicados | `other` | Hugging Face, 0 descargas |
| `Qwen/Qwen3.5-4B` (base) | 4B densos | No disponible en la informacion | Benchmarks del base no incluidos | Qwen (terminos propios) | Hugging Face |
| Otros adaptadores LoRA sobre Qwen3.5-4B | Variables | Heredado del base | No disponible | Segun autor | Hugging Face |

No se identifican en la informacion proporcionada modelos comparables adicionales con datos verificables.

## Limitaciones y advertencias

- Sesgo de dominio: el dataset esta fuertemente concentrado en `personal-growth`, `medical` y `parenting-family` (54% combinado), lo que puede degradar el comportamiento en el resto de categorias con cobertura cercana a 0%.
- Riesgo de alucinacion: al ser un adaptador SFT sobre datos de consejo en dominios sensibles (medico, legal, finanzas), puede generar recomendaciones plausibles pero incorrectas; no hay evaluacion de seguridad publicada.
- Idioma: solo ingles segun el campo `language`; el rendimiento en castellano no esta documentado.
- Contexto: la longitud de contexto no se especifica en la model card; depende del modelo base y de la configuracion de inferencia.
- Licencia: `other`, heredada de Qwen3.5-4B; no se detallan restricciones de uso comercial, por lo que hay que consultar los terminos del base antes de desplegar en produccion.
- Precision: el adaptador se guarda en FP32, lo que anade ~0,2 GB frente a una version BF16; no es un problema de memoria pero si de eficiencia en carga.
- Madurez: 0 descargas y 0 likes, creado y actualizado el mismo dia (2026-12-19), sin senales de mantenimiento ni comunidad.
- Evaluacion: los graficos de metricas y win rates no incluyen cifras en texto, lo que impide verificar la mejora frente al base.

## Enlaces

- Hugging Face: https://huggingface.co/p2kalita/adaption_krishna_wisdom
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma de entrenamiento (Adaption Labs): https://adaptionlabs.ai
