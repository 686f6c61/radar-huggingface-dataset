# Zain9989/pii-masker-qwen3-4b-lora

## Resumen

PII Masker & Ticket Router es un adaptador LoRA (QLoRA) publicado por Zain9989 que convierte el modelo base Qwen3-4B-Instruct-2507 en un sistema especializado de enmascaramiento de datos personales (PII) y clasificación de tickets de soporte. Dado un ticket en bruto o un fragmento de RR. HH. o legal, el modelo devuelve un unico objeto JSON estricto con tres campos: el texto enmascarado con etiquetas tipadas, la lista de tipos de PII detectados y la clasificacion del ticket por departamento y nivel de urgencia.

El problema que resuelve es concreto y medible: el modelo base sin ajustar filtraba el 61,6 % de los valores de PII presentes en los tickets, mientras que el adaptador reduce esa fuga al 1,1 % segun la evaluacion del autor sobre 200 tickets de test reservados. El adaptador pesa aproximadamente 0,1 GB, se entrena sobre el modelo base de 4 mil millones de parametros y se distribuye con licencia Apache-2.0, lo que lo hace apto para integracion en pipelines de preprocesado de datos sensibles antes de enviarlos a modelos mayores o a sistemas externos.

La relevancia actual radica en que combina dos tareas que en produccion suelen resolverse con dos modelos o con reglas fragiles: la redaccion determinista de PII y el enrutado de tickets. Al emitir JSON validable con Pydantic y mantener la fidelidad del texto (sin reescribir el contenido), encaja como componente de cumplimiento en flujos de atencion al cliente, RR. HH. y legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre atencion y proyecciones MLP |
| Parametros totales | 4 mil millones (modelo base Qwen3-4B-Instruct-2507) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso fija max_seq_length=2048 |
| Tipos de cuantizacion | QLoRA 4 bits para entrenamiento e inferencia; existe build GGUF para CPU/Ollama |
| Idiomas soportados | ingles (language: en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El adaptador se entrena mediante QLoRA con rango r=16 y alpha=32 sobre todas las proyecciones de atencion y MLP del modelo base Qwen3-4B-Instruct-2507, cargado en su build de 4 bits de Unsloth. La perdida se calcula unicamente sobre los tokens del asistente. El entrenamiento uso 3.400 ejemplos durante 2 epocas (850 pasos, batch efectivo de 8, learning rate 0,0002) en una Tesla T4 gratuita de Colab, con 95,2 minutos de duracion y un pico de 4,05 GB de VRAM; la perdida de validacion minima fue de 0,0036.

Una decision tecnica destacable es la sustitucion de la plantilla hibrida de Qwen3 por ChatML plano, de modo que el modelo nunca emite bloques de etiquetas think. El dataset de entrenamiento (Zain9989/enterprise-pii-ticket-sft) combina datos sinteticos generados con plantillas y filas reales del corpus ai4privacy. Las filas reales carecen de etiquetas de enrutado, por lo que sus etiquetas de departamento y urgencia se generan con un etiquetador basado en palabras clave; las filas sinteticas llevan etiquetas gold. El autor advierte que el test sintetico comparte plantillas con el entrenamiento, por lo que esa metrica mide recuperacion de plantilla mas que generalizacion.

## Capacidades

- Enmascaramiento tipado de PII con siete etiquetas: PERSON, EMAIL, PHONE, SSN, CREDIT_CARD, IP_ADDRESS y API_KEY.
- Salida en JSON estricto con tres campos: masked_text, detected_pii_types, ticket_category y urgency_level.
- Clasificacion de tickets en cinco departamentos: Billing_and_Payments, Technical_Support, Security_and_Access, Legal_and_Compliance y General_Inquiry.
- Asignacion de nivel de urgencia en tres niveles: Low, Medium y High.
- Alta fidelidad textual: el modelo preserva el texto original salvo las sustituciones de PII, sin parafrasear.
- Cumplimiento de esquema validable con Pydantic, lo que permite integrarlo tras una capa de validacion.
- Generacion determinista con decodificacion greedy en el ejemplo de uso.
- Capacidad multilingue limitada al ingles; no se documentan otras lenguas.
- No se documenta soporte de tool calling ni de razonamiento multi-paso mas alla de la tarea de extraccion y clasificacion.

## Casos de uso

- Preprocesado de tickets de soporte antes de enviarlos a un LLM mayor: el adaptador enmascara la PII y clasifica el ticket en una sola pasada, de modo que el modelo de destino nunca recibe datos personales en claro. Es adecuado por su bajo coste (4 GB de VRAM en 4 bits) y su salida JSON validable.
- Cumplimiento de RGPD en pipelines de analitica: se inserta como etapa de redaccion previa al almacenamiento o al envio a sistemas de terceros, con re-escaneo regex determinista como red de seguridad segun el diseno del repositorio GitHub del autor.
- Enrutado automatico de tickets en mesas de ayuda: la clasificacion por departamento y urgencia permite dirigir cada ticket al equipo correcto sin intervencion manual; el autor reporta un 98,0 % de exactitud de departamento y urgencia en el test reservado.
- Triaje en RR. HH. y legal: fragmentos de correos o documentos con datos de empleados se enmascaran antes de revisiones o de envio a herramientas externas, reduciendo la exposicion de SSN, telefonos y correos.
- Deteccion de secretos en textos de soporte: la etiqueta API_KEY permite localizar claves expuestas en tickets enviados por clientes, aunque es la entidad con menor recall del conjunto (83,3 %).
- Generacion de datasets anonimizados para entrenamiento: el modelo produce pares texto enmascarado y tipos detectados que pueden usarse para construir corpus de entrenamiento sin PII, con la cautela de que la redaccion es tipada y no una anonimizacion completa.
- Servicio FastAPI de redaccion bajo demanda: el repositorio del autor incluye un servidor con validacion Pydantic y fallback a enmascaramiento basado en reglas si el modelo falla, lo que facilita su despliegue como microservicio interno.

## Benchmarks y rendimiento

Evaluacion del autor sobre 200 tickets de test reservados, mismo system prompt, decodificacion greedy, pesos en 4 bits y Tesla T4:

| Metrica | Base Qwen3-4B | Fine-tuned (QLoRA) |
|---|---:|---:|
| JSON estricto (salida pura) | 100,0 % | 100,0 % |
| Adherencia al esquema (Pydantic) | 61,5 % | 100,0 % |
| Fidelidad textual (sin reescritura) | 54,0 % | 99,0 % |
| Precision PII (tipada, span exacto) | 60,7 % | 97,9 % |
| Recall PII (tipada, span exacto) | 28,7 % | 96,5 % |
| F1 PII (tipada, span exacto) | 39,0 % | 97,2 % |
| Recall de redaccion (valores no filtrados) | 38,4 % | 98,9 % |
| Exactitud de departamento | 50,5 % | 98,0 % |
| Macro-F1 de departamento | 60,2 % | 97,8 % |
| Exactitud de urgencia | 37,5 % | 98,0 % |
| Tokens/s (peticion unica, T4, transformers) | 28,8 | 26,3 |
| Latencia p50 / p95 | 2,96 s / 3,89 s | 2,76 s / 3,76 s |

Recall por tipo de entidad:

| Entidad | Recall base | Recall fine-tuned |
|---|---:|---:|
| PERSON | 25,0 % | 94,0 % |
| EMAIL | 57,1 % | 100,0 % |
| PHONE | 18,2 % | 95,5 % |
| SSN | 33,3 % | 100,0 % |
| CREDIT_CARD | 34,6 % | 100,0 % |
| IP_ADDRESS | 17,0 % | 98,3 % |
| API_KEY | 16,7 % | 83,3 % |

Exactitud de enrutado segun procedencia de etiquetas:

| Filas | n | Exactitud departamento (base a fine-tuned) | Exactitud urgencia (base a fine-tuned) |
|---|---:|---:|---:|
| Sinteticas (etiquetas gold) | 39 | 64,1 % a 100,0 % | 51,3 % a 100,0 % |
| ai4privacy (etiquetador por palabras clave) | 161 | 47,2 % a 97,5 % | 34,2 % a 97,5 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4 GB en cuantizacion 4 bits (el entrenamiento registro un pico de 4,05 GB en T4); en fp16 el modelo base de 4 mil millones de parametros requiere del orden de 8-9 GB.
- GPU recomendadas: Tesla T4 es suficiente para inferencia en 4 bits; A100 y H100 sobredimensionadas para este tamano, utiles solo para alto throughput por lotes; RTX 4090 y GPUs consumer con 8 GB o mas pueden ejecutar el modelo en 4 bits.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en 4 bits; el autor entreno en una T4 gratuita de Colab.
- Opciones de despliegue: transformers con Unsloth (ejemplo oficial), servidor FastAPI del repositorio GitHub del autor, build GGUF para CPU y Ollama, y vLLM o TGI para servir el modelo base con el adaptador fusionado.
- Latencia y throughput estimados: 26,3 tokens/s en peticion unica sobre T4 con transformers; latencia p50 de 2,76 s y p95 de 3,76 s en la evaluacion del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PII Masker & Ticket Router (este) | 4 mil millones + LoRA | no disponible (ejemplo a 2048) | Redaccion PII tipada y enrutado en JSON | Apache-2.0 | Hugging Face y GGUF |
| Qwen3-4B-Instruct-2507 (base) | 4 mil millones | no disponible | Modelo de proposito general | Apache-2.0 | Hugging Face |
| Microsoft Presidio | basado en reglas y NER | no aplica | Deteccion y anonimizacion de PII | MIT | open source, sin pesos LLM |
| Modelos NER tipo GLiNER | variable | no aplica | Extraccion de entidades zero-shot | Apache-2.0 o similar | Hugging Face |

La comparacion directa con Presidio o GLiNER no esta disponible en la informacion proporcionada; la model card solo aporta la comparacion contra el modelo base sin ajustar.

## Limitaciones y advertencias

- Redaccion tipada, no anonimizacion: direcciones, fechas y puestos de trabajo no se enmascaran, y dos personas distintas colapsan en la misma etiqueta PERSON, lo que impide distinguirlas.
- Solo ingles; el entrenamiento es mayoritariamente sintetico (ai4privacy mas plantillas), por lo que cabe esperar menor exactitud en tickets reales hasta evaluar en dominio.
- Las etiquetas de enrutado en filas reales son debiles (generadas por un etiquetador de palabras clave), de modo que la exactitud en esas filas mide en parte la concordancia con dicho etiquetador.
- El test sintetico comparte plantillas con el entrenamiento, por lo que la metrica sintetica mide recuperacion de plantilla mas que generalizacion.
- API_KEY es la entidad con menor recall (83,3 %), por lo que no debe ser la unica defensa contra secretos expuestos.
- Riesgo de alucinacion en la clasificacion de departamento y urgencia cuando el ticket es ambiguo; el diseno del autor mitiga esto con validacion Pydantic y fallback a reglas.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el cumplimiento normativo; en produccion conviene mantener el re-escaneo regex determinista descrito en el repositorio.
- El adaptador depende del modelo base Qwen3-4B-Instruct-2507 en su build de Unsloth; fusionar o servir con otras herramientas requiere verificar compatibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zain9989/pii-masker-qwen3-4b-lora
- Build GGUF para CPU/Ollama: https://huggingface.co/Zain9989/pii-masker-qwen3-4b-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Zain9989/enterprise-pii-ticket-sft
- Repositorio GitHub con codigo, API y tests: https://github.com/zainabbas14/slm-pii-masker
- Run de entrenamiento en W&B: https://wandb.ai/za488778-zelulabs/slm-pii-masker/runs/zt81un21
- Predicciones por ticket de la evaluacion: https://huggingface.co/Zain9989/pii-masker-qwen3-4b-lora/blob/main/eval/predictions.parquet
- Configuracion del system prompt: https://huggingface.co/Zain9989/pii-masker-qwen3-4b-lora/blob/main/prompt_config.json
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-unsloth-bnb-4bit
