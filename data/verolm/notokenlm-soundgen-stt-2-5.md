# VeroLM/NoTokenLM-SoundGen-STT-2.5

## Resumen

NoTokenLM-SoundGen-STT-2.5 es un modelo de reconocimiento automatico del habla (ASR) en ingles desarrollado por VeroLM. Se trata de un modelo pequeno, de 16,2 millones de parametros, entrenado desde cero en PyTorch sobre dos GPU NVIDIA T4 con datos en streaming. Su planteamiento es inusual: es un CTC Conformer a nivel de caracter, sin tokenizador, sin modelo de lenguaje y sin componente de texto externo. La salida es directamente texto en minusculas sobre un alfabeto de 29 simbolos (a-z, espacio y apostrofo).

El modelo resuelve el problema de transcripcion de audio a texto de forma ligera y autocontenida: acepta audio mono de cualquier frecuencia de muestreo (se remuestrea a 16 kHz), lo procesa con un front-end log-mel de 80 bins y devuelve texto sin puntuacion ni digitos. Al carecer de modelo de lenguaje, la decodificacion es CTC voraz, lo que lo hace muy rapido y desplegable en CPU, a costa de no corregir errores ortograficos.

Es relevante por su tamano reducido (32,5 MB de pesos en fp16), su licencia permisiva de tipo "other" y su capacidad de ejecutarse comodamente en CPU, lo que lo hace adecuado para transcripcion embebida, prototipado rapido y pipelines donde el coste computacional es critico. No obstante, su alcance es limitado: solo ingles, sin puntuacion y con precision inferior a la de modelos ASR grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC Conformer (subsampling convolucional + 12 bloques Conformer con atencion rotary) |
| Parametros totales | 16.235.229 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de 1-30 s en entrenamiento; audio mas largo se trocea automaticamente en fragmentos de hasta 24 s por defecto) |
| Tipos de cuantizacion | fp16 (pesos almacenados), fp32 (carga por defecto), bfloat16 y float16 soportados en `from_pretrained` |
| Idiomas soportados | ingles (en) |
| Licencia | other |
| Formato de pesos | safetensors (`model.safetensors`, 32,5 MB), cargado con `trust_remote_code=True` |

## Arquitectura y entrenamiento

La arquitectura es un CTC Conformer a nivel de caracter. El pipeline es: waveform a 16 kHz mono, log-mel de 80 bins (ventana de 25 ms, hop de 10 ms) con normalizacion por utterance de media y varianza, subsampling con dos Conv2d 3x3 stride 2 (64 canales) y una capa lineal de 64x20 a 256, seguido de 12 bloques Conformer de anchura 256. Cada bloque combina FFN con factor 1/2, atencion multi-cabeza de 4 cabezas x 64 con rotary position embeddings y mascara de padding, y un modulo convolucional con GLU y Conv1d depthwise de kernel 15. La salida es una capa lineal de 256 a 29 simbolos (blank, espacio, apostrofo, a-z) decodificada con CTC voraz. El dropout es 0,1 en entrenamiento. El front-end no tiene parametros aprendidos y se calcula con torchaudio.

El entrenamiento se realizo desde cero en PyTorch sobre dos GPU NVIDIA T4 (Kaggle), con reanudacion entre sesiones desde checkpoints del Hub. Se ejecutaron 35.620 pasos procesando aproximadamente 12.000 horas de audio (estimacion del autor), con optimizador AdamW, schedule coseno con warm-up, pesos EMA y precision mixta fp16. Los datasets empleados son openslr/librispeech_asr, parler-tts/mls_eng y MLCommons/peoples_speech. No se menciona RLHF ni DPO; el modelo es puramente supervisado con CTC. Como innovacion destacable, la ausencia total de tokenizador y de modelo de lenguaje externo, junto con el troceado automatico de audio largo en el punto mas silencioso cercano a cada frontera.

## Capacidades

- Reconocimiento automatico del habla en ingles a nivel de caracter, con salida en minusculas sobre a-z, espacio y apostrofo.
- Acepta audio mono de cualquier frecuencia de muestreo (remuestreo automatico a 16 kHz) y formatos wav, flac, ogg, mp3 y otros via ffmpeg (m4a, etc.).
- Acepta entradas como ruta de fichero, URL http(s), bytes crudos, arrays numpy o tensores torch, o listas de cualquiera de ellos.
- Troceado automatico de audio largo (por defecto fragmentos de hasta 24 s) con union de transcripciones por espacios.
- Decodificacion CTC voraz, sin beam search ni modelo de lenguaje.
- Inferencia en CPU y GPU; autocast fp16 por defecto en CUDA.
- No soporta tool calling, function calling, agentes, vision, audio de salida ni modo thinking.
- No genera puntuacion, digitos ni mayusculas.

## Casos de uso

- Transcripcion embebida en dispositivos de bajos recursos: al ocupar 32,5 MB en fp16 y ejecutarse en CPU, puede integrarse en aplicaciones de escritorio o sistemas empotrados para dictado y notas de voz sin GPU.
- Prototipado rapido de pipelines ASR: su API `model.transcribe` acepta rutas, URLs, bytes y arrays, lo que permite validar ideas de transcripcion en minutos antes de invertir en modelos mayores.
- Preprocesado de corpus de audio para investigacion: transcripcion masiva de grabaciones en ingles con coste computacional minimo, util para generar etiquetas aproximadas o filtrar datos.
- Subtitulado automatico de contenido en ingles sin requisitos de puntuacion: adecuado para generar transcripciones planas que luego se post-procesan con herramientas de puntuacion externas.
- Transcripcion de reuniones y entrevistas cortas: el troceado automatico en el punto mas silencioso permite procesar grabaciones largas sin cortes bruscos en mitad de palabra.
- Educacion y accesibilidad: dictado por voz en aplicaciones de aprendizaje de ingles o herramientas de accesibilidad que requieran un ASR ligero y offline.
- Benchmarking y experimentacion con arquitecturas Conformer: al incluir el codigo de entrenamiento en `training/`, sirve como referencia reproducible para estudiar CTC Conformer a pequena escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un script `evaluate.py` para reproducir numeros de validacion sobre LibriSpeech (`validation.clean` y `validation.other`) y una tabla de referencia, pero los valores concretos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp16 (pesos de 32,5 MB mas activaciones); en fp32 alrededor de 65 MB de pesos.
- GPU recomendadas: cualquier GPU moderna es sobrada; el modelo se entreno en NVIDIA T4 y funciona en A100, H100, RTX 4090, RTX 3090, etc.
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o incluso en CPU. La model card indica que se ejecuta comodamente en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido porque la arquitectura viaja con los pesos); no se mencionan soportes oficiales de vLLM, llama.cpp, Ollama ni TGI, y el pipeline automatico de ASR del Hub no esta soportado. Se incluye un `inference.py` de linea de comandos con opciones `--device cpu|cuda`, `--no-amp`, `--threads`, `--batch-sec`.
- Latencia y throughput: no se proporcionan cifras concretas; el script imprime la velocidad (x tiempo real) en stderr.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NoTokenLM-SoundGen-STT-2.5 | 16,2 M | audio 1-30 s (troceado) | en | other | Hugging Face |
| Whisper tiny (OpenAI) | 39 M | 30 s | multilingue | MIT | Hugging Face, transformers |
| Wav2Vec2 base (Meta) | 95 M | audio variable | en (fine-tunes) | MIT/Apache | Hugging Face, transformers |
| Conformer CTC pequenos (varios) | 10-30 M | variable | en | variable | Hugging Face |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada para establecer una comparacion cuantitativa con estos modelos. La comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- Salida sin puntuacion, sin digitos y sin mayusculas, lo que limita su uso directo en produccion sin post-procesado.
- Al no tener modelo de lenguaje, no corrige errores ortograficos: la model card muestra el ejemplo "askd" en lugar de "ask" en el discurso de JFK.
- Decodificacion CTC voraz sin beam search, lo que reduce la precision frente a sistemas con LM.
- Riesgo de alucinacion y errores en audio con ruido, acentos no vistos en entrenamiento o habla solapada; los datasets de entrenamiento (LibriSpeech, MLS, People's Speech) condicionan el dominio.
- Licencia "other": es necesario revisar los terminos exactos antes de uso comercial; no se especifican restricciones en la informacion disponible.
- El pipeline automatico de ASR del Hub no funciona con este modelo; requiere `trust_remote_code=True` y el metodo `model.transcribe`.
- El troceado de audio largo puede introducir errores en las fronteras si no hay silencios claros.
- Modelo con 0 descargas y 1 like en el momento de la consulta: sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/VeroLM/NoTokenLM-SoundGen-STT-2.5
