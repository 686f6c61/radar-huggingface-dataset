# t2-fujii/slm-ja-g2p-v11-lora

## Resumen

SLM-JA-G2P v11 es un adaptador LoRA sobre el modelo japonés Sarashina2.2-1B-Instruct-v0.1, desarrollado por Takafumi Fujii (t2-fujii), que convierte un modelo de lenguaje de 1.000 millones de parámetros en un estimador de lectura (yomi) y conversor grafema-fonema (G2P) para japonés. Dada una frase en japonés, el modelo devuelve su pronunciación en katakana, incluyendo la forma fonética de las partículas (は se pronuncia ワ, へ se pronuncia エ, を se pronuncia オ) y la lectura de números y símbolos.

El interés principal reside en que, combinado con una configuración de inferencia determinista (segmentación por frases, decodificación restringida al alfabeto katakana y búsqueda por haces de anchura 4), supera al estándar de facto en G2P japonés basado en diccionario (pyopenjtalk) en los siete elementos de evaluación del artículo asociado, con mejoras estadísticamente significativas en cuatro de ellos, y sin consultar ningún diccionario en tiempo de inferencia.

El adaptador es ligero (repositorio de 0,1 GB, LoRA con r=16 sobre todas las capas lineales), se distribuye con licencia MIT y está pensado para integrarse en pipelines de texto-a-voz (TTS), síntesis de voz y anotación fonética de corpus japoneses. Su entrenamiento se apoya exclusivamente en datos anotados por humanos y generación basada en reglas, sin datos sintéticos generados por LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Sarashina2.2-1B-Instruct); adaptador LoRA r=16 sobre todas las capas lineales |
| Parametros totales | 1B en el modelo base (el adaptador LoRA añade un conjunto reducido de pesos; el tamaño del repositorio es de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se publica en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT (modelo base Sarashina2.2 también MIT) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Sarashina2.2-1B-Instruct-v0.1, un transformer decoder-only de 1.000 millones de parámetros entrenado para instrucciones en japonés. El ajuste fino emplea LoRA con rango 16 sobre todas las capas lineales, durante 3 épocas y sobre aproximadamente 2,43 millones de filas de entrenamiento. La innovación no está en la arquitectura sino en el pipeline de datos y en la decodificación: en inferencia se segmenta el texto por frases, se aplica una máscara de logits que restringe la salida al alfabeto katakana (más el token EOS) y se usa búsqueda por haces de anchura 4 con `do_sample=False`.

El corpus de entrenamiento combina exclusivamente recursos anotados por humanos y generación basada en reglas, sin datos generados por LLM: frases de Wikipedia validadas por dos sistemas de diccionario independientes, frases con dígitos, ruby de Aozora Bunko (con lema atestiguado), el split de entrenamiento de KWDLC, ROHAN4600, palabras de lectura única de SudachiDict, frases de numerales y alfabeto generadas por reglas y jsut-label. El corpus no se redistribuye por restricciones de las fuentes, pero es reproducible de forma determinista (fuentes fijadas y semillas fijas) mediante un cuaderno en el repositorio de GitHub, que además audita por SHA-1 que ninguna frase de evaluación se filtra al entrenamiento.

## Capacidades

- Estimación de lectura (yomi) de texto japonés: convierte una frase en su pronunciación en katakana.
- Conversión grafema-fonema (G2P) para pipelines de texto-a-voz.
- Resolución de homógrafos y lecturas heterónimas (el conjunto de heterónimos mejora del 59,2 % al 69,1 % frente a pyopenjtalk).
- Pronunciación correcta de partículas en forma fonética (は→ワ, へ→エ, を→オ).
- Lectura de números, dígitos y símbolos en katakana.
- Decodificación restringida por gramática (máscara de kana) para garantizar salidas válidas.
- Generación de texto conversacional heredada del modelo base (pipeline text-generation), aunque el adaptador está especializado en G2P.
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Síntesis de voz (TTS) en japonés: el modelo genera la lectura en katakana que alimenta el front-end fonético de un sintetizador, sustituyendo o complementando a pyopenjtalk sin depender de un diccionario en tiempo de inferencia.
- Anotación fonética de corpus: procesamiento por lotes de textos japoneses para producir transcripciones en katakana con lectura de partículas y números, útil en investigación lingüística y en la construcción de datasets de voz.
- Lectura asistida y accesibilidad: generación de furigana o lectura fonética para lectores con dificultades, o para convertir texto en pronunciación legible por sistemas de lectura en voz alta.
- Preprocesado de pipelines ASR/TTS: normalización de texto y resolución de homógrafos antes de la síntesis, con la máscara de kana garantizando salidas siempre válidas.
- Localización y doblaje: obtención de la pronunciación correcta de nombres propios, cifras y fechas para guiones de doblaje o subtitulado fonético.
- Evaluación comparativa de G2P: uso como referencia en benchmarks de conversión grafema-fonema japonesa, dado que el repositorio incluye código y datos de evaluación reproducibles.
- Sistemas de diccionario o lectura aumentada: integración en aplicaciones de aprendizaje de japonés que necesitan mostrar la lectura de frases completas con partículas en forma hablada.

## Benchmarks y rendimiento

Resultados publicados en la model card frente a pyopenjtalk (el sistema propuesto requiere segmentación por frases, máscara de kana y beam 4):

| Elemento de evaluacion | pyopenjtalk | Este sistema | Significacion |
|---|---|---|---|
| jvs CER global (↓) | 0,933 % | 0,924 % | No indicada |
| Joyo (↑) | 96,54 % | 96,96 % | p=2,5e-3 |
| Joyo ed. Parakeet (↑) | 97,01 % | 97,68 % | p=2,8e-7 |
| KWDLC-test CER (↓) | 1,236 % | 0,934 % | p=1,8e-6 |
| Conjunto de heteronimos (↑) | 59,2 % | 69,1 % | p=3,1e-5 |

La model card indica que la decodificación greedy (`num_beams=1`) es más rápida y sigue igualando o superando al diccionario en seis de los siete elementos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 1B en bfloat16 ocupa aproximadamente 2 GB de VRAM; en float32, unos 4 GB. El adaptador LoRA añade una cantidad marginal (repositorio de 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes o mayor throughput, A100 o H100 no son necesarias pero aceleran el procesamiento por lotes.
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer modernas (RTX 3060 12 GB, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: transformers + peft (configuración de referencia de la model card), con `merge_and_unload()` para fusionar el adaptador. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible; al ser un adaptador PEFT sobre un modelo de 1B, es viable servirlo con transformers o TGI tras fusionar los pesos.
- Latencia y throughput: no disponibles. La model card señala que la decodificación greedy es más rápida que beam 4, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto | Rendimiento G2P | Licencia |
|---|---|---|---|---|---|
| SLM-JA-G2P v11 (este) | 1B (base) + LoRA | SLM con decodificación determinista | No disponible | Supera a pyopenjtalk en 7/7 elementos; 4 con significación | MIT |
| pyopenjtalk | Basado en diccionario | G2P por diccionario | No aplica | Referencia estándar; peor en heterónimos (59,2 %) | BSD (Open JTalk) |
| Sarashina2.2-1B-Instruct | 1B | LLM japonés generalista | No disponible | No especializado en G2P | MIT |

No se dispone de datos de otros adaptadores G2P basados en modelos de lenguaje en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado únicamente para G2P/lectura en japonés; su uso como modelo conversacional general no está validado y probablemente degrade las capacidades del modelo base.
- Dependencia de la configuración de inferencia: los resultados del artículo requieren segmentación por frases, máscara de kana y beam 4; otras configuraciones pueden dar resultados distintos.
- Solo japonés: no soporta otros idiomas.
- Riesgo de error en heterónimos y nombres propios: aunque mejora a pyopenjtalk, la precisión en el conjunto de heterónimos es del 69,1 %, por lo que sigue habiendo un 30,9 % de errores en ese subconjunto.
- Riesgo de alucinación: como modelo generativo, puede producir lecturas plausibles pero incorrectas en palabras poco frecuentes o neologismos; la máscara de kana evita salidas no válidas, pero no errores de lectura.
- Corpus de entrenamiento no redistribuido: la reproducibilidad depende del cuaderno del repositorio de GitHub y de las fuentes originales, algunas con restricciones de uso.
- Licencia: el adaptador y el modelo base son MIT, lo que permite uso comercial; deben revisarse las licencias de los datos de entrenamiento originales si se redistribuye el corpus.
- Sin datos publicados de latencia, throughput ni contexto máximo; conviene validar el rendimiento en producción antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/t2-fujii/slm-ja-g2p-v11-lora
- Modelo base: https://huggingface.co/sbintuitions/sarashina2.2-1b-instruct-v0.1
- Repositorio de código y datos de evaluación: https://github.com/tmfi-analytics/slm-ja-g2p
- Artículo (arXiv, ID pendiente de asignación): no disponible
