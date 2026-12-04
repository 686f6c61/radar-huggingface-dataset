# Vombit/decision-2b-v0.1

## Resumen

decision-2b-v0.1 es un modelo de 2.274 millones de parámetros publicado por Vombit, derivado mediante fine-tuning con LoRA del checkpoint unsloth/Qwen3.5-2B (familia Qwen3.5). No es un modelo generativo al uso: acopla al backbone un cabezal de decisión denominado Clef, que puntúa directamente las respuestas permitidas de un esquema de preguntas en lugar de producir texto libre. El modelo recibe un estado (por ejemplo, el mensaje de un cliente) y un esquema de preguntas tipadas, y devuelve distribuciones de probabilidad sobre las opciones válidas.

La relevancia práctica está en tareas de clasificación y enrutamiento estructurado, como la triage de peticiones de soporte: al no generar texto, se elimina el coste de decodificación y el riesgo de respuestas fuera de formato. Soporta tres tipos de pregunta: `choice` (selección entre opciones nombradas), `noul` (probabilidad de que una proposición sea cierta) y `score` (puntuación esperada sobre una escala ordenada).

El lanzamiento incluye los pesos completos en safetensors (backbone en BF16 más cabezal separado) y una exportación cuantizada independiente en GGUF. La licencia es Apache 2.0, lo que permite uso comercial sujeto a sus términos. Los benchmarks publicados corresponden únicamente a la modalidad de texto y a la exportación Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3.5 con cabezal de decisión Clef (joint schema decision head) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de la model card usa `max_length=4096`) |
| Tipos de cuantizacion | GGUF Q4_K_M publicado como release separado; pesos completos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (backbone BF16 + cabezal de decisión separado); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3.5-2B y le añade un cabezal de decisión Clef que opera sobre un esquema conjunto de preguntas. En lugar de generar tokens de respuesta, el cabezal puntúa las respuestas permitidas definidas en el esquema, devolviendo distribuciones de probabilidad para preguntas de tipo `choice`, `noul` y `score`. El ajuste se realizó con LoRA y la release contiene los pesos del backbone ya fusionados (merged) junto con el cabezal separado; cargar solo la clase estándar de Qwen no activa el cabezal.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se documenta ninguna innovación de decodificación (decodificación especulativa, atención lineal u otras). La interfaz admite entradas opcionales de imagen y vídeo, pero los benchmarks publicados cubren exclusivamente texto y la calidad multimodal no está establecida. El ejemplo de inferencia documentado se ejecutó en CPU con `attn_implementation="eager"` y dtype BF16.

## Capacidades

- Clasificación estructurada mediante esquemas de preguntas: selección entre opciones (`choice`), probabilidad de proposición (`noul`) y puntuación esperada sobre niveles ordenados (`score`).
- Enrutamiento de peticiones de soporte: asignación de categorías o colas a partir de un estado textual y un conjunto de criterios definidos.
- Salida de distribuciones de probabilidad en lugar de texto libre, lo que facilita umbrales y políticas de decisión aguas abajo.
- Aceptación de entradas opcionales de imagen y vídeo a nivel de interfaz, sin calidad multimodal validada en esta release.
- No soporta generación de texto como tal: el cabezal puntúa respuestas permitidas, no produce respuestas.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Triage de tickets de soporte: dado el texto de la petición y un esquema con categorías (facturación, técnico, cancelación), el modelo devuelve la distribución sobre categorías y permite enrutar al equipo adecuado con un umbral de confianza.
- Detección de solicitud de operador humano: con una pregunta `choice` de tipo sí/no, se identifica cuándo el cliente pide explícitamente hablar con una persona y se escala la conversación; es el ejemplo documentado en la model card.
- Priorización por severidad: usando preguntas `score` sobre una escala ordenada (baja, media, alta, crítica), se obtiene una puntuación esperada que ordena la cola de trabajo.
- Filtrado de moderación simple: preguntas `noul` sobre proposiciones concretas ("el mensaje contiene una amenaza") devuelven probabilidades que alimentan reglas de revisión humana.
- Enrutamiento en pipelines de atención automatizada: al no generar texto, la latencia se reduce frente a un modelo generativo y la salida siempre respeta el esquema, lo que simplifica la integración con sistemas de gestión de casos.
- Etiquetado asistido de datos: aplicar el modelo sobre corpus existentes para preetiquetar categorías y revisar después solo los casos de baja confianza, dado que las probabilidades no están perfectamente calibradas.
- Clasificación de intención en asistentes conversacionales: sustituir la generación de una respuesta de clasificación por la puntuación directa sobre un conjunto cerrado de intenciones.

## Benchmarks y rendimiento

Resultados medidos sobre la exportación GGUF Q4_K_M con el endpoint de decisión Clef `/v1/systemone`, sin ejemplos few-shot, recuperación, uso de herramientas ni generación de respuestas:

| Benchmark | Split | Aciertos / total | Precision | Intervalo Wilson 95% |
|---|---|---:|---:|---|
| ARC-Easy | test | 2.088 / 2.376 | 87,88% | 86,50–89,13% |
| ARC-Challenge | test | 860 / 1.172 | 73,38% | 70,78–75,83% |
| BoolQ | validation | 2.667 / 3.270 | 81,56% | 80,19–82,85% |

Calibración de confianza (ECE de 10 bins, menor es mejor): 0,2112 en ARC-Easy, 0,1756 en ARC-Challenge y 0,0815 en BoolQ. El backbone BF16 y el cabezal se cargaron juntos y superaron una prueba de humo sintética en CPU, pero no se publican resultados completos en BF16 ni comparación contra el checkpoint base original.

## Requisitos de hardware

- Pesos completos: repositorio de 4,6 GB; el backbone en BF16 requiere aproximadamente 4,5 GB de memoria solo para los pesos, más el cabezal y el estado de activaciones.
- Inferencia en BF16: cabe en GPUs de consumo con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) y en GPUs de datacenter (A100, H100) para mayor throughput.
- Exportación GGUF Q4_K_M: reduce el peso a aproximadamente 1,5 GB, por lo que cabe en GPUs de 4 GB o incluso en CPU, aunque requiere un runtime que soporte la arquitectura Clef y el cabezal de decisión.
- Despliegue: el ejemplo oficial usa Transformers con un loader propio (`joint_schema_model`) y `accelerate`; el endpoint de decisión se sirve mediante Clef (`/v1/systemone`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. Al no haber decodificación autorregresiva de respuestas, el coste por petición es una pasada de codificación más el cómputo del cabezal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| decision-2b-v0.1 | 2.274 M | No disponible | Clasificación estructurada con cabezal Clef | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3.5-2B (base) | ~2.000 M | No disponible | Generación de texto general | Según checkpoint original | Hugging Face |
| Modelos de clasificación BERT de tamano similar | 100–400 M | 512 tokens típicamente | Clasificación con etiquetas fijas | Variable | Hugging Face |

La comparación directa con el checkpoint base no está disponible: la model card indica explícitamente que no se incluye una comparación contra el modelo original, por lo que los resultados no aíslan el efecto del fine-tuning. Frente a clasificadores BERT, la ventaja declarada es la flexibilidad del esquema de preguntas en tiempo de inferencia, aunque el coste computacional es mayor.

## Limitaciones y advertencias

- Las puntuaciones publicadas no establecen fiabilidad en producción para soporte al cliente, políticas de enrutamiento ni ningún dominio concreto.
- La evaluación no descarta contaminación de benchmarks en el entrenamiento upstream o intermedio, y no es una evaluación independiente de terceros.
- No hay comparación contra el checkpoint base, por lo que no se puede atribuir la mejora al fine-tuning.
- La calibración varía por tarea: ECE de 0,2112 en ARC-Easy frente a 0,0815 en BoolQ; las probabilidades no deben tratarse como confianza calibrada universal.
- El modelo no está validado como detector autónomo de prompt injection ni como autoridad única en decisiones con consecuencias.
- Los benchmarks cubren solo texto; la calidad multimodal (imagen y vídeo) no está establecida.
- Los resultados corresponden a Q4_K_M y no se garantiza que la cuantización preserve las puntuaciones exactas en BF16.
- Cargar solo la clase estándar de Qwen no activa el cabezal de decisión; es necesario el loader específico del repositorio.
- Idiomas soportados no documentados; el comportamiento fuera del inglés evaluado es incierto.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar las licencias y avisos aplicables al redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vombit/decision-2b-v0.1
- Exportación GGUF: https://huggingface.co/Vombit/decision-2b-v0.1-GGUF
- Modelo base (unsloth): https://huggingface.co/unsloth/Qwen3.5-2B
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen3.5-2B
- Autor: https://huggingface.co/Vombit
- Licencia Apache 2.0: https://huggingface.co/Vombit/decision-2b-v0.1/blob/main/LICENSE
- Aviso de procedencia: https://huggingface.co/Vombit/decision-2b-v0.1/blob/main/NOTICE
