# wwewtech/zoomer-7b

## Resumen

zoomer-7b es un modelo de lenguaje conversacional en ruso desarrollado por wwewtech, consistente en un ajuste fino mediante QLoRA del modelo base Qwen/Qwen2.5-7B-Instruct. Su objetivo no es actuar como asistente, sino replicar el estilo de escritura de participantes reales de chats de Telegram en ruso sobre CS2, Dota, videojuegos y vida cotidiana: mensajes cortos, minúsculas, jerga y respuestas conversacionales en lugar de contestaciones de tipo asistente.

El modelo se entrenó sobre 146.927 pares reales de tipo `reply_to` extraídos de siete chats rusos, con 2.998 pares de validación. Se distribuye como adaptador LoRA (PEFT) sobre el modelo base y como archivo GGUF cuantizado en Q4_K_M listo para Ollama y llama.cpp. La licencia es Apache 2.0.

Es relevante ahora porque ilustra una tendencia creciente: modelos de persona y transferencia de estilo entrenados con datos conversacionales reales de dominio específico, útiles para investigación en generación conversacional, estudios de registro lingüístico y aplicaciones de entretenimiento, pero explícitamente no aptos para tareas de asistente, soporte o cualquier uso crítico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-7B-Instruct) con adaptador LoRA |
| Parametros totales | 7B (modelo base); adaptador LoRA de 161 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (configurado en Modelfile); entrenamiento con secuencia máxima de 1.024 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (4,68 GB); LoRA en safetensors; cuantización 4-bit NF4 con doble cuantización durante el entrenamiento |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros, y se ajusta mediante QLoRA con cuantización 4-bit NF4 y doble cuantización, con cómputo en bf16. El adaptador LoRA tiene rango r=16, alpha=16, dropout=0 y se aplica a todas las capas lineales (q, k, v, o, gate, up, down). El entrenamiento se detuvo en el paso 13.500 de 18.365 (aproximadamente 0,74 épocas), con optimizador paged AdamW 8-bit, learning rate 2e-4 con decaimiento coseno, warmup del 3 %, batch de 1 con acumulación de gradiente de 8 y una longitud máxima de secuencia de 1.024 tokens. La pérdida pasó de 6,22 en entrenamiento a 2,71, con 2,59 en validación. Todo el entrenamiento se realizó en una única RTX 3060 de 12 GB bajo WSL2.

Los datos provienen de exportaciones personales de Telegram Desktop del autor. Se construyeron únicamente pares reales de `reply_to_message_id`, sin reenvíos, con contexto de 10 a 600 caracteres y respuesta de 5 a 800 caracteres, deduplicados. El conjunto final contiene 146.927 pares de entrenamiento y 2.998 de validación en formato ChatML. Se usó un system prompt fijo en ruso que instruye al modelo a responder como un participante más de un chat de Telegram, de forma corta y estrictamente en ruso. La exportación final se fusionó a fp16, se convirtió a GGUF F16 y se cuantizó a Q4_K_M con llama.cpp.

## Capacidades

- Generación de texto conversacional en ruso con registro informal de chat de Telegram.
- Transferencia de estilo: replica la manera de escribir de los participantes (mensajes cortos, minúsculas, jerga, preguntas de vuelta, bromas).
- Conversaciones multi-turno con memoria limitada del contexto inmediato (ventana configurada de 8.192 tokens).
- Respuestas de 1 a 3 mensajes cortos, típicamente de 3 a 12 palabras, según el system prompt recomendado.
- No soporta tool calling ni function calling de forma fiable; no está entrenado para ello.
- No soporta agentes ni razonamiento multi-paso estructurado.
- No tiene capacidades de visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe muy limitada: solo ruso; otros idiomas degradan la salida.

## Casos de uso

- Investigación en generación conversacional informal: el modelo permite estudiar cómo se comporta un LLM ajustado con pares reales de respuesta en chats, analizando registro, longitud de mensaje y coherencia conversacional en un corpus controlado.
- Simulación de personajes para entretenimiento: con el system prompt de persona recomendado (por ejemplo, un joven de unos veinte años en un chat de videojuegos), se puede usar en demos interactivas o juegos de rol textuales donde el objetivo es una conversación verosímil, no informativa.
- Estudio de transferencia de estilo y registro lingüístico: útil para comparar cómo distintos ajustes LoRA capturan rasgos de estilo (vulgarismos, muletillas, estructura de respuesta) frente al modelo base.
- Generación de datos sintéticos de conversación informal en ruso: puede producir pares de diálogo con estilo de chat para aumentar datasets de entrenamiento de otros modelos, siempre con revisión humana previa.
- Evaluación de técnicas de RAG sobre estilos conversacionales: el propio autor incluye una ablación de recuperación sobre 56.000 pares de estilo con k=8, útil como referencia para quien quiera añadir una capa de recuperación que aporte contexto factual.
- Pruebas de despliegue local con Ollama y llama.cpp: el GGUF Q4_K_M de 4,68 GB permite validar pipelines de inferencia local en hardware de consumo (por ejemplo, una RTX 3060 de 12 GB) con el Modelfile incluido.
- Análisis de sesgos y memorización en modelos entrenados con datos privados: el modelo sirve como caso de estudio para medir hasta qué punto un ajuste fino sobre chats privados reproduce fragmentos, nombres o detalles personales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica una evaluación conductual y una ablación de recuperación.

Evaluación conductual (`eval/eval_50.md`): 50 diálogos de 8 turnos (400 respuestas) generados con temperatura 0,7 y contexto de 8.192 tokens.

| Metrica | Resultado |
|---|---|
| Respuestas generadas | 400 |
| Glitches (CJK, mezcla de alfabetos) | 0 |
| Flags de memoria ("как меня зовут?") | 6 |
| Recuerdo de nombre | 44/50 |
| Nombres inventados | 4 |
| Respuestas demasiado largas (>35 palabras) | 3 |
| Bucles | 2 |

Ablación de recuperación (`eval/eval_retrieval.json`): RAG complementario sobre 56.000 pares de estilo, 210 pares retenidos, k=8. `sim@1` es la similitud coseno entre la respuesta verdadera y la recuperada en primer lugar; `hit@8` es la proporción de consultas en las que alguna respuesta recuperada tiene similitud ≥0,88 con la verdadera.

| Retriever | sim@1 | sim@8 | hit@8 | register@1 | lexical@8 |
|---|---|---|---|---|---|
| dense e5-base | 0,8430 | 0,8798 | 0,4333 | 0,9429 | 0,8000 |
| + BM25 hybrid | 0,8428 | 0,8803 | 0,4571 | 0,8952 | 0,9048 |
| + bge-reranker-v2-m3 (reply) | 0,8473 | 0,8802 | 0,4714 | 0,8905 | 0,8714 |

El nivel de azar (`rand_sim`) es 0,8360.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,7 GB con el GGUF Q4_K_M; el adaptador LoRA sobre el modelo base en 4-bit NF4 requiere aproximadamente 5-6 GB.
- GPU recomendadas: RTX 3060 12 GB (hardware usado por el autor para el entrenamiento), RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 6-8 GB de VRAM usando Q4_K_M.
- Opciones de despliegue: Ollama (con el Modelfile incluido), llama.cpp, transformers + PEFT + bitsandbytes para el adaptador LoRA. No se menciona soporte de vLLM ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zoomer-7b | 7B (base Qwen2.5-7B-Instruct) | 8.192 tokens configurados | Estilo conversacional ruso informal (QLoRA) | Apache 2.0 | Hugging Face (adaptador + GGUF) |
| Qwen2.5-7B-Instruct | 7B | 32.768 tokens (modelo base) | Asistente generalista multilingüe | Apache 2.0 | Hugging Face |
| Modelos de persona/estilo rusos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base Qwen2.5-7B-Instruct es la referencia directa: mismo tamaño, contexto nativo mayor y capacidades de asistente, pero sin el estilo de chat informal ruso que zoomer-7b aprende. No se dispone de información sobre otros modelos comparables de estilo conversacional en ruso.

## Limitaciones y advertencias

- Solo ruso: otros idiomas producen salida degradada o rota.
- Lenguaje soez e insultos forman parte del estilo aprendido; el modelo puede ser grosero.
- Sin fundamentación factual: fechas, marcadores, cambios de plantilla, precios y datos personales se inventan con frecuencia. Requiere una capa RAG si se necesitan hechos.
- Posible memorización: entrenado con chats privados; puede reproducir fragmentos, nombres o detalles personales del conjunto de entrenamiento. No publicar generaciones sin revisión.
- No es un asistente: no sigue instrucciones de forma fiable y no debe usarse en soporte al cliente, medicina, legal ni tareas críticas de seguridad.
- Escala 7B: razonamiento, contexto largo y capacidades de instrucción limitadas.
- Sin ajuste de seguridad: no hay alineación de seguridad aplicada.
- El recuento de parámetros del repositorio no está verificado; no se deben inferir tamaños de pesos ni VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wwewtech/zoomer-7b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset (acceso restringido): https://huggingface.co/datasets/wwewtech/zoomer-chat-pairs
