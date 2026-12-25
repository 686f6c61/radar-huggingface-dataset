# wwewtech/zoomer-7b

## Resumen

zoomer-7b es un ajuste fino (fine-tuning) de Qwen/Qwen2.5-7B-Instruct mediante QLoRA, publicado por el usuario wwewtech, que convierte al modelo en un generador de respuestas con el registro estilístico de un chat de Telegram en ruso. El modelo no es un asistente al uso: imita la forma de escribir de los participantes de siete chats rusos sobre CS2, Dota, videojuegos y vida cotidiana (mensajes cortos, minúsculas, jerga y tacos usados como pegamento del discurso).

El entrenamiento se realizó sobre 146.927 pares `reply_to` reales extraídos de exportaciones personales de Telegram Desktop, con un adaptador LoRA de rango 16 entrenado en 4 bits NF4. El autor publica también un GGUF Q4_K_M listo para Ollama/llama.cpp, el adaptador PEFT en safetensors, scripts de preparación de datos, entrenamiento y evaluación, y una demo ZeroGPU.

Su relevancia actual es acotada pero clara: sirve como ejemplo reproducible de transferencia de estilo con recursos muy modestos (una sola RTX 3060 de 12 GB) y como alternativa a asistentes genéricos en aplicaciones de entretenimiento o investigación donde interesa un registro conversacional informal en ruso. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-7B-Instruct) con adaptador LoRA (r=16, alpha=16) |
| Parametros totales | 7B declarados en el nombre; recuento sin verificar en la información disponible |
| Parametros activos | No aplica (dense, no MoE) |
| Longitud de contexto | 8.192 tokens (según Modelfile y `-c 8192` en las instrucciones); entrenamiento con secuencia máxima de 1.024 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF publicado); entrenamiento en 4-bit NF4 con doble cuantización; exportación intermedia F16 |
| Idiomas soportados | Ruso (ru), único idioma declarado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, 161 MB), GGUF Q4_K_M (4,68 GB), F16 intermedio |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct y aplica un fine-tuning con QLoRA en 4-bit NF4 con doble cuantización y cómputo en bf16. El adaptador LoRA tiene rango 16, alpha 16 y dropout 0, aplicado a todas las capas lineales (`q, k, v, o, gate, up, down`). Los datos son 146.927 pares de entrenamiento y 2.998 de validación en formato ChatML, construidos exclusivamente a partir de pares reales `reply_to_message_id` (sin reenvíos), con contexto de 10–600 caracteres y respuesta de 5–800 caracteres, ya deduplicados.

El entrenamiento se detuvo en el paso 13.500 de 18.365 (aproximadamente 0,74 épocas) con AdamW 8-bit paginado, lr 2e-4 y programación coseno con warmup del 3 %, batch 1 × grad-accum 8. La pérdida bajó de 6,22 a 2,71 en entrenamiento y quedó en 2,59 en validación. Todo el proceso se ejecutó en una única RTX 3060 de 12 GB bajo WSL2. La exportación se hizo fusionando a fp16, generando el GGUF F16 y cuantizando finalmente a Q4_K_M con llama.cpp.

El prompt de sistema empleado en entrenamiento instruye al modelo a responder corto y estrictamente en ruso como participante de un chat de Telegram. Para ajustar la persona en inferencia, el autor recomienda anteponer una descripción breve en lugar de un prompt de asistente.

## Capacidades

- Generación de texto conversacional en ruso con registro de chat informal.
- Transferencia de estilo: minúsculas al inicio, periodos finales reducidos, uso de jerga y tacos, contrapreguntas y chistes.
- Conversación multi-turno con memoria del prompt limitada a los últimos 8 mensajes (hasta 6.000 caracteres en la demo).
- Respuestas breves (1–3 mensajes de 3–12 palabras en el prompt de persona sugerido).
- No incluye capacidades de visión, audio ni tool calling documentadas.
- No dispone de modo de razonamiento ni etiquetas think.
- No es un asistente: sin ajuste de seguridad ni conocimiento fiable de hechos.

## Casos de uso

- Chat de entretenimiento en ruso: desplegar el GGUF en Ollama y usar el modelo como interlocutor con estética de chat de Telegram, adecuado porque el entrenamiento se hizo sobre pares de respuesta reales.
- Investigación sobre transferencia de estilo: comparar el modelo ajustado con el base Qwen2.5-7B-Instruct usando el conjunto `eval_50.md` y sus estadísticas, viables gracias a que la evaluación es reproducible y de solo biblioteca estándar.
- Generación de datos sintéticos de conversación informal en ruso: producir respuestas con registro coloquial para entrenar o evaluar otros modelos.
- Bots de comunidad con personalidad fija: integrar el GGUF con el `Modelfile` publicado para crear una persona concreta (por ejemplo, "Вадя") en chats de gaming.
- Aprendizaje de pipelines QLoRA: reutilizar `prepare_data.py` y `train.py` como referencia práctica para ajustar estilos conversacionales con una GPU de 12 GB.
- Evaluación de deriva de estilo: utilizar el script `eval.py` contra Ollama para medir tasa de minúsculas iniciales, periodos finales y tacos en respuestas generadas.

## Benchmarks y rendimiento

Evaluación conductual del propio autor sobre 50 diálogos con 400 respuestas (modelo ajustado frente a Qwen2.5-7B-Instruct con el mismo prompt):

| Métrica | zoomer-7b | Base Qwen2.5-7B-Instruct |
|---|---|---|
| Inician en minúscula | 77,7 % | 1,5 % |
| Periodo final de frase | 1,8 % | 33,3 % |
| Respuestas con tacos | 13,3 % | 0,7 % |
| Recuerdo de nombre | 45/50 | 50/50 |
| Respuestas demasiado largas | 9 | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_M ocupa 4,68 GB, por lo que debería caber en GPUs con 6 GB o más; el adaptador LoRA añade 161 MB sobre el modelo base Qwen2.5-7B-Instruct.
- GPU recomendadas: RTX 3060 12 GB es la usada por el autor para entrenar; cualquier GPU con 8 GB o más debería mover la cuantización Q4_K_M con holgura.
- Cabe en GPU de consumo: sí, en tarjetas con 6–8 GB o más según cuantización.
- Despliegue: Ollama (con el `Modelfile` publicado, `num_ctx 8192`), llama.cpp (`llama-cli`), transformers + PEFT + bitsandbytes para el adaptador, y demo ZeroGPU con Qwen2.5-7B-Instruct en bf16 más el adaptador.
- Latencia y throughput: no disponible. Parámetros de muestreo recomendados: `max_new_tokens=96`, temperatura 0,7, top_p 0,95, repetition_penalty 1,1.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zoomer-7b | 7B + LoRA r=16 | 8.192 (entrenado con 1.024) | Evaluación conductual propia; sin benchmarks estándar | Apache 2.0 | Hugging Face (GGUF, adaptador, demo) |
| Qwen/Qwen2.5-7B-Instruct | 7B | 128K tokens (en la versión base publicada) | Base de referencia; el autor compara sobre su evaluación | Apache 2.0 | Hugging Face |
| Otros ajustes de estilo conversacional en ruso | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un asistente: no tiene ajuste de seguridad y carece de conocimiento fiable de hechos; puede alucinar y lo hace con mayor probabilidad al no negarse a inventar.
- Sesgos conocidos: reproduce la jerga, tacos y sesgos de un grupo concreto de chats rusos sobre videojuegos y vida cotidiana.
- Pérdida de rendimiento en recuerdo de nombres (45/50 frente a 50/50 en el base) y mayor proporción de respuestas demasiado largas (9 frente a 0).
- Solo ruso: el sistema pide explícitamente responder en ruso; en otros idiomas el comportamiento no está documentado.
- Datos de entrenamiento de chats privados: los datos brutos no se publican, solo una muestra saneada bajo acceso restringido.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja el uso en producción para fines distintos de investigación y entretenimiento.
- Límite de contexto en la demo: se mantienen los últimos 8 mensajes (6.000 caracteres totales, 2.000 por mensaje).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wwewtech/zoomer-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset: https://huggingface.co/datasets/wwewtech/zoomer-chat-pairs
- Demo ZeroGPU: https://huggingface.co/spaces/wwewtech/zoomer-7b-demo
