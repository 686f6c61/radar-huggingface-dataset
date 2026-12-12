# swaggerlatino/dpdp-shield-qwen3.5-2b-lora-v1

## Resumen

DPDP-Shield v1 es un adaptador LoRA sobre Qwen/Qwen3.5-2B, desarrollado por el usuario swaggerlatino, especializado en la extraccion de datos personales de India (PII) en textos con mezcla de ingles, hindi e hinglish. El modelo recibe un texto y devuelve una lista JSON corta con los elementos personales detectados, empleando etiquetas como AADHAAR, PAN, PHONE, EMAIL, UPI, ACCOUNT, CARD, OTP, NAME, ADDRESS, DOB, CVV y EXPIRY. Es relevante para equipos que necesitan cumplir con la normativa india DPDP (Digital Personal Data Protection Act) y que trabajan con texto real de atencion al cliente, tickets y registros en hinglish o devanagari.

El adaptador no se plantea como un detector autonomo, sino como una pieza dentro de un pipeline hibrido: las reglas y validadores de checksum (Verhoeff, Luhn, patron PAN) resuelven los identificadores estructurados y el modelo aporta valor en nombres, direcciones y fechas de nacimiento, ademas de desempatar numeros que las reglas no pueden decidir. Este diseno reduce falsos positivos y limita el riesgo de que el modelo reescriba caracteres no personales.

El modelo base Qwen3.5-2B es un transformer de 2.000 millones de parametros con capacidades multimodales (la model card usa `AutoModelForImageTextToText`), y el adaptador anade unos 0,1 GB de pesos LoRA con r=32 y alpha=64 sobre todas las proyecciones de atencion y MLP. La licencia Apache 2.0 facilita su integracion comercial, aunque el autor advierte explicitamente de que no debe usarse como unica salvaguarda de cumplimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer Qwen3.5-2B (atencion y MLP) |
| Parametros totales | 2.000 millones (modelo base) + adaptador LoRA (~0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite las cuantizaciones habituales de Qwen3.5-2B) |
| Idiomas soportados | en, hi (con textos hinglish y devanagari) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena con PEFT/LoRA sobre Qwen3.5-2B, con rango r=32, alpha=64 y modulos objetivo en todas las proyecciones de atencion y MLP. El modelo base es un transformer de 2.000 millones de parametros con capacidad multimodal (procesa texto e imagenes a traves de `AutoModelForImageTextToText`), aunque el adaptador esta especializado unicamente en extraccion de PII textual. La inferencia recomendada es greedy (temperatura 0) con `max_new_tokens=128` y `enable_thinking=False`.

El entrenamiento se realizo con la herramienta Adaption AutoScientist en formato de instrucciones, con 3 iteraciones y aproximadamente 105 minutos. El conjunto de datos es el DPDP-Shield Hinglish PII training set, compuesto por 12.979 filas sinteticas generadas a partir de 1.635 plantillas escritas con Adaption Invent y rellenadas localmente con datos falsos que pasan los checksums correspondientes. El autor indica que una version v2 con 35.176 filas y 2.793 plantillas mas dificiles obtuvo peores resultados en el conjunto de test, por lo que se publica y sirve la v1. El juez interno de Adaption otorgo un win rate del 55,0% frente al modelo base, metrica que el propio autor advierte que no equivale a la precision del sistema.

## Capacidades

- Extraccion de PII en formato JSON con etiquetas predefinidas: AADHAAR, PAN, PHONE, EMAIL, UPI, ACCOUNT, CARD, OTP, NAME, ADDRESS, DOB, CVV y EXPIRY.
- Deteccion en textos mixtos hinglish, hindi en devanagari e ingles.
- Discriminacion de numeros senuelo: el ejemplo de la model card muestra un order ID que pasa el checksum de Aadhaar y que el modelo correctamente omite.
- Salida estructurada y corta (lista JSON), apta para post-procesado programatico.
- No reescribe el texto original: los elementos devueltos deben aparecer literalmente en la entrada, lo que permite validacion exacta por codigo.
- Capacidad de desempate sobre numeros que las reglas no pueden clasificar.
- No soporta tool calling ni razonamiento multi-paso de forma nativa; es un modelo de tarea unica.
- Cobertura limitada a hindi como unica lengua indic; no maneja numeros escritos con palabras.

## Casos de uso

- Redaccion de PII en tickets de soporte: el adaptador se ejecuta junto a regex y validadores para enmascarar Aadhaar, PAN, telefonos y correos antes de almacenar o enviar tickets a sistemas externos, con verificacion exacta de que el texto devuelto aparece en la entrada.
- Cumplimiento DPDP en atencion al cliente: integrado en un gateway compatible con OpenAI, permite que los agentes conversacionales operen sobre texto ya saneado, reduciendo la exposicion de datos personales en logs y trazas.
- Deteccion de nombres y direcciones en hinglish: alli donde las reglas fallan, el modelo aporta la clasificacion de NAME y ADDRESS, que en el benchmark conjunto dejan solo un 6,3% y un 1,9% de valores visibles respectivamente.
- Saneado de registros y logs de aplicaciones: ejecutado en batch sobre lineas de log, filtra OTP, CVV, EXPIRY y numeros de tarjeta antes de enviarlos a sistemas de observabilidad.
- Preprocesado para pipelines de analitica: la salida JSON permite tokenizar y anonimizar campos personales de forma determinista, manteniendo intactos los caracteres no personales (98,5% de texto intacto en el benchmark).
- Filtro previo en aplicaciones de escritorio: el proyecto DPDP-Shield incluye una app de escritorio y un playground que sirven el adaptador en GPU y recurren a las reglas tras 8 segundos si el modelo no responde.
- Evaluacion de proveedores de privacidad: sirve como referencia para comparar con OpenAI privacy filter o Presidio + reconocedores de India en terminos de valores dejados visibles y senuelos ocultos.

## Benchmarks y rendimiento

Resultados del benchmark congelado de PII en hinglish del proyecto (300 textos, 698 valores plantados, 324 senuelos, nunca usados en entrenamiento), extraidos de `ml/eval.py` y `data/results.json`:

| Sistema | Valores visibles | Senuelos ocultos | Texto intacto | Latencia p50 |
|---|---|---|---|---|
| Reglas + este adaptador (L4 GPU, HTTP) | 2,4% | 9,9% | 98,5% | 3,6 s |
| Este adaptador solo | 6,5% | 1,5% | 99,8% | 3,0 s |
| Qwen3.5-2B sin fine-tuning | 100% | 0% | 100% | 6,1 s |
| Solo reglas | 42,5% | 8,3% | 98,7% | <1 ms |
| OpenAI privacy filter (CPU) | 12,0% | 88,3% | 80,9% | 231 ms |
| Presidio + reconocedores India (CPU) | 33,8% | 54,9% | 80,2% | 9 ms |

Desglose por etiqueta del sistema Reglas + adaptador (porcentaje de valores que quedan visibles): NAME 6,3%, PHONE 2,6%, ADDRESS 1,9%, EXPIRY 6,7%; el resto de etiquetas, 0%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 2.000 millones en bfloat16 requiere aproximadamente 4-5 GB; con cuantizacion de 8 bits baja a unos 2,5 GB y en 4 bits a unos 1,5 GB. El adaptador anade ~0,1 GB y puede fusionarse con `merge_and_unload()`.
- GPU recomendadas: L4 (usada en el endpoint del proyecto), A10G, A100 y H100 para despliegues concurrentes; RTX 4090, RTX 3090, RTX 4070 Ti o superiores para uso en consumer.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16, y en 6 GB con cuantizacion de 8 bits.
- Opciones de despliegue: transformers + PEFT (referencia oficial), vLLM con soporte de adaptadores LoRA, TGI, llama.cpp y Ollama tras convertir el modelo fusionado a GGUF. El proyecto original sirve el adaptador en Modal (`deploy/modal_app.py`) con un gateway compatible con OpenAI.
- Latencia y throughput: p50 de 3,0 s para el adaptador solo y 3,6 s con reglas en L4 via HTTP, con `max_new_tokens=128` y decodificacion greedy. En CPU la latencia es alta y el proyecto recurre a las reglas tras 8 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DPDP-Shield v1 (este) | 2B + LoRA | no disponible | Extraccion PII India (hinglish, hindi) | apache-2.0 | Hugging Face |
| Qwen3.5-2B base | 2B | no disponible | Modelo generalista multimodal | no disponible en la informacion | Hugging Face |
| OpenAI privacy filter | no disponible | no disponible | Filtro de privacidad general | propietaria | API |
| Presidio + reconocedores India | no aplica (reglas) | no aplica | Reglas y NER para PII | MIT (Presidio) | open source |

Frente al modelo base, el adaptador reduce los valores visibles del 100% al 6,5% en solitario y al 2,4% combinado con reglas, a costa de una latencia de 3-4 s. Frente a OpenAI privacy filter, deja menos valores visibles (2,4% frente a 12,0%) y preserva mucho mejor el texto (98,5% frente a 80,9%), aunque es mas lento. Frente a Presidio, mejora sustancialmente la deteccion en hinglish y devanagari, pero requiere GPU para una latencia aceptable.

## Limitaciones y advertencias

- El autor advierte explicitamente de que es una ayuda a la deteccion, no una herramienta de cumplimiento; no debe ser la unica salvaguarda.
- Es lento en CPU; el proyecto lo sirve en GPU y recurre a las reglas tras 8 segundos.
- Pierde algunos nombres (6,3% visibles con reglas) y trunca algunas direcciones.
- Solo cubre hindi como lengua indic; no maneja numeros escritos con palabras.
- Entrenado unicamente con texto sintetico generado por LLM, mas limpio que tickets y logs reales, lo que puede provocar degradacion en dominios reales.
- Riesgo de alucinacion mitigado por el diseno: el codigo solo conserva elementos cuya `text` aparece exactamente en la entrada y que pasan los validadores, pero el adaptador por si solo no garantiza esta verificacion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B debe verificarse por separado.
- El adaptador se entreno contra una arquitectura publicada como Qwen/Qwen3.5-2B cuya configuracion referencia un mirror (`togethercomputer/Qwen3.5-2B`), lo que puede afectar a la reproducibilidad exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swaggerlatino/dpdp-shield-qwen3.5-2b-lora-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del proyecto DPDP-Shield: https://github.com/devesh-narang/Hackathon-project
- Mirror del modelo base referenciado en la config: https://huggingface.co/togethercomputer/Qwen3.5-2B
