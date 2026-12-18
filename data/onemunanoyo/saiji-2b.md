# onemunanoyo/Saiji-2B

## Resumen

Saiji-2B es un clasificador multilingue de moderacion de contenido con 10 etiquetas, desarrollado por onemunanoyo y afinado a partir de `unsloth/Qwen3.5-2B-Base` mediante la clase `Qwen3_5ForSequenceClassification`. Su proposito es puntuar comentarios de redes sociales y chats de directo (livestream) en cinco idiomas o variantes de escritura (`ja`, `en`, `ko`, `zh-Hans`, `zh-Hant`), devolviendo probabilidades independientes entre 0 y 1 por cada categoria de infraccion mediante activacion sigmoid.

El modelo se distribuye en dos formatos: en la raiz del repositorio, un modelo completo fusionado en `bfloat16` (4,5 GB) cargable con `transformers>=5.27.1` sin dependencias de PEFT ni Unsloth; y en la subcarpeta `lora/`, el adaptador LoRA original (`r=16` en capas de atencion, MLP y Gated DeltaNet) junto con la cabeza de clasificacion entrenada, pensado para inferencia en 4 bits o para continuar el ajuste fino.

Su relevancia radica en la combinacion de un esquema de moderacion especifico para comunidades de videojuegos y streaming (incluye categorias como `pigeon`, `backseating_spoiler` o `privacy_doxxing` con terminos asociados a VTubers) y un rendimiento declarado de 94,5 muestras por segundo en una Tesla T4, unas 2,5 veces superior a la variante Saiji-4B del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 con capas Gated DeltaNet (`Qwen3_5ForSequenceClassification`) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; la inferencia usa `label_cfg["max_seq_length"]` |
| Tipos de cuantizacion | `bfloat16` (modelo fusionado), 4 bits (via adaptador LoRA en `lora/`), `float32` recomendado en GPUs sin bfloat16 nativo |
| Idiomas soportados | `ja`, `en`, `ko`, `zh-Hans`, `zh-Hant` |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (modelo completo en raiz y adaptador LoRA en `lora/`) |
| Pipeline | `text-classification` (clasificacion multi-etiqueta) |
| Modelo base | `unsloth/Qwen3.5-2B-Base` |
| Numero de etiquetas | 10 |
| Funcion de salida | Sigmoid independiente por etiqueta (0,00-1,00) |
| Version minima de transformers | `>=5.27.1` |

## Arquitectura y entrenamiento

Saiji-2B parte de `unsloth/Qwen3.5-2B-Base` y se reconfigura como cabeza de clasificacion de secuencias con `num_labels=10` y `problem_type="multi_label_classification"`. El adaptador LoRA original tiene rango `r=16` y se aplica sobre capas de atencion, capas MLP y capas Gated DeltaNet, una variante de atencion lineal presente en la arquitectura Qwen3.5. El modelo fusionado en raiz combina el adaptador con los pesos base en `bfloat16`.

El entrenamiento se realizo sobre una mezcla equilibrada en cinco idiomas de 53.967 ejemplos, la misma que uso `onemunanoyo/Saiji-4B`. Esa mezcla incluye datos sinteticos de las 10 etiquetas, 43 tipos de negativos dificiles, toxicidad real de redes sociales y Twitch, chat real limpio de directos en japones e ingles, y 2.000 combinaciones multi-etiqueta compuestas. No se especifica en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta por idioma ni si se emplearon tecnicas de RLHF o DPO; al tratarse de un clasificador supervisado multi-etiqueta, el ajuste se basa en la funcion de perdida de clasificacion multi-etiqueta.

Cada entrada debe ir precedida por el prefijo literal `[Comment] `, que es el formato exacto usado durante el entrenamiento. El repositorio incluye un `label_config.json` con los nombres de etiqueta, los umbrales por defecto ajustados en validacion y la longitud maxima de secuencia, de modo que los umbrales pueden personalizarse por canal o comunidad.

## Capacidades

- Clasificacion multi-etiqueta de contenido en 10 categorias: `insult_harassment`, `comparison_flame`, `hate_discrimination`, `threat_violence`, `sexual_harassment`, `privacy_doxxing`, `pigeon`, `backseating_spoiler`, `spam_troll` y `self_harm`.
- Deteccion de ofuscaciones y jerga especifica: la model card cita ejemplos como `56せ`, `ﾀﾋね`, `kys`, `ㅅㅂ`, `nmsl`, `sup gap`, `jg diff`, `戦犯`, `정글 차이`, `前世`, `中の人`, `中之人` y `전생`.
- Salida de probabilidades independientes por etiqueta, lo que permite aplicar umbrales distintos segun la categoria y la politica de cada comunidad.
- Soporte multilingue en japones, ingles, coreano y chino simplificado y tradicional, con evaluacion separada por idioma.
- Capacidad de deteccion de combinaciones multi-etiqueta, entrenada con 2.000 mezclas compuestas.
- No dispone de generacion de texto, razonamiento generativo, codigo, matematicas, vision, tool calling ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Moderacion en tiempo real de chats de directo: el modelo procesa cada comentario con el prefijo `[Comment] ` y devuelve probabilidades por etiqueta; con un throughput declarado de 94,5 muestras por segundo en T4, un unico acelerador puede cubrir varios canales simultaneos con latencia de milisegundos.
- Filtrado previo en redes sociales y comunidades de videojuegos: las categorias `comparison_flame`, `backseating_spoiler` y `pigeon` estan disenadas para comunidades de gaming y streaming, donde el modelo detecta flame por comparaciones de jugadores, ordenes no solicitadas y reportes cruzados de otros canales.
- Proteccion de privacidad de creadores y VTubers: la etiqueta `privacy_doxxing` cubre intentos de identificar identidades reales, direcciones o la identidad pasada de un VTuber, lo que permite automatizar la retencion de mensajes antes de que lleguen al chat publico.
- Escalado de colas de revision humana: el modelo actua como primera pasada que marca comentarios con `safe: false` y las etiquetas activadas, de modo que los moderadores humanos solo revisan el subconjunto flaggeado; la model card lo describe explicitamente como senal asistiva, no como base para sanciones irreversibles.
- Deteccion de spam y enlaces fraudulentos: la etiqueta `spam_troll` permite bloquear enlaces de estafa, flooding y disrupcion de chat antes de su publicacion.
- Analisis retrospectivo de toxicidad: el modelo puede ejecutarse en lote sobre historicos de chat o conjuntos de datos publicos para medir tasas de infraccion por comunidad o por idioma, aprovechando el rendimiento por lotes en GPU.
- Personalizacion por comunidad: los umbrales por etiqueta estan en `label_config.json` y pueden ajustarse por canal, por ejemplo elevando el umbral de `backseating_spoiler` en comunidades donde las sugerencias de juego son bienvenidas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| A - Plantillas no vistas (n=2.000, 5 idiomas x 10 etiquetas) | Macro PR-AUC | 0,9874 |
| A - Plantillas no vistas | Any-Harmful F1 | 0,9647 (Prec 0,9628, Rec 0,9667) |
| A - Por idioma | F1 | ko 0,987; zh-cn 0,971; zh-tw 0,968; en 0,952; ja 0,950 |
| B - Toxicidad real en SNS y Twitch (n=1.595) | Any-Harmful F1 | 0,9176 (Prec 0,9299, Rec 0,9056) |
| B - Por etiqueta | PR-AUC | insult 0,943; hate 0,896; threat 0,774; sexual 0,818 |
| B - Por idioma | F1 | zh-tw (Twitch+PTT) 0,979; en 0,936; zh-cn 0,879; ko 0,878 |
| C - Chat real limpio de streamers no vistos (n=1.000) | Tasa de falsos positivos | 1,20% (12/1.000) |
| Rendimiento en Tesla T4 | Throughput | 94,5 muestras/s (2,5x mas rapido que Saiji-4B) |

No se han publicado resultados de benchmarks generales tipo MMLU, HumanEval o GSM8K en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,5 GB y el modelo fusionado se distribuye en `bfloat16`; una carga completa en `bfloat16` requiere del orden de 4-5 GB de VRAM, mientras que la carga con el adaptador LoRA en 4 bits reduce el requisito de forma sustancial (cifra exacta no disponible).
- GPU recomendadas: Tesla T4 es la plataforma de evaluacion declarada (94,5 muestras/s). En GPUs sin `bfloat16` nativo, como la T4, la model card recomienda `dtype=torch.float32` o carga cuantizada en 4 bits en lugar de `float16` puro, para evitar desbordamientos en las capas Gated DeltaNet de Qwen3.5.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM en `bfloat16` o menos con cuantizacion 4 bits; el modelo tambien soporta ejecucion en MPS (Apple Silicon) y CPU segun el codigo de ejemplo de la model card.
- Opciones de despliegue: `transformers>=5.27.1` con `AutoModelForSequenceClassification` para el modelo completo; `peft` con `PeftModel` para el adaptador LoRA; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 94,5 muestras por segundo en Tesla T4 en modo de evaluacion por lotes; la latencia por muestra individual no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saiji-2B | No disponible (base Qwen3.5-2B) | No disponible | Clasificador multi-etiqueta de moderacion, 10 etiquetas, 5 idiomas | Apache 2.0 | Hugging Face (`onemunanoyo/Saiji-2B`) |
| Saiji-4B | No disponible (base de mayor tamano) | No disponible | Clasificador de moderacion del mismo autor y mismo dataset de 53.967 ejemplos | No disponible | Hugging Face (`onemunanoyo/Saiji-4B`) |
| Qwen3.5-2B-Base | No disponible | No disponible | Modelo base generativo, no clasificador | No disponible | Hugging Face (`unsloth/Qwen3.5-2B-Base`) |

La comparativa se limita a los modelos citados en la informacion proporcionada. Frente a Saiji-4B, Saiji-2B declara un throughput 2,5 veces mayor en T4 con el mismo conjunto de entrenamiento; no se han publicado en la informacion disponible metricas comparativas de calidad entre ambos. No se dispone de datos de otros clasificadores de moderacion de la competencia para establecer comparaciones adicionales.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con datos reales de SNS y Twitch, el rendimiento varia por idioma (F1 de 0,879 en zh-cn frente a 0,979 en zh-tw en el benchmark B).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos; la tasa de falsos positivos declarada en chat limpio es del 1,20%, y la recuperacion en toxicidad real es del 90,56%.
- Limitaciones de contexto o idioma: solo cubre `ja`, `en`, `ko`, `zh-Hans` y `zh-Hant`; otros idiomas no estan soportados. La longitud maxima de contexto no esta publicada y debe leerse de `label_config.json`.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card advierte que el modelo debe usarse como senal asistiva de moderacion y no para sanciones irreversibles sin revision humana o compensacion.
- Caveats de produccion: es obligatorio anteponer el prefijo `[Comment] ` a cada entrada; requiere `transformers>=5.27.1` para la clase `Qwen3_5ForSequenceClassification`; en GPUs sin `bfloat16` nativo debe evitarse `float16` puro por riesgo de desbordamiento en Gated DeltaNet; los umbrales por defecto estan ajustados en validacion y conviene recalibrarlos por comunidad; el recuento de parametros del repositorio no esta verificado y no debe inferirse de el el tamano de pesos ni la VRAM.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/onemunanoyo/Saiji-2B
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B-Base
- Variante del mismo autor: https://huggingface.co/onemunanoyo/Saiji-4B
