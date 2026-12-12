# Riz695/qwen2.5-0.5b-banking77-lora

## Resumen

El modelo `Riz695/qwen2.5-0.5b-banking77-lora` es un adaptador LoRA sobre el modelo base Qwen2.5-0.5B-Instruct, desarrollado por el usuario Riz695. Convierte un modelo de lenguaje generativo de 0,5 mil millones de parametros en un clasificador de intenciones de atencion al cliente especializado en las 77 categorias del dataset Banking77 (PolyAI). El adaptador se entrena en 105 minutos sobre una CPU de portatil (AMD Ryzen 5 4600H), lo que lo convierte en un ejemplo de ajuste fino de bajo coste.

El modelo resuelve un problema concreto: enrutar mensajes de clientes bancarios hacia la intencion correcta dentro de un conjunto cerrado de 77 etiquetas. Frente a alternativas de prompting, el adaptador alcanza un 89,8% de exactitud en el conjunto de test completo de Banking77 (3.080 mensajes) y un 0,898 de macro-F1, superando a modelos mucho mayores usados solo con prompting (Claude Haiku 5.5 con lista de etiquetas: 80,6%) y al propio Qwen2.5-0.5B con prompt de 77 ejemplos (37,8%).

Es relevante ahora porque forma parte del proyecto `lora-vs-prompting`, un benchmark que compara donde un ajuste fino LoRA supera al prompting y donde no. El adaptador demuestra que un modelo de 0,5B ajustado con 8,8 millones de parametros entrenables (1,75% del total) puede superar a modelos frontera en una tarea de clasificacion cerrada y de dominio especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Parametros entrenables (LoRA) | 8.798.208 (1,75%) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el modelo base admite cuantizacion estandar) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 (adaptador); datos de entrenamiento Banking77 bajo CC-BY-4.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |
| Libreria | peft |
| Pipeline | text-generation (uso real: clasificacion de intenciones) |
| Tamano del repo | 0,0 GB (adaptador de pequeno tamano) |

## Arquitectura y entrenamiento

El adaptador LoRA se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only. La configuracion LoRA usa r=16, alpha=32, dropout=0,05 y se aplica sobre las proyecciones q/k/v/o y gate/up/down. El entrenamiento emplea AdamW con learning rate 0,0002, un 5% de warm-up seguido de decaimiento lineal, batch de 16 y 602 pasos. La perdida se calcula solo sobre los tokens de etiqueta y el token de fin de secuencia (end-of-sequence).

Los datos de entrenamiento son Banking77 (PolyAI) menos una particion de desarrollo de 385 mensajes, resultando en 9.618 mensajes de entrenamiento. El entrenamiento se realizo en fp32 sobre una CPU AMD Ryzen 5 4600H en 105 minutos. El formato de prompt es critico para el rendimiento: `Banking message: {texto}\nIntent:`. El modelo responde con una unica etiqueta seguida del token de fin de secuencia. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre la tarea de clasificacion.

## Capacidades

- Clasificacion de intenciones de atencion al cliente en 77 categorias cerradas del dataset Banking77 (por ejemplo, `card_arrival`).
- Generacion de una unica etiqueta de intencion por mensaje, seguida del token de fin de secuencia, con decodificacion determinista (`do_sample=False`).
- Enrutamiento de mensajes bancarios: dado un texto de cliente, devuelve la intencion correspondiente.
- Capacidad de generar una puntuacion de confianza mediante la probabilidad de secuencia, util para derivar mensajes de baja confianza a un fallback.
- No soporta tool calling ni function calling de forma nativa para esta tarea.
- No soporta razonamiento multi-paso ni comportamiento de agente: es un enrutador, no un asistente.
- Capacidades multilingues: solo ingles.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte bancario: el modelo clasifica cada mensaje entrante en una de las 77 intenciones para dirigirlo al equipo o flujo adecuado, con un 89,8% de exactitud en el test de Banking77.
- Triaje automatizado en mesas de ayuda: al ser un modelo de 0,5B, puede desplegarse en infraestructura modesta y procesar grandes volumenes de mensajes con baja latencia, derivando los casos de baja confianza a agentes humanos.
- Clasificacion por lotes de historicos de conversaciones: permite etiquetar retroactivamente miles de mensajes de clientes para analitica y segmentacion de motivos de contacto.
- Filtrado previo en pipelines de atencion al cliente: como primera etapa antes de un modelo mayor, reduce el coste al resolver las intenciones claras y escalar solo las ambiguas.
- Sistema de alerta de mensajes fuera de alcance: usando la probabilidad de secuencia como confianza, se pueden detectar mensajes no bancarios y redirigirlos a un fallback en lugar de forzar una etiqueta.
- Base para ajustes en dominios adyacentes: el mismo esquema (LoRA sobre Qwen2.5-0.5B con prompt `Banking message: ...\nIntent:`) puede replicarse para otras taxonomias cerradas de intenciones con coste de entrenamiento muy bajo.
- Demostracion y evaluacion de la estrategia LoRA frente a prompting: util para equipos que quieran medir si el ajuste fino supera al prompting en su tarea concreta antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Sistema | Exactitud (subconjunto de evaluacion de 770 mensajes) |
|---|---|
| Este adaptador | 89,2% |
| Claude Haiku 5.5, con lista de etiquetas en el prompt | 80,6% |
| Qwen2.5-0.5B, prompt con 77 ejemplos | 37,8% |
| Qwen2.5-0.5B, prompt zero-shot | 19,4% |

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Accuracy | Banking77 (PolyAI/banking77) | test | 0,8984 |
| Macro F1 | Banking77 (PolyAI/banking77) | test | 0,8981 |

El conjunto de test completo de Banking77 (3.080 mensajes) reporta 89,8% de exactitud y 0,898 de macro-F1.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB de pesos, y el adaptador LoRA anade unos pocos MB. En cuantizacion de 4 bits cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien puede ejecutarse en CPU, como demuestra el entrenamiento en un Ryzen 5 4600H.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: transformers con peft (merge_and_unload), llama.cpp/Ollama tras fusionar el adaptador y convertir a GGUF, vLLM o TGI tras fusionar los pesos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el autor no reporta mediciones de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud Banking77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA) | 0,5B (8,8M entrenables) | no disponible | 89,8% (test completo) | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (zero-shot) | 0,5B | no disponible | 19,4% (subconjunto 770) | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct (prompt 77 ejemplos) | 0,5B | no disponible | 37,8% (subconjunto 770) | Apache-2.0 | Hugging Face |
| Claude Haiku 5.5 (prompting con etiquetas) | no disponible | no disponible | 80,6% (subconjunto 770) | propietaria | API |

La comparativa se limita a los sistemas reportados por el autor; no se dispone de datos de otros adaptadores especializados en Banking77 en la informacion proporcionada.

## Limitaciones y advertencias

- Conoce exactamente 77 intenciones: no puede emitir una intencion nueva sin reentrenamiento.
- Sin umbral de confianza, asigna una intencion bancaria a mensajes fuera de dominio; se recomienda usar la probabilidad de secuencia como score de confianza y derivar los casos dudosos a un fallback.
- Solo ingles y entrenado con el estilo de mensajes de un unico banco, lo que puede limitar la generalizacion a otras entidades o registros.
- Con su prompt de tarea responde siempre con una etiqueta de intencion: es un enrutador, no un asistente conversacional.
- Los resultados de benchmarks estan declarados por el autor y no estan verificados (`verified: false`).
- El formato de prompt es critico: usar otro formato degrada el rendimiento.
- Licencia Apache-2.0 para el adaptador; los datos de entrenamiento Banking77 estan bajo CC-BY-4.0, por lo que conviene revisar las condiciones de atribucion en uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Riz695/qwen2.5-0.5b-banking77-lora
- Repositorio del proyecto lora-vs-prompting: https://github.com/Riz695/lora-vs-prompting
- Video explicativo (3 min): https://youtu.be/YevdX1jX7q4
- Modelo base Qwen2.5-0.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset Banking77 (PolyAI): https://huggingface.co/datasets/PolyAI/banking77
