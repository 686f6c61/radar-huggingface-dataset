# setsuna-lab/akapen

## Resumen

Akaken (Setsuna AI赤ペン, `setsuna-lab/akapen`) es un clasificador de texto en japones que puntua de 0 a 100 como de "humano" o de "IA" resulta un texto, y que ademas devuelve una representacion semantica de 256 dimensiones para medir la similitud de significado antes y despues de una reescritura, junto con un vector de contribucion por token obtenido por gradientes. Esta construido como un fine-tuning de `sbintuitions/modernbert-ja-130m`, un encoder ModernBERT de 130 millones de parametros especializado en japones, y se distribuye en formato ONNX de 16 bits (aproximadamente 406 MB) para inferencia con ONNX Runtime.

Su relevancia practica esta en el nicho concreto de la deteccion de texto generado por IA en japones con fines de edicion y reescritura: no solo indica si un texto "suena a IA", sino que permite comprobar si una reescritura humana conserva el significado original mediante similitud coseno de embeddings, y localizar que tokens empujan la puntuacion hacia un lado u otro. El modelo declara una sensibilidad del 92,7 % en articulos tecnicos y del 96,0 % en intervenciones parlamentarias, con una especificidad del 99,3 % en ambos casos, sobre conjuntos de evaluacion de 150 ejemplos por genero no incluidos en el entrenamiento.

El proyecto se publica bajo licencia MIT, con un demo web que se ejecuta integramente en el navegador y un plugin para Claude Code / Agent Skill publicado en GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer ModernBERT (base `sbintuitions/modernbert-ja-130m`), con atencion alterna local/global y atencion deslizante |
| Parametros totales | 130 millones (modelo base); el artefacto ONNX en fp16 ocupa aproximadamente 406 MB |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | Entrada de hasta 1.280 tokens; en la practica se trocea en bloques de 318-320 tokens con BOS/EOS y se promedian los logits; la model card menciona chunking de 640-1.024 tokens para textos largos |
| Tipos de cuantizacion | Pesos en 16 bits (fp16) en ONNX; no se documentan otras cuantizaciones |
| Idiomas soportados | Japones (`ja`) |
| Licencia | MIT (modelo y scripts de inferencia); el modelo base tambien es MIT |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx.data`), tokenizer en `tokenizer.json` |

Salidas del modelo:

| Salida | Forma | Descripcion |
|---|---|---|
| `logits` | `float32[1, seq_len]` | Valores positivos indican estilo humano, negativos estilo IA. La puntuacion de "humanidad" se calcula como `100 / (1 + exp(-mean(logits)))` |
| `grad` | `float32[1, seq_len]` | Contribucion con signo por token (positivo = mas cercano a IA) |
| `sem` | `float32[1, 256]` | Vector semantico normalizado en L2; el producto escalar equivale a la similitud coseno |
| `diag` | `float32[1, 12]` | Vector de diagnostico de circuitos internos (`l00_probe`, `sliding_dla`, `global_dla`, `mlp_dla`, `base_logit`, `xattn_delta`, `open_logit`, `mid_logit`, `close_logit`, `ord_prob`, `cord_prob`, `master_l18h3_dla`) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de clasificacion de tokens sobre `sbintuitions/modernbert-ja-130m`, un encoder ModernBERT preentrenado en japones. ModernBERT combina capas con atencion local deslizante y capas con atencion global, lo que permite procesar secuencias mas largas con menor coste que un transformer encoder clasico. El modelo de Akapen anade tres cabezas sobre el encoder: una cabeza de logits por token (clasificacion binaria humano/IA a nivel de token), una proyeccion a un espacio semantico de 256 dimensiones normalizado, y un conjunto de sondas de diagnostico interno que se exponen en la salida `diag`. La salida `grad` corresponde a la contribucion por token calculada mediante gradientes (DLA, direct logit attribution) de las distintas componentes: atencion deslizante, atencion global y MLP.

El entrenamiento es un fine-tuning supervisado con datos etiquetados como humanos y como generados por IA. La model card detalla las fuentes del corpus pero no el numero total de tokens ni la composicion exacta de la mezcla, ni si se emplearon tecnicas de RLHF o DPO (no aplicables en un clasificador de este tipo). Las fuentes de texto humano incluyen Aozora Bunko, informes de proyectos KAKEN, patentes, actas del parlamento japones (Kokkai), subtitulos manuales de YouTube (YODAS), el corpus de noticias livedoor, Wikipedia y Wikinews en japones, el corpus Qiita-1.07M, dialogos de open2ch, mC4-ja, FineWeb-2 y CC-100, ademas de issues y pull requests publicos de GitHub. Las fuentes de texto IA incluyen WildChat-4.8M, lmsys-chat-1m-synth, swallow-gemma-magpie, arena-human-preference-140k, conversaciones de chatbot arena de llm-jp, `ja-ai-style-corpus`, `scaling-data-constrained-llms`, Nemotron-Personas-Japan y GPT-4-Self-Instruct-Japanese. Parte de estos conjuntos estan sujetos a Gemma Terms of Use, Qwen License, CC BY 3.0 y CC BY-SA 4.0, por lo que el uso del modelo debe respetar tambien esas condiciones.

## Capacidades

- Clasificacion binaria de estilo humano frente a estilo IA a nivel de token y agregada en una puntuacion de 0 a 100.
- Deteccion de texto generado por IA en japones, con sensibilidad declarada del 92,7 % en articulos tecnicos y 96,0 % en actas parlamentarias.
- Generacion de un embedding semantico de 256 dimensiones por texto, util para medir la conservacion de significado tras una reescritura (similitud coseno = producto escalar).
- Atribucion de contribucion por token (`grad`), que permite localizar que fragmentos empujan la puntuacion hacia "IA" o hacia "humano".
- Vector de diagnostico interno de 12 componentes (`diag`) para inspeccionar el comportamiento de la atencion local, la atencion global, el MLP y las sondas de capa.
- Procesamiento de textos largos mediante troceado en bloques de 318-320 tokens con promedio ponderado de logits y embeddings.
- Inferencia en CPU con ONNX Runtime, y demo web que se ejecuta integramente en el navegador.
- Integracion como Agent Skill / plugin de Claude Code mediante el repositorio de GitHub.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso, y no tiene capacidades multimodales.

## Casos de uso

- Edicion y reescritura de articulos en japones: el modelo puntua el texto original y la version reescrita, y la similitud coseno entre los embeddings `sem` de ambos permite verificar que la reescritura conserva el significado mientras se aleja del estilo IA.
- Control de calidad editorial en medios y blogs japoneses: integrado en un pipeline previo a publicacion, marca los parrafos con puntuacion baja (por debajo de 50, umbral usado en la evaluacion) para revision humana.
- Analisis de actas parlamentarias y discursos: con una sensibilidad del 96,0 % en actas del parlamento japones, permite auditar automaticamente si un texto atribuido a un orador presenta rasgos de generacion automatica.
- Deteccion de contenido sintetico en foros y comunidades: el modelo puede puntuar mensajes de usuario en japones para senalar contenido generado por IA, siempre como indicador orientativo y no como prueba.
- Investigacion sobre estilo linguistico: la salida `grad` y el vector `diag` permiten estudiar que tokens y que componentes internas (atencion local, atencion global, MLP) discriminan el estilo humano frente al de IA.
- Evaluacion de modelos generativos en japones: usar la puntuacion de "humanidad" como metrica complementaria para comparar la naturalidad de las salidas de distintos LLM en japones.
- Demo y asistente en navegador: el modelo ONNX en fp16 (aproximadamente 406 MB) se ejecuta en el navegador, lo que permite ofrecer una herramienta de puntuacion de estilo sin enviar el texto a un servidor.
- Integracion en flujos de agentes: el Agent Skill / plugin de Claude Code permite que un agente puntue y reescriba textos en japones de forma iterativa dentro de una tarea de edicion.

## Benchmarks y rendimiento

Evaluacion sobre conjuntos no incluidos en el entrenamiento, 150 ejemplos por genero, troceado a 640 tokens, con umbral de 50 puntos o menos para clasificar como IA:

| Genero | Sensibilidad (IA detectada como IA) | Especificidad (humano detectado como humano) |
|---|---|---|
| Articulos tecnicos | 92,7 % (139 / 150) | 99,3 % (149 / 150) |
| Actas parlamentarias | 96,0 % (144 / 150) | 99,3 % (149 / 150) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo es un clasificador y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 406 MB de pesos en fp16, mas el overhead de ONNX Runtime y las activaciones; en la practica cabe en menos de 1 GB de memoria.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecutarse en CPU con `CPUExecutionProvider`. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente si se usa el proveedor CUDA de ONNX Runtime.
- Cabe en cualquier GPU consumer e incluso en CPU y en el navegador.
- Opciones de despliegue: ONNX Runtime (Python, C++, JavaScript/WASM para navegador), con `onnxruntime`, `tokenizers`, `huggingface_hub` y `numpy` como dependencias en Python. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de clasificacion ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El coste por inferencia escala con el numero de bloques de 318-320 tokens en que se trocea el texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `setsuna-lab/akapen` | 130 M (base ModernBERT-ja) | 1.280 tokens (con troceado) | Deteccion de texto IA en japones + embedding semantico + atribucion por token | MIT | Hugging Face, ONNX fp16, demo web |
| `sbintuitions/modernbert-ja-130m` | 130 M | No disponible en la informacion proporcionada | Encoder de proposito general en japones | MIT | Hugging Face |
| Clasificadores de deteccion de IA en japones | No disponible | No disponible | Deteccion de texto generado por IA | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Textos de menos de aproximadamente 110 caracteres japoneses: la puntuacion no es estable por falta de contexto.
- Los articulos tecnicos de machine learning son un punto debil declarado por el autor.
- Textos que citan literalmente fragmentos largos generados por IA pueden confundir al clasificador.
- La puntuacion es un indicador de tendencia de estilo; el autor advierte explicitamente que no debe usarse como unica prueba para deteccion de fraude, sanciones o medidas disciplinarias.
- Solo soporta japones; no se ha entrenado ni evaluado en otros idiomas.
- El modelo es un clasificador: no genera texto, no soporta tool calling ni razonamiento multi-paso, y no tiene capacidades multimodales.
- La licencia del modelo es MIT, pero parte de los datos de entrenamiento estan sujetos a Gemma Terms of Use, Qwen License, CC BY 3.0 y CC BY-SA 4.0; el uso debe respetar tambien esas condiciones, aunque el autor indica que no redistribuye los textos del corpus.
- El modelo base es ModernBERT-ja-130m, por lo que hereda los sesgos y limitaciones del preentrenamiento en japones.
- No se documenta el numero total de tokens de entrenamiento ni la composicion exacta de la mezcla, lo que dificulta evaluar la cobertura de dominios.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la version `v2026.12.12.1` es reciente; no hay evidencia de uso en produccion a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/setsuna-lab/akapen
- Demo web (en navegador): https://akapen.setsuna-lab.com
- Agent Skill / Claude Code Plugin (GitHub): https://github.com/setsuna-lab/akapen
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Corpus Aozora Bunko: https://huggingface.co/datasets/globis-university/aozorabunko-clean
- Corpus KAKEN: https://huggingface.co/datasets/Podtech/llm-jp-corpus-v4-ja_kaken
- Corpus de patentes: https://huggingface.co/datasets/Podtech/llm-jp-corpus-v4-ja_patent
- Actas del parlamento japones: https://kokkai.ndl.go.jp/
- YODAS (subtitulos japoneses): https://huggingface.co/datasets/espnet/yodas
- Corpus de noticias livedoor: https://www.rondhuit.com/download.html#ldcc
- Wikipedia en japones: https://ja.wikipedia.org/
- Wikinews en japones: https://ja.wikinews.org/
- Qiita-1.07M: https://huggingface.co/datasets/OmniAICreator/Qiita-1.07M
- open2ch-dialogue-corpus: https://github.com/1never/open2ch-dialogue-corpus
- mC4-ja: https://huggingface.co/datasets/izumi-lab/mc4-ja
- FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- FineWeb-2 edu japones: https://huggingface.co/datasets/hotchpotch/fineweb-2-edu-japanese
- CC-100: https://data.statmt.org/cc-100/
- WildChat-4.8M: https://huggingface.co/datasets/allenai/WildChat-4.8M
- lmsys-chat-1m-synth: https://huggingface.co/datasets/tokyotech-llm/lmsys-chat-1m-synth
- swallow-gemma-magpie-v0.1: https://huggingface.co/datasets/tokyotech-llm/swallow-gemma-magpie-v0.1
- arena-human-preference-140k: https://huggingface.co/datasets/lmarena-ai/arena-human-preference-140k
- llm-jp-chatbot-arena-conversations: https://huggingface.co/datasets/llm-jp/llm-jp-chatbot-arena-conversations
- ja-ai-style-corpus: https://huggingface.co/datasets/coji/ja-ai-style-corpus
- scaling-data-constrained-llms: https://huggingface.co/datasets/llm-jp/scaling-data-constrained-llms
- Nemotron-Personas-Japan: https://huggingface.co/datasets/nvidia/Nemotron-Personas-Japan
- GPT-4-Self-Instruct-Japanese: https://huggingface.co/datasets/CausalLM/GPT-4-Self-Instruct-Japanese
