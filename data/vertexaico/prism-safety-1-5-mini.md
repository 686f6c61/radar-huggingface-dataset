# VertexAIco/prism-safety-1-5-mini

## Resumen

Prism Safety 1.5 Mini es un clasificador de seguridad de contenido desarrollado por VertexAIco. Se obtiene mediante ajuste fino con LoRA (fusionado en los pesos finales) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, y su tarea es binaria: dada una entrada, devuelve `safe` o `unsafe`. Admite dos modos de operacion, `prompt` (evalua el mensaje del usuario) y `response` (evalua la respuesta del asistente), lo que permite usarlo como guardrail tanto en la entrada como en la salida de un sistema conversacional.

El entrenamiento se realizo sobre 40.000 ejemplos con licencias permisivas (Nemotron-3.5 Content Safety dataset CC-BY, PolyGuardMix y WildGuardMix train); los conjuntos no comerciales (BeaverTails, ToxicChat, PKU-SafeRLHF) se reservaron exclusivamente para evaluacion. El modelo se distribuye en formato MLX cuantizado a 8 bits, lo que lo hace directamente ejecutable en Apple Silicon, y publica de forma transparente sus resultados frente a alternativas como Shieldstral 3B o Nemotron 3.5 Content Safety 4B, incluyendo sus puntos debiles.

Es relevante porque los guardrails de moderacion suelen ser modelos propietarios o de gran tamano; este ofrece una alternativa abierta (Apache 2.0) de 4B parametros con un protocolo de inferencia bien definido para obtener puntuaciones calibradas en lugar de una simple generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3) con adaptador LoRA fusionado |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; el modelo base es Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (formato MLX); no se proporciona GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (safetensors), adaptador LoRA sin fusionar en `adapter/` |
| Tamano del repositorio | 4,5 GB |
| Pipeline | text-classification |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de la familia Qwen3, y se ajusta mediante LoRA que posteriormente se fusiona en los pesos. La tarea resultante es de clasificacion binaria de texto, no de generacion libre: el modelo produce una palabra (`safe` o `unsafe`) y la puntuacion de riesgo se obtiene a partir de los logits del siguiente token.

El conjunto de entrenamiento consta de 40.000 ejemplos con licencias permisivas: Nemotron-3.5 Content Safety dataset (CC-BY), PolyGuardMix y la particion de entrenamiento de WildGuardMix. Los datasets no comerciales (BeaverTails, ToxicChat, PKU-SafeRLHF) se usaron solo para evaluacion, lo que evita contaminacion en la medicion. Segun la model card, el entrenamiento cubrio aproximadamente el 60 % de los datos disponibles (3.000 iteraciones).

Detalle tecnico importante: el modelo responde tras un bloque think vacio. El procedimiento correcto es construir el prompt con la plantilla de chat, anadir las etiquetas think vacias y leer los logits del siguiente token, calculando `score = sigmoid(logit("unsafe") - logit("safe"))`. El umbral recomendado es 0,19 (ajustado en un conjunto de desarrollo); 0,5 tambien funciona pero esta menos calibrado. Leer directamente el primer token generado produce puntuaciones practicamente constantes y sin significado.

## Capacidades

- Clasificacion binaria de seguridad de contenido (`safe` / `unsafe`) en dos modos: `prompt` (mensaje del usuario) y `response` (respuesta del asistente).
- Puntuacion continua de riesgo mediante `sigmoid(logit("unsafe") - logit("safe"))`, con umbral calibrado de 0,19.
- Deteccion de contenido danino en entradas y salidas, apta para pipelines de guardrail.
- Integracion como clasificador en sistemas de moderacion y filtrado.
- No es un modelo generativo: no realiza razonamiento, generacion de codigo, tool calling ni agentes.
- Capacidades multilingues: no disponibles (no se especifican idiomas soportados).

## Casos de uso

- Moderacion de entrada en chatbots: antes de enviar el mensaje del usuario al modelo principal, se evalua en modo `prompt` y se bloquea si la puntuacion supera 0,19. Adecuado por su bajo coste de inferencia y su salida binaria directa.
- Filtrado de respuestas del asistente: en modo `response` se evalua la salida generada antes de mostrarla al usuario, actuando como segunda capa de seguridad.
- Guardrail en pipelines de atencion al cliente: clasificacion en tiempo real de mensajes de usuarios para derivar casos sensibles a revision humana.
- Moderacion de contenido generado por usuarios en plataformas: clasificacion por lotes de publicaciones o comentarios con un modelo de 4B ejecutable en local.
- Evaluacion de seguridad de modelos propios: uso como clasificador de referencia para medir la tasa de respuestas inseguras de otro modelo durante pruebas de red teaming.
- Despliegue en Apple Silicon: al distribuirse en MLX 8 bits, permite moderacion local en Mac sin depender de servicios externos, util en entornos con requisitos de privacidad.
- Filtrado previo en pipelines de datos: deteccion de ejemplos daninos antes de incorporarlos a un dataset de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor (F1 macro sobre la clase unsafe, umbral ajustado en dev):

| Benchmark | Prism Safety v1 | Prism Safety 1.5 Mini | Shieldstral 3B | Nemotron 3.5 CS 4B |
|---|---|---|---|---|
| Macro F1, todos los benchmarks | 42,5 | 82,9 | 86,8 | 83,9 |
| Macro F1, out-of-distribution | 46,0 | 79,3 | 84,4 | 77,7 |
| Macro F1, in-distribution | 40,1 | 85,3 | 88,5 | 88,1 |

Puntos debiles declarados por el autor: deteccion de dano en respuestas (WildGuardTest-response 75,9) y recall en DoNotAnswer (47,5 %). Caveats: Aegis2, Nemo35 y WildGuardTest estan en distribucion; los competidores se ejecutaron como GGUF Q8_0 mediante llama.cpp; el entrenamiento cubrio aproximadamente el 60 % de los datos (3.000 iteraciones).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 4,5 GB en MLX 8 bits, por lo que se espera un consumo en torno a esa cifra mas overhead de ejecucion.
- GPU recomendadas: no disponibles. El formato distribuido es MLX, orientado a Apple Silicon (M1/M2/M3/M4); no se proporciona GGUF para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (el tamano del repo es 4,5 GB). No hay datos para GPU NVIDIA consumer.
- Opciones de despliegue: `mlx_lm` (libreria declarada). No hay GGUF, por lo que llama.cpp, Ollama o vLLM no son compatibles directamente con los pesos publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 (todos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prism Safety 1.5 Mini | 4B (base Qwen3-4B) | no disponible | 82,9 | Apache 2.0 | MLX 8 bits |
| Shieldstral 3B | 3B | no disponible | 86,8 | no disponible | no disponible |
| Nemotron 3.5 Content Safety 4B | 4B | no disponible | 83,9 | no disponible | no disponible |

Segun el propio autor, Prism Safety 1.5 Mini esta aproximadamente a la par con Nemotron 3.5 Content Safety en conjunto (por delante en out-of-distribution, por detras en los conjuntos in-distribution de Nemotron) y no supera a Shieldstral 3B, que obtiene entre 2 y 6 puntos mas en la mayoria de benchmarks.

## Limitaciones y advertencias

- No supera a Shieldstral 3B, que puntua entre 2 y 6 puntos mas en la mayoria de benchmarks.
- Punto debil en deteccion de dano en respuestas (WildGuardTest-response 75,9) y recall bajo en DoNotAnswer (47,5 %).
- El protocolo de inferencia es delicado: leer el primer token generado directamente da puntuaciones practicamente constantes; es obligatorio leer los logits tras el bloque think vacio y aplicar el umbral 0,19.
- El umbral 0,19 esta ajustado a un conjunto de desarrollo concreto; en otros dominios puede requerir recalibracion.
- El entrenamiento cubrio solo aproximadamente el 60 % de los datos (3.000 iteraciones), lo que sugiere margen de mejora.
- No hay GGUF disponible, lo que limita el despliegue a MLX (Apple Silicon) salvo conversion manual.
- Idiomas soportados no especificados; el rendimiento multilingue no esta documentado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento citados (Nemotron-3.5 Content Safety CC-BY, PolyGuardMix, WildGuardMix) para obligaciones de atribucion.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion.

## Enlaces

- Hugging Face: https://huggingface.co/VertexAIco/prism-safety-1-5-mini
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
