# Tayhill1/paroles

## Resumen

Paroles es un ajuste fino (fine-tuning) del modelo Text-to-Speech SpeechT5 de Microsoft, desarrollado por el usuario Tayhill1 como parte del curso de audio de Hugging Face (Unit 6, hands-on). El objetivo concreto es adaptar la síntesis de voz al idioma frances partiendo del checkpoint original en ingles. El modelo base es `microsoft/speecht5_tts`, con 144.433.890 parametros, y se distribuye en formato safetensors a traves de la libreria transformers.

El modelo resuelve un problema muy acotado: generar habla inteligible en frances a partir de texto cuando el SpeechT5 original no lo hace de forma nativa. Para ello, el autor entreno sobre transcripciones del corpus VoxPopuli (porcion francesa) usando como objetivos de audio sintetico generados por el modelo MMS French de Meta, en lugar de grabaciones humanas. Este enfoque de destilacion sintetica evita la necesidad de un dataset paralelo de audio-texto de alta calidad.

La relevancia es limitada y experimental: se trata de un ejercicio de curso, con licencia no comercial, sin voice embedding real (usa un vector de ceros de longitud 512) y con metricas de calidad modestas. No es un modelo de produccion, sino una demostracion reproducible de fine-tuning TTS con datos sinteticos y evaluacion mediante ASR (Whisper Small).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SpeechT5 (encoder-decoder transformer con prenet acustico y vocoder HiFi-GAN) |
| Parametros totales | 144.433.890 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de texto corta; entrenado con 25-150 token IDs) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | frances (fr) |
| Licencia | no disponible en metadatos; la model card indica uso exclusivo no comercial para coursework |
| Formato de pesos | safetensors |
| Modelo base | microsoft/speecht5_tts |
| Vocoder | SpeechT5 HiFi-GAN (convertido a safetensors) |
| Frecuencia de salida | 16 kHz mono |
| Dataset de entrenamiento | facebook/voxpopuli (porcion francesa, textos) + audio sintetico de facebook/mms-tts-fra |
| Tamano del repo | 0,6 GB |

## Arquitectura y entrenamiento

La arquitectura es la de SpeechT5: un transformer encoder-decoder con un prenet acustico que predice mel-espectrogramas y un vocoder HiFi-GAN que los convierte en forma de onda. El modelo parte del checkpoint `microsoft/speecht5_tts` y se ajusta con fine-tuning supervisado. El vocoder incluido es el SpeechT5 HiFi-GAN oficial de Microsoft, convertido a safetensors.

El entrenamiento uso textos de la porcion francesa de VoxPopuli, filtrando entradas de 25 a 150 token IDs, lo que dio 1.990 textos de entrenamiento y 71 de validacion. Los objetivos de audio no fueron grabaciones humanas sino audio sintetico generado por MMS French de Meta, con aproximadamente 3,33 horas de audio (incluyendo una pausa final corta). Se entreno con batches de 12, optimizador AdamW, tasa maxima de 0,00001 y 8 epocas, seleccionando la epoca 6 (update 996) mediante un conjunto de 10 prompts de desarrollo. La comparacion de 8 configuraciones de decodificacion llevo a fijar un umbral de parada de 0,1 y una relacion de longitud maxima de 14. El prenet acustico usa dropout durante la inferencia, por lo que se recomienda fijar semilla para comparar ejecuciones. No se incluyen grabaciones originales ni vectores de hablante; la inferencia usa un vector de ceros de longitud 512.

## Capacidades

- Sintesis de voz (text-to-speech) en frances a partir de texto corto.
- Generacion de audio mono a 16 kHz mediante vocoder HiFi-GAN integrado.
- Entrada de texto limitada a frases cortas; el autor recomienda deletrear numeros.
- Mapa de caracteres frances limitado que pliega algunas tildes.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso (no es un LLM).
- No soporta vision, audio de entrada ni otras modalidades.
- No soporta voice cloning: el script de inferencia nunca toma una referencia de voz.
- No incluye embeddings de hablante; usa un vector nulo fijo.

## Casos de uso

- Demostracion educativa de fine-tuning TTS: util para reproducir el flujo del curso de audio de Hugging Face, entendiendo como se adapta SpeechT5 a un idioma nuevo con datos sinteticos.
- Generacion de frases de prueba en frances para pipelines de ASR: sirve para crear clips cortos que alimenten un reconocedor y medir su comportamiento, como hizo el autor con Whisper Small.
- Prototipado de interfaces de voz en frances en entornos de investigacion: permite validar rapidamente si un diseno de interaccion funciona antes de contratar un TTS comercial.
- Benchmark de destilacion sintetica: el modelo es un caso de estudio de hasta donde llega entrenar con audio generado por otro TTS (MMS French) en lugar de voz humana.
- Pruebas de robustez de vocoders: al usar un vector de hablante nulo, sirve para estudiar el comportamiento del HiFi-GAN de SpeechT5 sin condicionamiento de hablante.
- Material docente para comparar metricas CER/WER via ASR: el autor documenta un protocolo reproducible con semilla fija y umbrales de decodificacion, util para ensenar evaluacion de TTS.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un panel nuevo de 12 frases (semilla 911, una sintesis por entrada), transcritas con Whisper Small en frances. CER = ediciones de caracter sobre 390 caracteres de referencia; WER = ediciones de palabra sobre 76 palabras.

| Sistema | CER | WER | Frases exactas |
|---|---:|---:|---:|
| SpeechT5 original | 0,4564 | 0,9342 | 0/12 |
| Paroles con umbral 0,5 | 0,3154 | 0,5132 | 1/12 |
| Paroles con umbral 0,1 (seleccionado) | 0,2718 | 0,5263 | 1/12 |
| MMS French (teacher) | 0,0795 | 0,1447 | 6/12 |

Ademas, sobre 147 grabaciones naturales de test, el error mel con teacher forcing fue de 0,31648 frente a 0,28484 del SpeechT5 original, lo que indica que el modelo se especializa en imitar al teacher sintetico y no mejora la fidelidad acustica frente a voz humana real.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 144 M de parametros; en fp32 ocupa aproximadamente 0,58 GB de pesos, mas el vocoder HiFi-GAN. Cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- El script de inferencia incluido (`speak.py`) esta pensado para CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier RTX 3060 o superior es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1650, RTX 2060, RTX 4090, etc.).
- Opciones de despliegue: transformers con pipeline `text-to-speech`; el autor no documenta vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (fr) | WER (fr) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Paroles (este modelo) | 144,4 M | entrada corta (25-150 token IDs) | 0,2718 | 0,5263 | no comercial (coursework) | Hugging Face |
| microsoft/speecht5_tts | ~144 M | no disponible | 0,4564 | 0,9342 | MIT | Hugging Face |
| facebook/mms-tts-fra | no disponible | no disponible | 0,0795 | 0,1447 | CC BY-NC 4.0 | Hugging Face |

El modelo mejora claramente al SpeechT5 original en frances segun las metricas del autor, pero queda lejos del teacher MMS French, que ademas tiene licencia CC BY-NC 4.0. Ninguno de los tres esta pensado para uso comercial de alta calidad sin revision adicional.

## Limitaciones y advertencias

- Licencia: los metadatos no declaran licencia y la model card restringe el uso a coursework no comercial. El checkpoint MMS French usado para generar los objetivos especifica CC BY-NC 4.0, lo que arrastra restricciones no comerciales.
- Calidad: WER de 0,5263 y solo 1 de 12 frases exactas; el autor advierte que se pueden omitir, repetir o pronunciar mal palabras.
- No usar para anuncios publicos, identificacion de personas ni servicios de accesibilidad criticos, segun el propio autor.
- El modelo esta especializado en imitar al teacher sintetico; el error mel con teacher forcing es peor que el del SpeechT5 original sobre voz natural (0,31648 frente a 0,28484).
- Mapa de caracteres frances limitado: pliega algunas tildes y puede fallar con entradas largas, ortografias inusuales, abreviaturas y nombres propios.
- Requiere deletrear numeros en la entrada.
- No incluye embeddings de hablante ni grabaciones; la voz resultante es generica y no clonable.
- El prenet acustico usa dropout en inferencia, por lo que los resultados varian entre ejecuciones; hay que fijar semilla.
- Riesgo de alucinacion acustica: el reconocedor mide sintesis y transcripcion combinadas, no naturalidad.
- Hay que revisar los terminos del corpus VoxPopuli y de las grabaciones del Parlamento Europeo antes de cualquier redistribucion.
- Sesgos: al derivar de VoxPopuli (Parlamento Europeo) y de un teacher sintetico, la prosodia y el registro pueden estar sesgados hacia ese dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tayhill1/paroles
- Modelo base SpeechT5: https://huggingface.co/microsoft/speecht5_tts
- Vocoder SpeechT5 HiFi-GAN: https://huggingface.co/microsoft/speecht5_hifigan
- Teacher MMS French: https://huggingface.co/facebook/mms-tts-fra
- Dataset VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Curso de audio, Unit 6 hands-on: https://huggingface.co/learn/audio-course/chapter6/hands_on
- Whisper Small (evaluacion ASR): https://huggingface.co/openai/whisper-small
- Licencia CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- Aviso legal del Parlamento Europeo: https://www.europarl.europa.eu/legal-notice/en/
