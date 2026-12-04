# sofiyaa/Llama-3.1-8B-triage-SJECT

## Resumen

Llama-3.1-8B-triage-SJECT es un ajuste fino mediante LoRA del modelo unsloth/Llama-3.1-8B-Instruct-unsloth-bnb-4bit, publicado por el usuario sofiyaa en Hugging Face. Su proposito es concreto y acotado: clasificar mensajes de atencion al cliente de una tienda online en Malasia, devolviendo un objeto JSON con tres campos (categoria, urgencia y necesidad de intervencion humana). No es un modelo generalista, sino un adaptador especializado en una tarea de triaje.

El modelo parte de la arquitectura Llama 3.1 de 8.000 millones de parametros, con una ventana de contexto nativa de 128.000 tokens en el modelo base (aunque el entrenamiento del adaptador se realizo con longitud de contexto de 1024). El adaptador LoRA se entreno con Unsloth sobre 780 ejemplos de mensajes de clientes, cubriendo seis categorias de incidencia y tres niveles de urgencia, con especial atencion a mezclas de ingles y malayo.

Su relevancia es limitada pero clara: demuestra como un adaptador de bajo rango puede convertir un modelo instructivo generico en un clasificador de triaje estructurado y ligero (0,4 GB de repo), desplegable en infraestructura modesta. Es util como referencia para equipos que quieran replicar el enfoque en sus propios dominios de soporte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA |
| Parametros totales | 8.000 millones (modelo base); adaptador LoRA de rango 32 sobre todas las capas lineales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; 1024 tokens durante el entrenamiento del adaptador |
| Tipos de cuantizacion | El modelo base se distribuye en bnb-4bit; el adaptador puede combinarse con cuantizaciones del base (no se especifican otras en la model card) |
| Idiomas soportados | Ingles, espanol, frances, hindi, malayo, tamil, chino (segun tags); el entrenamiento se realizo principalmente en ingles y malayo |
| Licencia | Llama 3.1 (licencia de comunidad de Meta) |
| Formato de pesos | safetensors (adaptador PEFT); modelo base en bnb-4bit |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) aplicado sobre Llama-3.1-8B-Instruct. La arquitectura subyacente es un transformer decoder-only de 8.000 millones de parametros, con atencion causal estandar y tokenizador Llama 3. El adaptador se entrena sobre todas las capas lineales con rango 32, alpha 32 y dropout 0,05, dejando congelados los pesos originales del modelo base. Esto reduce drasticamente los requisitos de memoria y permite entrenar en GPU de consumo.

El entrenamiento se realizo con Unsloth durante 3 epocas, con tasa de aprendizaje 2e-4, optimizador AdamW de 8 bits, scheduler lineal con 10 pasos de calentamiento, tamano de lote efectivo 8 (lote 2 con acumulacion de gradientes 4), weight decay 0,01 y semilla 3407. La longitud de contexto de entrenamiento fue de 1024 tokens y se activo early stopping con paciencia 0. El dataset consta de 780 ejemplos en formato JSONL con mensajes de sistema, usuario y asistente. La distribucion por categoria es: refund/return 174, delivery 151, payment/billing 124, product fault 119, account access 112 y general enquiry 100. Por urgencia: medium 440, low 178, high 162. Por escalado a humano: false 434, true 346. Los datos incluyen mensajes en ingles y malayo, con casos de code-switching y estilos informales.

## Capacidades

- Clasificacion de mensajes de atencion al cliente en seis categorias predefinidas: delivery, refund_return, product_fault, payment_billing, account_access y general_enquiry.
- Asignacion de nivel de urgencia en tres valores: low, medium, high.
- Determinacion booleana de si el mensaje requiere intervencion humana (needs_human).
- Salida estructurada en JSON con exactamente tres claves, adecuada para consumo programatico.
- Comprension de mensajes en ingles y malayo, incluyendo mezclas de idiomas y estilos informales.
- Capacidad multilingue heredada del modelo base (espanol, frances, hindi, tamil, chino) segun los tags, aunque no fue entrenada especificamente para triaje en esos idiomas.
- No soporta tool calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think) de forma nativa para esta tarea.

## Casos de uso

- Enrutamiento automatico de tickets en un helpdesk: el modelo recibe el texto del cliente y devuelve la categoria, permitiendo dirigir el ticket al equipo adecuado (logistica, devoluciones, pagos, etc.) sin intervencion manual.
- Priorizacion de colas de soporte: el campo urgency permite ordenar la bandeja de entrada y atender primero los casos high, reduciendo el tiempo de respuesta en incidencias criticas.
- Deteccion de escalado a agente humano: el campo needs_human identifica mensajes que requieren atencion personal, evitando que un bot responda automaticamente a casos sensibles.
- Clasificacion por lotes de historicos de conversaciones: procesar grandes volumenes de mensajes archivados para analizar la distribucion de incidencias y detectar tendencias por categoria o urgencia.
- Integracion en un chatbot de primera linea: usar el JSON de salida para decidir la siguiente accion del flujo conversacional (respuesta automatica, derivacion o recogida de datos adicionales).
- Filtrado y etiquetado en herramientas de analitica de voz del cliente: enriquecer cada mensaje con metadatos de categoria y urgencia para dashboards y alertas operativas.
- Base para fine-tuning adicional en otros dominios de soporte: al ser un adaptador LoRA ligero, sirve como punto de partida para reentrenar en verticales distintas (banca, telco, seguros) con pocos ejemplos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa aproximadamente 0,4 GB; el modelo base en bnb-4bit requiere en torno a 6-7 GB de VRAM, y en fp16 alrededor de 16 GB.
- GPU recomendadas: A100 o H100 para despliegues de alta concurrencia; RTX 4090 o RTX 3090 para entornos de desarrollo y produccion ligera.
- Cabe en GPU de consumo: si, con cuantizacion 4-bit en tarjetas de 8 GB o superiores; en fp16 requiere 16 GB o mas (RTX 4090, RTX A5000, etc.).
- Opciones de despliegue: transformers con PEFT, vLLM (con soporte de adaptadores LoRA), llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF, TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de una tarea de clasificacion con salidas cortas (menos de 100 tokens), la latencia sera baja en GPU modernas, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-triage-SJECT | 8B (LoRA r=32) | 128k base / 1024 entrenamiento | Triaje de soporte en JSON | Llama 3.1 | Hugging Face |
| Llama-3.1-8B-Instruct | 8B | 128k | Instrucciones generales | Llama 3.1 | Meta / Hugging Face |
| Mistral-7B-Instruct | 7B | 32k | Instrucciones generales | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7B | 128k | Instrucciones generales y JSON | Apache 2.0 | Hugging Face |

Frente a los modelos generalistas, este adaptador ofrece una salida JSON mas consistente para la tarea de triaje concreta, a costa de perder flexibilidad y de estar limitado a seis categorias y tres niveles de urgencia. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 780 ejemplos, lo que limita la robustez ante mensajes fuera de distribucion o dominios distintos al de una tienda online en Malasia.
- Las categorias y niveles de urgencia son fijos; no puede clasificar incidencias fuera de las seis categorias definidas.
- El entrenamiento se realizo con contexto de 1024 tokens, por lo que mensajes muy largos pueden truncarse o degradar la calidad de la clasificacion.
- Aunque los tags listan siete idiomas, el entrenamiento se centro en ingles y malayo; el rendimiento en espanol, frances, hindi, tamil o chino no esta validado.
- Riesgo de alucinacion en el formato JSON: puede generar claves adicionales, valores fuera del conjunto permitido o texto extra si el prompt no es estricto.
- No se han publicado metricas de evaluacion (precision, recall, F1) ni benchmarks, lo que impide conocer su calidad real frente a alternativas.
- Licencia Llama 3.1: uso comercial permitido con condiciones (atribucion, politica de uso aceptable de Meta); revisar los terminos antes de desplegar en produccion.
- El modelo es un adaptador PEFT: requiere cargar el modelo base, lo que anade dependencia y complejidad al despliegue.
- No dispone de salvaguardas especificas para contenido sensible; en produccion conviene combinarlo con filtros y validacion de la salida JSON.

## Enlaces

- Hugging Face: https://huggingface.co/sofiyaa/Llama-3.1-8B-triage-SJECT
- Modelo base: https://huggingface.co/unsloth/Llama-3.1-8B-Instruct-unsloth-bnb-4bit
- Llama 3.1 (Meta): https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Unsloth: https://github.com/unslothai/unsloth
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
