# vimora/voice-models

## Resumen

`vimora/voice-models` no es un modelo individual, sino un repositorio espejo (mirror) que agrupa los modelos de voz y de IA en dispositivo empleados por la aplicacion Vimora Voice. El repositorio recopila exportaciones en formato ONNX, con metadatos de sherpa-onnx anadidos, de reconocedores de voz (ASR) de distintos autores originales: NVIDIA Parakeet, Moonshine, Dolphin, Meta Omnilingual ASR, Whisper (usado como detector de idioma) y los IndicConformer de AI4Bharat para lenguas indias. Tambien incluye dos pequenos modelos de lenguaje Qwen2.5 (0.5B y 1.5B Instruct) en cuantizacion q8 para tareas de IA local.

El valor del repositorio reside en su funcion de empaquetado: reune en un unico lugar un conjunto heterogeneo de modelos ligeros optimizados para ejecucion offline en dispositivos, listos para integrarse con el runtime sherpa-onnx. No aporta entrenamiento ni pesos nuevos; cada carpeta es una copia sin modificar de la publicacion original y conserva su licencia propia, de modo que el usuario debe respetar los terminos de cada modelo por separado.

Por su naturaleza agregada, no existe una unica arquitectura, tamano o contexto: conviven modelos CTC y TDT (Parakeet), transformers encoder-decoder (Whisper, Moonshine) y LLMs tipo decoder-only (Qwen2.5). El repositorio ocupa 5,8 GB en total y esta pensado para despliegues de reconocimiento de voz y asistentes locales sin conexion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Repositorio agregado: ASR CTC/TDT (Parakeet), encoder-decoder (Whisper, Moonshine), CTC multilingual (Dolphin, Omnilingual ASR, IndicConformer) y LLM decoder-only (Qwen2.5) |
| Parametros totales | Variable por carpeta: 110M (Parakeet 110M), 0.6B (Parakeet v2/v3), 300M (Omnilingual ASR), 0.5B y 1.5B (Qwen2.5) |
| Parametros activos | No aplica (ninguno de los modelos incluidos es MoE) |
| Longitud de contexto | No disponible (modelos ASR; para Qwen2.5 depende del modelo original) |
| Tipos de cuantizacion | int8 (mayoria de modelos ASR), q8 (Qwen2.5), quantized (Moonshine) |
| Idiomas soportados | Ingles (Parakeet, Moonshine), 25 lenguas europeas (Parakeet v3), lenguas asiaticas (Dolphin), 1600 lenguas (Omnilingual ASR), hindi, kannada, telugu, tamil, marathi, bengali, malayalam, gujarati, punjabi y urdu (IndicConformer) |
| Licencia | other (agregada); cada modelo conserva su licencia: CC-BY-4.0, MIT, Apache-2.0 |
| Formato de pesos | ONNX con metadatos sherpa-onnx |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Cada carpeta corresponde a una exportacion ONNX de un modelo publicado por terceros, con metadatos de sherpa-onnx anadidos para permitir su carga directa en ese runtime. La diversidad arquitectonica es amplia: Parakeet emplea TDT (Token-and-Duration Transducer) y variantes CTC; Moonshine y Whisper son encoder-decoder; Dolphin, Omnilingual ASR e IndicConformer son CTC; y Qwen2.5 es un transformer decoder-only con instrucciones.

No se dispone de informacion sobre volumen de datos de entrenamiento, composicion de datasets ni procesos de alineacion (RLHF/DPO) en la model card proporcionada, ya que esta solo describe el empaquetado y remite a las fuentes originales. La innovacion practica del repositorio es la estandarizacion del formato y la inclusion de modelos multilingues y de lenguas indias en un mismo paquete compatible con inferencia offline.

## Capacidades

- Reconocimiento de voz (ASR) en ingles de alta eficiencia con Parakeet 110M y 0.6B.
- ASR multilingue europeo (25 lenguas) con Parakeet 0.6B v3.
- ASR en lenguas asiaticas con Dolphin small.
- ASR en 1600 lenguas con Meta Omnilingual ASR 300M.
- ASR en diez lenguas indias con las exportaciones de AI4Bharat IndicConformer.
- Deteccion de idioma mediante Whisper tiny.
- Generacion de texto e instrucciones en dispositivo con Qwen2.5 0.5B y 1.5B Instruct.
- Ejecucion completamente offline y en dispositivo (on-device), sin dependencia de servicios en la nube.
- Integracion con el runtime sherpa-onnx.

## Casos de uso

- Transcripcion offline en aplicaciones moviles: Parakeet 110M int8 permite dictado en ingles con baja huella de memoria y sin conexion.
- Asistentes de voz locales: la combinacion de Whisper tiny (deteccion de idioma) y un modelo ASR del repositorio permite enrutar el audio al reconocedor adecuado.
- Subtitulado en tiempo real en lenguas europeas: Parakeet v3 cubre 25 lenguas y es adecuado para transcripcion en vivo en dispositivos.
- Accesibilidad para lenguas indias: los IndicConformer permiten dictado y transcripcion en hindi, tamil, telugu y otras lenguas indias en entornos sin red.
- Procesamiento de audio en archivos y pipelines por lotes: el formato ONNX con sherpa-onnx facilita la integracion en scripts de transcripcion masiva.
- Asistente conversacional embebido: Qwen2.5 0.5B/1.5B q8 permite generar respuestas o resumenes localmente tras la transcripcion, sin enviar datos a la nube.
- Investigacion en ASR multilingue: Omnilingual ASR 300M sirve para experimentar con cobertura de 1600 lenguas en un unico modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los modelos ASR int8 de 110M a 300M caben en pocos cientos de MB; Parakeet 0.6B int8 requiere aproximadamente 0.6-1 GB; Qwen2.5 0.5B q8 en torno a 0.5-1 GB y Qwen2.5 1.5B q8 en torno a 1.5-2 GB (estimaciones orientativas, no confirmadas en la model card).
- GPU recomendadas: no disponible; el diseno on-device sugiere ejecucion en CPU y aceleradores moviles.
- Cabe en GPU de consumo: si, los modelos ASR y Qwen2.5 0.5B/1.5B son aptos para GPUs de consumo e incluso CPU.
- Opciones de despliegue: sherpa-onnx (runtime objetivo), ONNX Runtime; no se indica soporte explicito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Formato |
|---|---|---|---|---|
| Parakeet 0.6B v3 (incluido) | 0.6B | 25 europeas | CC-BY-4.0 | ONNX int8 |
| Whisper (referencia) | 39M-1.5B | ~99 | MIT | Multiples |
| Omnilingual ASR 300M (incluido) | 300M | 1600 | Apache-2.0 | ONNX int8 |
| IndicConformer (incluido) | No disponible | 10 indias | MIT | ONNX int8 |

La comparativa directa entre carpetas no es homogenea porque cubren tareas e idiomas distintos; se recomienda evaluar cada modelo segun el idioma y el caso de uso objetivo.

## Limitaciones y advertencias

- El repositorio es un espejo: no hay garantia de mantenimiento ni de actualizacion respecto a las fuentes originales.
- La licencia global es "other"; el uso comercial depende de la licencia de cada modelo (CC-BY-4.0, MIT, Apache-2.0) y debe verificarse por separado.
- Cobertura de idiomas fragmentada: no hay un unico modelo que cubra todas las lenguas incluidas.
- Los modelos ASR pueden presentar errores en audio con ruido, acentos marcados o vocabulario especializado.
- Qwen2.5 0.5B/1.5B son modelos pequenos con riesgo de alucinacion en tareas complejas.
- No se documentan sesgos especificos en la informacion disponible.
- No se proporcionan datos de rendimiento ni de latencia para validar en produccion.

## Enlaces

- Repositorio: https://huggingface.co/vimora/voice-models
- Parakeet 110M: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet_tdt_ctc_110m-en-36000-int8
- Moonshine base: https://huggingface.co/csukuangfj2/sherpa-onnx-moonshine-base-en-quantized-2026-02-27
- Parakeet 0.6B v2: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8
- Parakeet 0.6B v3: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8
- Dolphin small: https://huggingface.co/csukuangfj/sherpa-onnx-dolphin-small-ctc-multi-lang-int8-2025-04-02
- Omnilingual ASR 300M: https://huggingface.co/csukuangfj/sherpa-onnx-omnilingual-asr-1600-languages-300M-ctc-v2-int8-2026-02-05
- Whisper tiny: https://huggingface.co/csukuangfj/sherpa-onnx-whisper-tiny
- IndicConformer Hindi: https://huggingface.co/daxpatel235/sherpa-onnx-indicconformer-hi-ctc-int8
- IndicConformer (otras lenguas): https://huggingface.co/OpenVoiceOS
- Qwen2.5 0.5B Instruct: https://huggingface.co/litert-community/Qwen2.5-0.5B-Instruct
- Qwen2.5 1.5B Instruct: https://huggingface.co/litert-community/Qwen2.5-1.5B-Instruct
