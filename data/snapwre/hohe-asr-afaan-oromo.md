# snapwre/hohe-asr-afaan-oromo

## Resumen

Hohe ASR Afaan Oromoo (v0.2) es un modelo de reconocimiento automático del habla (ASR) especializado en afaan oromoo, la lengua cushítica hablada principalmente en Etiopía. Lo publica Snapwre bajo el paraguas de Dataset.ET y se distribuye de forma abierta en Hugging Face con licencia CC BY 4.0. El modelo toma audio en afaan oromoo y devuelve texto en escritura latina Qubee.

Se trata de un ajuste fino de `badrex/Ethio-ASR-multilingual-600M`, que a su vez deriva de `facebook/w2v-bert-2.0`. La arquitectura es Wav2Vec2-BERT de 600 millones de parámetros con una cabeza CTC, lo que permite transcribir el audio en una sola pasada sin generación autorregresiva. Esa decisión de diseño reduce el riesgo de alucinación sobre silencios, un problema habitual en modelos seq2seq aplicados a lenguas de bajos recursos.

El modelo es relevante porque el afaan oromoo es una lengua con recursos limitados: la mayoría de los ASR comerciales no la cubren y los modelos multilingües genéricos rinden mal en ella. Esta versión v0.2 se publica abiertamente, mientras que una versión más reciente se ofrece como API en Hohe Labs. Incluye además un modelo de lenguaje de 5-gramas opcional para decodificación por haz que reduce el WER en torno a dos puntos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Wav2Vec2-BERT 600M con cabeza CTC |
| Parámetros totales | 606.104.800 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de audio a 16 kHz mono; ventana típica de Wav2Vec2-BERT) |
| Tipos de cuantización | no disponible (pesos en safetensors; admite cuantización estándar de transformers) |
| Idiomas soportados | afaan oromoo (código `om`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea Wav2Vec2-BERT, un codificador de audio basado en transformer con atención convolucional y auto-supervisión previa, al que se añade una cabeza de Connectionist Temporal Classification (CTC). El audio de entrada debe ser mono a 16 kHz. Al ser CTC, la transcripción es no autorregresiva: el modelo emite una etiqueta por fotograma y colapsa repeticiones, lo que evita la generación de texto inventado sobre segmentos de silencio.

El punto de partida es `badrex/Ethio-ASR-multilingual-600M` (CC BY 4.0), ajustado sobre `facebook/w2v-bert-2.0` (MIT). Los datos de ajuste provienen de `DigitalUmuganda/Afrivoice_Ethiopia` y de `snapwre/afaan-oromoo-speech`. La model card no detalla el número exacto de horas de audio, la composición del dataset ni si se aplicaron técnicas de aumento de datos. El modelo se acompaña de un 5-grama opcional en el directorio `lm/` para decodificación por haz con `pyctcdecode` (alpha 0,4, beta 0, beam 64, ajustado sobre 1.200 clips de desarrollo). La salida incluye un etiquetado de idioma `[ORM]` al inicio que el usuario debe eliminar, y el texto resultante va en minúsculas y con poca o ninguna puntuación.

## Capacidades

- Transcripción de voz a texto en afaan oromoo con salida en escritura latina Qubee.
- Decodificación CTC en una sola pasada, sin generación autorregresiva, lo que reduce la alucinación sobre silencios.
- Modo greedy (por defecto) y modo beam search con 5-grama opcional para mejorar el WER.
- Emisión de etiqueta de idioma `[ORM]` al inicio de la transcripción (eliminable).
- Entrada de audio mono a 16 kHz; requiere remuestreo previo si el audio viene en otra frecuencia o en estéreo.
- No soporta tool calling, agentes, visión, audio de salida ni razonamiento multi-paso: es un modelo puramente ASR.
- Capacidad multilingüe limitada al afaan oromoo; el modelo base era multilingüe etíope, pero este ajuste está especializado en `om`.

## Casos de uso

- Transcripción de reuniones y entrevistas en afaan oromoo: el modelo convierte grabaciones de audio en texto para actas o subtítulos, con la ventaja de que al ser CTC no inventa frases durante pausas largas.
- Subtitulado de vídeo y contenido audiovisual: se puede integrar en un pipeline que extraiga audio, lo remuestree a 16 kHz mono y genere subtítulos en Qubee para plataformas de vídeo dirigidas a hablantes de afaan oromoo.
- Atención al cliente en lengua local: permite transcribir llamadas o mensajes de voz de usuarios en afaan oromoo para su posterior clasificación o respuesta, algo que los ASR comerciales no cubren.
- Digitalización de archivos orales y patrimonio cultural: grabaciones de campo, poesía oral o testimonios históricos en afaan oromoo pueden transcribirse para su indexación y búsqueda textual.
- Investigación lingüística y sociolingüística: corpus de habla espontánea en afaan oromoo pueden transcribirse de forma automática para estudios de fonética, léxico o variación dialectal.
- Accesibilidad y voz a texto en aplicaciones locales: integración en apps de notas o mensajería para usuarios que prefieren dictar en afaan oromoo, ejecutando el modelo en CPU o GPU modesta.
- Evaluación y benchmarking de ASR de bajos recursos: el modelo sirve como referencia pública (CC BY 4.0) para comparar sistemas en WAXAL y FLEURS en la configuración `om_et`.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Dataset | Split / configuración | Métrica | Valor |
|---|---|---|---|
| google/WaxalNLP (orm_asr v1, 3.782 clips) | test, `orm_asr` | WER (greedy) | 23,16 |
| google/WaxalNLP (orm_asr v1, 3.782 clips) | test, `orm_asr` | CER (greedy) | 5,92 |
| google/WaxalNLP (orm_asr v1, 3.782 clips) | test, `orm_asr` | WER (con 5-grama en `lm/`) | 21,13 |
| google/fleurs (om_et, 41 clips) | test, `om_et` | WER (greedy) | 64,49 |
| google/fleurs (om_et, 41 clips) | test, `om_et` | CER (greedy) | 18,73 |

La model card indica que el 5-grama reduce el WER en WAXAL en torno a dos puntos. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 2,4 GB solo de pesos (606 M de parámetros); en fp16/bf16, en torno a 1,2 GB; en int8, aproximadamente 0,6 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090). En entornos de servidor, A100, H100 o L4/ T4 funcionan sin problema, aunque el modelo está muy por debajo de su capacidad.
- Cabe en GPU consumer y también en CPU: la model card indica que se ha probado con `transformers` 5.27 y `torch` 2.16 en CPU.
- Opciones de despliegue: `transformers` con `AutoModelForCTC` y `AutoProcessor`; para beam search con 5-grama, `pyctcdecode` y KenLM. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo CTC de audio).
- Latencia y throughput: no disponibles en la información proporcionada. El repo ocupa 2,6 GB, lo que incluye pesos, tokenizer y el 5-grama.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| snapwre/hohe-asr-afaan-oromo | 606 M | audio 16 kHz mono | WER 23,16 en WAXAL `orm_asr`; WER 64,49 en FLEURS `om_et` | CC BY 4.0 | Hugging Face |
| badrex/Ethio-ASR-multilingual-600M | ~600 M | audio 16 kHz mono | no disponible en la información | CC BY 4.0 | Hugging Face |
| facebook/w2v-bert-2.0 | ~600 M | audio 16 kHz mono | no disponible en la información (modelo base auto-supervisado) | MIT | Hugging Face |
| Modelos ASR comerciales multilingües | no disponible | no disponible | no disponible | propietaria | API |

La comparativa se limita a los modelos de la cadena de derivación, ya que no se han proporcionado datos de benchmarks de alternativas en afaan oromoo.

## Limitaciones y advertencias

- Es la versión v0.2; el autor indica que existe una versión más reciente disponible solo como API en Hohe Labs, por lo que esta ficha puede quedar desactualizada.
- El WER en FLEURS `om_et` es muy alto (64,49), aunque la muestra es pequeña (41 clips) y puede no ser representativa; conviene validar con datos propios antes de usar en producción.
- La salida es en minúsculas y con poca o ninguna puntuación; no genera mayúsculas ni signos de puntuación fiables.
- Incluye una etiqueta de idioma `[ORM]` al inicio que debe eliminarse mediante postprocesado.
- Riesgo de errores en nombres propios, números y préstamos léxicos, como se observa en los ejemplos de la model card (por ejemplo, "taphni" frente a "xaphni").
- El modelo es CTC y no autorregresivo: no inventa frases sobre silencios, pero tampoco corrige errores gramaticales ni contextualiza con un modelo de lenguaje salvo que se use el 5-grama opcional.
- El uso del 5-grama requiere pasar la lista de unigramas (`lm/unigrams.txt`); sin ella, el beam search rinde peor que el modo greedy.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero exige citar al autor y la licencia.
- No se han documentado sesgos específicos, pero al estar entrenado con datos de Etiopía puede tener sesgo hacia determinadas variantes dialectales o registros.
- No se especifica la duración máxima de audio soportada; conviene segmentar grabaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/snapwre/hohe-asr-afaan-oromo
- Modelo base: https://huggingface.co/badrex/Ethio-ASR-multilingual-600M
- Modelo original Wav2Vec2-BERT: https://huggingface.co/facebook/w2v-bert-2.0
- Dataset de ajuste: https://huggingface.co/datasets/snapwre/afaan-oromoo-speech
- Dataset adicional: DigitalUmuganda/Afrivoice_Ethiopia (en Hugging Face)
- Dataset de evaluación WAXAL: google/WaxalNLP (en Hugging Face)
- Dataset de evaluación FLEURS: google/fleurs (en Hugging Face)
- Servicio gestionado: https://hohelabs.com
- Referencias arXiv citadas en los tags: arxiv:2603.23654 y arxiv:2602.02734 (no se dispone del contenido en la información proporcionada)
- Repositorio de pyctcdecode: https://github.com/kpu/kenlm (KenLM) y https://github.com/kpu/pyctcdecode (pyctcdecode)
