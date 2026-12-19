# uniton23/bolpay-slm-hinglish-upi

## Resumen

BolPay-IN SLM es un adaptador LoRA (PEFT) de bajo rango entrenado sobre el modelo base `Qwen/Qwen3.5-4B` por el usuario `uniton23` mediante la plataforma Adaption Labs (Adaptive Data + Tiny AutoScientist). Su proposito es convertir comandos de pago UPI, recargas, quick-commerce, taxis, recordatorios, autopagos y disputas expresados en *Hinglish* (mezcla code-mixed de hindi e ingles, a menudo con ruido de transcripcion) en un unico objeto JSON estricto con claves fijas (`action`, `intent`, `missing_slots`, `safety_flag`, `slots`), sin texto adicional ni bloques Markdown.

El modelo esta pensado como capa NLU offline delante de un motor deterministico de ejecucion de pagos que siempre exige confirmacion humana (PIN o biometria) antes de mover dinero real. Su relevancia radica en que aborda un nicho poco cubierto: el parseo estructurado y seguro de lenguaje code-mixed indio para *voice-commerce*, con politicas de seguridad embebidas (confirmacion por importe alto, autocorrecciones, negaciones, inyeccion de prompts) y un rendimiento muy superior a heuristicas regex y al modelo base sin ajustar.

El repositorio ocupa 0,2 GB e incluye unicamente el adaptador LoRA (unos 160 MB), no los pesos completos del modelo base. La licencia es Apache 2.0 y los idiomas declarados son ingles e hindi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-4B) con adaptador LoRA PEFT |
| Parametros totales | No disponible (modelo base Qwen3.5-4B; adaptador ~160 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) e hindi (hi); entrenado especificamente para Hinglish code-mixed |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango `r=32`, `lora_alpha=64` y `lora_dropout=0.05` aplicado sobre `Qwen/Qwen3.5-4B`, con modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El adaptador contiene 256 tensores LoRA y se entreno con el pipeline AutoScientist de Adaption Labs (run ID `0dc686be-7989-4de5-9125-e1e74fc661e8`).

El conjunto de entrenamiento son 6.000 filas SFT con esquema bloqueado (`bolpay_sft_train.csv`, dataset ID `56e9ca79-61ba-4d46-89cb-cfefaa8148f8`), generadas de forma programatica con cero PII real. El entrenamiento duro 3,0 epocas y 63 pasos sin lotes NaN; la perdida de entrenamiento bajo de 0,9019 a 0,00076 (minimo 0,00050 en el paso 62) y la perdida final de evaluacion fue 0,00135. El `best_win_rate` de AutoScientist frente a `Qwen/Qwen3.5-4B` sin ajustar es del 79,02 %. Los tags del repositorio mencionan tambien DPO, aunque la model card describe el entrenamiento como SFT.

Una innovacion practica destacable es la politica de seguridad codificada en el propio prompt de sistema y reforzada durante el ajuste: importes mayores o iguales a 5000 INR fuerzan `action="confirm"` con `safety_flag="high_value_confirm"`; las autocorrecciones usan el valor final con `safety_flag="self_correction"`; las negaciones o abortos y las inyecciones de prompt se rechazan con `action="reject"`; y la falta de slots criticos o su ambiguedad provoca `action="clarify"`. Ademas, el modelo normaliza numerales indios (por ejemplo, *dhai sau* = 250, *dedh hazar* = 1500, *sawa sau* = 125, *paune do hazar* = 1750) a `amount_inr` numerico.

## Capacidades

- Generacion de texto estructurado: devuelve un unico objeto JSON minificado con las claves exactas `action`, `intent`, `missing_slots`, `safety_flag` y `slots`, sin bloques de codigo ni prosa.
- Parseo de comandos en Hinglish code-mixed con ruido de transcripcion de voz.
- Extraccion de slots para pagos UPI, pago de facturas, recargas, quick-commerce, taxis, recordatorios, autopagos y disputas.
- Normalizacion de numerales indios hablados a valores numericos en INR.
- Aplicacion de politicas de seguridad: confirmacion por importe alto, autocorrecciones, negaciones o abortos, deteccion de inyeccion de prompt y peticiones de aclaracion cuando faltan slots.
- Generacion determinista recomendada (`do_sample=False`) con `enable_thinking=False` en la plantilla de chat.
- Capacidad de ejecucion completamente offline sobre el modelo base.
- No dispone de vision, audio ni tool calling nativo; el modelo es un parser de texto a JSON, no un agente.

## Casos de uso

- Capa NLU para pagos UPI por voz: el modelo recibe la transcripcion ASR de un comando como *"bhai raju ko dhai sau rupay bhej do chai ke liye"* y devuelve un JSON con `intent`, `slots` (beneficiario, importe normalizado a 250 INR, concepto) y `action`, que un motor deterministico valida antes de pedir PIN.
- Confirmacion de pagos de importe alto: cualquier transferencia igual o superior a 5000 INR se marca con `action="confirm"` y `safety_flag="high_value_confirm"`, lo que permite construir flujos de doble confirmacion sin logica ad hoc en el cliente.
- Recargas y pago de facturas en quick-commerce: el parser extrae operador, numero, importe y periodicidad de frases code-mixed y los entrega a un backend de facturacion o recarga con esquema fijo.
- Reserva de taxis y recordatorios: comandos como peticiones de cab o recordatorios con hora se traducen a slots estructurados que alimentan un planificador de tareas.
- Autopagos y gestion de disputas: el modelo identifica intenciones de configurar autopago o iniciar una disputa y devuelve los slots necesarios para abrir un ticket o programar una orden recurrente.
- Filtro de seguridad en front-end conversacional: gracias a la deteccion de inyeccion de prompt (`safety_flag="prompt_injection"`) y de negaciones (`safety_flag="negation_abort"`), puede actuar como primera barrera antes de pasar la peticion al motor de ejecucion.
- Despliegue en dispositivo: al ser un adaptador de ~160 MB sobre un modelo de 4B, puede ejecutarse en entornos con GPU de consumo o incluso CPU cuantizada, manteniendo el parseo offline sin enviar datos financieros a la nube.

## Benchmarks y rendimiento

Evaluacion sobre `test_adversarial`, un split Hinglish dificil y disjunto del entrenamiento:

| Modelo | Split | JSON% | Schema% | Intent F1 | Slot F1 | Amount EM | Safety Recall | Strict EM | Latencia media |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `naive_keyword_regex` | n=500 | 100,0 % | 100,0 % | 35,4 % | 22,9 % | 28,2 % | 0,0 % | 3,2 % | <1 ms |
| `hinglish_heuristic_v1` | n=500 | 100,0 % | 100,0 % | 36,3 % | 27,0 % | 38,8 % | 22,4 % | 4,8 % | <1 ms |
| `Qwen/Qwen3.5-4B` (stock) | n=100 | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 2.159 ms |
| **BolPay-IN Qwen3.5-4B (Adaption SFT)** | **n=200** | **99,5 %** | **89,0 %** | **74,2 %** | **85,8 %** | **91,6 %** | **77,8 %** | **56,0 %** | **670 ms** |

Desglose de errores (n=200): `wrong_intent` 46, `wrong_slot` 29, `wrong_action_or_safety` 12, `bad_json` 1. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al cargar `Qwen/Qwen3.5-4B` en `float16` con `device_map="auto"` se requiere aproximadamente el espacio de un modelo de 4B en precision media (del orden de 8-10 GB en funcion de la implementacion y del margen para KV cache).
- GPU recomendadas: no disponibles en la informacion; por tamano del modelo base, encajan GPU de consumo de gama alta (RTX 4090, RTX 3090) y GPU de datacenter (A100, H100) para mayor throughput.
- Compatibilidad con GPU de consumo: si, siempre que se disponga de VRAM suficiente para el modelo base de 4B; el adaptador LoRA anade solo ~160 MB.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en el quickstart), y en principio cualquier runtime que soporte el modelo base Qwen3.5-4B y adaptadores LoRA (vLLM, TGI, llama.cpp/Ollama tras fusionar o convertir el adaptador). No se documentan configuraciones especificas para estos runtimes.
- Latencia y throughput: latencia media de 670 ms por peticion en la evaluacion del autor (frente a 2.159 ms del modelo base sin ajustar). No se publica throughput.

Nota de carga importante: AutoScientist guardo los 256 tensores LoRA bajo `base_model.model.model.language_model.layers.*` (`Qwen3_5ForConditionalGeneration`). Si se carga con `AutoModelForCausalLM`, hay que remapear `.model.language_model.` a `.model.` en `adapter_model.safetensors` antes de llamar a `PeftModel.from_pretrained(...)`, y pasar siempre `enable_thinking=False` a `tokenizer.apply_chat_template`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Strict EM) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BolPay-IN Qwen3.5-4B (adaptador LoRA) | Base 4B + LoRA r=32 | No disponible | 56,0 % (n=200) | Apache 2.0 | Hugging Face (adaptador) |
| `Qwen/Qwen3.5-4B` (stock) | 4B | No disponible | 0,0 % (n=100) | No disponible en la informacion | Hugging Face |
| `hinglish_heuristic_v1` (regex/heuristica) | No aplica | No aplica | 4,8 % (n=500) | No disponible | No disponible |
| `naive_keyword_regex` (regex) | No aplica | No aplica | 3,2 % (n=500) | No disponible | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoria (parsers Hinglish a JSON) en la informacion proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento y evaluacion son sinteticos y generados programaticamente, con cero PII real; el rendimiento sobre transcripciones ASR reales con acentos regionales (mezclas tamil, telugu, bengali, marathi, punyabi-ingles) no esta validado.
- El modelo no esta pensado para ejecutar fondos de forma autonoma sin confirmacion humana por PIN o biometria, ni para decision de fraude en produccion sin datos ASR reales anotados por humanos.
- Riesgo de alucinacion en slots: aunque el esquema JSON es estricto, la evaluacion reporta 29 errores de slot y 46 de intencion sobre 200 casos, ademas de un 89,0 % de adherencia al esquema (es decir, un 11 % de salidas que no cumplen el esquema completo).
- Sensibilidad al prompt de sistema: la politica de seguridad depende de que se incluya el system prompt documentado; sin el, el comportamiento seguro no esta garantizado.
- Limitacion idiomatica: entrenado solo para Hinglish (en + hi); no cubre otros idiomas indios ni ingles estandar fuera del dominio UPI/comercio.
- Requiere remapeo manual de las claves del adaptador y `enable_thinking=False` para cargar correctamente; un uso ingenuo con `AutoModelForCausalLM` puede fallar.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base `Qwen/Qwen3.5-4B` tiene su propia licencia que debe verificarse por separado.
- Repositorio con 2 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/uniton23/bolpay-slm-hinglish-upi
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
