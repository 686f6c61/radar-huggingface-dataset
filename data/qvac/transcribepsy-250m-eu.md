# qvac/TranscribePsy-250M-EU

## Resumen

TranscribePsy-250M-EU es un modelo de reconocimiento automatico del habla (ASR) multilingue de 254 millones de parametros, desarrollado por qvac (Tether) y publicado bajo licencia Apache 2.0. Se trata de un destilado del modelo Nvidia Parakeet-TDT-0.6B-v3, redisenado para ejecutarse en portatiles y telefonos moviles, y cubre 25 idiomas europeos, entre ellos el espanol, el portugues, el frances, el aleman, el italiano y la mayoria de las lenguas eslavas y balticas.

El modelo emplea una arquitectura FastConformer con decodificador transducer TDT (Token-and-Duration Transducer) y una innovacion propia denominada CAFE, un diseno de adaptadores enrutados por idioma que permite cubrir 25 lenguas sin multiplicar el coste computacional. Con solo 254M de parametros, el autor reporta un WER de 8,02 en el Open ASR Leaderboard, 6,58 en Multilingual LibriSpeech y 21,56 en Common Voice, superando a modelos tres y cuatro veces mas grandes como Whisper-Medium u OWSM-CTC-v4.

Su relevancia actual radica en la combinacion de tres factores: precision competitiva a un cuarto del tamano de los modelos de referencia, disponibilidad de builds GGUF (Q8_0) y Core ML para inferencia en dispositivo, y una licencia permisiva para uso comercial. El modelo se distribuye como checkpoint PyTorch en formato NeMo, con variantes derivadas para CPU movil y Apple Neural Engine.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador transducer TDT (adaptadores CAFE enrutados por idioma) |
| Parametros totales | 253.954.838 (254M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada en la informacion) |
| Tipos de cuantizacion | Q8_0 (build GGUF); Core ML para Apple Neural Engine |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint NeMo); GGUF y Core ML en variantes derivadas |

## Arquitectura y entrenamiento

El modelo parte de Nvidia Parakeet-TDT-0.6B-v3 y se obtiene mediante destilacion, reduciendo el tamano de 0,6B a 254M de parametros. La arquitectura base es un encoder FastConformer (una variante de Conformer con atencion por bloques y subsampling agresivo) acoplado a un decodificador transducer TDT, que predice conjuntamente tokens y duraciones, lo que acelera la decodificacion frente a transducers clasicos.

La innovacion tecnica destacable es CAFE (descrita en el paper arXiv:2610.19134), un mecanismo de adaptadores enrutados por idioma que permite al modelo compartir la mayor parte de los pesos entre las 25 lenguas y activar solo adaptadores especificos segun el idioma detectado. Esto evita el coste de mantener cabezas o modulos independientes por lengua. La model card no detalla el numero exacto de horas de audio de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables habitualmente en ASR). Se referencia tambien el paper arXiv:2612.01891, sin que la informacion proporcionada describa su contenido.

## Capacidades

- Transcripcion de voz a texto en 25 idiomas europeos, incluidos espanol, portugues, frances, aleman, italiano, neerlandes y la mayoria de lenguas eslavas, balticas y nordicas.
- Reconocimiento multilingue con enrutamiento automatico por idioma mediante adaptadores CAFE.
- Inferencia en dispositivo: builds GGUF Q8_0 para CPU de telefono y Core ML para Apple Neural Engine.
- Procesamiento de audio de larga duracion: 10 minutos de audio transcritos en 1,65 segundos en un iPhone 17 Pro Max con el build Core ML.
- Bajo consumo de memoria: 534 MiB de pico a 10 segundos de audio y 252 ms de arranque en frio en el build GGUF.
- No se documentan capacidades de tool calling, agentes, vision ni audio multimodal; es un modelo puramente ASR.

## Casos de uso

- Transcripcion en tiempo real en aplicaciones moviles: el build Core ML permite transcribir audio del microfono en el propio dispositivo con un factor de tiempo real de 0,052, sin enviar datos a la nube y con menos de 2 segundos para 10 minutos de audio.
- Subtitulado automatico de reuniones y videollamadas: la cobertura de 25 idiomas europeos y el bajo coste computacional permiten generar subtitulos en portatiles sin GPU dedicada.
- Asistentes de voz para atencion al cliente: el modelo puede transcribir consultas en el idioma del usuario y alimentar un pipeline posterior de NLU, con la ventaja de que la inferencia en dispositivo reduce latencia y cumple requisitos de privacidad (RGPD).
- Dictado por voz en herramientas de productividad: integracion en editores de texto o IDE mediante el build GGUF y el motor qvac-fabric-speech.cpp, con 534 MiB de memoria pico compatible con telefonos de gama media.
- Indexacion y busqueda de archivos de audio: transcripcion por lotes de grabaciones largas en servidores CPU, aprovechando el bajo coste por hora de audio frente a modelos de 0,6B o 1B parametros.
- Accesibilidad para personas con discapacidad auditiva: generacion de transcripciones en directo en dispositivos de bajo consumo, con soporte para multiples lenguas europeas en un unico modelo.
- Analisis de llamadas en centros de contacto multilingues: el enrutamiento por idioma CAFE permite procesar conversaciones en distintas lenguas sin desplegar un modelo separado por idioma.

## Benchmarks y rendimiento

Datos reportados por el autor (WER, menor es mejor):

| Suite | TranscribePsy-250M-EU | Whisper-small (242M) | omniASR-CTC-300M-v2 (326M) | OWSM v4 small (370M) |
|---|---|---|---|---|
| Open ASR Leaderboard | 8,02 | 12,34 | 15,31 | 9,72 |
| Multilingual LibriSpeech | 6,58 | 11,51 | 11,89 | 11,84 |
| Common Voice | 21,56 | 38,17 | 32,23 | 37,74 |

Comparativa con modelos de mayor tamano en Multilingual LibriSpeech: TranscribePsy-250M-EU obtiene 6,58 frente a 12,60 de Qwen3-ASR-0.6B (782M), 7,71 de omniASR-CTC-1B-v2 (976M), 7,76 de Whisper-Medium (764M) y 10,65 de OWSM-CTC-v4 (1,01B). En Common Voice solo lo supera omniASR-CTC-1B-v2 (20,07 frente a 21,56).

Rendimiento en dispositivo (build GGUF de la variante EU-sub, media de seis telefonos): factor de tiempo real de 0,052, 534 MiB de memoria pico a 10 segundos de audio y 252 ms de arranque en frio. La latencia es 2,6 veces menor que omniASR-CTC-300M-v2, 5,7 veces menor que Whisper-small y entre 7,5 y 15 veces menor que los tres modelos mayores. En iPhone 17 Pro Max con Core ML: 10 minutos de audio en 1,65 segundos, con menos de la mitad de espacio en disco y 1,7 veces menos memoria que otro modelo ASR Core ML.

## Requisitos de hardware

- VRAM estimada: el checkpoint PyTorch de 254M en fp16 ocupa aproximadamente 0,5 GB de pesos; en Q8_0 el build GGUF ronda los 250-300 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en fp16 (RTX 3060, RTX 4090, A100, H100). El modelo es lo suficientemente pequeno como para no requerir GPU de datacenter.
- Consumer GPU: si, cabe holgadamente en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- CPU movil: el build GGUF Q8_0 esta disenado para CPUs de telefono, con 534 MiB de memoria pico a 10 segundos de audio.
- Apple Neural Engine: build Core ML disponible para iPhone (probado en iPhone 17 Pro Max).
- Opciones de despliegue: NeMo (PyTorch), qvac-fabric-speech.cpp (GGUF), Core ML en Apple. No se mencionan vLLM, llama.cpp estandar, Ollama ni TGI, que no son aplicables a un modelo transducer ASR.
- Latencia y throughput: factor de tiempo real de 0,052 en movil (build GGUF); 10 minutos de audio en 1,65 segundos en iPhone 17 Pro Max (build Core ML).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | WER MLS | WER CV | Licencia | Formatos |
|---|---|---|---|---|---|---|
| TranscribePsy-250M-EU | 254M | 25 | 6,58 | 21,56 | Apache 2.0 | NeMo, GGUF, Core ML |
| Whisper-small | 242M | ~99 | 11,51 | 38,17 | MIT | PyTorch, GGUF, etc. |
| omniASR-CTC-300M-v2 | 326M | no disponible | 11,89 | 32,23 | no disponible | no disponible |
| OWSM v4 small | 370M | no disponible | 11,84 | 37,74 | no disponible | no disponible |
| Whisper-Medium | 764M | ~99 | 7,76 | no disponible | MIT | PyTorch, GGUF, etc. |
| omniASR-CTC-1B-v2 | 976M | no disponible | 7,71 | 20,07 | no disponible | no disponible |

TranscribePsy-250M-EU ofrece el mejor WER de su clase de tamano en las tres suites y compite con modelos de 0,7B a 1B parametros, con la ventaja adicional de builds optimizados para dispositivo y licencia Apache 2.0.

## Limitaciones y advertencias

- Cobertura limitada a 25 idiomas europeos; no soporta arabe, mandarin, hindi ni otras lenguas fuera de ese conjunto.
- Los benchmarks son reportados por el autor; no se han verificado de forma independiente en la informacion disponible.
- El WER en Common Voice (21,56) es notablemente superior al de Multilingual LibriSpeech (6,58), lo que sugiere degradacion en audio espontaneo, ruidoso o con acentos marcados.
- No se documentan sesgos especificos, pero como modelo entrenado sobre corpus de habla (probablemente Common Voice y MLS), puede heredar sesgos de representacion demografica de dichos datasets.
- Riesgo de alucinacion en segmentos de silencio o ruido, comun en modelos transducer; conviene aplicar deteccion de voz (VAD) en produccion.
- La model card no detalla la composicion exacta del dataset de entrenamiento ni el numero de horas, lo que dificulta evaluar la cobertura de acentos y dominios.
- El checkpoint principal es PyTorch/NeMo; los builds GGUF y Core ML publicados corresponden a la variante EU-sub (8 idiomas), mientras que los builds de 25 idiomas estan marcados como "coming soon".
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene revisar las condiciones del modelo base Parakeet-TDT-0.6B-v3 de Nvidia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qvac/TranscribePsy-250M-EU
- Variante EU-sub (8 idiomas): https://huggingface.co/qvac/TranscribePsy-250M-EU-sub
- Variante EU-sub GGUF: https://huggingface.co/qvac/TranscribePsy-250M-EU-sub-gguf
- Variante EU-sub Core ML: https://huggingface.co/qvac/TranscribePsy-250M-EU-sub-coreml
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Motor de inferencia qvac-fabric-speech.cpp: https://github.com/tetherto/qvac-fabric-speech.cpp
- Paper CAFE: https://arxiv.org/abs/2610.19134
- Paper adicional: https://arxiv.org/abs/2612.01891
- Open ASR Leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
- Catalogo QVAC: https://qvac.tether.io/products/models
