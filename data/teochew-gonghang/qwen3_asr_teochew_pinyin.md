# teochew-gonghang/Qwen3_ASR_Teochew_pinyin

## Resumen

Qwen3_ASR_Teochew_pinyin es un adaptador LoRA de reconocimiento automático del habla (ASR) para el dialecto teochew (minnan, ISO 639-3 `nan`), desarrollado por el usuario teochew-gonghang. Se construye sobre el modelo base Qwen/Qwen3-ASR-1.7B y su propósito es transcribir audio en teochew a pinyin teochew de la norma de 1960 (DP), con tonos numerados del 1 al 8, sílabas separadas por espacios y puntuación preservada. El repositorio contiene únicamente los pesos del adaptador LoRA (0,2 GB), no el modelo completo.

La motivación es práctica: el teochew es una lengua de bajos recursos con una gran cantidad de morfemas sin carácter escrito estándar, de modo que una salida en pinyin fonético resulta más útil que intentar forzar una transcripción a hanzi. El adaptador se entrenó con LoRA (r=32, α=64) sobre 18.595 muestras (11.000 del corpus teochew-wild más varios miles de grabaciones propias), y reporta una tasa de error de sílaba (SER) del 10,30% con tono y del 5,11% sin tono sobre el conjunto de test/val de teochew-wild.

Su relevancia radica en que cubre la práctica totalidad del inventario fonológico del teochew (17 iniciales más `f`, 104 finales, 6/6 sílabas nasales puras y 4.882 sílabas con tono), además de añadir combinaciones para representar las 26 letras latinas en contexto de préstamos y siglas. Es un ejemplo de adaptación eficiente de un modelo ASR grande a una lengua de bajos recursos mediante PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen3-ASR-1.7B (transformer encoder-decoder para ASR); r=32, α=64 en todas las capas de proyección de encoder y decoder |
| Parametros totales | No disponible (el repositorio contiene solo los pesos LoRA, 0,2 GB; el modelo base es de 1,7B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card usa `dtype=torch.bfloat16` en los ejemplos) |
| Idiomas soportados | `zh` y `nan` (teochew); tras el fine-tuning el modelo clasifica toda entrada como teochew |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, requiere `peft` y el modelo base Qwen/Qwen3-ASR-1.7B) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre el modelo base Qwen/Qwen3-ASR-1.7B, un sistema ASR de tipo encoder-decoder. El adaptador se aplica a todas las capas de proyección del encoder y del decoder, con rango 32 y α=64, entrenado durante 5 épocas con tasa de aprendizaje 1e-4. El checkpoint seleccionado como óptimo es el paso 2910 (final de la quinta época). La inferencia requiere cargar primero el modelo base con la librería `qwen-asr` y después fusionar el adaptador mediante `peft.PeftModel.merge_and_unload()`.

El conjunto de entrenamiento totaliza 18.595 muestras: 11.000 provenientes del corpus teochew-wild y varios miles de grabaciones propias (serie S000) destinadas a cubrir sílabas de baja frecuencia. La salida se formatea en pinyin teochew de 1960 con tonos numéricos 1-8, sílabas separadas por espacios y puntuación conservada. El inventario fonológico cubierto incluye 17 iniciales más la `f` añadida, 104 finales, 6 de 6 sílabas nasales puras y 4.882 sílabas con tono; la convención de teochew-wild escribe `iou` en lugar de `ieu`. Además, se añadieron iniciales y finales (`f`, `S`/`seh4`, `M`/`êm`) para poder transcribir las 26 letras latinas en préstamos y siglas.

## Capacidades

- Reconocimiento automático del habla en teochew con salida en pinyin teochew (norma DP de 1960), con tonos numerados 1-8.
- Transcripción con preservación de puntuación y separación por espacios entre sílabas.
- Reconocimiento de sílabas aisladas (evaluado sobre un conjunto de 180 sílabas sueltas).
- Salida de etiqueta de idioma (`language`, devuelve "Teochew") junto al texto transcrito.
- Soporte de marcas de tiempo a nivel de sílaba mediante el modelo externo Qwen/Qwen3-ForcedAligner-0.6B (el propio autor advierte que la precisión de estas marcas no es apta para uso práctico).
- Procesamiento por lotes de múltiples ficheros de audio.
- No genera caracteres hanzi: únicamente pinyin.
- No dispone de tool calling, modo de razonamiento ni capacidades multimodales más allá del audio.

## Casos de uso

- Transcripción de archivos de audio en teochew para documentación lingüística: el modelo convierte grabaciones de campo en pinyin fonético con tonos, lo que permite anotar morfemas sin carácter escrito estándar y construir corpus anotados de forma rápida.
- Construcción de corpus para entrenamiento de modelos de lengua teochew: la salida en pinyin con tonos sirve como transcripción de referencia para entrenar modelos de lenguaje o sistemas de síntesis de voz en esta lengua de bajos recursos.
- Modelo de recompensa (reward model) en pipelines de refuerzo: el propio autor lo plantea como reward model para RL, evaluando la corrección fonética de transcripciones candidatas en tareas de alineamiento o generación de audio.
- Atención al cliente o servicios públicos en comunidades teochew: con la salida en pinyin se puede alimentar un sistema posterior de búsqueda o normalización que mapee el pinyin a caracteres o a conceptos, útil en contextos donde la transcripción a hanzi no es fiable.
- Archivado y búsqueda de grabaciones históricas: transcripción por lotes de carpetas completas (`--audio_dir`) con salida en JSONL para indexar y recuperar contenido por fonética.
- Evaluación y validación de pronunciación: la transcripción con tonos permite comparar la pronunciación de un hablante con una referencia y detectar errores de tono o de sílaba.
- Análisis dialectológico comparativo: al cubrir un inventario fonológico completo (17+1 iniciales, 104 finales, 4.882 sílabas con tono), permite estudiar la distribución de sílabas y tonos en grabaciones reales.
- Integración en aplicaciones de accesibilidad para hablantes de teochew que no dominan el mandarín escrito, ofreciendo una representación fonética legible.

## Benchmarks y rendimiento

La model card reporta la tasa de error de sílaba (SER), calculada como WER pero contando cada sílaba (por ejemplo `sing5`) como un ítem, con y sin tono:

| Evaluacion | Numero de muestras | Con tono | Sin tono |
|---|---|---|---|
| teochew-wild (test 800 + val 700) | 1500 | 10,30% | 5,11% |
| Sílabas aisladas | 180 | 6,67% | 6,11% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB, pero la inferencia exige cargar el modelo base Qwen/Qwen3-ASR-1.7B (1,7B parámetros) en `bfloat16`, lo que supone aproximadamente 3,4 GB de VRAM solo para los pesos, más memoria para activaciones y audio.
- Se recomienda una GPU con al menos 8 GB de VRAM para inferencia en `bfloat16`; una RTX 4090, A100 o H100 son opciones holgadas.
- Cabe en GPU de consumo como RTX 3060/4060 de 8 GB o superiores; no se indica soporte de cuantización en la model card.
- Si se usa el ForcedAligner para marcas de tiempo, hay que sumar el modelo Qwen/Qwen3-ForcedAligner-0.6B (otros 0,6B parámetros).
- Despliegue: mediante la librería `qwen-asr` y `peft` en Python; la model card incluye un script `infer_example.py` para inferencia por línea de comandos (fichero único, lote, con o sin marcas de tiempo). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. El propio modelo base Qwen/Qwen3-ASR-1.7B es la referencia natural, pero no se han publicado en la información disponible métricas de ese modelo sobre teochew con las que contrastar el adaptador.

## Limitaciones y advertencias

- Solo produce pinyin: no genera caracteres hanzi, por lo que no sirve para tareas que requieran texto en escritura china.
- Catastrophic forgetting: tras el fine-tuning el modelo ha perdido la capacidad de detectar el idioma y trata toda entrada como teochew. El autor indica que el idioma devuelto ya no es "Chinese" y que el mandarín se transcribe con la lectura en pinyin teochew de los caracteres correspondientes (por ejemplo, 上本科 → `ziên6 bung2 kuê1`).
- Las marcas de tiempo generadas con qwen-asr no son precisas y no son aptas para uso práctico según el autor; recomienda MFA en su lugar.
- La precisión con tono (10,30% SER) es notablemente peor que sin tono (5,11%), por lo que la identificación tonal es el punto débil.
- El repositorio solo contiene el adaptador: es obligatorio descargar y cargar el modelo base Qwen/Qwen3-ASR-1.7B y usar `peft` para fusionarlo.
- Licencia Apache-2.0, sin restricciones adicionales conocidas para uso comercial, pero conviene revisar también la licencia del modelo base.
- El dataset de entrenamiento incluye grabaciones propias del autor además de teochew-wild; el dominio y la variante dialectal pueden no cubrir todos los subdialectos del teochew.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/teochew-gonghang/Qwen3_ASR_Teochew_pinyin
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio de Qwen3-ASR: https://github.com/QwenLM/Qwen3-ASR
- Dataset teochew-wild: https://huggingface.co/datasets/panlr/teochew-wild
- ForcedAligner: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- Wikipedia sobre teochew (inglés): https://en.wikipedia.org/wiki/Teochew_Min
- Wikipedia sobre el pueblo teochew (inglés): https://en.wikipedia.org/wiki/Teochew_people
- Asociación Jeunes Teochew de Francia: https://www.jeunesteochew.com/
