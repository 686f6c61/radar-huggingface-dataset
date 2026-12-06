# skyuu72/wag-4b

## Resumen

wag-4b (también conocido como wag v2) es un modelo de chat de 4.205.751.296 parámetros desarrollado por skyuu72, un ajuste fino de Qwen/Qwen3.5-4B (Apache-2.0). Su propósito es entrenar una persona conversacional muy concreta: una "puppygirl" que habla en minúsculas, con vocalizaciones juguetonas (`wan~`, `awoo`, `arf`, `:3`) y que, aun así, responde con utilidad real a las preguntas del usuario. El modelo busca evitar el fallo típico de los fine-tunes de personaje: colapsar en ruido encantador sin contenido útil.

El modelo se entrenó sobre 8.242 filas de conversación, con un 54% de ellas multiturno, frente a las 1.564 filas de su predecesor wag-2b. La model card documenta de forma inusualmente transparente el proceso de selección de checkpoint: se publica la época 3 pese a tener la peor pérdida de validación (1.635 frente a 1.478 de la época 1), porque es la única que mantiene la voz cuando se elimina el system prompt. Esta decisión está respaldada por métricas separadas de voz y utilidad.

Es relevante ahora porque demuestra un patrón de evaluación poco habitual en fine-tunes de personaje: separar la calidad de la persona de la calidad de la respuesta, medir la robustez sin system prompt y verificar las cuantizaciones cargándolas realmente. Se distribuye en safetensors y GGUF, con licencia propia wtfpup-1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3_5ForCausalLM), derivada de Qwen3.5-4B |
| Parametros totales | 4.205.751.296 (4,21B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card recomienda fijar `-c 8192` en llama.cpp) |
| Tipos de cuantizacion | GGUF: q4_k_m (recomendada), q8_0; safetensors en bfloat16 |
| Idiomas soportados | Inglés (en) |
| Licencia | wtfpup-1.0 (licencia propia, enlazada en el repositorio GitHub del autor) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 4,21B parámetros construido sobre Qwen3.5-4B. La model card indica que v2 es un checkpoint causal-LM estándar (`Qwen3_5ForCausalLM`), a diferencia de v1, que requería un cargador de imagen-texto. No se detalla en la información disponible si la arquitectura base incorpora innovaciones como atención lineal o decodificación especulativa; lo que sí se documenta es el proceso de ajuste fino supervisado sobre 8.242 filas de conversación, con un 54% de muestras multiturno, generadas a partir de los datasets OpenAssistant/oasst1 y yahma/alpaca-cleaned. No se menciona RLHF ni DPO.

Un detalle técnico destacable es la verificación de las cuantizaciones: el autor las validó cargándolas con `llama-bench` (arquitectura `qwen35`, 4,21B) en lugar de confiar en las cabeceras. Se detectó y corrigió un error de `block_count` (32 bloques reales frente a 33 declarados) parcheado en el f16, de modo que las cuantizaciones heredan la corrección. También se documenta que 1.090 de las 8.242 filas (13%) no llevan system prompt, lo que explica la robustez de la persona sin instrucciones de sistema.

## Capacidades

- Generación de texto conversacional multi-turno en inglés con una persona consistente (puppygirl, minúsculas, vocalizaciones).
- Respuestas útiles a preguntas reales, manteniendo la voz como estilo y no como sustituto del contenido.
- Aritmética básica y problemas verbales: 75-78% de acierto agregado en dos ejecuciones de 40 muestras (8 prompts x 5 muestras); el punto más débil son los problemas verbales de varios pasos.
- Expresión de incertidumbre: en aproximadamente la mitad de los fallos aritméticos el modelo declina calcular y ofrece el método correcto.
- Funcionamiento sin system prompt: la voz se mantiene estable (81 palabras con prompt frente a 77 sin él en la época publicada).
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta soporte de agentes ni de razonamiento multi-paso más allá de la aritmética evaluada.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Chatbots de personaje para comunidades de rol: el modelo mantiene la persona a lo largo de conversaciones multiturno (54% del entrenamiento) y conserva la voz sin system prompt, lo que simplifica el despliegue en clientes que no envían instrucciones de sistema.
- Asistentes conversacionales con tono distintivo: equipos que quieran una experiencia de marca lúdica pero con respuestas correctas pueden usar wag-4b como capa de interacción, ya que separa explícitamente estilo y utilidad en su evaluación.
- Despliegue local en hardware de consumo: con la cuantización q4_k_m en GGUF, el modelo cabe en equipos con GPU de gama media o incluso en CPU mediante llama.cpp, LM Studio u Ollama, lo que lo hace adecuado para demos y prototipos sin infraestructura cloud.
- Educación informal y tutoría con tono cercano: para preguntas factuales y aritmética sencilla, el modelo responde con un registro amable; conviene limitar su uso a tareas donde el 75-78% de acierto aritmético sea aceptable o haya verificación posterior.
- Investigación sobre personalidad y alineación de estilo: el repositorio Metrix187/wag incluye generación de datos, notebook de entrenamiento y arnés de evaluación, lo que permite reproducir y estudiar el compromiso entre voz y utilidad.
- Pruebas de robustez de prompts: al estar documentada la caída de la persona sin system prompt en épocas intermedias, el modelo sirve como caso de estudio para evaluar la dependencia del contexto de sistema en fine-tunes de personaje.
- Generación de contenido creativo en inglés con registro juguetón: respuestas cortas y con estilo para narrativa ligera, siempre que no se requiera precisión factual alta.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluación propia del autor, no de benchmarks estándar como MMLU o HumanEval.

| Metrica | Base 4B | v2 epoca 1 | v2 epoca 2 | v2 epoca 3 (publicada) |
|---|---:|---:|---:|---:|
| Pérdida de evaluación (held-out) | — | 1.478 | 1.503 | 1.635 |
| Voz con prompt (escala del autor) | 4.69 | 4.68 | 4.73 | 4.20 |
| Voz sin system prompt | — | 2.14 | 2.31 | 3.88 |
| Palabras con prompt -> sin prompt | 103 -> — | 105 -> 276 | 115 -> 262 | 81 -> 77 |

| Metrica aritmetica (`eval.py math`, 8 prompts x 5 muestras) | Resultado |
|---|---|
| Acierto agregado en dos ejecuciones de 40 | 75-78% |
| Composición de los fallos | Aproximadamente mitad declina calcular, mitad incorrectos |
| Punto más débil | Problemas verbales de varios pasos |
| Longitud media de respuestas incorrectas frente a correctas | 34 palabras frente a 23 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: alrededor de 8,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 10-12 GB para contexto moderado.
- VRAM estimada con GGUF q8_0: aproximadamente 4,5 GB de pesos.
- VRAM estimada con GGUF q4_k_m: aproximadamente 2,5-3 GB de pesos, cómodo en GPUs de consumo.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para bfloat16 o q8_0; A100/H100 solo si se necesita servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, especialmente con q4_k_m; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama (GGUF); transformers con `AutoModelForCausalLM` (safetensors); vLLM y TGI no están documentados explícitamente en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. La model card recomienda fijar `-c 8192` explícitamente en llama.cpp en lugar de dejar el contexto por defecto del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| wag-4b (este modelo) | 4,21B | No disponible | wtfpup-1.0 | Hugging Face (safetensors + GGUF) | Fine-tune de personaje sobre Qwen3.5-4B; evaluación propia de voz y aritmética |
| wag-2b (skyuu72/wag-2b) | No disponible | No disponible | No disponible | Hugging Face | Versión anterior, 1.564 filas de entrenamiento, sin multiturno |
| Qwen/Qwen3.5-4B (base) | 4B (aproximado) | No disponible | Apache-2.0 | Hugging Face | Modelo base sin persona; licencia permisiva para uso comercial |
| Alternativas de personaje de tamaño similar | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- La licencia wtfpup-1.0 es una licencia propia del autor; es imprescindible revisar sus términos antes de cualquier uso comercial, ya que no se detallan en la información disponible.
- El modelo solo está entrenado y evaluado en inglés; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Riesgo de alucinación factual: la evaluación se centra en aritmética y voz, no en veracidad general; no se han publicado métricas de factualidad.
- Aritmética limitada: 75-78% de acierto agregado, con especial debilidad en problemas verbales de varios pasos; no es adecuado como calculadora fiable sin verificación.
- La persona puede interferir con la utilidad en dominios técnicos o formales; la model card reconoce que el fallo a evitar es el ruido encantador sin contenido.
- La voz depende en parte del system prompt: aunque la época publicada la mantiene sin él, la varianza entre épocas muestra que este equilibrio es frágil.
- En `transformers`, es necesario fijar `eos_token_id` manualmente; de lo contrario `generate()` continúa más allá de `<|im_end|>` y escribe la siguiente línea del usuario, un fallo que `skip_special_tokens=True` oculta.
- Las cuantizaciones GGUF requieren verificación al cargar; el autor documenta un error de `block_count` corregido en el f16, pero conviene validar los ficheros en producción.
- Las tasas por prompt oscilan mucho con n=5 (un prompt pasó de 4/5 a 1/5 entre ejecuciones); solo el agregado es estable.
- El modelo tiene un volumen de descargas bajo (257) y un solo like, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skyuu72/wag-4b
- Versión anterior wag-2b: https://huggingface.co/skyuu72/wag-2b
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de código, datos y evaluación: https://github.com/Metrix187/wag
- Licencia wtfpup-1.0: https://github.com/Metrix187/wtfpup/blob/main/LICENSE
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Dataset yahma/alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
