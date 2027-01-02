# Saystroke/whisper-small-gguf

## Resumen
Saystroke/whisper-small-gguf es una redistribución en formato GGUF del modelo Whisper Small de OpenAI, convertido originalmente por handy-computer y empaquetado por Saystroke para su uso en la aplicacion de transcripcion local del mismo autor. Se trata de un modelo de reconocimiento automatico del habla (ASR) de 242 millones de parametros, especializado en transcripcion de audio y traduccion de voz a texto, con soporte para 99 codigos de idioma.

El modelo mantiene la arquitectura y los pesos del Whisper Small original, pero se distribuye en un unico archivo GGUF cuantizado en Q8_0 de 269,8 MB, pensado para ejecutarse con el runtime transcribe.cpp en equipos de consumo sin necesidad de GPU dedicada. Su relevancia radica en que permite transcripcion local, privada y sin conexion en un tamano minimo, con deteccion automatica de idioma, marcas de tiempo y traduccion al ingles.

La ficha describe un artefacto de cuantizacion, no un modelo entrenado desde cero: no hay datos propios de entrenamiento, ajuste fino ni evaluaciones independientes del autor. Las cifras de calidad proceden de mediciones upstream no reproducidas por Saystroke.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper (modelo base openai/whisper-small) |
| Parametros totales | 241.751.392 (242M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (ventana de audio de 30 segundos en Whisper; no se indica en la informacion proporcionada) |
| Tipos de cuantizacion | GGUF Q8_0 (unica variante distribuida) |
| Idiomas soportados | 99 codigos: af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo whisper-small-Q8_0.gguf, 269,8 MB; SHA-256 9b9c8811bbcc82a7766f0fb0925614bdacb0923b2cc630daeac17108b655b860) |

## Arquitectura y entrenamiento
El modelo es un Whisper Small de OpenAI: un transformer encoder-decoder para tareas de reconocimiento automatico del habla, con 242M de parametros y entrada de audio muestreada a 16 kHz convertida en espectrograma log-Mel. El encoder procesa la ventana de audio y el decoder genera tokens de texto de forma autorregresiva, con tokens especiales para el idioma, la tarea (transcribir o traducir) y las marcas de tiempo.

No se ha realizado ningun entrenamiento adicional en este artefacto. Saystroke redistribuye sin cambios la conversion GGUF de handy-computer sobre openai/whisper-small, cuantizada en Q8_0. No hay informacion disponible en la documentacion proporcionada sobre el corpus de entrenamiento original, el numero de tokens, el uso de RLHF o DPO, ni sobre innovaciones tecnicas propias. El unico dato de calidad facilitado por el autor es un WER de 3,33 % en LibriSpeech test-clean, citado como medicion upstream y no reproducida por Saystroke.

## Capacidades
- Reconocimiento automatico del habla (transcripcion de audio a texto) en 99 idiomas.
- Deteccion automatica del idioma de la entrada.
- Traduccion de voz a texto en ingles.
- Generacion de marcas de tiempo en la transcripcion.
- Inferencia local en el equipo del usuario mediante transcribe.cpp.
- Integracion con la aplicacion Saystroke (flujo: Models, buscar "Whisper Small", Download, Use).
- No soporta: tool calling, function calling, agentes, razonamiento multi-paso, vision, generacion de codigo ni matematicas. No es un modelo de chat ni tiene modo de razonamiento.

## Casos de uso
- Transcripcion de reuniones y notas de voz personales: el modelo convierte grabaciones en texto en local, sin enviar audio a servidores externos, aprovechando su tamano reducido (269,8 MB) y su ejecucion en CPU.
- Subtitulado de videos: genera transcripciones con marcas de tiempo, utiles para producir subtitulos SRT en varios idiomas y traducirlos al ingles.
- Sistema de notas para estudiantes: transcribe clases o conferencias grabadas con un telefono y permite buscar el contenido en texto posteriormente.
- Atencion al cliente basada en voz sobre entornos sin internet: la transcripcion de llamadas puede servir de paso previo para alimentar un clasificador o sistema de ticketing, aunque el modelo por si solo no gestiona dialogos.
- Investigacion linguistica o archivado: transcripcion de audio en idiomas minoritarios o poco habituales gracias a la cobertura de 99 codigos de idioma.
- Prototipado de aplicaciones de dictado: integracion del GGUF con transcribe.cpp como base para una funcionalidad de dictado en escritorio o en un dispositivo con recursos limitados.
- Procesamiento por lotes de archivos de audio: ejecucion offline sobre grandes colecciones de grabaciones en un servidor sin GPU, con coste de memoria bajo.

## Benchmarks y rendimiento
La unica metrica publicada en la informacion disponible es el WER en LibriSpeech test-clean para esta cuantizacion Q8_0:

| Evaluacion | Word error rate |
|---|---:|
| LibriSpeech test-clean | 3,33 % |

El dato se atribuye a mediciones upstream del conversor (handy-computer) y Saystroke indica que no lo ha reproducido de forma independiente. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, y estos no son aplicables directamente a un modelo ASR.

## Requisitos de hardware
- VRAM estimada: no disponible. El artefacto pesa 269,8 MB en disco (Q8_0) y el autor advierte que hay que reservar memoria adicional para el motor y los buffers de audio.
- GPU recomendadas: no se indican; al ejecutarse con transcribe.cpp, el modelo esta orientado a inferencia local en CPU, aunque no se detalla si el runtime soporta aceleracion por GPU.
- GPU de consumo: no hay datos especificos, pero por su tamano (242M de parametros y 269,8 MB) es compatible con equipos sin GPU dedicada; no se confirman modelos concretos como RTX 4090.
- Opciones de despliegue: transcribe.cpp y la aplicacion Saystroke (ruta oficial documentada). No se menciona soporte oficial de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saystroke/whisper-small-gguf (Q8_0) | 242M | No disponible (30 s de audio en Whisper) | WER 3,33 % en LibriSpeech test-clean | Apache 2.0 | GGUF para transcribe.cpp |
| openai/whisper-small | 242M | No disponible | No disponible en la informacion proporcionada | Apache 2.0 (modelo original) | Pesos originales en Hugging Face |
| handy-computer/whisper-small-gguf | 242M | No disponible | WER 3,33 % en LibriSpeech test-clean | Apache 2.0 | GGUF (origen de esta conversion) |

La comparativa con otros modelos ASR (por ejemplo Whisper Medium, Large o alternativas open source) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Es una cuantizacion Q8_0 de un modelo ya pequeno: puede haber perdidas de precision respecto al modelo original, aunque el WER reportado en LibriSpeech test-clean es bajo.
- El WER de 3,33 % procede de mediciones upstream y no ha sido reproducido por Saystroke; no hay evaluaciones en castellano ni en otros idiomas en la informacion disponible.
- Whisper Small tiene menor capacidad que las versiones Medium y Large en acentos, audio ruidoso, terminologia especializada y nombres propios; el riesgo de transcripciones erroneas o alucinaciones en segmentos con silencio o ruido es conocido en la familia Whisper.
- La ventana de audio de Whisper es de 30 segundos y no se ha indicado en la documentacion un mecanismo de troceado para audios mas largos.
- Licencia Apache 2.0 del modelo, independiente de la licencia MIT de la aplicacion Saystroke; es necesario respetar el archivo NOTICE y la licencia del modelo original de OpenAI.
- El modelo no es un LLM: no admite instrucciones en lenguaje natural, tool calling ni generacion de texto libre.
- Para produccion, conviene validar el WER en el idioma y dominio concretos antes de desplegarlo, y tener en cuenta que las capacidades de la aplicacion (Saystroke, transcribe.cpp) pueden evolucionar de forma independiente al archivo GGUF.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Saystroke/whisper-small-gguf
- Descarga directa del GGUF: https://huggingface.co/Saystroke/whisper-small-gguf/resolve/main/whisper-small-Q8_0.gguf?download=true
- Licencia: https://huggingface.co/Saystroke/whisper-small-gguf/blob/main/LICENSE
- Creditos: https://huggingface.co/Saystroke/whisper-small-gguf/blob/main/NOTICE
- Modelo original: https://huggingface.co/openai/whisper-small
- Conversion GGUF de handy-computer (mediciones upstream): https://huggingface.co/handy-computer/whisper-small-gguf/blob/c0214bd34be9296695486f838e0142f900803159/README.md
- Perfil del autor: https://huggingface.co/Saystroke
- Catalogo de modelos de voz de Saystroke: https://huggingface.co/Saystroke/speech-models
