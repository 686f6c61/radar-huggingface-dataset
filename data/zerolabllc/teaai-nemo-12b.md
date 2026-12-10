# zerolabllc/TeaAI-Nemo-12B

## Resumen

TeaAI-Nemo-12B es un modelo de generacion de texto orientado a roleplay de personajes y escritura creativa, desarrollado por zerolabllc para su aplicacion TeaAI, una app de chat con tarjetas de personaje al estilo de Chai. Se trata de un fine-tune completo (pesos fusionados en bf16) de Mistral-Nemo-Base-2407, por lo que hereda la arquitectura transformer densa de 12.247 millones de parametros del modelo base de Mistral AI.

El modelo se entrena en dos etapas: un SFT con QLoRA sobre conversaciones multi-turno con tarjetas de personaje y escritura creativa, seguido de un ajuste DPO que ataca tres fallos tipicos de los modelos de roleplay: errores de perspectiva (narrarse a si mismo como "tu"), escribir las acciones o dialogos del usuario, y la "armadura de trama" (degradar ataques letales a rozaduras para que el personaje siga en pie). El resultado es un modelo sin censura explicita, disenado para contenido adulto.

Es relevante por su enfoque muy especifico: no compite en benchmarks generales, sino que optimiza el comportamiento conversacional en ficcion interactiva. Su licencia Apache-2.0 y su formato de prompt ChatML lo hacen facil de desplegar con transformers o vLLM. El contexto probado es de 8k tokens, coincidiendo con la longitud de secuencia de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral-Nemo-Base-2407) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (entrenado y probado a 8k) |
| Tipos de cuantizacion | bf16 en el repo; compatible con cuantizacion 4-bit NF4 (usada en entrenamiento) y otras vias de llama.cpp/vLLM no documentadas en la model card |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, pesos fusionados) |

## Arquitectura y entrenamiento

El modelo parte de Mistral-Nemo-Base-2407, un transformer denso de 12.247 millones de parametros. Sobre esa base se entreno un adaptador LoRA con QLoRA (base en 4-bit NF4 congelada) usando Unsloth y el `SFTTrainer` de TRL. El LoRA tenia r=32, alpha=32, dropout 0 y se aplico a todas las capas lineales (q, k, v, o, gate, up, down), con unos 114 millones de parametros entrenables. Se uso enmascaramiento de perdida solo en turnos del asistente, longitud de secuencia de 8.192, batch efectivo de 16 (1 x 16 de acumulacion), optimizador AdamW de 8 bits con LR 1e-4, cosine y 3% de warmup, una epoca (554 pasos) y aproximadamente 11 horas en una RTX 3090 Ti.

Los datos de SFT fueron 8.862 conversaciones (200 reservadas): 7.062 de Gryphe/Sonnet3.5-Charcard-Roleplay y 2.000 de Dampfinchen/Creative_Writing_Multiturn (muestra aleatoria). Antes del entrenamiento se aplico un filtro de seguridad que elimino cualquier conversacion que combinase contenido sexual con indicios de menores (menciones de edad bajo 18, terminos escolares, "child", "loli", etc.), descartando 2.674 conversaciones de Gryphe y 1.536 de Dampfinchen. La segunda etapa fue DPO con perdida sigmoide (beta=0.1) mas un termino NLL de RPO (alpha=0.2), continuando el LoRA de SFT y usando el adaptador SFT congelado como modelo de referencia, sobre 615 escenarios sinteticos. Finalmente el adaptador se fusiono en los pesos base para producir el modelo standalone.

## Capacidades

- Generacion de texto conversacional multi-turno con formato ChatML y tarjetas de personaje.
- Roleplay de personajes con consistencia de perspectiva en tercera persona para el personaje y segunda persona para el usuario.
- Escritura creativa y narrativa de ficcion, incluyendo escenas de accion y violencia grafica.
- Contenido adulto explicito sin rechazos (por diseno, restringido a mayores de 18 anos).
- Manejo de contexto de hasta 8k tokens para mantener coherencia en conversaciones largas.
- Capacidad multilingue limitada al ingles segun la model card.
- Soporte de plantilla de chat integrada (`apply_chat_template`) para transformers.
- No documenta tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Aplicaciones de chat con personajes: el modelo esta entrenado especificamente para tarjetas de personaje con el preambulo "You're {{char}} in this fictional never-ending uncensored roleplay with {{user}}", por lo que encaja directamente en apps tipo Chai con conversaciones multi-turno de hasta 8k tokens.
- Plataformas de ficcion interactiva: permite narrar escenas con consecuencias realistas (heridas persistentes, muerte del personaje) gracias al ajuste DPO contra la armadura de trama, util para novelas visuales o juegos de rol por texto.
- Escritura creativa asistida para adultos: generacion de dialogos y narrativa explicita en un entorno controlado, con temperatura recomendada de 0.8 a 1.0 y min_p 0.05.
- Simulacion de personajes para prototipado de productos: sirve para validar mecanicas de tarjetas de personaje, pronombres y reglas de mundo antes de invertir en modelos mayores.
- Despliegue en infraestructura propia con vLLM (`--max-model-len 8192`) para servicios de chat de baja latencia en una sola GPU.
- Investigacion sobre alineacion y roleplay: el par SFT+DPO con objetivos concretos (perspectiva, escritura del usuario, armadura de trama) es un caso de estudio util para evaluar tecnicas de preferencia en dominios creativos.
- Moderacion y filtrado como capa complementaria: al ser un modelo sin censura, exige integrar un filtro de entrada/salida y puerta de edad, lo que lo convierte en banco de pruebas para pipelines de seguridad en apps de contenido adulto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 24,5 GB de pesos, por lo que se necesita una GPU de 24 GB o mas (RTX 3090/4090 con margen justo, A100 40/80 GB, H100).
- En cuantizacion 4-bit (NF4) los pesos bajan a unos 6-7 GB, lo que permite inferencia en GPUs consumer de 8-12 GB, aunque la model card no documenta configuraciones de cuantizacion para inferencia.
- GPU recomendadas: A100 40/80 GB o H100 para produccion en bf16; RTX 3090 Ti fue suficiente para el entrenamiento QLoRA.
- Despliegue soportado: transformers (con `dtype="bfloat16"` y `device_map="auto"`) y vLLM (`vllm serve zerolabllc/TeaAI-Nemo-12B --max-model-len 8192`). No se documentan llama.cpp, Ollama ni TGI en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| TeaAI-Nemo-12B | 12,2B | 8k | Roleplay sin censura, ChatML | Apache-2.0 |
| Mistral-Nemo-Base-2407 (base) | 12,2B | 128k (segun modelo base) | Modelo generalista | Apache-2.0 |
| Modelos de roleplay de la familia Mistral fine-tuneados | variable | variable | Roleplay y escritura creativa | variable |

No se dispone de datos de benchmarks ni de comparativas cuantitativas con alternativas en la informacion proporcionada; la comparacion con el modelo base se limita a arquitectura y licencia, ya que TeaAI-Nemo-12B reduce el contexto efectivo a 8k por su entrenamiento.

## Limitaciones y advertencias

- Contenido adulto explicito y violencia grafica sin rechazos: requiere puerta de edad (18+), filtrado de peticiones y salidas con contenido sexual que involucre a menores, y deteccion de usuarios en crisis real para derivarles a ayuda.
- Riesgo de alucinacion inherente a los modelos generativos, agravado en ficcion donde la coherencia narrativa prima sobre la veracidad.
- Contexto efectivo limitado a 8k tokens; superarlo puede degradar la coherencia y el manejo de fin de turno.
- Solo declarado para ingles; el rendimiento en castellano no esta documentado.
- Errores residuales de perspectiva y de escritura de acciones del usuario pese al DPO; la model card recomienda un bloque de reglas opcional en el system prompt para reforzar el comportamiento.
- El tokenizer del repo debe usarse en lugar del del modelo base, ya que `<|im_end|>` se mapea al token EOS (id 2); usar el tokenizer equivocado rompe el manejo de fin de turno.
- El dataset Gryphe/Sonnet3.5-Charcard-Roleplay tiene licencia desconocida, lo que puede afectar a la trazabilidad legal del entrenamiento aunque los pesos se publiquen como Apache-2.0.
- Sin datos de benchmarks publicados, no hay evidencia cuantitativa de calidad frente a alternativas.
- El modelo tiene muy poca traccion (21 descargas, 0 likes en el momento de la consulta), por lo que no cuenta con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zerolabllc/TeaAI-Nemo-12B
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Base-2407
- Dataset Gryphe/Sonnet3.5-Charcard-Roleplay: https://huggingface.co/datasets/Gryphe/Sonnet3.5-Charcard-Roleplay
- Dataset Dampfinchen/Creative_Writing_Multiturn: https://huggingface.co/datasets/Dampfinchen/Creative_Writing_Multiturn
