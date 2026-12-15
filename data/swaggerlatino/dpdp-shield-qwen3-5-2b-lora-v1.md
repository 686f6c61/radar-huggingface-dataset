# swaggerlatino/dpdp-shield-qwen3.5-2b-lora-v1

## Resumen

obscura-india v1 es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3.5-2B (2.000 millones de parametros, arquitectura transformer) que detecta y extrae datos personales de texto en hinglish (mezcla de hindi e ingles) y devanagari. Lo desarrolla el usuario swaggerlatino como componente del proyecto obscura-india, un sistema de anonimizacion de PII orientado al cumplimiento de la normativa india de proteccion de datos (DPDP Act). El adaptador devuelve una lista JSON corta con los fragmentos sensibles encontrados y su etiqueta de tipo.

Su relevancia radica en el enfoque hibrido: el modelo no sustituye a las reglas deterministas, sino que las complementa. Las expresiones regulares y los validadores de checksum (Verhoeff, Luhn, patron PAN) detectan identificadores estructurados, mientras que el adaptador decide sobre entidades no estructuradas como nombres, direcciones y fechas de nacimiento. Esta combinacion reduce el porcentaje de valores sensibles que quedan visibles al 2,9% en el benchmark propio del proyecto, frente al 42,5% de las reglas solas.

El adaptador ocupa 0,1 GB, se distribuye en formato safetensors con licencia Apache 2.0 y esta pensado para ejecutarse junto a un pipeline de validacion que verifica que cada fragmento devuelto aparece literalmente en el texto de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-2B) con adaptador LoRA (r=32, alpha=64, todas las proyecciones de atencion y MLP) |
| Parametros totales | 2.000 millones (modelo base); adaptador LoRA de 0,1 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el ejemplo usa bfloat16) |
| Idiomas soportados | Ingles (en) e hindi (hi), incluyendo hinglish y devanagari |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parametros. El LoRA tiene rango 32 y alpha 64, y se aplica a todas las proyecciones de atencion y MLP del modelo base. El entrenamiento se realizo con AutoScientist de Adaption en formato de instrucciones, con 3 iteraciones y una duracion aproximada de 105 minutos. Segun la model card, el juez propio de Adaption otorgo un win rate del 55,0% frente al modelo base, aunque el autor aclara que esa es una medida de Adaption y no la precision del modelo.

Los datos de entrenamiento proceden del conjunto sintetico Hinglish PII de obscura-india: 12.979 filas generadas a partir de 1.635 plantillas escritas con Adaption Invent y rellenadas localmente con valores falsos que pasan los checksums correspondientes. Se subieron en bruto para que las etiquetas no fuesen reescritas. El autor indica que una version v2 entrenada con 35.176 filas y 2.793 plantillas mas dificiles obtuvo peores resultados en el conjunto de test, por lo que se publico y sirve la v1. Las etiquetas cubiertas son AADHAAR, PAN, PHONE, EMAIL, UPI, ACCOUNT, CARD, OTP, NAME, ADDRESS, DOB, CVV y EXPIRY.

## Capacidades

- Extraccion de PII en texto hinglish y devanagari, devolviendo una lista JSON con pares `type` y `text`.
- Deteccion de identificadores estructurados indios: AADHAAR, PAN, PHONE, EMAIL, UPI, ACCOUNT, CARD, OTP, CVV y EXPIRY.
- Deteccion de entidades no estructuradas: NAME, ADDRESS y DOB.
- Discriminacion de senuelos: en el ejemplo de la model card, un ID de pedido que pasa el checksum de Aadhaar no se lista.
- No reescribe el texto de entrada: solo devuelve fragmentos literales, lo que permite validacion posterior por coincidencia exacta.
- Modo de generacion sin razonamiento (enable_thinking=False en el ejemplo) y decodificacion greedy con max_new_tokens=128.
- Capacidades multilingues limitadas a ingles e hindi (incluido hinglish).
- No se documentan capacidades de vision, audio, tool calling ni agentes.

## Casos de uso

- Anonimizacion previa al envio a modelos externos: el adaptador se ejecuta junto a reglas y checksums para enmascarar PII antes de pasar un ticket o log a un LLM de terceros, reduciendo el riesgo de fuga de datos personales.
- Cumplimiento de la DPDP Act india en pipelines de datos: integrado en un gateway compatible con OpenAI, permite auditar y redactar identificadores indios en flujos de atencion al cliente o back-office.
- Redaccion de registros de soporte: los logs de tickets en hinglish contienen nombres, telefonos y direcciones; el modelo extrae esos fragmentos para sustituirlos por marcadores antes de almacenarlos o compartirlos.
- Validacion de formularios y documentos: combinado con reglas, verifica que los identificadores introducidos por un usuario (Aadhaar, PAN, telefono) tienen formato valido y detecta datos sensibles adicionales en campos de texto libre.
- Enmascarado en aplicaciones de escritorio: el proyecto obscura-india incluye una app de escritorio que usa el adaptador en local para redactar texto antes de copiarlo o enviarlo.
- Filtrado de datos en entornos de pruebas: al generar conjuntos sinteticos con PII realista, el modelo permite comprobar que los datos plantados se detectan correctamente y que los senuelos no se marcan como sensibles.
- Preprocesado para analitica: antes de indexar conversaciones o correos en un motor de busqueda, el adaptador identifica y permite redactar nombres, direcciones y fechas de nacimiento que las reglas no cubren.

## Benchmarks y rendimiento

Los datos provienen del benchmark congelado de Hinglish PII del proyecto: 300 textos, 698 valores plantados y 324 senuelos, nunca usados en entrenamiento. Las cifras proceden de `ml/eval.py` (`data/results.json`).

| Sistema | Valores visibles | Senuelos ocultos | Texto intacto | Latencia p50 |
|---|---|---|---|---|
| Reglas + este adaptador (GPU L4, HTTP) | 2,9% | 6,5% | 99,0% | 3,0 s |
| Este adaptador solo | 6,5% | 1,5% | 99,8% | 2,9 s |
| Qwen3.5-2B sin ajustar | 100% | 0% | 100% | 6,1 s |
| Solo reglas | 42,5% | 4,9% | 99,2% | <1 ms |
| Filtro de privacidad de OpenAI (CPU) | 12,0% | 88,3% | 80,9% | 231 ms |
| Presidio + reconocedores de India (CPU) | 33,8% | 54,9% | 80,2% | 9 ms |

Con las reglas, los valores visibles por etiqueta son: NAME 6,3%, PHONE 2,6%, ADDRESS 1,9%, EXPIRY 6,7%; el resto de etiquetas, 0%.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base tiene 2.000 millones de parametros y el ejemplo usa bfloat16, lo que situa la inferencia en torno a 4-5 GB de VRAM.
- GPU recomendadas: el proyecto sirve el modelo en una GPU L4 (latencia p50 de 3,0 s por peticion HTTP). Tambien cabe en GPUs de consumo con suficiente VRAM.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM en bfloat16 o cuantizado; no se documentan cuantizaciones especificas.
- Opciones de despliegue: PEFT + transformers (ejemplo oficial), gateway compatible con OpenAI del proyecto obscura-india, despliegue en Modal (`deploy/modal_app.py`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 3,0 s p50 con reglas + adaptador en L4 via HTTP; 2,9 s p50 con el adaptador solo; 6,1 s p50 con el modelo base sin ajustar. En CPU es lento y el proyecto cae a las reglas tras 8 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (valores visibles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| obscura-india v1 (LoRA sobre Qwen3.5-2B) | 2.000 M | No disponible | 2,9% con reglas; 6,5% solo | Apache 2.0 | Hugging Face (14 descargas) |
| Qwen3.5-2B sin ajustar | 2.000 M | No disponible | 100% | Apache 2.0 | Hugging Face |
| Filtro de privacidad de OpenAI | No disponible | No disponible | 12,0% | No disponible | No disponible |
| Presidio + reconocedores de India | No disponible | No disponible | 33,8% | No disponible | No disponible |

La comparativa se limita a los sistemas medidos en el benchmark del proyecto; no se dispone de datos de otros adaptadores de PII comparables.

## Limitaciones y advertencias

- Es lento en CPU; el proyecto lo sirve en GPU y recurre a las reglas si supera los 8 s.
- Se le escapan algunos nombres (6,3% visibles incluso con reglas) y corta algunas direcciones antes de tiempo.
- El hindi es el unico idioma indico cubierto; no maneja numeros escritos en palabras.
- Entrenado solo con texto sintetico generado por LLM, mas limpio que tickets y logs reales, por lo que puede degradarse en produccion.
- Es una ayuda a la deteccion, no una herramienta de cumplimiento; no debe usarse como unica salvaguarda.
- La model card advierte explicitamente de que debe ejecutarse junto a reglas, nunca solo, y de que no se debe confiar en su salida tal cual: el codigo debe verificar coincidencia exacta y validadores de checksum.
- El adaptador fue entrenado contra la arquitectura publicada como Qwen/Qwen3.5-2B, cuyo config nombra un espejo (togethercomputer/Qwen3.5-2B).
- No se documentan sesgos concretos ni riesgo de alucinacion medido; el diseno de coincidencia exacta mitiga la reescritura del texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el proyecto recomienda validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/swaggerlatino/dpdp-shield-qwen3.5-2b-lora-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del proyecto: https://github.com/devesh-narang/obscura-india
- Demo en vivo: https://obscura-india.onrender.com
