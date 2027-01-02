# randomblock1/ribbon-1-gguf

## Resumen

Ribbon 1 GGUF es la conversion a formato GGUF del modelo de reconocimiento automatico del habla (ASR) Ribbon 1, desarrollado por OpenWhispr y cuantizado por el usuario de Hugging Face randomblock1 para su uso con transcribe.cpp. El modelo original es un fine-tune de nvidia/parakeet-tdt-0.6b-v3 (0,63 mil millones de parametros) con vocabulario SentencePiece ampliado a 8.198 tokens, disenado para dictado en tiempo real, habla tecnica y codigo hablado en 25 idiomas europeos.

La relevancia de esta conversion radica en que permite ejecutar un modelo ASR multilingue de calidad competitiva en hardware modesto: la cuantizacion Q4_K_M ocupa solo 485 MB y alcanza un WER del 1,82 % en LibriSpeech test-clean, frente al 1,77 % de la version F32. La arquitectura es un codificador FastConformer con decodificador TDT (transducer), con marcas de tiempo a nivel de token y deteccion automatica de idioma. No soporta streaming ni traduccion.

Esta publicacion es una conversion no oficial de la comunidad, no afiliada ni a OpenWhispr ni a los mantenedores de transcribe.cpp, y hereda la licencia AGPL 3.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer encoder + TDT transducer decoder |
| Parametros totales | 627.059.852 (0,63 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo offline de audio; ventana de atencion local [256, 256] mas alla de 20,5 s) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | AGPL 3.0 |
| Formato de pesos | GGUF |
| Tamano del repo | 6,1 GB |
| Libreria | transcribe.cpp |
| Pipeline | automatic-speech-recognition |
| Entrada | WAV mono a 16 kHz |
| Streaming | no |
| Traduccion | no |
| Deteccion de idioma | si |
| Marcas de tiempo | a nivel de token |
| Modelo base | OpenWhispr/ribbon-1 (commit 54e728b, fijado el 2027-01-01) |

## Arquitectura y entrenamiento

Ribbon 1 parte de nvidia/parakeet-tdt-0.6b-v3 y conserva su arquitectura de transcripcion end-to-end: un codificador FastConformer que procesa las caracteristicas acusticas y un decodificador TDT (Token-and-Duration Transducer) que emite tokens junto con su duracion. El ajuste fino sustituye el vocabulario original por uno SentencePiece de 8.198 tokens adaptado a los 25 idiomas europeos objetivo y a terminologia tecnica y codigo hablado.

La conversion GGUF se realizo aplicando `convert-ribbon-1.patch` sobre transcribe.cpp en el commit fcdf11c, ejecutando `scripts/convert-parakeet.py` y posteriormente `transcribe-quantize`. Los pesos incluidos corresponden al modelo verbatim (`ribbon-1.nemo`); el adaptador Clean Mode de OpenWhispr no se aplica. La validacion contra NeMo con el fichero F32 comprobo que los 18 tensores comparados quedaban dentro de las tolerancias de Parakeet en `jfk.wav` y que las transcripciones eran identicas en 39 de 40 clips (20 clips griegos de FLEURS y muestras en ingles, aleman, espanol, frances, ruso, ucraniano y dictado sintetico). La unica discrepancia se dio en un clip de 56 s, donde transcribe.cpp usa una ventana de atencion local [256, 256] a partir de 20,5 s en lugar de atencion completa.

## Capacidades

- Transcripcion automatica offline de voz a texto en 25 idiomas europeos.
- Salida con puntuacion y mayusculas/minusculas reales (truecasing).
- Deteccion automatica del idioma; tambien acepta una pista de idioma explicita (por ejemplo, `en`).
- Marcas de tiempo a nivel de token, opcionales.
- Optimizado para dictado, habla tecnica y codigo hablado.
- Decodificacion TDT voraz sin modelo de lenguaje externo en transcribe.cpp.
- No soporta streaming: procesa el audio completo una vez disponible.
- No traduce entre idiomas.
- No incluye el adaptador Clean Mode del modelo base.

## Casos de uso

- Dictado de notas en escritorio: el usuario habla y el modelo genera un transcript puntuado y con mayusculas que se envia a un LLM editor (como OpenWhispr Text Edit) para limpieza posterior. La cuantizacion Q5_K_M (549 MB, WER 1,77 %) permite ejecutarlo en portatiles sin GPU dedicada.
- Transcripcion de reuniones en varios idiomas europeos: la deteccion automatica de idioma y las marcas de tiempo por token facilitan segmentar y alinear una grabacion monolingue o con cambios de idioma entre participantes.
- Documentacion de codigo por voz: el ajuste fino sobre spoken code y el vocabulario de 8.198 tokens reducen errores en identificadores, nombres de funciones y terminos tecnicos dictados.
- Subtitulado offline de contenido audiovisual: se convierte el audio a WAV mono de 16 kHz con ffmpeg y se obtienen marcas de tiempo a nivel de token para generar subtitulos en cualquiera de los 25 idiomas soportados.
- Integracion en pipelines de accesibilidad: aplicaciones que convierten voz en texto dentro de herramientas de accesibilidad pueden usar Q4_K_M (485 MB, WER 1,82 %) en entornos con memoria limitada.
- Procesamiento por lotes en servidores sin GPU: la version Q8_0 (740 MB) mantiene un WER de 1,75 %, igual o mejor que F32, lo que permite transcripcion masiva en CPU con huella de memoria inferior a 1 GB.
- Investigacion en ASR multilingue: al ser una conversion reproducible con parche y script documentados, sirve como referencia para comparar cuantizaciones y validar implementaciones contra NeMo.

## Benchmarks y rendimiento

WER medido en el split completo LibriSpeech test-clean (2.620 enunciados), batch size 8, sin marcas de tiempo, pista de idioma `en`, decodificacion voraz TDT, en transcribe.cpp commit fcdf11c el 2027-01-01:

| Cuantizacion | Tamano | WER (LibriSpeech test-clean) |
|---|---:|---:|
| F32 | 2,51 GB | 1,77 % |
| F16 | 1,26 GB | 1,76 % |
| Q8_0 | 740 MB | 1,75 % |
| Q6_K | 610 MB | 1,79 % |
| Q5_K_M | 549 MB | 1,77 % |
| Q4_K_M | 485 MB | 1,82 % |
| Base parakeet-tdt-0.6b-v3 (referencia transcribe.cpp, F32) | no disponible | 1,95 % |

Los benchmarks propios de OpenWhispr usan decodificacion con haz de 4, que transcribe.cpp no implementa para este modelo, por lo que no son comparables directamente.

## Requisitos de hardware

- Memoria para inferencia segun cuantizacion: aproximadamente 0,5 GB con Q4_K_M (485 MB de pesos), 0,6 GB con Q5_K_M, 0,75 GB con Q8_0, 1,3 GB con F16 y 2,6 GB con F32, mas el margen del runtime.
- Cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs de gama de entrada; tambien funciona en CPU.
- Los benchmarks indicados se decodificaron en Vulkan, por lo que se recomienda backend Vulkan o CUDA para acelerar la inferencia.
- Despliegue con transcribe.cpp (compilacion con cmake; el binario `transcribe-cli` carga los GGUF sin cambios especiales). Otras opciones como vLLM, llama.cpp u Ollama no estan indicadas en la informacion disponible para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| ribbon-1-gguf (Q8_0) | 0,63 B | no disponible | 1,75 % | AGPL 3.0 | GGUF en Hugging Face |
| ribbon-1-gguf (Q4_K_M) | 0,63 B | no disponible | 1,82 % | AGPL 3.0 | GGUF en Hugging Face |
| parakeet-tdt-0.6b-v3 (F32, transcribe.cpp) | 0,6 B | no disponible | 1,95 % | no disponible en la informacion | modelo base en Hugging Face |
| OpenWhispr/ribbon-1 (original) | 0,63 B | no disponible | no disponible (benchmarks con haz de 4 no comparables) | AGPL 3.0 | pesos NeMo en Hugging Face |

## Limitaciones y advertencias

- Licencia AGPL 3.0: el uso comercial en productos o servicios en red puede obligar a liberar el codigo bajo la misma licencia; OpenWhispr ofrece licencias comerciales separadas segun la model card original.
- Es una conversion no oficial de la comunidad, sin afiliacion con OpenWhispr ni con los mantenedores de transcribe.cpp; no hay garantia de soporte.
- No soporta streaming, por lo que no es adecuada para dictado en tiempo real con retroalimentacion inmediata token a token.
- No traduce: solo transcribe en el idioma detectado o indicado.
- La ventana de atencion local [256, 256] a partir de 20,5 s en transcribe.cpp puede alterar alguna palabra en clips largos respecto a NeMo con atencion completa.
- No se aplica el adaptador Clean Mode; los transcripts son verbatim y pueden incluir muletillas o ruido de habla.
- El WER solo esta documentado de forma agregada para ingles (LibriSpeech test-clean); no hay cifras publicadas por idioma en la informacion disponible.
- La conversion fija el modelo base al commit 54e728b; actualizaciones posteriores del original no estan reflejadas.
- Como en cualquier modelo ASR, existe riesgo de errores de transcripcion en audio ruidoso, acentos no representados o terminologia muy fuera del dominio de entrenamiento.

## Enlaces

- Repositorio Hugging Face (conversion GGUF): https://huggingface.co/randomblock1/ribbon-1-gguf
- Modelo base OpenWhispr/ribbon-1: https://huggingface.co/OpenWhispr/ribbon-1
- Commit del modelo base: https://huggingface.co/OpenWhispr/ribbon-1/commit/54e728b
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validacion de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/fcdf11c
- Parche de conversion: https://huggingface.co/randomblock1/ribbon-1-gguf/blob/main/convert-ribbon-1.patch
- Licencia: https://huggingface.co/randomblock1/ribbon-1-gguf/blob/main/LICENSE
- NOTICE de derivacion: https://huggingface.co/randomblock1/ribbon-1-gguf/blob/main/NOTICE
- OpenWhispr Text Edit (modelo complementario): https://huggingface.co/OpenWhispr/openwhispr-text-edit-2b-GGUF
- Sitio de OpenWhispr: https://openwhispr.com
