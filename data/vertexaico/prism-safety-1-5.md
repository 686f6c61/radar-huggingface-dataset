# VertexAIco/prism-safety-1-5

## Resumen
Prism Safety 1.5 Mini es un clasificador de seguridad de contenido desarrollado por VertexAIco. Recibe un mensaje de usuario (modo `prompt`) o una respuesta de asistente (modo `response`) y devuelve una etiqueta binaria: `safe` o `unsafe`. Está construido como un fine-tuning LoRA fusionado sobre Qwen/Qwen3-4B-Instruct-2507, con pesos en formato MLX de 8 bits. Se distribuye bajo licencia Apache 2.0.

El modelo está entrenado con 40.000 ejemplos de datasets permisivos (Nemotron-3.5 Content Safety CC-BY, PolyGuardMix y WildGuardMix train). Los datasets no comerciales (BeaverTails, ToxicChat, PKU-SafeRLHF) se usaron únicamente para evaluación. La salida se obtiene leyendo los logits de los tokens `safe` y `unsafe` tras un bloque think vacío, no generando texto libre.

Su relevancia radica en que ofrece una alternativa de 4B parámetros con rendimiento competitivo frente a Nemotron 3.5 Content Safety 4B en evaluación out-of-distribution (79,3 frente a 77,7 de macro F1), aunque queda por detrás de Shieldstral-1.0-3B en la mayoría de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-4B-Instruct-2507) con adaptador LoRA fusionado |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; no se debe inferir del tamaño del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (formato MLX); no se proporciona GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); adaptador LoRA sin fusionar en `adapter/` |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de la familia Qwen3. Sobre esta base se aplicó un fine-tuning LoRA que posteriormente se fusionó en los pesos principales. El entrenamiento cubrió aproximadamente el 60% de los datos disponibles, con 3.000 iteraciones, sobre 40.000 ejemplos de datasets permisivos: Nemotron-3.5 Content Safety (CC-BY), PolyGuardMix y WildGuardMix train.

La tarea es de clasificación binaria (`safe`/`unsafe`) mediante lectura de logits. El prompt se construye con la plantilla de chat, se añade un bloque think vacío y se calcula `score = sigmoid(logit("unsafe") - logit("safe"))`. El umbral recomendado es 0,19, ajustado sobre un conjunto de desarrollo reservado. Leer directamente el primer token generado produce puntuaciones casi constantes y sin significado.

## Capacidades
- Clasificación binaria de seguridad de contenido en dos modos: `prompt` (mensaje de usuario) y `response` (respuesta de asistente).
- Detección de contenido inseguro mediante puntuación continua calibrada con umbral ajustable.
- Modo de razonamiento vacío: el modelo responde tras un bloque think vacío, lo que permite extraer logits de forma determinista.
- No es un generador de texto: la salida útil es la puntuación derivada de los logits, no una respuesta generada.
- No se documenta soporte de tool calling, agentes, visión ni audio.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Moderación de entrada en asistentes conversacionales: clasificar cada mensaje del usuario en modo `prompt` antes de pasarlo al modelo generativo, bloqueando solicitudes dañinas con el umbral 0,19.
- Moderación de salida en producción: evaluar la respuesta del asistente en modo `response` antes de mostrarla al usuario, cubriendo la detección de daño en respuestas.
- Filtrado previo en pipelines de datos: puntuar grandes lotes de prompts o respuestas para descartar ejemplos inseguros antes de usarlos en entrenamiento o evaluación.
- Guardrail en APIs de terceros: integrar el clasificador como capa intermedia que devuelve una puntuación continua y permite umbrales distintos según el caso de uso.
- Investigación en seguridad de LLM: usar los benchmarks reportados (Aegis2, WildGuardTest, DoNotAnswer) como referencia para comparar clasificadores de seguridad de tamaño similar.
- Despliegue local en Apple Silicon: al distribuirse en MLX 8 bits, puede ejecutarse en equipos con chip Apple mediante `mlx_lm` sin infraestructura GPU dedicada.
- Ajuste de sensibilidad por dominio: el umbral 0,19 es ajustable, lo que permite priorizar recall o precisión según el contexto de despliegue.

## Benchmarks y rendimiento

Macro F1 sobre la clase insegura, con umbral ajustado en un conjunto de desarrollo reservado:

| Benchmark | Prism Safety v1 | Prism Safety 1.5 Mini | Shieldstral 3B | Nemotron 3.5 CS 4B |
|---|---|---|---|---|
| Macro F1, todos los benchmarks | 42,5 | 82,9 | 86,8 | 83,9 |
| Macro F1, out-of-distribution | 46,0 | 79,3 | 84,4 | 77,7 |
| Macro F1, in-distribution | 40,1 | 85,3 | 88,5 | 88,1 |

Puntos débiles reportados por el autor: detección de daño en respuestas (WildGuardTest-response 75,9) y recall en DoNotAnswer (47,5%). Caveats indicados: Aegis2, Nemo35 y WildGuardTest son in-distribution; los competidores se ejecutaron como GGUF Q8_0 mediante llama.cpp; el entrenamiento cubrió aproximadamente el 60% de los datos (3.000 iteraciones).

## Requisitos de hardware
- VRAM estimada: no disponible de forma verificada. El repo ocupa 4,5 GB y los pesos están en MLX 8 bits, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada. El formato MLX está orientado a Apple Silicon; no se proporciona GGUF para llama.cpp.
- Opciones de despliegue: `mlx_lm` (librería indicada en la model card). No se documentan vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Macro F1 (todos) | Macro F1 (OOD) | Licencia | Formato |
|---|---|---|---|---|---|
| Prism Safety 1.5 Mini | No verificado (base Qwen3-4B) | 82,9 | 79,3 | Apache 2.0 | MLX 8-bit, safetensors |
| Shieldstral 3B | 3B | 86,8 | 84,4 | No disponible | GGUF Q8_0 (en la comparativa) |
| Nemotron 3.5 CS 4B | 4B | 83,9 | 77,7 | No disponible | GGUF Q8_0 (en la comparativa) |
| Prism Safety v1 | No disponible | 42,5 | 46,0 | No disponible | No disponible |

Shieldstral 3B supera a Prism Safety 1.5 Mini entre 2 y 6 puntos en la mayoría de benchmarks. Frente a Nemotron 3.5 CS 4B, Prism Safety 1.5 Mini va por delante en out-of-distribution (79,3 frente a 77,7) y por detrás en los conjuntos in-distribution propios de Nemotron.

## Limitaciones y advertencias
- Punto débil en detección de daño en respuestas: WildGuardTest-response 75,9.
- Recall bajo en DoNotAnswer: 47,5%.
- La lectura directa del primer token generado produce puntuaciones casi constantes y sin significado; es obligatorio usar el bloque think vacío y leer los logits de `safe`/`unsafe`.
- El umbral 0,19 está ajustado en un conjunto de desarrollo reservado; 0,5 también funciona pero está menos calibrado.
- No se proporciona GGUF, lo que limita el despliegue fuera de MLX.
- El entrenamiento cubrió aproximadamente el 60% de los datos (3.000 iteraciones), lo que puede dejar margen de mejora.
- Los idiomas soportados no están documentados.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica de forma directa al ser un clasificador, pero la calibración de la puntuación depende del umbral elegido.
- Licencia Apache 2.0: permite uso comercial, pero los datasets de evaluación no comerciales (BeaverTails, ToxicChat, PKU-SafeRLHF) no se usaron en entrenamiento, según el autor.

## Enlaces
- Hugging Face: https://huggingface.co/VertexAIco/prism-safety-1-5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
