# Xylolabs/parakeet-tdt-0.6b-v3-Tenstorrent-Tensix

## Resumen

Xylolabs/parakeet-tdt-0.6b-v3-Tenstorrent-Tensix es una version adaptada del modelo de reconocimiento automatico del habla (ASR) nvidia/parakeet-tdt-0.6b-v3, preparada por Xylolabs para su ejecucion sobre aceleradores NPU de Tenstorrent (arquitectura Tensix). El modelo base, desarrollado por NVIDIA, emplea una arquitectura TDT (Token-and-Duration Transducer) con aproximadamente 600 millones de parametros y soporta 25 idiomas europeos. Esta variante no introduce cambios en la arquitectura ni en el entrenamiento: se limita a redondear los pesos de las multiplicaciones matriciales a nueve bits de mantisa (formato que el autor denomina RNE9) y almacenarlos como float32, de modo que el modelo pueda cargarse en el runtime tensix-runner para hardware Tenstorrent.

La relevancia de esta publicacion es practica: demuestra que la precision del modelo base se preserva casi intacta tras la cuantizacion orientada a Tensix. Segun la model card, la tasa de error de palabras (WER) sobre LibriSpeech test-clean es del 2,03 % frente al 2,05 % del modelo original en float32, y sobre 13 clips de dev-clean los resultados son identicos palabra por palabra. El repositorio ocupa 2,5 GB y requiere unos 2,7 GB de memoria para procesar una locucion de 30 segundos en batch 1.

El modelo se distribuye bajo licencia CC BY 4.0, la misma que el modelo base de NVIDIA, e incluye los pesos en safetensors con nombres y formas de tensor compatibles con la clase `ParakeetForTDT` de Transformers, lo que permite cargarlo directamente sin conversiones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer); encoder con atencion y feed-forward, convoluciones pointwise y depthwise, predictor LSTM de dos capas y joint head |
| Parametros totales | aproximadamente 0,6 mil millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (evaluado con locuciones de 30 segundos) |
| Tipos de cuantizacion | float32 con redondeo RNE9 (9 bits de mantisa, 14 bits bajos a cero) en 271 pesos de multiplicacion matricial; resto de tensores en float32 sin cambios |
| Idiomas soportados | 25: en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (carpeta `fp32-rne9/`, 2,508 GB de payload) |

## Arquitectura y entrenamiento

El modelo base es un transducer TDT de NVIDIA. La arquitectura combina un encoder (con atencion, capas feed-forward y convoluciones pointwise y depthwise), un predictor basado en LSTM de dos capas y una cabeza conjunta (joint head) que emite tokens y predicciones de duracion. Esta variante de Xylolabs no reentrena ni modifica la topologia: conserva los nombres y formas de tensor del modelo original para que `ParakeetForTDT` de Transformers lo cargue directamente.

La unica transformacion aplicada es el redondeo RNE9 (round-to-nearest-even a nueve bits de mantisa fraccionaria) sobre 271 tensores de multiplicacion matricial, dejando los 14 bits bajos de cada float32 a cero. Los 452 tensores restantes (subsampling, taps depthwise, normalizaciones, sesgos y embedding del predictor) permanecen identicos bit a bit al modelo base. La validacion confirma que cada tensor `fp32rne9` equivale al del modelo original redondeado a nueve bits. No se documentan datos de entrenamiento, numero de tokens ni procesos de RLHF o DPO en la informacion disponible, ya que corresponden al modelo base de NVIDIA y no se detallan aqui.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en 25 idiomas europeos.
- Decodificacion greedy TDT con prediccion conjunta de tokens y duraciones.
- Compatibilidad directa con Transformers mediante `ParakeetForTDT`.
- Ejecucion sobre NPU Tenstorrent (Blackhole y Wormhole) a traves de tensix-runner.
- Procesamiento de locuciones de al menos 30 segundos con un pico de memoria de aproximadamente 2,7 GB en batch 1.
- El runner rechaza explicitamente el parametro `--language` para este modelo, por lo que la seleccion de idioma no se controla por argumento en la herramienta de referencia.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo procesa locuciones de 30 segundos en batch 1 con 2,7 GB de memoria, adecuado para pipelines de resumen automatico en servidores con NPU Tenstorrent.
- Subtitulado multilingue: al cubrir 25 idiomas europeos, permite generar subtitulos en una sola pasada para contenido audiovisual con mezcla de lenguas (por ejemplo, espanol, frances y aleman).
- Atencion al cliente basada en voz: integrado en un sistema de telefonia, transcribe llamadas en tiempo casi real sobre hardware Tensix de bajo consumo.
- Investigacion en ASR sobre hardware alternativo: sirve como referencia para estudiar el impacto del redondeo RNE9 en la precision, dado que se documentan comparaciones directas de WER frente al modelo float32.
- Despliegue en el borde (edge): el tamano de 2,5 GB y su precision casi intacta lo hacen viable en dispositivos con NPU Tenstorrent y memoria limitada.
- Generacion de transcripciones para corpus academicos: la licencia CC BY 4.0 permite su uso en investigacion y en productos comerciales con atribucion.
- Verificacion de portabilidad de modelos ASR: util para equipos que evaluan migrar inferencia de GPU a NPU sin perder calidad, gracias a las pruebas token a token reportadas.

## Benchmarks y rendimiento

| Pesos | 13 clips LibriSpeech dev-clean (WER) | LibriSpeech test-clean, primeras 200 locuciones por ID (WER) |
|---|---:|---:|
| Xylolabs `fp32-rne9/` | 2,27 % (4/176) | 2,03 % (94/4.634) |
| Modelo base, float32 | 2,27 % (4/176) | 2,05 % (95/4.634) |

En los 13 clips de dev-clean las transcripciones coinciden palabra por palabra con el modelo base (CER de 10/815 en ambos). En las 200 locuciones de test-clean difiere una sola transcripcion. La validacion de tensix-runner reporta PCC por capa en Blackhole y Wormhole simulados con ttsim, y transcripcion completa de dos clips en Blackhole ttsim con igualdad token a token frente a Transformers (38 de 38 y 24 de 24 ids).

## Requisitos de hardware

- Memoria para inferencia: aproximadamente 2,705 GB para una locucion de 30 segundos en batch 1 (2,508 GB de pesos, 10 KB de estado del predictor y 197 MB de memoria de trabajo pico).
- Hardware objetivo: NPU Tenstorrent Blackhole y Wormhole; las pruebas de precision se realizaron en GPU NVIDIA y las de capa/transcripcion en simulador ttsim.
- CPU: se uso x86_64 para la exportacion y verificacion de tensores.
- Cabe en GPU de consumo: si, dado el tamano de 2,5 GB en float32; no se especifican modelos concretos de GPU en la informacion disponible.
- Despliegue: tensix-runner (commit `eee02df` o posterior) con el comando `tensix-runner transcribe`; tambien cargable en Transformers 5.27.0 mediante `ParakeetForTDT`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (LibriSpeech test-clean) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs parakeet-tdt-0.6b-v3-Tenstorrent-Tensix | ~0,6 B | no disponible | 2,03 % (200 locuciones) | CC BY 4.0 | Hugging Face, requiere tensix-runner |
| nvidia/parakeet-tdt-0.6b-v3 (base) | ~0,6 B | no disponible | 2,05 % (200 locuciones) | CC BY 4.0 | Hugging Face |
| Otras variantes ASR de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta optimizado para hardware Tenstorrent; fuera de tensix-runner o de Transformers su uso requiere adaptaciones.
- El runner de referencia rechaza el parametro `--language`, por lo que no se puede forzar el idioma de salida en esa herramienta.
- El redondeo RNE9 introduce una diferencia minima pero real: una de 200 transcripciones difiere del modelo base.
- No se documentan sesgos especificos ni tasas de alucinacion; al ser un modelo ASR, los errores se manifiestan como sustituciones u omisiones de palabras, no como texto inventado.
- La evaluacion se limita a LibriSpeech en ingles; no hay datos de WER para los otros 24 idiomas en la informacion disponible.
- La licencia CC BY 4.0 exige atribucion tanto a Xylolabs como a NVIDIA (el archivo NOTICE detalla los cambios); es compatible con uso comercial con esa condicion.
- El modelo base es de NVIDIA y esta fechado en 2026; conviene verificar actualizaciones del repositorio original.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/parakeet-tdt-0.6b-v3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Codigo tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/eee02dfdc0c514e988d1b4b018558050308c382b
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/parakeet-tdt-0.6b-v3-Tenstorrent-Tensix/blob/main/LICENSE
