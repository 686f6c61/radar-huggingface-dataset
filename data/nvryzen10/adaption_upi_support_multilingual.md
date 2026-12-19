# NVRyzen10/adaption_upi_support_multilingual

## Resumen

`adaption_upi_support_multilingual` es un adaptador LoRA (PEFT) desarrollado por el usuario NVRyzen10 sobre el modelo base Qwen/Qwen3.5-4B. Se ha entrenado mediante fine-tuning supervisado (SFT) con la plataforma AutoScientist de Adaption Labs sobre un conjunto de datos de 11.599 filas orientado a soporte de UPI (sistema de pagos instantaneos indio) y dominios relacionados, con un sesgo marcado hacia finanzas personales (64% de los datos).

El adaptador esta especializado en conversaciones multilingues en ingles, hindi y tamil, y su proposito es mejorar el rendimiento del modelo base en tareas de atencion y soporte financiero, particularmente en el contexto de pagos UPI. No es un modelo autonomo: requiere cargarse sobre Qwen/Qwen3.5-4B y, opcionalmente, fusionarse con los pesos base para inferencia.

Su relevancia radica en ser un ejemplo de adaptacion ligera y de bajo coste (repo de 0,2 GB, LoRA con r=32) para verticalizar un modelo generalista de 4B parametros hacia un dominio concreto y multilingue, con un win rate reportado del 24% frente al modelo base en el dominio de finanzas personales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantizacion | Adaptador guardado en FP32; entrenamiento en BF16 mixed precision. El base admite cuantizacion segun el ecosistema Qwen |
| Idiomas soportados | Ingles (en), hindi (hi), tamil (ta) |
| Licencia | other (heredada del modelo base; consultar terminos de Qwen) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se ha entrenado con SFT sobre Qwen/Qwen3.5-4B usando LoRA con rango 32, alpha 64 y dropout 0. Los modulos entrenables son `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`, es decir, las proyecciones de atencion y de la MLP. Los hiperparametros incluyen learning rate de 1e-5, scheduler coseno con 0,5 ciclos, warmup ratio de 0,06, weight decay de 0,01, 4 epocas, `max_grad_norm` de 1 y `train_on_inputs` desactivado. Los pesos entrenables se mantienen como master weights en FP32 y el adaptador se guarda en FP32 sin cuantizacion.

El conjunto de entrenamiento consta de 11.599 filas en formato chat con la siguiente distribucion por dominio: finanzas personales (64%), negocio corporativo (20%), tecnologia (5%), gobernanza (3%), legal (2%), how-to (2%), escritura-edicion-comunicacion (2%), cultura (1%), ciencia (1%), carrera-entorno laboral (1%) y educacion academica (1%). La evaluacion se realizo sobre un conjunto de test held-out in-distribution y un conjunto de test especifico de dominio mas amplio para medir generalizacion; solo se reporta un win rate del 24% frente al modelo base en el dominio de finanzas personales. No se detalla si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles, hindi y tamil, con especializacion en soporte de pagos UPI y finanzas personales.
- Razonamiento y respuesta en dominios secundarios presentes en el dataset: negocio corporativo, tecnologia, legal, gobernanza, educacion y carrera profesional.
- Soporte de conversaciones multi-turno en formato chat (el dataset de entrenamiento usa `data_format: chat`).
- Capacidades heredadas del modelo base Qwen/Qwen3.5-4B (generacion, codigo, matematicas, tool calling, agentes), aunque el adaptador no las refuerza ni las documenta de forma especifica.
- Capacidad multilingue limitada a los tres idiomas declarados (en, hi, ta); no se garantiza cobertura de otros idiomas.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking) en la informacion disponible.

## Casos de uso

- Atencion al cliente para pagos UPI: el adaptador puede gestionar conversaciones multi-turno en hindi, tamil e ingles sobre transferencias, reembolsos y estado de transacciones, aprovechando el sesgo del dataset hacia finanzas personales (64%) y el contexto heredado del modelo base.
- Asistente de soporte financiero en banca movil: integrado en una app de banca, el modelo puede responder dudas sobre comisiones, limites y procedimientos UPI en los tres idiomas soportados, con un win rate del 24% frente al base en finanzas personales.
- Chatbot de onboarding para comercios: ayuda a pequenos comercios a configurar y entender la aceptacion de pagos UPI, cubriendo el 20% del dataset dedicado a negocio corporativo.
- Soporte tecnico de primer nivel: responde incidencias relacionadas con la app o el sistema de pagos (5% del dataset de tecnologia) y escala casos complejos a agentes humanos.
- Generacion de respuestas de compliance y legal: para consultas basicas sobre normativa de pagos y gobernanza (3% y 2% del dataset), con la advertencia de que no sustituye asesoramiento legal profesional.
- Fine-tuning adicional o destilacion: al ser un adaptador LoRA ligero (0,2 GB), puede servir como punto de partida para adaptaciones posteriores en dominios financieros multilingues sin reentrenar el modelo base.
- Evaluacion de tecnicas de adaptacion: util como caso de estudio reproducible de AutoScientist y LoRA sobre Qwen3.5-4B para investigadores que comparen metodos de SFT.

## Benchmarks y rendimiento

| Dominio | Win rate vs. modelo base |
|---|---|
| personal-finance | 24% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion es el win rate del 24% frente al modelo base en el dominio de finanzas personales sobre un conjunto de test held-out.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa aproximadamente 0,2 GB en FP32; el modelo base Qwen/Qwen3.5-4B requiere en torno a 8-9 GB en BF16/FP16, unos 4-5 GB en cuantizacion de 4 bits y unos 2,5-3 GB en 4 bits con cuantizacion agresiva (estimaciones orientativas, no confirmadas en la informacion disponible).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con throughput alto; RTX 4090, RTX 3090 o RTX A6000 para inferencia en BF16; GPUs consumer de 8-12 GB (RTX 4070, RTX 3060 12GB) para cuantizacion 4 bits.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas con cuantizacion, y en 16-24 GB en BF16.
- Opciones de despliegue: transformers + PEFT (con `merge_and_unload()` para fusionar el adaptador), vLLM (tras fusionar pesos), llama.cpp/Ollama (requiere convertir el modelo fusionado a GGUF), TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_upi_support_multilingual (LoRA sobre Qwen3.5-4B) | 4B base + LoRA r=32 | No disponible | UPI y finanzas multilingue (en, hi, ta) | other | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | Generalista | Qwen (consultar) | Hugging Face |
| Otros adaptadores LoRA sobre Qwen3.5-4B | 4B base + LoRA | No disponible | Variable segun dataset | Variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la informacion proporcionada. La comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgo de dominio: el 64% del dataset corresponde a finanzas personales, por lo que el rendimiento fuera de ese ambito (legal, ciencia, cultura, etc.) es marginal y puede degradarse respecto al modelo base.
- Riesgo de alucinacion: como cualquier modelo de 4B, puede generar informacion incorrecta sobre procedimientos de pago, comisiones o normativa; no debe usarse como fuente de verdad sin verificacion.
- Cobertura linguistica limitada: solo se declaran en, hi y ta; el comportamiento en otros idiomas no esta garantizado.
- Licencia "other": hereda las restricciones del modelo base Qwen/Qwen3.5-4B; es imprescindible revisar los terminos de Qwen antes de uso comercial.
- Dependencia del modelo base: el adaptador no funciona de forma autonoma; requiere cargar Qwen/Qwen3.5-4B y, para produccion, fusionar los pesos.
- Repositorio sin descargas ni likes (0/0) y creado en diciembre de 2026: no hay evidencia de validacion por la comunidad ni de mantenimiento.
- Evaluacion limitada: solo se reporta un win rate del 24% en un dominio; no hay benchmarks estandar ni evaluacion de seguridad.
- No se documenta el contexto maximo efectivo tras el fine-tuning; el adaptador puede degradar el rendimiento del base en tareas generales no vistas durante el SFT.

## Enlaces

- Hugging Face: https://huggingface.co/NVRyzen10/adaption_upi_support_multilingual
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaption Labs: https://adaptionlabs.ai
