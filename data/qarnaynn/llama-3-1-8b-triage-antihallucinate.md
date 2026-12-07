# qarnaynn/Llama-3.1-8B-triage-AntiHallucinate

## Resumen

Llama-3.1-8B-triage-AntiHallucinate es un adaptador LoRA (PEFT) construido sobre `unsloth/Llama-3.1-8B-Instruct` y publicado por el equipo Anti-Hallucinate (Zulqarnain `qarnaynn` y Haziq Zulkifli). Su funcion es muy concreta: recibe un unico mensaje de cliente de una tienda online malasia y devuelve exclusivamente un objeto JSON con tres campos (`category`, `urgency`, `needs_human`), sin texto adicional. El modelo base es un transformer decoder-only de 8.000 millones de parametros en su version Instruct; el adaptador anade un delta LoRA de rango 32 sobre las capas del modelo, con un repositorio de solo 0,4 GB.

El interes del modelo no reside en su tamano ni en una arquitectura novedosa, sino en el enfoque de evaluacion y en el objetivo declarado de eliminar alucinaciones en la salida estructurada: el modelo pasa del 9% al 99% de respuestas "solo JSON" respecto al modelo base sin ajustar, y del 31% al 84% de acierto en las tres etiquetas simultaneamente sobre un conjunto de 100 mensajes de prueba (24 estandar y 76 dificiles). Es un ejemplo practico de adaptacion de bajo coste (1.932 ejemplos, 3 epocas, LoRA de 16 bits en Unsloth) para una tarea de triaje de soporte al cliente.

Se trata de un artefacto de investigacion academica publicado como adaptador, no de un modelo generalista. Su ambito linguistico declarado es ingles, bahasa malasia y manglish, y su licencia hereda la Llama 3.1 Community License. Para produccion real requeriria fusion con el modelo base, validacion adicional y supervision humana, tal como advierte el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA (PEFT) |
| Parametros totales | 8.000 millones (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens durante el entrenamiento (el modelo base soporta hasta 131.072) |
| Tipos de cuantizacion | 4 bits (carga recomendada con `load_in_4bit=True`); el adaptador se publica en 16 bits |
| Idiomas soportados | Ingles, bahasa malasia y manglish (segun model card; los metadatos de HF no listan idiomas) |
| Licencia | Llama 3.1 Community License + Acceptable Use Policy |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en safetensors |
| Tamano del repositorio | 0,4 GB |
| Libreria | PEFT (entrenado con Unsloth) |
| Modelo base | unsloth/Llama-3.1-8B-Instruct |
| Descargas / likes | 55 / 1 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.1 8B Instruct, un transformer decoder-only con atencion por grupos (GQA) y RoPE. El ajuste es un LoRA de 16 bits con rango 32 y alpha 32, entrenado en Unsloth Studio durante 3 epocas, con learning rate 0,0001, tamano de lote efectivo de 8 (2 x 4 de acumulacion), longitud maxima de 1.024 tokens y semilla 3407. La perdida se calcula unicamente sobre la respuesta del asistente, lo que concentra el aprendizaje en el formato JSON de salida. El autor justifica el uso de LoRA por el reducido tamano del conjunto de datos (unos 2.000 ejemplos) y por generar un adaptador ligero y facil de distribuir.

El conjunto de entrenamiento consta de 1.932 ejemplos en ingles, bahasa malasia y manglish, con deduplicacion y eliminacion de filas cercanas a los mensajes de prueba para evitar fuga de datos. La innovacion tecnica no esta en la arquitectura sino en el diseno de la tarea: salida estrictamente estructurada (JSON con tres campos cerrados), prompt de sistema fijo, temperatura 0 y evaluacion estricta (acierto solo si los tres campos coinciden). No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre pares instruccion-respuesta.

## Capacidades

- Clasificacion de mensajes de cliente en seis categorias cerradas: delivery, refund_return, product_fault, payment_billing, account_access y general_enquiry.
- Asignacion de urgencia en tres niveles: low, medium, high.
- Deteccion de necesidad de intervencion humana (`needs_human`: true/false), con recall del 96%.
- Salida estrictamente en JSON, sin texto conversacional adicional (99% de cumplimiento en el conjunto de prueba).
- Comprension de mensajes multilingues en ingles, bahasa malasia y manglish, incluido codigo mezclado.
- No soporta tool calling ni function calling de forma nativa mas alla del formato JSON de salida.
- No dispone de modo de razonamiento explicito ni de etiquetas think.
- No tiene capacidades de vision, audio ni generacion de codigo como tarea entrenada.
- No esta disenado para conversacion multi-turno: procesa un unico mensaje por invocacion.

## Casos de uso

- Triaje automatico en mesa de ayuda de comercio electronico: cada ticket entrante se clasifica en una de las seis categorias y se enruta al equipo correspondiente (logistica, devoluciones, pagos), reduciendo el tiempo de primera respuesta.
- Priorizacion de colas de soporte: el campo `urgency` permite ordenar la cola y adelantar los casos high antes de que un agente humano los revise.
- Escalado a humano basado en riesgo: `needs_human` actua como disparador para derivar automaticamente los casos sensibles (fraude, disputas de pago) a un agente, con recall del 96% en pruebas.
- Preprocesamiento para sistemas CRM: la salida JSON se ingesta directamente en un pipeline (por ejemplo, un webhook o una cola) sin necesidad de parseo de lenguaje natural, gracias al 99% de cumplimiento de formato.
- Analitica de motivos de contacto: agregando las categorias asignadas a lo largo del tiempo se obtienen series temporales de incidencias por tipo, utiles para detectar picos de fallos de producto o problemas de pago.
- Filtrado y enrutado en chat de atencion al cliente: integrado como primer paso antes de un agente conversacional mayor, reduce el coste y la latencia al resolver la clasificacion con un modelo de 8B cuantizado a 4 bits.
- Soporte en el mercado malasio: al cubrir bahasa malasia y manglish, es adecuado para tiendas que operan en Malasia y reciben mensajes en registro coloquial.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 100 mensajes de prueba (24 estandar, 76 dificiles), con acierto estricto en las tres etiquetas:

| Metrica | Llama 3.1 8B base | Modelo ajustado |
|---|---|---|
| Las tres etiquetas correctas | 31% | 84% |
| Categoria correcta | 84% | 95% |
| Urgencia correcta | 40% | 95% |
| Recall de needs_human | 95% | 96% |
| Salida solo JSON | 9% | 99% |
| Mensajes dificiles (acierto triple) | 30% | 80% |

El autor indica una mejora de +53 puntos sobre el modelo base, superacion del umbral del 75% y segundo puesto en una competicion interna (el primero obtuvo 88%). No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K, ya que la tarea no es de proposito general.

## Requisitos de hardware

- VRAM estimada: en torno a 6-8 GB con cuantizacion de 4 bits (recomendada por el autor); aproximadamente 16 GB en FP16 para el modelo base completo.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) para inferencia cuantizada; A100 o H100 para despliegues de alto throughput o sin cuantizar.
- Cabe en GPU consumer: si, con cuantizacion de 4 bits.
- Opciones de despliegue: Unsloth (via `FastLanguageModel`, tal como indica la model card), llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF, vLLM o TGI tras fusionar y exportar el modelo completo.
- Latencia y throughput: no disponibles. El modelo genera como maximo 64 tokens nuevos por invocacion, lo que limita la latencia de salida, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-triage-AntiHallucinate | 8B + LoRA r32 | 1.024 en entrenamiento (131.072 en base) | Triaje JSON de tickets | Llama 3.1 Community | HF (adaptador PEFT) |
| Llama-3.1-8B-Instruct (base) | 8B | 131.072 | Proposito general | Llama 3.1 Community | HF |
| Qwen2.5-7B-Instruct | 7B | 32.768 | Proposito general, buen JSON | Apache 2.0 | HF |
| Mistral-7B-Instruct-v0.3 | 7B | 32.768 | Proposito general | Apache 2.0 | HF |

Frente al modelo base, la comparativa directa esta en la tabla de benchmarks: el ajuste multiplica por casi tres el acierto triple y por once el cumplimiento de formato JSON. Frente a alternativas generalistas de tamano similar (Qwen2.5-7B, Mistral-7B), este adaptador no compite en capacidades generales, sino en precision de clasificacion para una taxonomia cerrada y en un dominio linguistico concreto. No se dispone de comparaciones publicadas contra modelos especializados de triaje de otras familias.

## Limitaciones y advertencias

- Rendimiento inferior en mensajes largos, atipicos o con mezcla de idiomas: 80% de acierto triple en el subconjunto dificil frente al 84% global.
- Solo se entreno y evaluo en ingles, bahasa malasia y manglish; no se garantiza comportamiento en castellano ni en otros idiomas.
- El autor advierte explicitamente que no debe usarse para decisiones sin revision humana.
- Riesgo de alucinacion en la clasificacion: aunque el formato JSON se respeta en el 99% de los casos, el 5% de categorias y el 5% de urgencias son incorrectas en el conjunto de prueba.
- Evaluacion limitada a 100 mensajes de un unico dominio (tienda online malasia); no hay validacion externa ni en produccion.
- Licencia Llama 3.1 Community: restricciones de uso comercial y obligacion de cumplir la Acceptable Use Policy; requiere atribucion "Built with Llama".
- Al ser un adaptador PEFT, no es autocontenido: necesita el modelo base `unsloth/Llama-3.1-8B-Instruct` para funcionar.
- La ventana de entrenamiento es de solo 1.024 tokens; mensajes mas largos pueden truncarse y degradar la clasificacion.
- Metadatos incompletos en Hugging Face (idiomas no listados, sin datos de throughput ni latencia); el proyecto parece academico y con mantenimiento incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qarnaynn/Llama-3.1-8B-triage-AntiHallucinate
- Repositorio de codigo y datos: https://github.com/qarnaynn/Llama-3.1-8B-triage-AntiHallucinate
- Modelo base: https://huggingface.co/unsloth/Llama-3.1-8B-Instruct
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Politica de uso aceptable: https://llama.meta.com/llama3_1/use-policy
