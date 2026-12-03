# shafiqahnabila/Llama-3.1-8B-triage-Oyen

## Resumen

Llama-3.1-8B-triage-Oyen es un adaptador LoRA (QLoRA) construido sobre el modelo base unsloth/Llama-3.1-8B-Instruct, desarrollado por la usuaria de Hugging Face shafiqahnabila. No se trata de un modelo fundacional nuevo, sino de un ajuste fino supervisado orientado a una tarea muy concreta: la clasificación y el triaje de mensajes de atención al cliente para una tienda online ficticia en Malasia. El adaptador recibe un mensaje de cliente y devuelve exclusivamente un objeto JSON con tres claves: category (seis valores posibles), urgency (low, medium, high) y needs_human (booleano).

El modelo resuelve un problema de enrutamiento y priorización de tickets: dado un mensaje entrante, decide a qué categoría pertenece, con qué urgencia debe tratarse y si requiere intervención humana. Es relevante como ejemplo de adaptación eficiente de un modelo de 8.000 millones de parámetros a una tarea estrecha con un conjunto de datos pequeño, empleando cuantización en 4 bits y LoRA de rango 16, lo que permite entrenar e inferir en una única GPU de consumo.

El adaptador mantiene la arquitectura del transformer decoder de Llama 3.1 (8.030.261.312 parámetros totales según los safetensors del repositorio) y hereda su ventana de contexto, aunque el entrenamiento se realizó con max_seq_length de 2048 tokens. Está pensado para inglés y malayo (Bahasa Malaysia), y su licencia es la Llama 3.1 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Llama 3.1), adaptador LoRA sobre el modelo base |
| Parametros totales | 8.030.261.312 (modelo base; el adaptador LoRA es de rango 16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; entrenamiento con max_seq_length de 2048 |
| Tipos de cuantizacion | 4-bit (QLoRA, bitsandbytes) en entrenamiento; se publican pesos safetensors del adaptador y GGUF |
| Idiomas soportados | Ingles (en) y malayo (ms) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 (alpha 16) aplicado sobre unsloth/Llama-3.1-8B-Instruct, un transformer decoder denso de 8.000 millones de parámetros. El entrenamiento se realizó con QLoRA mediante la librería Unsloth: el modelo base se cargó en 4 bits y solo se entrenaron los adaptadores, manteniendo intactos los pesos originales. El proceso se dividió en dos ejecuciones. La primera usó 4 épocas, batch size 8, learning rate 0,0002, optimizador adamw_8bit, scheduler lineal con 3 pasos de warmup, dropout 0,05 y seed 3407. La segunda continuó desde los pesos exportados de la primera, con 1 época, batch size 2, learning rate 0,0001, dropout 0,0 y eval_steps 17. Todo el entrenamiento se ejecutó en una NVIDIA GeForce RTX 4090.

Los datos provienen de dos fuentes: 157 filas de entrenamiento y 50 de test proporcionadas por el instructor (train_raw.jsonl y test_raw.jsonl), más mensajes sintéticos generados con ChatGPT y Claude, deduplicados también contra el conjunto de test. El pool combinado de 1.643 filas se dividió 80/20 en 1.314 filas de entrenamiento y 329 de validación, dejando las 50 filas de test del instructor exclusivamente para evaluación. Cada mensaje tiene tres etiquetas: category, urgency y needs_human. Todos los datos son ficticios y no contienen información real de clientes. La innovación técnica principal no está en la arquitectura, sino en el enfoque de adaptación eficiente a una tarea de clasificación estructurada con salida JSON estricta.

## Capacidades

- Clasificación de mensajes de atención al cliente en seis categorías: delivery, refund_return, product_fault, payment_billing, account_access y general_enquiry.
- Asignación de urgencia en tres niveles: low, medium, high.
- Determinación booleana de si el ticket requiere intervención humana (needs_human).
- Generación de salida estrictamente en formato JSON con las tres claves especificadas.
- Procesamiento bilingüe inglés y malayo (Bahasa Malaysia).
- Funcionamiento como modelo conversacional al heredar la plantilla de chat de Llama 3.1 Instruct.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido más allá de lo que ofrece el modelo base.

## Casos de uso

- Enrutamiento automático de tickets de soporte: el modelo lee cada mensaje entrante y devuelve la categoría, lo que permite dirigirlo al equipo adecuado (logística, devoluciones, facturación, etc.) sin intervención manual.
- Priorización de colas de atención: la etiqueta de urgencia permite ordenar la cola de tickets y atender primero los casos de urgencia alta, reduciendo el tiempo de respuesta en incidencias críticas.
- Escalado a agentes humanos: el campo needs_human permite decidir automáticamente cuándo un caso debe pasar a una persona, por ejemplo en disputas de pago o quejas complejas.
- Preclasificación en pipelines de CRM: el JSON de salida se puede insertar directamente en un sistema de ticketing o CRM, ya que el formato es fijo y validable con json.loads.
- Análisis de volumen de consultas: agregando las categorías y urgencias generadas se pueden construir métricas sobre los tipos de incidencia más frecuentes en una tienda online.
- Prototipado rápido de clasificadores bilingües: sirve como base para experimentar con adaptadores LoRA en entornos con una sola GPU, dado que el adaptador es pequeño y se carga sobre el modelo base en 4 bits.
- Filtrado previo en sistemas de chat: el modelo puede actuar como primera capa que etiqueta el mensaje antes de que un modelo mayor o un agente humano lo procese.

## Benchmarks y rendimiento

Evaluación sobre 100 ejemplos retenidos no usados en entrenamiento, según la model card:

| Modelo | Las tres correctas | Category | Urgency | needs_human recall | JSON only |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct (sin ajustar) | 27% | 81% | 37% | 95% | 75% |
| Llama-3.1-8B-triage-Oyen | 77% | 91% | 92% | 86% | 100% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en bfloat16 requiere aproximadamente 16 GB; en cuantización 4 bits, alrededor de 5-6 GB, a lo que se suma el pequeño adaptador LoRA.
- GPU recomendadas: NVIDIA RTX 4090 (usada en entrenamiento), A100 o H100 para despliegues de mayor throughput; una GPU de consumo con 8-12 GB puede ejecutar el modelo en 4 bits.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM usando cuantización de 4 bits.
- Opciones de despliegue: transformers con PEFT, llama.cpp u Ollama mediante los pesos GGUF publicados, y vLLM o TGI para servir el modelo base con el adaptador fusionado.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-triage-Oyen | 8.030 M (base) + adaptador LoRA r16 | 2048 en entrenamiento | Clasificación de tickets en JSON, inglés y malayo | Llama 3.1 Community License | Hugging Face (adaptador PEFT y GGUF) |
| unsloth/Llama-3.1-8B-Instruct | 8.030 M | Contexto de Llama 3.1 | Modelo instruct generalista | Llama 3.1 Community License | Hugging Face |
| Llama-3.1-8B-Instruct (sin ajustar) | 8.030 M | Contexto de Llama 3.1 | Modelo instruct generalista | Llama 3.1 Community License | Hugging Face |

La comparación con otros adaptadores de triaje específicos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con un conjunto de datos pequeño y parcialmente sintético para una tienda ficticia; no está validado para ningún negocio real.
- Los mensajes reales de clientes son más desordenados que los sintéticos, por lo que la precisión en producción probablemente será inferior a la reportada.
- La urgencia y needs_human son subjetivos; los casos límite pueden clasificarse mal. No debe usarse como única fuente en quejas o disputas de pago.
- Funciona mejor en inglés y malayo estándar; la jerga, el code-switching intenso y otros idiomas pueden degradar el rendimiento.
- Los mensajes son entrada no confiable: debe validarse que la salida sea JSON válido con valores permitidos antes de actuar sobre ella (envolver json.loads en try/except).
- Licencia Llama 3.1 Community License: es un derivado de Llama 3.1 y su uso comercial está sujeto a los términos de dicha licencia.
- Riesgo de alucinación en el formato de salida si el prompt no coincide con el usado en entrenamiento; se recomienda decodificación greedy (do_sample=False) y el mismo system prompt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shafiqahnabila/Llama-3.1-8B-triage-Oyen
- Modelo base: https://huggingface.co/unsloth/Llama-3.1-8B-Instruct
- Repositorio GitHub: https://github.com/ShafiqahNabila/Llama-3.1-8B-triage-Oyen/tree/main
- Licencia Llama 3.1: https://www.llama.com/llama3_1/license/
- Curvas de entrenamiento Run 1: https://cdn-uploads.huggingface.co/production/uploads/6b0924ed36fe4d0c408585a1/uaVXEVH7pb_4t2SGw1BIu.png
- Curvas de entrenamiento Run 2: https://cdn-uploads.huggingface.co/production/uploads/6b0924ed36fe4d0c408585a1/psN0c2qJMN_KAr6lpzh6D.png
