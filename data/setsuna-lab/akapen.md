# setsuna-lab/akapen

## Resumen

Akapen (Setsuna AI赤ペン) es un clasificador de texto en japones desarrollado por Setsuna Lab, disenado para detectar si un texto ha sido generado por una IA o escrito por un humano. El modelo asigna una puntuacion de 0 a 100 (donde valores bajos indican texto mas probablemente generado por IA) y, de forma simultanea, produce un vector de embedding semantico de 256 dimensiones y un mapa de contribucion por token. Se distribuye como modelo ONNX de 16 bits de aproximadamente 406 MB, lo que permite inferencia en CPU y en el navegador.

El modelo es un fine-tuning del encoder japones `sbintuitions/modernbert-ja-130m`, con 130 millones de parametros y arquitectura ModernBERT. Esta orientado exclusivamente al idioma japones y se publica bajo licencia MIT. Su interes practico radica en que combina deteccion de estilo generativo con una medida de preservacion semantica, lo que lo hace util para tareas de reescritura y humanizacion de textos asistidas por IA.

La version actual es `v2026.12.03.3`. El autor advierte explicitamente que la puntuacion es un indicador de tendencia estilistica y no debe emplearse como prueba unica en contextos disciplinarios o de deteccion de fraude.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), fine-tuning de `sbintuitions/modernbert-ja-130m` |
| Parametros totales | 130 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 1.280 tokens; textos largos se dividen en fragmentos de 640 a 1.024 tokens y se promedian |
| Tipos de cuantizacion | pesos de 16 bits en formato ONNX (fp16); no se documentan otras cuantizaciones |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`, ~406 MB) |
| Salidas | `logits`, `grad`, `sem` (256 dim), `diag` (12 dim) |
| Tamano del repositorio | 4,8 GB |

## Arquitectura y entrenamiento

El modelo parte de `sbintuitions/modernbert-ja-130m`, un encoder ModernBERT preentrenado en japones, y se ajusta finamente como clasificador de tokens con salida a nivel de secuencia. La cabeza de clasificacion produce un logit por token y la puntuacion final de humanidad se calcula como `100 / (1 + exp(-mean(logits)))`, es decir, una sigmoide sobre la media de los logits. Ademas de la clasificacion, el modelo expone una salida de gradiente (`grad`) con la contribucion con signo de cada token, un embedding semantico L2-normalizado de 256 dimensiones (`sem`) y un vector de diagnostico interno de 12 dimensiones (`diag`) que recoge sondas de capas y contribuciones de atencion.

El ajuste se realizo sobre un corpus mixto de textos humanos y generados por IA. Entre las fuentes humanas figuran Aozora Bunko, informes KAKEN, patentes, actas parlamentarias japonesas, subtitulos de YouTube (YODAS), el corpus de noticias livedoor, Wikipedia y Wikinews, Qiita, Open2ch, mC4-ja, FineWeb-2 y CC-100. Para la clase IA se emplearon WildChat-4.8M, lmsys-chat-1m-synth, Swallow-Gemma-Magpie, datos de preferencia de LMArena, `ja-ai-style-corpus`, Nemotron-Personas-Japan y GPT-4-Self-Instruct-Japanese, entre otros. No se documenta el numero exacto de tokens de entrenamiento ni si se aplico RLHF o DPO; al tratarse de un clasificador, el ajuste es supervisado.

## Capacidades

- Clasificacion binaria efectiva de texto japones como generado por IA o escrito por humano, con puntuacion continua de 0 a 100.
- Deteccion de estilo generativo en generos como articulos tecnicos y discursos parlamentarios.
- Embedding semantico de 256 dimensiones para medir la similitud coseno entre un texto original y su reescritura.
- Atribucion por token mediante gradientes con signo, util para identificar fragmentos que empujan la prediccion hacia IA o hacia humano.
- Vector de diagnostico interno de 12 dimensiones con sondas de capas, contribuciones de atencion y logits por posicion.
- Procesamiento de textos largos mediante fragmentacion y promediado ponderado.
- Inferencia en CPU y en navegador gracias al formato ONNX y a los pesos de 16 bits.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es exclusivamente un clasificador.

## Casos de uso

- Revision editorial de articulos: el modelo puntua un borrador y senala con `grad` que frases concretas suenan mas a IA, permitiendo al editor reescribir solo esos fragmentos.
- Control de calidad en reescritura asistida: tras pasar un texto por un modelo generativo, se compara la puntuacion antes y despues y se verifica con `sem` que la similitud coseno se mantiene alta, garantizando que no se ha alterado el significado.
- Filtrado de contenido en plataformas japonesas: clasificacion por lotes de publicaciones o comentarios para marcar posible contenido generado, con la advertencia de que no debe ser criterio unico.
- Investigacion linguistica: analisis de la evolucion del estilo generativo en japones comparando la distribucion de puntuaciones entre corpus de distintas fuentes y epocas.
- Verificacion de autoridad documental: deteccion de secciones generadas por IA en informes tecnicos o actas antes de su publicacion, usando la atribucion por token para localizar parrafos sospechosos.
- Integracion en plugins de editores y agentes: el autor publica un Agent Skill y un plugin para Claude Code, de modo que un asistente puede invocar el modelo para autoevaluar y humanizar su propia salida en japones.
- Demo web en navegador: la inferencia ONNX permite desplegar la clasificacion en el cliente sin enviar el texto a un servidor, util para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Evaluacion sobre conjuntos no incluidos en el entrenamiento, 150 muestras por clase, fragmentacion a 640 tokens y umbral de 50 puntos para clasificar como IA:

| Genero | Sensibilidad (IA detectada) | Especificidad (humano detectado) |
|---|---|---|
| Articulos tecnicos | 92,7 % (139/150) | 99,3 % (149/150) |
| Discursos parlamentarios | 96,0 % (144/150) | 99,3 % (149/150) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de razonamiento, ya que el modelo no es generativo.

## Requisitos de hardware

- Inferencia en CPU viable: el modelo ONNX de 16 bits ocupa unos 406 MB y funciona con `CPUExecutionProvider` de ONNX Runtime.
- VRAM estimada en GPU: por debajo de 1 GB para el modelo en fp16, mas el espacio de activaciones segun la longitud de secuencia (hasta 1.280 tokens).
- Cabe en cualquier GPU consumer, incluidas GTX 1050, RTX 3050 o superiores; tambien en Apple Silicon y en el navegador via WebAssembly o WebGPU.
- Despliegue mediante ONNX Runtime (CPU o CUDA), con la libreria `tokenizers` para el tokenizador; no se documenta soporte para vLLM, TGI, llama.cpp ni Ollama, al no ser un modelo generativo.
- Latencia y throughput no disponibles en la informacion proporcionada; al tratarse de un encoder de 130 M de parametros, se espera inferencia en decenas de milisegundos por fragmento en CPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| setsuna-lab/akapen | 130 M | 1.280 tokens (por fragmentos) | Deteccion IA en japones + embedding semantico | MIT | ONNX en Hugging Face |
| sbintuitions/modernbert-ja-130m | 130 M | no disponible | Encoder base japones | MIT | Hugging Face |
| Clasificadores de deteccion de IA genericos (p. ej. basados en RoBERTa) | variable | variable | Deteccion IA multilingue o en ingles | variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros detectores de IA en japones en la informacion proporcionada. La comparativa con el modelo base es directa por herencia, pero este no realiza clasificacion de autoria.

## Limitaciones y advertencias

- Textos de menos de aproximadamente 110 caracteres producen puntuaciones inestables por falta de contexto.
- Rendimiento degradado en articulos tecnicos de machine learning, genero que el autor identifica como punto debil.
- Textos que citan extensamente contenido generado por IA pueden confundirse con texto generado.
- La puntuacion es un indicador de tendencia estilistica; el autor desaconseja explicitamente usarla como prueba unica en deteccion de fraude o procedimientos disciplinarios.
- Solo soporta japones; no hay capacidades multilingues.
- Riesgo de alucinacion no aplica como tal al no ser generativo, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion.
- Aunque el modelo es MIT, los datos de entrenamiento incluyen corpus con licencias restrictivas (Gemma Terms of Use, Qwen License, CC BY-ND 2.1 JP, entre otras); el autor no redistribuye los textos pero recomienda revisar las condiciones de cada fuente para usos derivados.
- El repositorio tiene 4,8 GB frente a los ~406 MB del modelo, por lo que la descarga incluye artefactos adicionales que conviene revisar antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/setsuna-lab/akapen
- Demo web: https://akapen.setsuna-lab.com
- Repositorio Agent Skill / Claude Code Plugin: https://github.com/setsuna-lab/akapen
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Aozora Bunko clean: https://huggingface.co/datasets/globis-university/aozorabunko-clean
- KAKEN (llm-jp-corpus-v4-ja_kaken): https://huggingface.co/datasets/Podtech/llm-jp-corpus-v4-ja_kaken
- Patentes (llm-jp-corpus-v4-ja_patent): https://huggingface.co/datasets/Podtech/llm-jp-corpus-v4-ja_patent
- Actas parlamentarias: https://kokkai.ndl.go.jp/
- YODAS: https://huggingface.co/datasets/espnet/yodas
- livedoor news corpus: https://www.rondhuit.com/download.html#ldcc
- Qiita-1.07M: https://huggingface.co/datasets/OmniAICreator/Qiita-1.07M
- open2ch-dialogue-corpus: https://github.com/1never/open2ch-dialogue-corpus
- mC4-ja: https://huggingface.co/datasets/izumi-lab/mc4-ja
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- FineWeb-2 edu japones: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
- CC-100: https://data.statmt.org/cc-100/
- WildChat-4.8M: https://huggingface.co/datasets/allenai/WildChat-4.8M
- lmsys-chat-1m-synth: https://huggingface.co/datasets/tokyotech-llm/lmsys-chat-1m-synth
- Swallow-Gemma-Magpie: https://huggingface.co/datasets/tokyotech-llm/swallow-gemma-magpie-v0.1
- LMArena human preference: https://huggingface.co/datasets/lmarena-ai/arena-human-preference-140k
- llm-jp chatbot arena: https://huggingface.co/datasets/llm-jp/llm-jp-chatbot-arena-conversations
- ja-ai-style-corpus: https://huggingface.co/datasets/coji/ja-ai-style-corpus
- Nemotron-Personas-Japan: https://huggingface.co/datasets/nvidia/Nemotron-Personas-Japan
