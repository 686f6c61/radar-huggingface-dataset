# Wolkyen/Minico-M2-1.7B-GGUF

## Resumen

Minico M2 1.7B es un modelo de razonamiento de 1.700 millones de parámetros desarrollado por Mincofficial, obtenido mediante fine-tuning de LFM3-1.7B de Liquid AI. El modelo está diseñado para "pensar antes de responder", con un mecanismo de esfuerzo de razonamiento configurable en tres niveles: `low`, `high` (por defecto) y `max`. No existe modo sin razonamiento: los valores `off` o `medium` no forman parte del contrato del modelo y se redirigen a `low`.

La versión aquí descrita es la conversión a GGUF publicada por Wolkyen, que incluye 12 archivos de cuantización generados localmente con una importance matrix real (no sintética) para los niveles IQ2 e IQ3. La matriz se calculó sobre wikitext-2-raw con 200 fragmentos, alcanzando una perplejidad final de 24,07 ± 0,35 sobre la referencia BF16.

El modelo soporta 16 idiomas (inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco) y está pensado para despliegue en llama.cpp, incluyendo servidor compatible con la API de OpenAI. Su relevancia radica en ofrecer razonamiento explícito en un formato muy compacto (desde 570 MB en IQ2_XXS), apto para entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de LFM3-1.7B de Liquid AI); detalles internos no disponibles |
| Parámetros totales | 1.728.801.600 (1,7B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Configuración de 262.144 posiciones; entrenado y probado hasta 32k, que se considera el techo sensato |
| Tipos de cuantización | BF16, Q8_0, Q6_K, Q4_K_M, Q4_0, IQ3_M, IQ3_XS, IQ3_XXS, IQ2_M, IQ2_XS, IQ2_XXS |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en HF) |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base |

## Arquitectura y entrenamiento

Minico M2 parte de LFM3-1.7B de Liquid AI, un modelo base de 1.700 millones de parámetros, y se afina para incorporar un comportamiento de razonamiento explícito con traza de pensamiento separada de la respuesta final. El modelo emite la traza de razonamiento en el campo `reasoning_content` cuando se usa con `--reasoning-format auto`, y el nivel de esfuerzo se controla mediante el argumento de plantilla `reasoning_effort` (valores `low`, `high`, `max`). La plantilla Jinja es obligatoria (`--jinja`) porque el nivel de esfuerzo y la separación entre pensamiento y respuesta se gestionan en ella.

Los detalles sobre el volumen de tokens de entrenamiento, la composición del dataset y si se aplicaron técnicas de RLHF o DPO no están disponibles en la información proporcionada. La model card del GGUF indica que el modelo fue entrenado con respuestas de hasta 32k tokens y que el historial de conversación no conserva las trazas de pensamiento de turnos anteriores (`--no-reasoning-preserve`), replicando el comportamiento de entrenamiento. La conversión a GGUF usa una importance matrix real calculada sobre wikitext-2-raw (200 fragmentos, PPL 24,07 ± 0,35 sobre BF16), lo que mejora la calidad de las cuantizaciones IQ2 e IQ3 frente al uso de una matriz sintética.

## Capacidades

- Generación de texto conversacional con razonamiento explícito previo a la respuesta.
- Razonamiento configurable en tres niveles de esfuerzo (`low`, `high`, `max`), sin modo desactivado.
- Razonamiento matemático y resolución de problemas de competición (evaluado en AIME 2025–2026).
- Generación y evaluación de código (evaluado en HumanEval+).
- Soporte multilingüe en 16 idiomas, incluido el español.
- Soporte de tool calling / function calling mediante el formato `<tool_call><function=...><parameter=...>` de la plantilla LFM3, con la advertencia de que requiere builds de llama.cpp con parser compatible.
- Capacidad de conversación multi-turno con contexto largo (hasta 32k tokens recomendados).
- Separación de la traza de razonamiento respecto a la respuesta final en la API compatible con OpenAI.
- No se mencionan capacidades de visión ni audio.

## Casos de uso

- Razonamiento matemático asistido: el modelo puede resolver problemas de competición (AIME) con traza de pensamiento visible, útil en herramientas educativas que necesitan mostrar el proceso y no solo el resultado, ajustando el esfuerzo según la dificultad.
- Generación de código en entornos con recursos limitados: con Q8_0 (1,85 GB) o Q6_K (1,43 GB) puede desplegarse en una estación de trabajo modesta para autocompletar, explicar o revisar fragmentos de código, con la traza de razonamiento separada para auditoría.
- Asistente de atención al cliente multilingüe: los 16 idiomas soportados y la ventana de 32k permiten gestionar conversaciones multi-turno con historial largo en mercados diversos, con el nivel `low` para respuestas rápidas y `high` para casos complejos.
- Despliegue en dispositivos de borde o contenedores pequeños: la cuantización IQ3_XS (0,83 GB) o IQ2_M (0,67 GB) permite ejecutar el modelo en Raspberry Pi, portátiles antiguos o contenedores con poca RAM, manteniendo comportamiento aceptable en tareas sencillas.
- Servidor local compatible con OpenAI: mediante `llama-server` con `--reasoning-format auto`, se puede integrar en pipelines existentes que ya consumen la API de OpenAI, aprovechando el campo `reasoning_effort` en el cuerpo de la petición.
- Prototipado de agentes con tool calling: en builds recientes de llama.cpp con parser LFM3, el modelo puede emitir llamadas a funciones estructuradas para tareas de automatización, aunque conviene validar el parser antes de producción.
- Evaluación comparativa de cuantizaciones: la disponibilidad de 11 cuantizaciones con matriz real permite a investigadores medir la degradación de razonamiento e identidad según el nivel de compresión en un modelo pequeño.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo base (Minicofficial, MLX en Mac: 591 preguntas sobre 8 benchmarks, 2 intentos cada una, temperatura 0,6, top_p 0,95, respuestas de hasta 32k tokens —16k para IFEval, IFBench, MMLU-Pro y HumanEval+—). No se han re-ejecutado sobre los GGUF.

| Benchmark (preguntas) | M2 high | LFM3-1.7B | Diferencia (IC 95%) | M2 low | M2 max |
|---|---|---|---|---|---|
| AIME 2025–2026 (60) | 70,8 | 68,3 | +2,5 (−5,8 a +10,8) | 53,3 | 70 (dato truncado en la fuente) |

El resto de resultados de benchmarks no está disponible en la información proporcionada. No se deben inferir cifras para MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM/RAM estimada según cuantización: BF16 3,47 GB; Q8_0 1,85 GB (~2,8 GiB residentes a 32k de contexto); Q6_K 1,43 GB; Q4_K_M 1,10 GB; Q4_0 1,05 GB; IQ3_M 0,87 GB; IQ3_XS 0,83 GB; IQ3_XXS 0,75 GB; IQ2_M 0,67 GB; IQ2_XS 0,62 GB; IQ2_XXS 0,57 GB.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, cualquier GPU consumer con 4 GB o más de VRAM puede alojar Q8_0 a contexto moderado; para contexto completo de 32k conviene al menos 6–8 GB.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas modernas (GTX 1060 6 GB, RTX 3060, RTX 4060, etc.) con cuantizaciones Q4 o superiores.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), con soporte de API compatible con OpenAI. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. La model card solo indica que Q8_0 es la build que el autor sirve en producción "sin pérdida medible".

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Minico M2 1.7B (este) | 1,7B | 32k recomendado (config 262k) | LFM Open License v1.0 | GGUF en HF | Razonamiento con esfuerzo configurable; 16 idiomas |
| LFM3-1.7B (base) | 1,7B | No disponible | No disponible | HF (Mincofficial/Liquid AI) | Modelo base del que deriva M2; referencia en benchmarks |
| Otros modelos de 1,7B con razonamiento | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

La comparativa con alternativas de la misma categoría no está disponible más allá del modelo base LFM3-1.7B, que aparece como referencia en la tabla de benchmarks.

## Limitaciones y advertencias

- No existe modo sin razonamiento: `off` y `medium` se redirigen a `low`, lo que impide respuestas puramente directas.
- El contexto configurado (262.144 posiciones) excede con mucho el entrenado; usar más de 32k degrada la calidad y consume RAM adicional.
- El tool calling es poco fiable en builds antiguas de llama.cpp: el parser debe reconocer el formato LFM3, o la llamada llega con nombre de función vacío.
- Las cuantizaciones de 2 bits (IQ2_*) degradan visiblemente la identidad y el razonamiento; solo deben usarse como último recurso.
- La licencia LFM Open License v1.0 puede imponer restricciones al uso comercial; conviene revisar el texto completo antes de desplegar en producción.
- No se han publicado resultados de benchmarks sobre los GGUF; las cifras disponibles son del modelo base y no garantizan el mismo rendimiento tras la cuantización.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible, pero son esperables en un modelo de 1,7B y deben evaluarse en el dominio concreto de uso.
- El repositorio tiene 0 descargas en el momento de la consulta, lo que limita la validación comunitaria de estas cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Wolkyen/Minico-M2-1.7B-GGUF
- Modelo base: https://huggingface.co/Mincofficial/Minico-M2-1.7B
- Licencia: https://huggingface.co/Mincofficial/Minico-M2-1.7B/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
