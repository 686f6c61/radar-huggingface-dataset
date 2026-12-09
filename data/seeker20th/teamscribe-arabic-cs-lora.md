# seeker20th/teamscribe-arabic-cs-lora

## Resumen

TeamScribe Arabic code-switching Whisper LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario seeker20th para el checkpoint base `MohamedRashad/Arabic-Whisper-CodeSwitching-Edition`, un modelo Whisper de 1.540 millones de parametros entrenado para reconocimiento automatico del habla (ASR) en conversaciones que alternan arabe y ingles. El adaptador ocupa 21 MB en disco y se ha desarrollado en el contexto del proyecto TeamScribe, un sistema ASR pensado para reuniones de equipos de software donde el vocabulario tecnico en ingles aparece intercalado en frases en arabe.

El problema que aborda es el code-switching real en entornos profesionales: los hablantes cambian de idioma a nivel de palabra o de sintagma, y los modelos ASR monoliticos suelen degradarse en esas transiciones. El adaptador ajusta solo las proyecciones de query y value de la atencion del decodificador (self-attention y cross-attention), dejando congelado el resto del modelo base, lo que reduce el coste de entrenamiento a 14,2 horas de GPU en una porcion MIG de una A100.

Es relevante porque demuestra que un adaptador de rango bajo y bajo coste puede reducir el WER de forma medible (11,1 puntos absolutos, 22% relativo) sobre un subconjunto del test de MGB-3, aunque con un tamano de muestra pequeno (160 segmentos, 0,34 h) y sin normalizacion ortografica del arabe. La licencia GPL-3.0 y la dependencia del checkpoint base condicionan su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder) con adaptador LoRA sobre el decodificador |
| Parametros totales | 1.540 millones en el modelo base; adaptador LoRA de ~21 MB en disco |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 s a 16 kHz (estandar de Whisper) |
| Tipos de cuantizacion | no disponible (la model card solo documenta bf16 para entrenamiento e inferencia) |
| Idiomas soportados | arabe (ar) e ingles (en), con foco en code-switching ar-en |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | r=16, alpha=32, dropout 0,05, task type `SEQ_2_SEQ_LM` |
| Modulos adaptados | `q_proj` y `v_proj` de `self_attn` y `encoder_attn` del decodificador |
| Modelo base | `MohamedRashad/Arabic-Whisper-CodeSwitching-Edition` (congelado) |
| Libreria | peft |
| Tamano del repo | 0,0 GB (adaptador de 21 MB mas ficheros de procesador y tokenizer) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un Whisper estandar de 1.540 millones de parametros con encoder y decodificador transformer. La intervencion LoRA se limita a las proyecciones de query y value de la self-attention y la cross-attention del decodificador, seleccionadas mediante la expresion regular `.*\.decoder\.layers\.\d+\.(self_attn|encoder_attn)\.(q_proj|v_proj)$`. No se adaptan la self-attention del encoder, las proyecciones key y output ni las dos pilas feed-forward, lo que limita la capacidad de adaptacion a cambios en la representacion de consultas y valores del decodificador.

El entrenamiento uso 26.766 enunciados de AMI IHM (20,00 h, ingles) y 2.153 enunciados de MGB-3 Arabic (4,40 h, arabe) como datos de entrenamiento, con validacion separada de 13.098 y 1.927 enunciados respectivamente. En total, 28.919 segmentos en ventanas de 30 s a 16 kHz. El desbalance es notable: el 82% de las horas de entrenamiento son en ingles, de modo que la senal de gradiente en arabe es menor de lo que sugiere el nombre del adaptador. Se empleo AdamW con lr 1e-4, schedule coseno con 10% de warmup, batch efectivo de 16 (2 por dispositivo x 8 pasos de acumulacion), 3 epocas (5.424 pasos de optimizacion), precision bf16 con gradient checkpointing y semilla 42 en una unica ejecucion sin busqueda de hiperparametros. El entrenamiento se realizo en una porcion MIG `1g.20gb` de una A100-SXM4 (19,5 GiB), con 8 CPU y 32 GB de RAM, durante 51.230 s (14,2 h). Las versiones fueron torch 2.10.0+cu128, transformers 5.26.0, peft 0.22.0 y CUDA 12.8.

## Capacidades

- Transcripcion de voz a texto (ASR) en arabe e ingles, con enfasis en habla que alterna ambos idiomas a nivel de palabra o sintagma.
- Manejo de vocabulario tecnico de ingenieria de software y terminos de bases de datos intercalados en frases en arabe.
- Procesamiento de audio en ventanas de 30 s a 16 kHz, segun el formato estandar de Whisper.
- Decodificacion con beam search (la evaluacion publicada usa beam width 1) y generacion autoregresiva de hasta 225 tokens nuevos.
- Integracion con el ecosistema Hugging Face Transformers y PEFT mediante `PeftModel.from_pretrained`.
- Incluye `processor_config.json`, `tokenizer.json` y `tokenizer_config.json` en el repositorio, por lo que el procesador se carga sin una segunda descarga.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio generation ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion de reuniones de equipos de software con habla mixta arabe-ingles: el adaptador esta entrenado sobre AMI y MGB-3 precisamente para reuniones donde los terminos tecnicos en ingles aparecen dentro de frases en arabe, y reduce el WER un 22% relativo frente al checkpoint base en el test estratificado de MGB-3.
- Generacion de actas y notas de reunion: al mejorar la tasa de palabras correctas y reducir `word information lost` de 0,685 a 0,552, el texto resultante requiere menos correccion manual antes de alimentar un resumen automatico.
- Subtitulado de contenido audiovisual arabe con prestamos del ingles: util para programas de television o pódcast tecnicos donde los hablantes alternan idiomas, con la cautela de que las referencias de MGB-3 contienen artefactos de subtitulado.
- Preprocesamiento de corpus para entrenamiento de modelos de lenguaje: la transcripcion de reuniones y llamadas puede servir para construir datasets de dialogo tecnico ar-en, aunque conviene normalizar la ortografia antes de usarlos.
- Sistemas de busqueda y recuperacion sobre grabaciones: una transcripcion con menor WER mejora la indexacion y la recuperacion de fragmentos relevantes en un archivo de reuniones.
- Evaluacion comparativa de adaptadores LoRA para ASR: el repositorio documenta la configuracion exacta (rango, modulos, hiperparametros y hardware), lo que lo convierte en una referencia reproducible para experimentos de bajo coste en code-switching.
- Analisis de llamadas de atencion al cliente en centros bilingues: el modelo puede transcribir conversaciones donde el agente usa terminologia en ingles y el cliente responde en arabe, siempre que se valide el rendimiento en el dominio concreto.

## Benchmarks y rendimiento

Evaluacion sobre una porcion estratificada por genero del split de test de MGB-3: 20 segmentos de cada uno de los ocho generos de programa, 160 segmentos en total, 0,34 h de audio. Ambos modelos se decodificaron con beam width 1, sin biasing, sin prompt y sin formateo de texto.

| Modelo | Enunciados | WER | CER | MER | WIL |
|---|---|---|---|---|---|
| Checkpoint base | 160 | 0,498 | 0,221 | 0,482 | 0,685 |
| Base + este adaptador | 160 | 0,387 | 0,312 | 0,369 | 0,552 |

Perdida de validacion (cross-entropy de etiquetas sobre 15.025 segmentos retenidos):

| Epoca | eval loss |
|---|---|
| 1 | 0,3231 |
| 2 | 0,3159 |
| 3 | 0,3142 |

El WER cae 11,1 puntos absolutos (22% relativo) y `word information lost` baja de 0,685 a 0,552. El CER empeora (de 0,221 a 0,312) por un artefacto: el adaptador escribe algunas palabras con diacriticos (por ejemplo `أبداً` frente a `أبدا` en la referencia) y deletrea palabras que el modelo base omite, y el conteo de errores por caracter si computa esas marcas. La muestra es pequena (160 enunciados, 0,34 h) y el WER se calcula sin normalizacion ortografica del arabe, por lo que las variantes de hamza y ta marbuta cuentan como sustituciones. Ademas, las referencias de MGB-3 contienen artefactos de subtitulado (marcas `#` sueltas) que ningun modelo puede reproducir, lo que fija un suelo de error inalcanzable.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 1.540 millones de parametros; en bf16 requiere aproximadamente 3,1 GB solo para pesos, mas activaciones y cache de atencion. En la practica, entre 4 y 6 GB de VRAM para audio de 30 s con batch 1. El adaptador anade unos 21 MB.
- GPU recomendadas: A100 o H100 para throughput alto y batch grande; RTX 4090, RTX 3090, A10G o L4 para inferencia en produccion con batch moderado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores) en bf16 o fp16; con cuantizacion a 8 bits cabria en 6 GB.
- Opciones de despliegue: Transformers + PEFT (documentado en la model card), vLLM no aplica directamente por ser ASR, llama.cpp no soporta Whisper de forma nativa, whisper.cpp requiere conversion a GGML, y Faster-Whisper o TGI con backend de Whisper son alternativas para serving. El adaptador debe fusionarse o cargarse con PEFT en el pipeline de Transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El entrenamiento consumio 14,2 GPU-horas en una porcion MIG de 20 GB, dato que no permite extrapolar latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TeamScribe Arabic CS LoRA (este) | 1.540 M (base) + adaptador LoRA | ventanas de 30 s | ar, en (code-switching) | GPL-3.0 | Hugging Face, 35 descargas |
| Whisper large-v3 | 1.550 M | ventanas de 30 s | multilingue (99 idiomas) | MIT (segun OpenAI) | Amplia, ecosistema maduro |
| MohamedRashad/Arabic-Whisper-CodeSwitching-Edition | 1.540 M | ventanas de 30 s | ar, en | no disponible en la informacion | Hugging Face |
| MGB-3 sistemas especificos de arabe | variable | variable | ar | variable | Publicaciones academicas |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada: no se han publicado resultados de WER de este adaptador frente a Whisper large-v3 ni frente a otros sistemas de MGB-3 en la model card. La unica comparacion documentada es contra su propio checkpoint base, con la mejora de WER descrita en la seccion anterior.

## Limitaciones y advertencias

- El adaptador escribe algunos identificadores en ingles con letras arabes: en un clip de 74 s de arabe egipcio con terminos de ingenieria de bases de datos produjo "بي أر تلاتة وعشرين" para "PR 23".
- El 82% de las horas de entrenamiento son en ingles (AMI), por lo que la senal de gradiente en arabe es menor de lo que sugiere el nombre del adaptador; el rendimiento en arabe puro puede no ser el esperado.
- La evaluacion se basa en 160 enunciados (0,34 h) de MGB-3, una muestra pequena con intervalo de confianza amplio; los resultados deben tratarse como indicativos.
- El WER se calcula sin normalizacion ortografica del arabe: las variantes de hamza y ta marbuta cuentan como sustituciones, lo que infla el error de forma artificial.
- El CER empeora respecto al base por diacriticos y deletreo, no por un deterioro real de la transcripcion; debe compararse contra una referencia normalizada.
- Las referencias de MGB-3 contienen artefactos de subtitulado (marcas `#` sueltas) que imponen un suelo de error inalcanzable.
- La licencia GPL-3.0 es copyleft y puede imponer obligaciones de distribucion del codigo fuente en productos derivados; conviene revisarla antes de un uso comercial.
- El adaptador solo modifica las proyecciones q y v del decodificador; cualquier necesidad de mayor capacidad de adaptacion exige reentrenar con un conjunto de modulos mas amplio o un rango mayor.
- El modelo base debe descargarse por separado y permanece congelado en inferencia; el adaptador no es autonomo.
- No se documentan sesgos especificos, pero al heredar el comportamiento de Whisper y entrenarse sobre AMI y MGB-3, puede reproducir sesgos de dominio, genero y variedad dialectal presentes en esos corpus.
- Riesgo de alucinacion inherente a los modelos generativos de ASR: Whisper puede inventar texto en segmentos con silencio o ruido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seeker20th/teamscribe-arabic-cs-lora
- Modelo base: https://huggingface.co/MohamedRashad/Arabic-Whisper-CodeSwitching-Edition
- Curvas de entrenamiento (Trackio): https://huggingface.co/spaces/seeker20th/teamscribe-runs
- Dataset AMI: https://huggingface.co/datasets/edinburghcstr/ami
- Dataset MGB-3 Arabic: https://huggingface.co/datasets/MohamedRashad/MGB-3-Arabic
- Repositorio PEFT: https://github.com/huggingface/peft
- Repositorio Transformers: https://github.com/huggingface/transformers
