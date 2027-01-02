# randomblock1/ribbon-1-clean-gguf

## Resumen

Ribbon 1 Clean GGUF es una conversión a formato GGUF del modelo de reconocimiento automático del habla OpenWhispr/ribbon-1, llevada a cabo por el usuario randomblock1 para su uso con la librería transcribe.cpp. El modelo original ha sido desarrollado por OpenWhispr y está orientado a dictado por voz, habla técnica y "spoken code" (código dictado) en 25 idiomas europeos.

Se trata de un fine-tune de nvidia/parakeet-tdt-0.6b-v3, con un encoder FastConformer y un decodificador transductor TDT, que incorpora un vocabulario SentencePiece ampliado de 8.198 tokens. La variante Clean integra el adaptador "Clean Mode" de OpenWhispr en los pesos base, de modo que las transcripciones eliminan vacilaciones ("um", "uh") y numerosos falsos comienzos y palabras repetidas.

Con 627.059.852 parámetros, el modelo funciona de forma offline sobre audio WAV mono a 16 kHz y genera transcripciones con puntuación, capitalización y timestamps opcionales a nivel de token. No es un modelo de streaming ni traduce entre idiomas, pero sí detecta el idioma automáticamente. Su relevancia radica en ofrecer una alternativa local, multilingüe y de baja huella de memoria (desde 485 MB en Q4_K_M) para pipelines de ASR en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + transductor TDT (decoder) |
| Parametros totales | 627.059.852 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de atención local en clips de más de 20,5 s) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 25 idiomas europeos: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | AGPL-3.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de reconocimiento del habla basada en transductor: un encoder FastConformer procesa la señal de audio y un decodificador TDT (Token-and-Duration Transducer) genera la secuencia de tokens. Deriva de nvidia/parakeet-tdt-0.6b-v3, sobre el que OpenWhispr ha realizado un fine-tune con un vocabulario SentencePiece ampliado a 8.198 tokens, lo que permite cubrir los 25 idiomas europeos declarados.

La variante Clean se obtiene plegando el adaptador Clean Mode del modelo original en los pesos base mediante el script `fold-clean-mode.py` publicado en el repositorio. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. La decodificación es greedy TDT sin modelo de lenguaje externo, y el modelo no soporta streaming ni traducción.

## Capacidades

- Transcripción de voz offline en 25 idiomas europeos (búlgaro, croata, checo, danés, neerlandés, inglés, estonio, finés, francés, alemán, griego, húngaro, italiano, letón, lituano, maltés, polaco, portugués, rumano, ruso, eslovaco, esloveno, español, sueco y ucraniano).
- Detección automática de idioma (`lang_detect: true`).
- Generación de transcripciones con puntuación y capitalización (truecasing).
- Timestamps a nivel de token (`timestamps: token`).
- Modo Clean: eliminación de vacilaciones y falsos comienzos respecto a la variante verbatim del modelo original.
- Orientado a dictado, habla técnica y "spoken code" (código dictado).
- No soporta streaming (`streaming: false`) ni traducción (`translate: false`).

## Casos de uso

- Dictado por voz en aplicaciones de escritorio: transcripción local de notas de voz en 25 idiomas europeos con puntuación y capitalización automáticas, eliminando vacilaciones gracias al modo Clean.
- Documentación técnica hablada: transcripción de reuniones o grabaciones con terminología técnica y código dictado, donde el vocabulario de 8.198 tokens y el fine-tune para "spoken code" mejoran la fidelidad.
- Integración en pipelines de CI/CD de aplicaciones de audio: los archivos GGUF se pueden cargar con transcribe.cpp, con cuantizaciones desde 485 MB para entornos con recursos limitados.
- Asistentes de voz offline: despliegue en dispositivos sin conexión a internet usando transcripciones con timestamps de token para alinear la salida con la señal de audio.
- Post-procesado de audio combinado con LLM: la variante verbatim del modelo original está pensada para encadenarse a un editor de texto como OpenWhispr Text Edit; la variante Clean actúa como salida directa si el usuario prefiere transcripciones depuradas.
- Aplicaciones multilingües de transcripción de contenido: detección de idioma integrada que permite enrutar grabaciones en cualquiera de los 25 idiomas europeos sin especificar el idioma de entrada.
- Investigación en ASR: el repositorio documenta la reproducibilidad completa (script de plegado del adaptador, parche para transcribe.cpp y validación frente a la referencia NeMo), lo que lo hace útil para estudios comparativos.

## Benchmarks y rendimiento

Los datos disponibles corresponden al WER sobre LibriSpeech test-clean (2.620 utterances, batch size 8, sin timestamps, indicación de idioma `en`, decodificado en Vulkan, greedy TDT sin LM externo):

| Cuantizacion | Tamano | WER (LibriSpeech test-clean) |
|---|---:|---:|
| F32 | 2,51 GB | 1,77 % |
| F16 | 1,26 GB | 1,78 % |
| Q8_0 | 740 MB | 1,78 % |
| Q6_K | 610 MB | 1,79 % |
| Q5_K_M | 549 MB | 1,78 % |
| Q4_K_M | 485 MB | 1,85 % |

Además, sobre 12 clips de reunión AMI con disfluencias, el modelo verbatim escribió 11 "um"/"uh" mientras que las cuantizaciones Clean F32, Q8_0 y Q4_K_M no escribieron ninguno; algunas palabras repetidas todavía se cuelan, como ocurre en NeMo. Las transcripciones del archivo F32 coinciden con NeMo en 48 de 52 clips de prueba. No se han publicado otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en F32, 1,26 GB en F16, 740 MB en Q8_0 y unos 485 MB en Q4_K_M (tamaño del archivo de pesos).
- Cabe en GPUs de consumo: con Q4_K_M y Q8_0 es viable en cualquier GPU moderna con 4 GB o más; las cuantizaciones mayores requieren 4-8 GB.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; los benchmarks se midieron en Vulkan, lo que indica soporte de GPUs genéricas.
- Opciones de despliegue: transcribe.cpp (única librería soportada, según `library_name: transcribe.cpp`); no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ribbon-1-clean-gguf (este) | 627 M | no disponible | AGPL-3.0 | GGUF, transcribe.cpp |
| OpenWhispr/ribbon-1 | 0,63 B | no disponible | no disponible | Hugging Face (modelo base) |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B | no disponible | no disponible | Hugging Face (modelo origen) |

No se dispone de datos de rendimiento comparativos con otros modelos de ASR en la información proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0 heredada del modelo base: impone obligaciones de código abierto en caso de uso en red, lo que debe evaluarse antes de integrar en productos comerciales.
- Riesgo de alucinación en transcripciones: como todo modelo ASR, puede generar texto plausible pero incorrecto, especialmente con audio ruidoso o acentos no representados.
- No es un modelo de streaming: no es adecuado para aplicaciones de dictado en tiempo real estricto.
- No traduce: solo transcribe en el idioma detectado.
- En clips de más de 20,5 s, transcribe.cpp utiliza una ventana de atención local, lo que puede provocar diferencias menores frente a NeMo.
- Aunque el modo Clean elimina la mayoría de vacilaciones, algunas palabras repetidas todavía aparecen.
- Los benchmarks publicados se limitan a LibriSpeech test-clean en inglés; no hay datos de WER para los otros 24 idiomas.
- Los números autoinformados de OpenWhispr usan decodificación con 4 beams y no son directamente comparables con los resultados publicados aquí (greedy).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación de la comunidad muy limitada.
- La conversión a GGUF no está soportada oficialmente por transcribe.cpp: requiere aplicar un parche (`convert-ribbon-1-clean.patch`) sobre el commit `fcdf11c`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/randomblock1/ribbon-1-clean-gguf
- Modelo base: https://huggingface.co/OpenWhispr/ribbon-1
- Commit del modelo base: https://huggingface.co/OpenWhispr/ribbon-1/commit/54e728b
- Variante verbatim GGUF: https://huggingface.co/randomblock1/ribbon-1-gguf
- Librería transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación: https://github.com/handy-computer/transcribe.cpp/tree/fcdf11c
- Modelo origen (Parakeet): https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Sitio de OpenWhispr: https://openwhispr.com
- Script de plegado del adaptador: https://huggingface.co/randomblock1/ribbon-1-clean-gguf/blob/main/fold-clean-mode.py
- Parche de conversión: https://huggingface.co/randomblock1/ribbon-1-clean-gguf/blob/main/convert-ribbon-1-clean.patch
- Licencia: https://huggingface.co/randomblock1/ribbon-1-clean-gguf/blob/main/LICENSE
- NOTICE: https://huggingface.co/randomblock1/ribbon-1-clean-gguf/blob/main/NOTICE
