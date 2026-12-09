# Riz695/qwen2.5-0.5b-banking77-lora

## Resumen

Riz695/qwen2.5-0.5b-banking77-lora es un adaptador LoRA de PEFT que convierte el modelo base Qwen/Qwen2.5-0.5B-Instruct en un clasificador de intenciones especializado para el dominio bancario. El adaptador se ha entrenado sobre el conjunto de datos Banking77 de PolyAI, que define 77 intenciones de atencion al cliente en banca, y responde con una unica etiqueta seguida de la etiqueta de fin de secuencia. Lo publica el usuario Riz695 como parte del proyecto lora-vs-prompting, un banco de pruebas que compara donde un ajuste fino con LoRA supera al prompting y donde no.

El modelo base es un transformer decoder-only de 0,5 mil millones de parametros de la familia Qwen2.5, con licencia Apache-2.0. El adaptador anade 8.798.208 parametros entrenables (el 1,75% del total) sobre las proyecciones q/k/v/o/gate/up/down. Su relevancia practica esta en el contraste de coste y rendimiento: se entrena en 105 minutos sobre una CPU de portatil (AMD Ryzen 5 4600H, fp32) y alcanza un 89,8% de accuracy en el conjunto de test completo de Banking77, frente al 37,8% del mismo modelo base con un prompt de 77 ejemplos y el 19,4% en zero-shot.

El interes de la ficha es doble. Por un lado, documenta un caso realista de enrutamiento de intenciones de bajo coste en produccion. Por otro, sirve como evidencia empirica de que, para tareas de clasificacion cerrada y vocabulario fijo, un adaptador pequeno puede superar a un modelo generalista mucho mayor usado solo con prompting (en la evaluacion de 770 mensajes del autor, el adaptador obtiene 89,2% frente al 80,6% de Claude Haiku 5.5 con la lista de etiquetas en el prompt).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre proyecciones q/k/v/o/gate/up/down |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Parametros entrenables del adaptador | 8.798.208 (1,75%) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct; el autor no la declara) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el autor no documenta cuantizaciones GGUF ni otras) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 (adaptador); datos de entrenamiento Banking77 bajo CC-BY-4.0 (PolyAI) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft |
| Dataset de entrenamiento | PolyAI/banking77 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros. La configuracion LoRA usa r=16, alpha=32 y dropout=0,05 sobre las proyecciones q/k/v/o/gate/up/down, lo que da 8.798.208 parametros entrenables (1,75% del total). El entrenamiento usa AdamW con learning rate 0,0002, un 5% de warm-up seguido de decaimiento lineal, batch de 16 y 602 pasos. La perdida se calcula unicamente sobre los tokens de etiqueta y la etiqueta de fin de secuencia.

Los datos proceden de Banking77, excluyendo una particion de desarrollo de 385 mensajes, lo que deja 9.618 mensajes de entrenamiento. El conjunto de test completo tiene 3.080 mensajes. El entrenamiento se realizo en fp32 sobre una CPU AMD Ryzen 5 4600H en 105 minutos, sin GPU. El formato de prompt es fijo y determinante: `Banking message: {texto}\nIntent:`, y el modelo responde con una unica etiqueta seguida de la etiqueta de fin de secuencia. El adaptador se puede fusionar con el modelo base mediante `merge_and_unload()` para inferencia sin la capa PEFT.

## Capacidades

- Clasificacion de intenciones de atencion al cliente en banca: mapea un mensaje de usuario a una de las 77 intenciones de Banking77 (por ejemplo, `card_arrival`).
- Generacion de texto restringida a etiquetas: con el prompt de tarea, responde con una sola etiqueta y fin de secuencia; no es un asistente conversacional.
- Enrutamiento de bajo coste: pensado como router previo a un sistema mayor o a un flujo de atencion al cliente.
- Confianza por probabilidad de secuencia: el autor recomienda usar la probabilidad de la secuencia como score de confianza para derivar mensajes fuera de dominio a un fallback.
- Capacidades multilingues: solo ingles.
- Tool calling / function calling: no disponible; el adaptador no documenta esta capacidad.
- Agentes y razonamiento multi-paso: no disponible; el modelo es un clasificador de un solo paso.
- Vision, audio, modo thinking: no disponible.

## Casos de uso

- Enrutamiento de tickets de soporte bancario: el adaptador clasifica cada mensaje entrante en una de las 77 intenciones y lo dirige al equipo o flujo correspondiente; su coste de inferencia es minimo al ser un modelo de 0,5B.
- Triaje previo a un LLM mayor: se usa como primer filtro para etiquetar la intencion y decidir si el mensaje requiere un modelo generalista o puede resolverse con una respuesta predefinida, reduciendo coste por token.
- Deteccion de mensajes fuera de dominio: usando la probabilidad de secuencia como confianza, los mensajes con baja puntuacion se derivan a un fallback humano o a un modelo mayor, segun el experimento out-of-scope del repositorio del autor.
- Clasificacion por lotes de historicos de conversaciones: procesar grandes volumenes de mensajes ya registrados para analitica de motivos de contacto, sin necesidad de GPU.
- Despliegue en entornos con recursos limitados: al entrenarse y ejecutarse en CPU, encaja en entornos sin GPU o en el borde, con el modelo base de 0,5B y el adaptador fusionado.
- Base para ajuste fino en otros dominios: la receta (LoRA r=16 sobre Qwen2.5-0.5B-Instruct con prompt fijo) es reutilizable para conjuntos de intenciones de otros sectores, sustituyendo el dataset y las etiquetas.
- Evaluacion comparativa de estrategias: sirve como referencia en experimentos que comparan LoRA frente a prompting sobre tareas de clasificacion cerrada.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Sistema | Accuracy (subconjunto de evaluacion de 770 mensajes) |
|---|---|
| Este adaptador | 89,2% |
| Claude Haiku 5.5, con la lista de etiquetas en el prompt | 80,6% |
| Qwen2.5-0.5B, prompt con 77 ejemplos | 37,8% |
| Qwen2.5-0.5B, prompt zero-shot | 19,4% |

Conjunto de test completo de Banking77 (3.080 mensajes):

| Metrica | Valor |
|---|---|
| Accuracy | 0,8984 (89,84%) |
| Macro F1 | 0,8981 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB de pesos; el adaptador anadido son unos 35 MB en fp32 (8,8M parametros). Tras `merge_and_unload()` no hay sobrecoste de inferencia por la capa PEFT.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 4090 o A100 quedan sobredimensionadas para este tamano. Tambien funciona en CPU, como demuestra el entrenamiento del autor en un Ryzen 5 4600H.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers + peft (flujo documentado por el autor); al ser un modelo de 0,5B, es compatible con llama.cpp, Ollama o vLLM si se convierte a los formatos correspondientes, aunque el autor no documenta estas rutas.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo reporta el tiempo de entrenamiento (105 minutos en CPU).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Banking77 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA) | 0,5B (8,8M entrenables) | no disponible | 89,8% accuracy, 0,898 macro-F1 (test completo) | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B-Instruct con prompting (77 ejemplos) | 0,5B | no disponible | 37,8% (subconjunto de 770) | Apache-2.0 | Hugging Face |
| Claude Haiku 5.5 con prompting | no disponible | no disponible | 80,6% (subconjunto de 770) | propietaria | API |
| Clasificador especifico de Banking77 (referencia del dataset) | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible | no disponible |

La comparacion directa solo es posible con los sistemas evaluados por el autor; no se dispone de datos de otros adaptadores o clasificadores especializados en Banking77 en la informacion proporcionada.

## Limitaciones y advertencias

- Vocabulario cerrado: conoce exactamente 77 intenciones; no puede emitir una intencion nueva sin reentrenamiento.
- Sin umbral de rechazo: asigna una intencion bancaria a mensajes fuera de dominio; el autor recomienda usar la probabilidad de secuencia como confianza y derivar los casos de baja confianza a un fallback.
- Solo ingles y un unico estilo de mensajes: entrenado con el estilo de mensajes de un banco concreto; puede degradarse con otros registros o variantes dialectales.
- No es un asistente: con su prompt de tarea responde siempre con una etiqueta; no mantiene conversacion ni genera respuestas libres.
- Formato de prompt rigido: el rendimiento depende del formato `Banking message: {texto}\nIntent:`; cambios en el formato pueden alterar los resultados.
- Riesgo de alucinacion acotado pero presente: al ser generativo, podria emitir una etiqueta fuera del conjunto si se le fuerza con prompts distintos; el autor no documenta este comportamiento.
- Resultados no verificados: las metricas del model-index figuran como `verified: false` y proceden del propio autor.
- Licencia: el adaptador es Apache-2.0, pero los datos de entrenamiento Banking77 estan bajo CC-BY-4.0 (PolyAI), lo que exige atribucion si se redistribuyen derivados del dataset.
- Uso comercial: la licencia Apache-2.0 lo permite, pero conviene revisar las condiciones de atribucion de Banking77 y las del modelo base Qwen2.5.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Riz695/qwen2.5-0.5b-banking77-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Repositorio del proyecto lora-vs-prompting: https://github.com/Riz695/lora-vs-prompting
