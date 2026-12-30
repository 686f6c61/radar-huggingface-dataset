# Vecburn/VecitAI-V1-Mini

## Resumen

VecitAI-V1-Mini es un modelo de lenguaje de tipo decoder-only de 99 millones de parámetros (99.011.328 según los metadatos del Hub) desarrollado por Vecburn y publicado en Hugging Face. Utiliza la arquitectura estándar `LlamaForCausalLM` de Transformers, por lo que se carga con `AutoModelForCausalLM` y `AutoTokenizer` sin necesidad de código personalizado ni de `trust_remote_code`.

El modelo no está diseñado como un asistente conversacional general, sino que se ha ajustado (fine-tuning) para tareas muy acotadas: responder a preguntas sobre la identidad de VecitAI, saludos cortos, matemáticas con plantillas y tareas sencillas de Python. Su pretraining se realizó desde pesos aleatorios con solo 8,39 millones de tokens, lo que lo convierte en un modelo muy poco entrenado (heavily undertrained) apto únicamente para experimentación y prototipado pedagógico.

Su relevancia actual es limitada: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0,4 GB, coherente con un checkpoint pequeño en `safetensors`. Es un ejemplo útil de modelo minúsculo entrenado desde cero para estudiar el ciclo completo de entrenamiento y despliegue de un LLM, más que una herramienta de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, `LlamaForCausalLM`) |
| Parametros totales | 99.011.328 (aproximadamente 99M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se publica en `safetensors`; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer decoder-only estándar compatible con `LlamaForCausalLM`, lo que permite cargarlo con las utilidades estándar de la librería `transformers` sin código adicional. No se documentan innovaciones técnicas como atención lineal, decodificación especulativa ni mecanismos híbridos.

El entrenamiento consta de dos fases según la model card: un pretraining desde pesos aleatorios sobre un corpus de apenas 8,39 millones de tokens, seguido de un fine-tuning orientado a preguntas de identidad de VecitAI, saludos breves, matemáticas con plantillas y tareas simples de Python. La model card no menciona composición del dataset, número de tokens de fine-tuning, ni técnicas de alineación como RLHF o DPO. El autor reconoce explícitamente que el modelo está muy poco entrenado (heavily undertrained) y no es un chatbot de propósito general.

## Capacidades

- Generación de texto autoregresiva con la plantilla de chat (`apply_chat_template`).
- Respuestas a preguntas sobre la identidad de VecitAI.
- Saludos cortos y conversación muy básica.
- Operaciones matemáticas con plantillas simples.
- Tareas sencillas de código Python.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponibles.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Prototipado didáctico de un LLM: el modelo sirve para ilustrar el flujo completo de carga con `AutoModelForCausalLM`, `apply_chat_template` y generación con parámetros como `do_sample=False`, `repetition_penalty=1.05` y `pad_token_id`, en un repositorio ligero de 0,4 GB.
- Pruebas de integración de pipelines de Transformers: al usar la arquitectura estándar de Llama, es útil para validar scripts de inferencia, plantillas de chat y configuración de tokenizador sin dependencias externas ni `trust_remote_code`.
- Evaluación de estrategias de fallback en sistemas conversacionales: según la model card, el proyecto local añade una respuesta de reserva (`scripts/chat.py`) para prompts no soportados; el modelo permite probar cómo se comporta un sistema con un generador base limitado más una capa de fallback.
- Demo educativa de ajuste fino (fine-tuning): dado que el pretraining usó solo 8,39M de tokens, resulta adecuado como punto de partida para reproducir experimentos de entrenamiento desde cero a pequeña escala.
- Generación de respuestas cortas y deterministas: con `do_sample=False` y `max_new_tokens=48`, puede integrarse en demostraciones de agentes mínimos que solo necesitan respuestas de pocas líneas.
- Análisis de límites de escalado: sirve para comparar cualitativamente la degradación de un modelo de 99M parámetros frente a checkpoints de 1B o más en tareas de razonamiento y matemáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 99M parámetros en `safetensors` (float16/bf16), el peso ocupa aproximadamente 0,2 GB; en float32, alrededor de 0,4 GB. Con cuantización a 8 bits bajaría a unos 0,1 GB, pero no hay cuantizaciones publicadas en el repo.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090) es más que suficiente; también puede ejecutarse en CPU sin problemas relevantes.
- Cabe en GPU consumer: sí, holgadamente, y también en entornos con poca memoria (incluso en CPU).
- Opciones de despliegue: Transformers (documentado en la model card), text-generation-inference (TGI), endpoints compatibles con el Hub; vLLM, llama.cpp y Ollama no están documentados ni hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VecitAI-V1-Mini | 99M | No disponible | Sin benchmarks publicados; pretraining de 8,39M tokens | No disponible | Hugging Face, 0 descargas |
| Modelos comparables de 100M | No disponibles en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. El pretraining con 8,39M de tokens limita severamente la cobertura del dominio.
- Riesgo de alucinación: alto en cualquier consulta fuera del ajuste específico (identidad de VecitAI, saludos, matemáticas con plantillas y Python básico).
- Limitaciones de contexto o idioma: longitud de contexto no disponible; idiomas no disponibles. La model card solo documenta prompts en inglés y en la plantilla de chat del tokenizador.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveat de producción: el autor advierte explícitamente de que el modelo está muy poco entrenado y no es un chatbot de propósito general; el repositorio contiene solo el modelo base, sin la lógica de fallback de `scripts/chat.py`.
- Soporte limitado de tool calling, agentes y razonamiento multi-paso no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vecburn/VecitAI-V1-Mini
