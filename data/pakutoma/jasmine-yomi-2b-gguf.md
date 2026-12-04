# pakutoma/jasmine-yomi-2b-GGUF

## Resumen

jasmine-yomi-2b-GGUF es la distribucion en formato GGUF del modelo pakutoma/jasmine-yomi-2b, un modelo especializado de 2.390.384.448 parametros (aproximadamente 2,39 mil millones) disenado para la conversion grafema-a-fonema (G2P) del japones, es decir, la asignacion de lecturas kana (yomi) y furigana a texto japones. Lo desarrolla el autor independiente pakutoma y deriva de Qwen/Qwen3.5-2B, segun la informacion de la model card del repositorio.

El modelo resuelve un problema muy concreto del procesamiento del lenguaje natural japones: determinar la lectura correcta de los kanji en contexto, una tarea con alta ambiguedad por las multiples lecturas posibles de cada caracter. Segun los datos publicados en la model card, el modelo original alcanza un 99,05 por ciento de exactitud estricta en el benchmark JKYB-Parakeet (13.536 frases), lo que lo situa como una herramienta practica para pipelines de sintesis de voz, generacion de furigana y anotacion linguistica.

Esta variante GGUF es relevante para despliegue local porque permite ejecutar el modelo con llama.cpp en CPU o GPU de consumo, con cuantizaciones BF16, Q8_0 y Q4_K_M. No es un modelo conversacional: el autor advierte explicitamente de que no debe usarse con plantilla de chat ni en modo dialogo, sino mediante el endpoint de completado con el token separador correspondiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (tag qwen3_5); detalles internos no disponibles |
| Parametros totales | 2.390.384.448 (aprox. 2,39 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible de forma oficial; los ejemplos de uso emplean `-c 2048` y `n_predict 384` |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo base en safetensors) |

Tamano de los ficheros publicados:

| Fichero | Cuantizacion | Tamano |
|---|---|---:|
| jasmine-yomi-2b-BF16.gguf | BF16 | 4.570,8 MiB |
| jasmine-yomi-2b-Q8_0.gguf | Q8_0 | 2.434,1 MiB |
| jasmine-yomi-2b-Q4_K_M.gguf | Q4_K_M | 1.498,5 MiB |

## Arquitectura y entrenamiento

La model card indica que el modelo deriva de Qwen/Qwen3.5-2B (Copyright 2026 Alibaba Cloud, Apache-2.0), por lo que la arquitectura de base es la de un transformer de la familia Qwen3.5 con aproximadamente 2,39 mil millones de parametros. El repositorio no detalla la configuracion interna (numero de capas, dimension oculta, atencion) ni el proceso de ajuste fino mas alla de la tarea objetivo de asignacion de lecturas.

En cuanto a datos, la model card cita dos conjuntos de entrenamiento: pakutoma/reazonspeech-v2-reading, derivado de ReazonSpeech v2 bajo CDLA-Sharing-1.0 y el articulo 30-4 de la ley de derechos de autor japonesa, y statmt/cc100 (Common Crawl). Tambien documenta el uso de modelos de anotacion de lecturas: DeepSeek-V4-Flash-0731 (MIT), Qwen3.8-27B (Apache-2.0) y Gemma 4 31B (Apache-2.0). No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

La innovacion practica de esta distribucion es la conversion a GGUF realizada con `--no-nextn`, con `eos_token_id = 248046` y el token `<sep>` con ID 248077. El modelo espera el texto seguido del token separador y genera la lectura; no emplea plantilla de chat.

## Capacidades

- Conversion grafema-a-fonema del japones: asignacion de lecturas kana a texto con kanji.
- Generacion de furigana y anotacion de yomi a nivel de frase.
- Desambiguacion de lecturas de kanji en contexto, con una exactitud estricta reportada del 99,05 por ciento en JKYB-Parakeet.
- Procesamiento de frases individuales mediante el endpoint de completado de llama.cpp.
- No soporta tool calling ni function calling segun la informacion disponible.
- No esta disenado para agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al japones (unico idioma declarado).
- No dispone de modo thinking, vision ni audio segun la informacion disponible.

## Casos de uso

- Sintesis de voz (TTS) en japones: el modelo proporciona la lectura kana necesaria para convertir texto con kanji en fonemas antes de la sintesis, lo que resuelve la ambiguedad de lectura que degrada la pronunciacion en sistemas TTS.
- Generacion automatica de furigana: anotar textos japoneses con ruby/furigana para materiales educativos, libros infantiles o interfaces de lectura asistida, usando el endpoint de completado con el token separador.
- Preprocesamiento de corpus para NLP: normalizar la lectura de grandes volumenes de texto japones antes de tareas de analisis morfologico, alineamiento o entrenamiento de otros modelos.
- Diccionarios y herramientas de aprendizaje de japones: generar lecturas correctas de vocabulario y frases de ejemplo en contexto, reduciendo errores frente a diccionarios estaticos que no desambiguan.
- Accesibilidad y lectura asistida: alimentar lectores de pantalla o sistemas de lectura en voz alta que necesitan la pronunciacion correcta de nombres propios y kanji poco frecuentes.
- Despliegue local en CPU: con la cuantizacion Q4_K_M (1.498,5 MiB) el modelo puede ejecutarse en un portatil mediante llama.cpp para anotar texto sin depender de servicios en la nube, util en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Datos publicados en la model card para el modelo original (bfloat16) sobre el dataset Parakeet-Inc/joyo-kanji-yomi-benchmark-parakeet (13.536 frases, jkyb-eval 0.2.0):

| Metrica | jasmine-yomi-2b (modelo original) |
|---|---:|
| Accuracy (exactitud estricta) | 99,05% (13.407 / 13.536) |
| Relaxed accuracy | 99,10% |
| Target kana-CER (raw / @1) | 0,89% / 0,80% |
| Sentence kana-CER | 3,16% |

No se han publicado resultados de benchmarks de esta variante GGUF en la informacion disponible; los valores anteriores corresponden al modelo original en bfloat16 y pueden diferir con cuantizacion.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5 GiB para Q4_K_M, 2,4 GiB para Q8_0 y 4,6 GiB para BF16, segun los tamanos de fichero publicados.
- Cabe en cualquier GPU de consumo moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) e incluso en CPU, dado el reducido tamano.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con al menos 2-5 GB de memoria libre es suficiente.
- Opciones de despliegue: llama.cpp mediante `llama-server` (endpoint `/completions` con `--special`) o `llama-completion`. No se recomienda el modo chat ni `/v1/chat/completions`.
- Latencia y throughput: no disponibles en la informacion proporcionada. Los ejemplos usan contexto de 2048 tokens y hasta 384 tokens de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| jasmine-yomi-2b-GGUF | 2,39 mil millones | no disponible | G2P japones / yomi | Apache-2.0 | GGUF |
| Qwen/Qwen3.5-2B (modelo base) | aprox. 2 mil millones | no disponible | LLM general | Apache-2.0 | safetensors |
| pakutoma/jasmine-yomi-2b (original) | 2,39 mil millones | no disponible | G2P japones / yomi | Apache-2.0 | safetensors (bfloat16) |

No se dispone de datos de benchmarks de modelos alternativos de G2P japones en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Modelo especializado: no es un modelo conversacional. El autor advierte de no usar plantilla de chat ni modo dialogo; debe emplearse el endpoint de completado con el token `<sep>` al final del prompt y la opcion `--special`.
- Solo japones: no soporta otros idiomas.
- La exactitud reportada (99,05 por ciento) corresponde al modelo original en bfloat16; el rendimiento con cuantizacion Q4_K_M puede ser inferior y no se han publicado mediciones.
- Riesgo de error en kanji con lecturas muy dependientes del contexto o nombres propios; la metrica de sentence kana-CER (3,16 por ciento) indica que persisten errores a nivel de frase.
- Riesgo de alucinacion en entradas fuera de dominio o texto mal formado, dado que es un modelo generativo.
- Datos de entrenamiento derivados de Common Crawl y ReazonSpeech: posibles sesgos de dominio y de registro linguistico; conviene revisar el aviso NOTICE del repositorio.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones de los datos de origen (CDLA-Sharing-1.0, terminos de Common Crawl) y las atribuciones del modelo base Qwen3.5-2B.
- No hay informacion sobre longitud de contexto oficial; los ejemplos usan 2048 tokens, por lo que textos largos deben dividirse en frases.

## Enlaces

- Repositorio GGUF: https://huggingface.co/pakutoma/jasmine-yomi-2b-GGUF
- Modelo original: https://huggingface.co/pakutoma/jasmine-yomi-2b
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion: https://huggingface.co/datasets/Parakeet-Inc/joyo-kanji-yomi-benchmark-parakeet
- Dataset de entrenamiento: https://huggingface.co/datasets/pakutoma/reazonspeech-v2-reading
- Dataset ReazonSpeech v2: https://huggingface.co/datasets/reazon-research/reazonspeech
- Dataset CC-100: https://huggingface.co/datasets/statmt/cc100
- Terminos de Common Crawl: https://commoncrawl.org/terms-of-use
- Modelo de anotacion DeepSeek-V4-Flash-0731: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Modelo de anotacion Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo de anotacion Gemma 4 31B: https://huggingface.co/google/gemma-4-31B-it
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
