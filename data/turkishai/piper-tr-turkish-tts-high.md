# turkishai/piper-tr-turkish-tts-high

## Resumen

Piper TTS - Turkish (tr_TR, Cem) es un modelo de texto a voz (TTS) en turco para el motor Piper, desarrollado originalmente por dcx514ai y espejado en este repositorio por turkishai (Turkish AI). Sintetiza voz para un único locutor, Cem, a partir de texto turco, empleando la arquitectura Piper VITS con cuantización INT8 para ejecución local en CPU y Raspberry Pi. Sus pesos no han sido modificados respecto al repositorio original; solo se han añadido la atribución y la documentación de licencia.

El modelo deriva de aproximadamente 4.490 grabaciones de voz (utterances) y está entrenado durante 437 épocas, unas 1,77 millones de pasos. El checkpoint actual proporciona 21,0 millones de parámetros de inferencia, con salida a 24 kHz y un conjunto de 256 fonemas generado mediante espeak-ng en dialecto turco (tr_TR). Su relevancia radica en que es un TTS offline, de licencia MIT y muy ligero (30,8 MB en INT8), lo que permite generar voz turca en hardware de bajo consumo sin depender de la nube.

La familia incluye dos variantes de pesos: `last.onnx` (FP32, 84,9 MB) y `last.q8.onnx` (INT8 dinámico, 30,8 MB, recomendada para CPU y Raspberry Pi). El repositorio pesa 0,1 GB en total y la tarjeta de modelo también apunta a un modelo hermano más pequeño, `piper-tr-turkish-tts-xlow`, con 1,7 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper VITS (hibrida propia, resblock=1, upsample_initial_channel=512) |
| Parametros totales | 21,0 M (parametros de inferencia) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (`last.onnx`) e INT8 dinamica (`last.q8.onnx`) |
| Idiomas soportados | Turco (tr, tr_TR) |
| Licencia | MIT |
| Formato de pesos | ONNX (`last.onnx`, `last.q8.onnx`) + configuracion JSON (`last.onnx.json`) |
| Frecuencia de muestreo | 24000 Hz |
| Fonemas | 256 (espeak-ng/tr) |
| Locutores | 1 (Cem) |
| Entrenamiento | 437 epochs, ~1,77 M pasos |
| Tamano de los pesos | 84,9 MB (FP32) / 30,8 MB (INT8) |
| RTF medido | 0,4 de media en CPU Intel 14600K |

## Arquitectura y entrenamiento

Se trata de un modelo VITS (Variational Inference with adversarial learning for Text-to-Speech) adaptado a Piper, con una configuración híbrida (resblock=1, upsample_initial_channel=512). El pipeline de texto a voz utiliza la conversión a fonemas a través de espeak-ng en modo tr_TR, con un vocabulario de 256 fonemas. Al ser un modelo de un solo locutor, no incluye un codificador de embeddings de locutor ni capacidades de clonación.

El entrenamiento se llevó a cabo sobre un corpus de aproximadamente 4.490 utterances de la voz Cem en turco, durante 437 épocas y unos 1,77 millones de pasos. La tarjeta no documenta de forma explícita el proceso de alineamiento, la pérdida, el uso de RLHF o DPO, ni la composición detallada del dataset, fuera del número de utterances. La cuantización INT8 aplicada al modelo `q8` es dinámica y proporciona una reducción de tamaño de alrededor del 64 % con una pérdida de calidad mínima. No se menciona el uso de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Texto a voz en turco (tr_TR) para un único locutor, Cem.
- Generación de audio a 24 kHz a partir de texto con fonemas generados por espeak-ng/tr.
- Soporte de ejecución offline (sin conexión), orientado a entornos locales y hardware embebido.
- Cuantización INT8 disponible para inferencia en CPU y Raspberry Pi.
- No soporta clonación de voz ni selección de locuttor (modelo de un único speaker).
- No dispone de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada ni modo de pensamiento (no es un LLM).
- Capacidad multilingüe: solo turco; no se documentan otros idiomas.

## Casos de uso

- Narración offline en aplicaciones embebidas: el modelo puede generar voz turca en Raspberry Pi o dispositivos sin conexión con el archivo `last.q8.onnx` de 30,8 MB y un RTF de 0,4 en CPU, adecuado para locuciones de interfaz de usuario.
- Sistemas de accesibilidad: lectura en voz alta de textos turcos (avisos, noticias, documentación) en aplicaciones locales, usando la API de línea de comandos de Piper (`echo "..." | piper --model last.q8.onnx --output_file output.wav`).
- Asistentes de voz domésticos o de punto de venta: integración de un sintetizador ligero para respuestas habladas en tiendas, cajeros o kioscos que operan sin conexión.
- Generación de audiolibros o podcasts de bajo coste: síntesis por lotes de capítulos en turco con la variante FP32 (`last.onnx`) cuando se busca mayor calidad y hay CPU disponible.
- Prototipado de pipelines de TTS en investigación: modelo base de 21 M de parámetros con licencia MIT para experimentos de síntesis en turco, comparaciones con otros sistemas o entrenamiento de variantes con más locutores.
- Telefonía o IVR en turco sin conexión: respuestas automáticas en centralitas y sistemas telefónicos locales, donde las variantes INT8 reducen el consumo de recursos.
- Automatización de locuciones de vídeo o tutoriales: generación rápida de pistas de narración en turco con el RTF inferior a 1 que permite síntesis más rápida que tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica de rendimiento documentada es el RTF medio de 0,4 en un procesador Intel 14600K con la variante cuantizada (RTF inferior a 1 significa más rápido que tiempo real). No hay datos de MOS, WER de fonemas u otras métricas de calidad objetivas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no se documenta; el modelo corre en CPU con ONNX Runtime y no requiere GPU.
- GPU recomendadas: no disponibles ni necesarias. Opcionalmente puede ejecutarse en GPU si el runtime ONNX lo soporta, pero la tarjeta está orientada a CPU.
- Cabida en GPU de consumo: no aplica como requisito; con 21 M de parámetros y 30,8 MB en INT8 cabe en cualquier dispositivo, incluidas Raspberry Pi.
- Opciones de despliegue: CLI de Piper (`pip install piper-tts`), con `echo "texto" | piper --model last.q8.onnx --output_file output.wav`, colocando `last.onnx.json` junto a `last.q8.onnx`. Se puede integrar mediante el repositorio rhasspy/piper.
- Latencia y throughput: RTF medio de 0,4 en CPU Intel 14600K; no se documentan otros datos de latencia, memoria o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| piper-tr-turkish-tts-high (este modelo) | 21,0 M | no disponible | tr | MIT | ONNX (FP32/INT8) | Hugging Face |
| piper-tr-turkish-tts-xlow (dcx514ai) | 1,7 M | no disponible | tr | no disponible | ONNX | Hugging Face |
| DosPuntoCinco / otros Piper de turco | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables de referencia en la información proporcionada, más allá del modelo hermano `piper-tr-turkish-tts-xlow` (1,7 M de parámetros), pensado para uso en recursos ultra-bajos.

## Limitaciones y advertencias

- Modelo de un solo locutor (Cem): no admite otras voces ni clonación.
- Solo soporta turco (tr_TR); no hay multilingüismo.
- No hay información sobre sesgos del hablante ni sobre el origen del corpus (solo se indica 4.490 utterances).
- Calidad y naturalidad dependen de la conversión a fonemas de espeak-ng/tr; errores de fonemización pueden afectar a la pronunciación.
- La cuantización INT8 introduce una pérdida de calidad mínima, no cuantificada oficialmente.
- El repositorio es un espejo comunitario de `dcx514ai/piper-tr-turkish-tts-high`; no se modificaron los pesos. En producción conviene atribuir al autor original.
- La licencia MIT permite uso comercial con atribución; sin embargo, no se documentan las condiciones del corpus de entrenamiento.
- No se han publicado benchmarks objetivos, por lo que no es posible comparar su calidad frente a otros TTS turcos con datos rigurosos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente (creada y actualizada el 2026-12-24).
- `last.onnx.json` debe colocarse junto al archivo `.onnx` para que Piper pueda cargar la configuración.

## Enlaces

- Hugging Face: https://huggingface.co/turkishai/piper-tr-turkish-tts-high
- Modelo original: https://huggingface.co/dcx514ai/piper-tr-turkish-tts-high
- Revision original: https://huggingface.co/dcx514ai/piper-tr-turkish-tts-high/tree/3e5aedb158846c9fd8f1f0f11d160b800e90328f
- Movelo hermano xlow: https://huggingface.co/dcx514ai/piper-tr-turkish-tts-xlow
- Piper (repositorio): https://github.com/rhasspy/piper
- Peso FP32: https://huggingface.co/dcx514ai/piper-tr-turkish-tts-high/resolve/main/last.onnx
- Peso INT8: https://huggingface.co/dcx514ai/piper-tr-turkish-tts-high/resolve/main/last.q8.onnx
- Muestra de audio: https://huggingface.co/dcx514ai/piper-tr-turkish-tts-high/resolve/main/sample_tr.wav
- Licencia MIT: https://opensource.org/license/mit
