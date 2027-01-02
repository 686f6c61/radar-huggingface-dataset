# tony-all/MamboTTS-Live-Models

## Resumen

MamboTTS Live Models (v4 ONNX) es un conjunto de paquetes de modelos ONNX preexportados para MamboTTS Live, una aplicacion de escritorio de sintesis de voz (TTS) en tiempo real escrita en Go puro sobre ONNX Runtime con CUDA, sin dependencias de Python. El repositorio lo publica el usuario tony-all y esta orientado al despliegue local de un pipeline TTS de tipo GPT-SoVITS: un codificador semantico RoBERTa, un encoder SoVITS, un vocoder HiFi-GAN y una etapa de generacion autorregresiva (prefill y decode) que, junto con un paso de flow matching (`cfm_step.onnx`), sintetizan audio a partir de texto y una voz de referencia.

El repo pesa 3,5 GB y se divide en dos paquetes: un paquete compartido (`mambotts-shared-v4.zip`, 899 MB) con los modelos base comunes a todas las voces v4 y un paquete de voz concreta (`mambotts-voice-manbo-v4.zip`, 1063 MB) con pesos FP16 deduplicados y el codificador de flow matching. La relevancia actual es practica: permite ejecutar TTS neuronal de calidad en local sin stack Python, integrandolo en aplicaciones de escritorio o servidores ligeros que solo dispongan de Go y ONNX Runtime.

No se publican datos sobre arquitectura exacta del componente generativo, numero de parametros, datos de entrenamiento ni evaluaciones objetivas; la informacion disponible se limita a la estructura de ficheros, formatos y funcion del pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS tipo GPT-SoVITS exportado a ONNX: RoBERTa (encoder de texto/semantico), encoder SoVITS, generador autorregresivo (prefill + decode), CFM/flow matching y vocoder HiFi-GAN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (pesos `gpt_weights.bin` deduplicados en FP16); no se documentan otras cuantizaciones |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`roberta.onnx`, `sovits_encp.onnx`, `hifigan.onnx`, `cfm_step.onnx`, `gpt_prefill.onnx`, `gpt_decode.onnx`) y binario FP16 (`gpt_weights.bin`) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo unico sino un empaquetado de inferencia en formato ONNX de una arquitectura de sintesis de voz basada en GPT-SoVITS. El paquete compartido incluye `roberta.onnx` (extraccion de representaciones de texto), `sovits_encp.onnx` (encoder de contenido/estilo), `hifigan.onnx` (vocoder neuronal) y recursos auxiliares (`vocab.txt`, `symbols_v2.json`, directorio `lexicon/` para normalizacion textual). El paquete de voz anade `cfm_step.onnx` para el muestreo de flow matching y los pesos del modulo generativo, dividido en `gpt_prefill.onnx`, `gpt_decode.onnx` y un `gpt_weights.bin` en FP16 deduplicado.

La segmentacion en prefill y decode sugiere generacion autorregresiva por tokens acusticos con cache reutilizable, seguida de un paso de flow matching y del vocoder. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, si se emplearon RLHF o DPO, ni innovaciones adicionales (decodificacion especulativa, atencion lineal, etc.). Tampoco se especifica el tamano de los componentes individuales ni la procedencia de los checkpoints originales.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en chino e ingles.
- Clonacion de voz mediante audio de referencia incluido en el paquete (`ref/`).
- Inferencia en tiempo real mediante ONNX Runtime con backend CUDA, sin Python.
- Generacion por fases (prefill y decode) compatible con cache de contexto acustico.
- Uso de lexico y simbolos (`lexicon/`, `symbols_v2.json`) para normalizacion de texto chino e ingles.
- Soporte de despliegue multiplataforma esta sugerido por el uso de Go y ONNX Runtime, pero no se documenta explicitamente.
- No se documentan capacidades de razonamiento, codigo, vision, tool calling ni modo de pensamiento.

## Casos de uso

- Doblaje y locucion automatizada en escritorio: usar el paquete v4 con el vocoder HiFi-GAN y la voz de referencia incluida para generar narraciones en chino o ingles sin depender de servicios en la nube.
- Asistentes locales sin Python: integrar los ONNX en una aplicacion Go con ONNX Runtime CUDA para leer respuestas de texto a voz en tiempo real en un ordenador de escritorio.
- Prototipado de clonacion de voz: sustituir o anadir paquetes `voice-*` con audios `ref/` para experimentar con distintas voces manteniendo el paquete `shared-v4` comun.
- Sistemas de accesibilidad: generar avisos hablados en aplicaciones locales con bajo requisito de dependencias, aprovechando la licencia MIT para redistribucion.
- Investigacion en TTS: usar los ONNX exportados como referencia para medir latencia, throughput y calidad percibida de un pipeline GPT-SoVITS ejecutado en CUDA.
- Integracion en kioscos o dispositivos con GPU: desplegar el pipeline en un equipo con GPU NVIDIA para producir anuncios pregrabados o respuestas habladas en tiempo real sin servidor Python intermedio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El paquete completo (shared + voz) suma aproximadamente 1,9 GB comprimido y el repo 3,5 GB; una vez cargados los ONNX y los pesos FP16, el consumo tipico de un pipeline GPT-SoVITS de este tipo suele situarse en el entorno de 2-6 GB, pero el autor no publica cifras.
- GPU recomendadas: el proyecto declara soporte de ONNX Runtime CUDA, lo que implica GPU NVIDIA con CUDA; no se enumeran modelos concretos.
- GPU de consumo: no se confirma compatibilidad con GPU consumer (RTX 3060, 4070, 4090, etc.). Dado el uso de CUDA y el tamano de los pesos, es plausible en tarjetas NVIDIA modernas, pero no hay datos oficiales.
- Opciones de despliegue: aplicacion de escritorio MamboTTS Live (Go + ONNX Runtime CUDA). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un pipeline TTS ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MamboTTS Live Models (v4 ONNX) | TTS tipo GPT-SoVITS | zh, en | MIT | ONNX + FP16 bin | Empaquetado para ONNX Runtime CUDA en app Go |
| GPT-SoVITS (checkpoints originales) | TTS | multipropósito | MIT | PyTorch (.ckpt, .pth) | Requiere Python; este repositorio parece una exportacion ONNX del mismo enfoque |
| Otros TTS ONNX (p. ej. VITS/Piper) | TTS ligero | varios | variable (a menudo MIT/Apache) | ONNX | Menor huella de disco y mayor simplicidad; sin clonacion de voz avanzada documentada |

Los datos de parametros, contexto y rendimiento de los modelos comparables no estan disponibles en la informacion proporcionada, por lo que la comparativa se limita a tipo, licencia y formato.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero un modelo entrenado en chino e ingles hereda los sesgos de sus corpus, especialmente en prosodia y lexico.
- Riesgo de alucinacion: no aplica en el sentido de texto generativo; en TTS el riesgo se manifiesta como pronuncieincias erroneas o artefactos acusticos en texto fuera del dominio (nombres propios, siglas, idiomas no soportados).
- Limitaciones de idioma: solo se declaran chino e ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Contexto: no se especifica longitud maxima de entrada; textos largos probablemente requieran segmentacion manual o automatizada.
- Restricciones de licencia: MIT, sin restricciones comerciales aparentes. Son aplicables las condiciones de la licencia del proyecto MamboTTS Live y de las dependencias (ONNX Runtime, roberta, hifigan) que no se detallan en el repo.
- Caveat de produccion: el repo declara 0 descargas y solo 2 likes; es un proyecto muy reciente y sin validacion externa. No hay benchmarks ni garantias de estabilidad. El despliegue depende de la aplicacion MamboTTS Live y de la importacion del manifiesto (`resource_manifest.json`) en el asistente de primer arranque.
- El contenido de los ficheros no se verifica en la informacion disponible; los SHA-256 aparecen truncados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/tony-all/MamboTTS-Live-Models
- ModelScope: https://www.modelscope.cn/models/tonyall/MamboTTS-Live-Models
- HF-Mirror (CN): https://hf-mirror.com/tony-all/MamboTTS-Live-Models
- Paper: no disponible
- Blog: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
