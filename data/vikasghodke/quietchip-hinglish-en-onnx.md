# vikasghodke/quietchip-hinglish-en-onnx

## Resumen

QuietChip Hinglish-to-English es un modelo de traduccion automatica neuronal especializado en convertir texto Hinglish (hindi escrito con alfabeto latino, tal y como lo teclean los hablantes) a ingles, sin requerir transliteracion previa a devanagari. Lo desarrolla Vikas Ghodke como parte del proyecto QuietChip y se distribuye en formato ONNX cuantizado de 8 bits para ejecutarse integramente en el navegador mediante `onnxruntime-web` y WebAssembly, sin servidor.

El modelo parte de Helsinki-NLP/opus-mt-mul-en (MarianMT, 77 millones de parametros, licencia CC-BY-4.0) y se ha ajustado fino sobre el dataset findnitai/english-to-hinglish (189 000 pares, Apache-2.0) durante 2 epocas en una unica GPU T4 (18 minutos, eval loss 0.65). El resultado son dos ficheros ONNX cuantizados: encoder de 52 MB y decoder de 59 MB, con un total de 111 MB.

Su relevancia radica en el caso de uso: traduccion de Hinglish a ingles en cliente, con baja latencia y sin enviar datos a un servidor, algo poco comun en modelos de traduccion de esta categoria. En la particion de test CMU Hinglish DoG obtiene un chrF de 55.2 frente al 35.3 de la linea base que copia el texto sin traducir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianMT) |
| Parametros totales | 77 millones (modelo base); el repo ONNX pesa 0.8 GB en total, 111 MB en pesos cuantizados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el decoder se limita a 128 tokens en el ejemplo de inferencia) |
| Tipos de cuantizacion | Cuantizacion dinamica de 8 bits (encoder 52 MB, decoder 59 MB) |
| Idiomas soportados | hi, en (Hinglish como entrada) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder_model_quantized.onnx, decoder_model_quantized.onnx), SentencePiece (source.spm, target.spm), vocab.json |

## Arquitectura y entrenamiento

El modelo es un MarianMT estandar, transformer encoder-decoder con atencion completa, derivado de Helsinki-NLP/opus-mt-mul-en. El ajuste fino se realizo sobre el dataset findnitai/english-to-hinglish (189 000 pares) en direccion Hinglish a ingles, durante 2 epocas en una sola GPU T4 (18 minutos), con una eval loss de 0.65. Para evitar fuga de datos, todas las lineas del split de test de CMU Hinglish DoG se eliminaron del entrenamiento.

Como innovacion tecnica destacable, el modelo se exporto a ONNX sin cache KV (encoder y decoder separados) y con cuantizacion dinamica de 8 bits, lo que permite ejecutarlo en WebAssembly con `onnxruntime-web` en el navegador. La tokenizacion debe hacerse con SentencePiece (`source.spm`) y no con un longest-match sobre `vocab.json`, ya que este ultimo divide las palabras latinas de forma distinta y degrada las traducciones. El script de entrenamiento es `scripts/train/hinglish-mt.py` del repositorio QuietChip.

## Capacidades

- Traduccion de Hinglish (hindi en alfabeto latino) a ingles, leyendo el texto tal y como lo escriben los usuarios, sin paso intermedio por devanagari.
- Manejo de frases con mezcla de palabras en hindi romanizado e ingles (por ejemplo, "kal office mein important meeting hai").
- Ejecucion en cliente (navegador) mediante ONNX Runtime Web y WebAssembly, sin servidor.
- Inferencia en Python con `onnxruntime` y `sentencepiece`.
- No dispone de tool calling, function calling, modo thinking, vision ni audio.
- Capacidades de agentes y razonamiento multi-paso: no disponibles.
- Capacidades multilingues limitadas a hi y en (con Hinglish como registro de entrada).

## Casos de uso

- Traduccion en navegador sin servidor: integracion en una web app (como la demo de QuietChip) para que el usuario traduzca mensajes Hinglish a ingles localmente, evitando enviar texto a un backend.
- Procesamiento de mensajes de chat y redes sociales: normalizar mensajes escritos en Hinglish a ingles antes de pasarlos a un sistema de analisis o moderacion, gracias a que el modelo lee el texto tal cual lo teclea el usuario.
- Atencion al cliente en mercados indios: preprocesar consultas de usuarios que escriben en Hinglish para dirigirlas a un bot o a un agente angloparlante, con la ventaja de que la inferencia local reduce coste y latencia.
- Transcripcion y actas de reuniones: traducir notas o transcripciones parcialmente en Hinglish a ingles antes de resumirlas o almacenarlas.
- Extension de navegador o PWA offline: al pesar 111 MB en ONNX cuantizado, puede empaquetarse en una extension o aplicacion web progresiva para traduccion sin conexion.
- Pipeline de datos para investigacion: convertir corpus Hinglish (por ejemplo, CMU Hinglish DoG) a ingles para alimentar modelos de analisis o clasificacion entrenados solo en ingles.
- Traduccion de subtitulos o comentarios generados por usuarios: normalizar comentarios en Hinglish a ingles en plataformas de contenido, con chrF 55.2 sobre la particion de test CMU frente al 35.3 de la linea base de copia.

## Benchmarks y rendimiento

Evaluacion sobre 60 lineas del split de test de CMU Hinglish DoG (festvox/cmu_hinglish_dog), con chrF frente al ingles humano:

| Modelo | chrF |
|---|---|
| Copiar el Hinglish sin traducir (linea base) | 35.3 |
| QuietChip Hinglish-to-English | 55.2 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en el modelo cuantizado (encoder 52 MB + decoder 59 MB en 8 bits); el modelo base sin cuantizar ronda los 300 MB en fp32.
- GPU recomendadas: cualquier GPU consumer sirve; el entrenamiento se realizo en una T4. En inferencia no se requiere GPU: puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y tambien en CPU y en navegador via WebAssembly.
- Opciones de despliegue: `onnxruntime` (Python), `onnxruntime-web` con WebAssembly en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo es ONNX, no GGUF ni safetensors).
- Latencia y throughput estimados: no disponibles. El ejemplo de inferencia limita la generacion a 128 tokens en el decoder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuietChip Hinglish-to-English (este) | 77 M (base); 111 MB ONNX cuantizado | no disponible | chrF 55.2 en CMU Hinglish DoG (60 lineas) | CC-BY-4.0 | Hugging Face (ONNX) y web app QuietChip |
| Helsinki-NLP/opus-mt-mul-en | 77 M | no disponible | no disponible en la informacion | CC-BY-4.0 | Hugging Face |
| Helsinki-NLP/opus-mt-hi-en | no disponible | no disponible | no disponible en la informacion | CC-BY-4.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa de rendimiento no puede establecerse con cifras.

## Limitaciones y advertencias

- El modelo solo cubre Hinglish a ingles; no traduce a la inversa ni entre otros pares de idiomas.
- La evaluacion publicada se limita a 60 lineas de CMU Hinglish DoG, una muestra pequena; el chrF 55.2 no garantiza el comportamiento en dominios muy distintos (jerga, abreviaturas, errores ortograficos).
- La tokenizacion debe realizarse con SentencePiece (`source.spm`); usar un longest-match sobre `vocab.json` degrada gravemente las traducciones.
- El decoder del ejemplo de inferencia esta limitado a 128 tokens, lo que restringe la longitud de las salidas en esa configuracion.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser un modelo de traduccion pequeno, es esperable que falle en frases ambiguas o con mucho ruido.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; el dataset de entrenamiento es Apache-2.0 y el modelo base CC-BY-4.0, por lo que deben respetarse ambas atribuciones.
- No hay soporte de tool calling, agentes, vision ni audio; no es adecuado para tareas generativas generales.
- El modelo no incluye cache KV en la exportacion ONNX, lo que implica recalcular el decoder en cada paso y penaliza la latencia en secuencias largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vikasghodke/quietchip-hinglish-en-onnx
- Web app QuietChip: https://quietchip.com/hinglish-to-english/
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-mul-en
- Dataset de entrenamiento: https://huggingface.co/datasets/findnitai/english-to-hinglish
- Dataset de evaluacion (CMU Hinglish DoG): https://huggingface.co/datasets/festvox/cmu_hinglish_dog
- Perfil del autor en X: https://x.com/vikasfrontend
