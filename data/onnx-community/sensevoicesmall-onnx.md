# onnx-community/SenseVoiceSmall-ONNX

## Resumen

SenseVoiceSmall-ONNX es la conversion a formato ONNX del modelo FunAudioLLM/SenseVoiceSmall, un sistema de reconocimiento automatico del habla (ASR) desarrollado originalmente por el equipo FunAudioLLM de Alibaba. Esta version, publicada por la organizacion onnx-community, empaqueta los pesos en ONNX para su uso directo con Transformers.js, lo que permite ejecutar la transcripcion de audio en navegador o en Node.js sin depender de Python ni de infraestructura de servidor.

El modelo cubre cinco idiomas (chino mandarin, ingles, japones, coreano y cantonés) y esta disenado para transcripcion de audio con baja latencia, lo que lo hace adecuado para aplicaciones web en tiempo real. Al ser una conversion cuantizada del modelo base, el repositorio ocupa 2,3 GB e incluye variantes ONNX en distintos niveles de precision.

Su relevancia actual radica en que facilita el despliegue de ASR multilingue en el cliente (edge computing), reduciendo costes de servidor y mejorando la privacidad al procesar el audio localmente en el navegador del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base SenseVoiceSmall; arquitectura exacta no detallada en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de audio; ventana de audio no especificada) |
| Tipos de cuantizacion | ONNX con pesos cuantizados (niveles especificos no detallados) |
| Idiomas soportados | zh, en, ja, ko, yue |
| Licencia | other (model-license, enlazada al MODEL_LICENSE de FunASR) |
| Formato de pesos | ONNX (compatible con Transformers.js) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base SenseVoiceSmall ni los datos de entrenamiento utilizados (numero de tokens, composicion del dataset, uso de RLHF o DPO). Se trata de una conversion a ONNX del modelo original FunAudioLLM/SenseVoiceSmall, realizada por onnx-community para garantizar compatibilidad con Transformers.js.

El unico detalle tecnico explicito es que requiere una version de `@huggingface/transformers` que soporte la arquitectura `sensevoice` (referencia al PR #1974 de transformers.js). No se dispone de informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal u otras optimizaciones.

## Capacidades

- Reconocimiento automatico del habla (ASR) en cinco idiomas: chino, ingles, japones, coreano y cantonés.
- Transcripcion de audio desde ficheros WAV u otras fuentes soportadas por Transformers.js.
- Ejecucion en navegador y en Node.js mediante Transformers.js, sin backend Python.
- Procesamiento local del audio (privacidad y reduccion de latencia de red).
- Integracion mediante pipeline `automatic-speech-recognition` de Transformers.js.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio de salida (es un modelo exclusivamente ASR).

## Casos de uso

- Transcripcion en aplicaciones web: integrar el pipeline de Transformers.js en una pagina para transcribir audio grabado por el usuario directamente en el navegador, evitando enviar datos a un servidor.
- Subtitulado de videos multilingues: generar subtitulos en chino, ingles, japones, coreano o cantonés a partir de pistas de audio, procesando localmente.
- Asistentes de voz en el cliente: transcribir comandos de voz en tiempo real en aplicaciones web progresivas (PWA) sin depender de APIs externas.
- Notas de reunion: convertir grabaciones de reuniones en texto para su posterior indexacion o busqueda, con procesamiento local por privacidad.
- Accesibilidad: generar transcripciones para contenido audiovisual dirigido a personas con discapacidad auditiva.
- Prototipado rapido en JavaScript: validar flujos de ASR en entornos Node.js sin montar infraestructura Python, util para demos y pruebas de concepto.
- Procesamiento por lotes en edge: transcribir grabaciones en dispositivos con recursos limitados aprovechando la cuantizacion ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 2,3 GB, por lo que la huella en memoria dependera de la variante ONNX cargada y del nivel de cuantizacion.
- GPU recomendadas: no especificadas en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la documentacion; al ejecutarse via Transformers.js puede correr en CPU y en WebGPU/navegador, pero no se detallan requisitos minimos.
- Opciones de despliegue: Transformers.js (navegador y Node.js); no se mencionan vLLM, llama.cpp, Ollama ni TGI (son orientados a LLM, no a este modelo ASR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SenseVoiceSmall-ONNX | no disponible | no disponible | zh, en, ja, ko, yue | other (model-license) | ONNX |
| FunAudioLLM/SenseVoiceSmall (base) | no disponible | no disponible | zh, en, ja, ko, yue | other (model-license) | safetensors/PyTorch (no confirmado) |
| Whisper (variantes) | no disponible en esta ficha | no disponible | multilingue | MIT/Apache segun variante | multiples |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa rigurosa con alternativas concretas. La comparativa con Whisper se incluye solo como referencia de categoria y no debe interpretarse como datos verificados en esta fuente.

## Limitaciones y advertencias

- La licencia es "other" (model-license de FunASR); es necesario revisar el enlace de licencia antes de cualquier uso comercial.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- El soporte linguistico se limita a los cinco idiomas indicados; no hay evidencia de cobertura para otros.
- Al ser una conversion cuantizada a ONNX, puede existir una ligera perdida de precision frente al modelo base original.
- Requiere una version de Transformers.js que soporte la arquitectura `sensevoice`; versiones anteriores no funcionaran.
- No se proporcionan datos de rendimiento, latencia ni requisitos de hardware, lo que dificulta planificar despliegues en produccion.
- El modelo es exclusivamente ASR; no ofrece capacidades de generacion de texto, razonamiento ni vision.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/onnx-community/SenseVoiceSmall-ONNX
- Modelo base: https://huggingface.co/FunAudioLLM/SenseVoiceSmall
- Licencia del modelo: https://github.com/modelscope/FunASR/blob/main/MODEL_LICENSE
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Paquete NPM: https://www.npmjs.com/package/@huggingface/transformers
- PR de soporte `sensevoice` en transformers.js: https://github.com/huggingface/transformers.js/pull/1974
- Audio de ejemplo (JFK): https://huggingface.co/datasets/Xenova/transformers.js-docs/resolve/main/jfk.wav
