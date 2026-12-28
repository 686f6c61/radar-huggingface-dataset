# yassermakram/franco-gemma-4-E4B-it-lora

## Resumen
Franco Gemma 4 E4B-it LoRA es un adaptador LoRA (PEFT) publicado por el usuario yassermakram sobre el modelo base `google/gemma-4-E4B-it`. Su tarea es convertir texto escrito en arabizi egipcio (también llamado franco), la transliteración del árabe con caracteres latinos y dígitos que se usa en chats, a escritura árabe tal y como la escribiría un hablante egipcio en una conversación, preservando palabras en inglés, nombres de producto, cláusulas completas en inglés, números, puntuación, saltos de línea y cualquier texto que ya estuviera en árabe.

El adaptador se destiló a partir de Gemma 4 31B (`gemma4:31b-it-q8_0`) sobre 3.000 ejemplos verificados por ida y vuelta (árabe-franco-árabe), con un conjunto de entrenamiento de 2.850 ejemplos y 150 de validación. Según la model card, permite inferencia local en aproximadamente 4,7 GiB de asignación GTT en Vulkan (base QAT GGUF `Q4_K_XL` más LoRA) quedando a 0,9 puntos porcentuales del modelo Gemma 4 26B-A4B, que requiere aproximadamente 14-16 GB.

El adaptador incluye pesos LoRA en safetensors, un fichero GGUF F16 de LoRA para llama.cpp y soporte de cuantización mediante el base GGUF. La licencia declarada es MITNC-1.0 y los idiomas cubiertos son árabe e inglés. Está diseñado para integrarse en la aplicación [franco](https://github.com/barmag/franco) de conversión local de Franco egipcio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el decodificador de texto de Gemma 4 E4B-it; únicamente las 258 proyecciones lineales del decodificador de texto (`q/k/v/o_proj`, `gate/up/down_proj` en 42 capas, excluyendo 18 capas con `k_proj`/`v_proj` compartidos por KV) |
| Parametros totales | No disponible de forma verificada. El adaptador LoRA tiene 69.763.072 parámetros entrenables (0,87% del modelo). El recuento de parámetros del modelo base no se declara en la información proporcionada |
| Parametros activos | No aplica (el adaptador LoRA no es MoE; el modelo base no declara parámetros activos en la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base GGUF cuantizable (`Q4_K_XL` QAT citado en la evaluación); LoRA F16 en GGUF para llama.cpp; safetensors PEFT |
| Idiomas soportados | Ar (árabe), en (inglés) |
| Licencia | MITNC-1.0 (`license: other`, `license_link: LICENSE`) |
| Formato de pesos | `adapter_model.safetensors` (PEFT LoRA, `r=32`, `alpha=64`), `franco-e4b-3k-lora-f16.gguf` (134 MB, 516 tensores), `adapter_config.json` |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 32 con `lora_alpha=64`, `lora_dropout=0.05` y `bias="none"`, aplicado exclusivamente sobre las 258 proyecciones lineales del decodificador de texto de `google/gemma-4-E4B-it` (el espejo BF16 usado fue `unsloth/gemma-4-E4B-it`, con licencia Apache 2.0). La model card indica que la visión, el audio y los embeddings no se entrenan (texto truncado en la información disponible). El adaptador entrena 69.763.072 parámetros, un 0,87% del total.

El conjunto de destilación tiene 3.000 ejemplos con partición 2.850 de entrenamiento y 150 de validación estratificada (A=58, B=58, C=22, D=12). El profesor fue `gemma4:31b-it-q8_0` con `think=false`, `temperature=0`, preservación de dígitos ASCII, regla de nombres propios árabes y guía de dígitos extendidos en Franco. La composición por bloques es: A (1.044) tweets coloquiales egipcios reales del dataset `amgadhasan/arabic_tweets_dialects`, filtrados y convertidos árabe-Franco-árabe 31B; B (1.185) chat cotidiano sintético con subconjuntos de chat diario (277), trabajo/tecnología con términos latinos (307), cláusulas mixtas en inglés (181), árabe y Franco mezclados (87), actualizaciones multilínea y listas (163) y párrafos de 35-65 palabras (170); C (528) casos difíciles egipcios (dígitos extendidos con apóstrofo mezclados con números reales, prefijos y sufijos pegados, nombres propios árabes o egipcios junto a apps extranjeras, homógrafos, abreviaturas y typos); D (243) turnos de continuación 4-shot para edición dirigida. El filtrado de calidad descartó el 4,3% (78/1.816) de los ejemplos sintéticos B+C por fallos de ida y vuelta o de preservación del inglés; el 47,7% (1.314/2.757) de la muestra seleccionada tuvo coincidencia exacta de ida y vuelta y la diferencia media de palabras fue del 6,52%. La auditoría de fugas reporta 0 solapamientos exactos, de subcadena o de 4-gramas (>= 0,25) con los conjuntos de evaluación, ejemplos del prompt o mensajes privados reservados.

## Capacidades
- Transcripción de arabizi egipcio (Franco) a escritura árabe en registro de chat egipcio.
- Preservación de palabras y cláusulas en inglés, nombres de producto, números, puntuación y saltos de línea.
- Respeto del texto que ya está en escritura árabe (no lo reescribe innecesariamente).
- Manejo de dígitos extendidos o con apóstrofo, prefijos y sufijos pegados, homógrafos, abreviaturas y erratas propios del Franco egipcio.
- Preservación de ediciones manuales del usuario cuando la escritura continúa (turnos de continuación 4-shot).
- Comportamiento con y sin ejemplos en el prompt (`shots=0` y `shots=3`).
- Soporte de `enable_thinking=false` en la evaluación; la model card menciona las etiquetas think como parte del comportamiento del modelo base, no como característica evaluada.
- Capacidades del modelo base no describibles aquí porque la información proporcionada no las detalla (visión, audio y embeddings quedan fuera del adaptador).
- No hay evidencia en la información disponible de soporte de tool calling o function calling específico del adaptador.

## Casos de uso
- Conversión local de mensajes de chat egipcio: integrar el adaptador en la aplicación de escritorio `franco` para que los usuarios escriban en Arabizi y obtengan texto en árabe egipcio sin salir de su máquina, dado el consumo de aproximadamente 4,7 GiB GTT con `Q4_K_XL` y LoRA F16 en Vulkan.
- Normalización de transcripciones dialectales para corpus de investigación: procesar tweets y mensajes egipcios en Franco para construir corpus en escritura árabe antes de análisis morfológico o de sentimiento. Es adecuado por su entrenamiento sobre el dataset `amgadhasan/arabic_tweets_dialects` y el filtrado por bloques temáticos.
- Limpieza de registros de atención al cliente: convertir hilos multi-turno escritos con mezclas de Franco, inglés y árabe a texto árabe legible para revisores humanos, preservando nombres de producto y referencias numéricas.
- Traducción asistida de mensajes en foros y redes sociales: pasar publicaciones egipcias en Arabizi a árabe estándar legible para moderadores o equipos de soporte que no dominan la transliteración, manteniendo cláusulas en inglés sin traducir.
- Generación de pares de datos para entrenamiento: usar el adaptador para producir ejemplos Franco-árabe a bajo coste en GPUs de consumo (4,7 GiB) y alimentar modelos más pequeños, aprovechando la preservación de saltos de línea y la consistencia con ediciones del usuario.
- Procesamiento por lotes en portátiles con GPU de consumo: ejecutar la conversión en equipos con 8 GB de VRAM mediante llama.cpp y el LoRA GGUF F16, dada la latencia mediana de 0,26 s en frases cortas y 1,35 s en frases largas del benchmark.
- Soporte a encuestas o formularios en egipto: normalizar respuestas abiertas escritas en Arabizi a árabe para su posterior codificación, manteniendo números y referencias a marcas intactas.
- Asistente de escritura bilingüe: permitir a usuarios egipcios que redacten en mezcla de árabe, inglés y Franco y obtengan una versión en árabe consistente antes de enviar correos o mensajes profesionales.

## Benchmarks y rendimiento
Evaluación con `temperature=0`, `enable_thinking=false` y el prompt/scorer compartido del conversor `franco`. `set.json` contiene 24 frases cortas, `set2.json` 12 frases cortas y `set3.json` 8 mensajes largos de 46-65 palabras (incluidos 4 multilínea). La memoria se mide como asignación AMD GTT en Vulkan (base GGUF QAT `Q4_K_XL` más LoRA).

| Modelo | GTT | `set.json` (24) | `set2.json` (12) | `set3.json` (8, largas) | Total | Saltos de línea | Mediana corta / larga |
|---|---:|---|---|---|---|---|---|
| Base Gemma 4 E4B | 4,62 GiB | 18/24 · 94,2% (146/155) | 11/12 · 98,6% (71/72) | 1/8 · 93,4% (324/347) | 94,3% (541/574) | 4/4 | 0,23 s / 1,19 s |
| Distilled E4B 3K (`shots=3`) | 4,70 GiB | 22/24 · 98,7% (153/155) | 10/12 · 97,2% (70/72) | 1/8 · 94,2% (327/347) | 95,8% (550/574) | 4/4 | 0,26 s / 1,35 s |
| Distilled E4B 3K (`shots=0`) | 4,70 GiB | 21/24 · 98,1% (152/155) | 10/12 · 97,3% (71/73) | 0/8 · 94,3% (328/348) | 95,7% (551/576) | 4/4 | 0,24 s / 1,35 s |
| Base Gemma 4 E2B | 2,86 GiB | 9/24 · 82,6% (128/155) | 9/12 · 94,4% (68/72) | 0/8 · 79,0% (274/347) | 81,9% (470/574) | 3/4 | 0,12 s / 0,64 s |
| Distilled E2B 1K (`shots=3`) | 2,85 GiB | 15/24 · 91,0% (141/155) | 7/12 · 91,7% (66/72) | 0/8 · 88,8% (308/347) | 89,7% (515/574) | 4/4 | 0,14 s / 0,71 s |
| Distilled E2B 3K (`shots=3`) | 2,97 GiB | 15/24 · 92,9% (144/155) | 9/12 · 95,8% (69/72) | 0/8 · 89,6% (311/347) | 91,3% (524/574) | 4/4 | 0,14 s / 0,76 s |
| Distilled E2B 3K (`shots=0`) | 2,97 GiB | 16/24 · 93,5% (145/155) | 9/12 · 95,8% (69/72) | 0/8 · 90,2% (313/347) | 91,8% (527/574) | 4/4 | 0,14 s / 0,77 s |
| Gemma 4 26B-A4B (QAT `Q4_K_XL`) | ~14-16 GB | 22/24 · 98,7% (153/155) | 12/12 · 100,0% (72/72) | 1/8 · 95,1% (330/347) | 96,7% (555/574) | 4/4 | 0,26 s / 1,24 s |
| Gemma 4 31B-Q8 (profesor, Ollama) | 33,6 GiB | 23/24 · 99,4% (154/155) | 11/12 · 98,6% (71/72) | 0/8 · 95,4% (331/347) | 96,9% (556/574) | 4/4 | 2,62 s / 13,05 s |

Nota del autor: las frases de evaluación y las respuestas de referencia son benchmarks escritos por IA, no un corpus amplio de chats reales, así que deben tratarse como guía direccional; ejecuciones repetidas varían uno o dos puntos. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Inferencia del adaptador sobre el base Gemma 4 E4B con QAT GGUF `Q4_K_XL` más LoRA F16: aproximadamente 4,70 GiB de asignación AMD GTT medida en Vulkan. El base E4B sin adaptador ocupa 4,62 GiB.
- El modelo base sin adaptador y con GGUF cuantizado no requiere GPU dedicada en el rango de 6-8 GB de VRAM, aunque no se dispone de una medición equivalente en CUDA en la información proporcionada.
- La model card solo reporta medidas en Vulkan sobre AMD; no se indica hardware NVIDIA (A100, H100, RTX 4090) ni su rendimiento.
- Opciones de despliegue: llama.cpp (con el LoRA GGUF F16 de 134 MB), PEFT con `adapter_config.json` y `adapter_model.safetensors` sobre `google/gemma-4-E4B-it`, y la aplicación `franco`.
- Latencia media en el benchmark: 0,26 s (16 s-1) en frases cortas y 1,35 s (16 s-1) en frases largas para el modelo destilado E4B con `shots=3`; con `shots=0`, 0,24 s y 1,35 s. El profesor 31B-Q8 en Ollama tarda 2,62 s y 13,05 s.
- No se proporciona throughput en tokens por segundo ni la longitud de contexto efectiva para calcular ocupación de memoria KV cache.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano / memoria | Rendimiento en la tarea Franco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Franco Gemma 4 E4B-it LoRA (`yassermakram`) | LoRA PEFT sobre Gemma 4 E4B | 4,70 GiB GTT; 69.763.072 parámetros entrenables | 95,8% total (550/574); 98,7% en `set.json` | MITNC-1.0 | Hugging Face (adapter safetensors + GGUF LoRA) |
| Franco Gemma 4 E2B-it LoRA (`yassermakram`) | LoRA PEFT sobre Gemma 4 E2B | ~2,85-2,97 GiB GTT en destilados | Hasta 91,8% total (distilled 3K, `shots=0`); 93,5% en `set.json` | no disponible en la información | Hugging Face |
| Base Gemma 4 E4B-it sin adaptador | Modelo base | 4,62 GiB GTT en la evaluación | 94,3% total (541/574); 94,2% en `set.json` | Apache 2.0 (según model card del adaptador) | Hugging Face / Google |
| Gemma 4 26B-A4B (QAT `Q4_K_XL`) | Modelo mayor, MoE según el nombre | ~14-16 GB | 96,7% total (555/574); 98,7% en `set.json` | no disponible en la información | Ollama / GGUF |
| Gemma 4 31B-Q8 (profesor) | Modelo mayor denso | 33,6 GiB | 96,9% total (556/574); 98,7% en `set.json` | no disponible en la información | Ollama |

## Limitaciones y advertencias
- Las métricas de evaluación provienen de benchmarks escritos por IA, no de un corpus de chats reales; el autor recomienda tomarlas como orientación direccional y advierte de variaciones de 1-2 puntos entre ejecuciones.
- La licencia `MITNC-1.0` (`license: other`) no aparece detallada en la información disponible; conviene revisar el fichero `LICENSE` del repositorio antes de un uso comercial.
- El adaptador hereda el comportamiento del modelo base y el modelo base no tiene parámetros activos ni contexto declarados en la información disponible, por lo que no se puede garantizar el máximo de contexto útil de la conversión.
- El adaptador cubre árabe e inglés; el árabe objetivo es el egipcio hablado, de modo que otros dialectos (golfo, levantino, magrebí) no están garantizados.
- Los resultados de conservación del inglés y del árabe preexistente se midieron solo con los criterios del autor y su scorer `set.json`, `set2.json`, `set3.json`; no hay evaluación independiente.
- En `set3.json` (mensajes largos) el destilado E4B acierta solo 1/8 oraciones exactas, aunque logra el 94,2-94,3% de las puntuaciones parciales; no es un modelo para corrección de textos densos o literarios.
- Hay riesgo de alucinación típico de modelos de generación libre; los números, puntuación y enlaces deben revisarse cuando el resultado se use en producción.
- El modelo no es MoE, pero el adaptador solo actúa sobre el decodificador de texto; visión, audio y embeddings no quedan cubiertos por el adaptador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y ocupa 0,4 GB; no hay evidencia de validación externa por terceros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yassermakram/franco-gemma-4-E4B-it-lora
- Modelo hermano E2B: https://huggingface.co/yassermakram/franco-gemma-4-E2B-it-lora
- Aplicación `franco`: https://github.com/barmag/franco
- Dataset de tweets usado: https://huggingface.co/datasets/amgadhasan/arabic_tweets_dialects
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Espejo BF16 del base usado en entrenamiento: `unsloth/gemma-4-E4B-it` (sin enlace directo en la información proporcionada)
- Ficheros del repositorio: `adapter_model.safetensors`, `adapter_config.json`, `franco-e4b-3k-lora-f16.gguf`, `LICENSE`
