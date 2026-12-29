# Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1

## Resumen

kuih-tts-yeeling-cantonese-9mb-v0.1 es un modelo de síntesis de voz (text-to-speech) en cantonés desarrollado por Suarify, publicado en Hugging Face el 23 de diciembre de 2026. Se trata de una variante compacta de la familia Kuih TTS que sintetiza voz femenina exclusivamente en cantonés (código de idioma `yue`) a partir de caracteres hanzi, tanto en escritura tradicional como simplificada. El modelo se distribuye como un ONNX cuantizado en int8 de aproximadamente 9,27 MB, lo que lo hace apto para entornos con recursos muy limitados.

El problema que resuelve es la generación de voz en cantonés con un peso mínimo y sin dependencia de APIs externas: el frontend incluido convierte hanzi a jyutping usando herramientas de fonemas cantonés, tras la conversión de escritura con OpenCC (`s2hk`), y después a IPA dentro del vocabulario del modelo. Incorpora controles de tono y velocidad (`speed`, `pitch`, `range`), lo que permite ajustar prosodia sin reentrenar.

Es relevante ahora porque demuestra un flujo de destilación práctica (modelo maestro OmniVoice clonando voz sobre un corpus cantonés CC-BY-4.0, filtrado con SenseVoiceSmall) que produce un TTS de 9 MB con error de carácter mediano de 0,15 en 125 líneas de validación, un tamaño compatible con aplicaciones embebidas, móviles y pipelines de inferencia en CPU con `onnxruntime`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ONNX; el emisor lo describe como "text stage + sound stage" en el proceso de destilación) |
| Parámetros totales | No disponible (peso int8 ONNX de 9,27 MB; parámetros exactos no publicados) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int8 (ONNX) |
| Idiomas soportados | Cantonés (`yue`) únicamente; entrada en hanzi tradicional o simplificado |
| Licencia | CC-BY-4.0 en la model card (frontmatter `license: cc-by-4.0`); la sección de licencia del texto menciona Apache-2.0 para pesos y código salvo licencias upstream |
| Formato de pesos | ONNX (int8) |
| Frecuencia de salida | 24 kHz mono |
| Controles de inferencia | `input_ids` (int64), `speed` (float32), `pitch` (float32, semitonos), `range` (float32, 0,5 a 1,5) |
| Librería | onnxruntime |

## Arquitectura y entrenamiento

El modelo se construye siguiendo el procedimiento habitual del autor en Kaggle (cuenta `suarifymalaysia`): primero se usa un modelo maestro de voz (descrito en la model card como "the teacher model base", `k2-fsa/the teacher model`, idioma `yue`, identificado como OmniVoice en la sección de licencias) para clonar la voz de referencia de Yeeling sobre 2.000 líneas cotidianas en cantonés extraídas de `leeduckgo/cantonese-life-scenarios-corpus` (CC-BY-4.0). Posteriormente se valida el audio con SenseVoice (`iic/SenseVoiceSmall`, idioma `yue`), conservando 1.741 clips con error de carácter ≤ 0,35 (mediana 0,15).

El estudiante ajusta el "text stage" y el "sound stage" de Yeeling sobre esos clips: el sound stage se entrenó durante 60 minutos y su `held_spec_loss` bajó de 4,08 a 2,49. No se detalla tipo de capa, número de bloques ni datos sobre RLHF/DPO. La innovación técnica destacable es el frontend cantónés (`frontend/cantonese_layer.py`): hanzi → jyutping (vía ToJyutping y conversión `s2hk` de OpenCC) → IPA, con marcas de tono tras cada sílaba. Los tonos cantonés 1, 2 y 4 reutilizan las marcas del modelo de mandarín (formas de tono 55, 25, 21) y los tonos 3, 5 y 6 usan tres marcas nuevas (₃ ₅ ₆, ids 26-28 del vocabulario).

## Capacidades

- Síntesis de voz femenina en cantonés a partir de hanzi (tradicional o simplificado), con salida en 24 kHz mono.
- Controles explícitos de velocidad (`speed`), tono en semitonos (`pitch`) y rango de entonación (`range`).
- Conversión automática de texto a fonemas con marcas de tono cantonesas mediante el frontend incluido.
- Inferencia autocontenida con ONNX Runtime (peso int8 de 9,27 MB), apta para CPU sin GPU.
- No habla inglés, malayo, mandarín ni hokkien; solo cantonés.
- No se anuncian capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento; es exclusivamente TTS.
- El modelo aún no ha sido verificado por escucha por parte del autor ("Not yet ear-checked by the owner").

## Casos de uso

- Atención al cliente en cantonés: generar respuestas habladas en tiempo real desde sistemas backend; el modelo cabe en entornos de servidor modestos por su tamaño de 9 MB en int8 y permite ajustar `speed` para adaptarse al ritmo de locución.
- Apps móviles o embebidas bilingües: integrar el ONNX en aplicaciones Android/iOS o en Kioscos que muestren texto en hanzi y reproduzcan audio en cantonés, usando `onnxruntime` y `soundfile`.
- Asistentes de accesibilidad para personas con discapacidad visual: leer en voz alta noticias, mensajes o avisos escritos en hanzi cantonés en un dispositivo local, aprovechando la salida de 24 kHz mono y el peso reducido.
- Generación de locuciones para contenidos breves (vídeos, redes sociales, radio comunitaria): producir clips de voz femenina en cantonés a partir de guiones, controlando entonación con `pitch` y `range` para adecuar el estilo.
- Automatización de avisos y notificaciones de transporte o servicios públicos: sintetizar anuncios cortos ("落雨喇，記得帶遮呀！") a partir de texto guardado en base de datos, con control de velocidad para mensajes largos.
- Prototizado y evaluación de datasets de ASR/TTS en cantonés: generar datos de audio sintético de bajo coste para aumentar cobertura en dialectos o validar pipelines de ASR con SenseVoice, dado que el autor ya publica resultados por línea en `samples/bench_qc.json`.
- Sistemas de lectura de documentos: convertir documentos en hanzi cantonés a audio para lectura en movilidad, con la conversión automática hanzi → jyutping → IPA del frontend.

## Benchmarks y rendimiento

| Conjunto de evaluación | Métrica | Resultado |
|---|---|---|
| 125 líneas de cantonés fuera de entrenamiento | Mediana de error de carácter (SenseVoice, `yue`) | 0,15 |
| 125 líneas de cantonés fuera de entrenamiento | Líneas con error de carácter ≤ 0,35 | 106 / 125 |
| Líneas de 5 caracteres o menos (6 líneas) | Mediana de error de carácter | 0,38 |
| Referencia (clips del maestro) | Mediana de error de carácter | 0,15 |

Los resultados se han medido con transcripción de SenseVoiceSmall sobre salida normalizada a chino simplificado; parte del error corresponde a variantes de caracteres que el ASR escribe de forma distinta (por ejemplo, 返/翻, 嘅/噶) y no a errores de pronunciación. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K por tratarse de un modelo TTS.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un ONNX int8 de 9,27 MB en disco, la huella en memoria en inferencia es mínima y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican. El modelo está pensado para inferencia con `onnxruntime` en CPU, por lo que GPU no resulta imprescindible.
- Cabe en GPU de consumo: sí, con toda probabilidad, incluso en tarjetas de gama muy baja y en sistemas embebidos, aunque el fabricante no lo declara explícitamente.
- Opciones de despliegue: `onnxruntime` mediante `synth.py` incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS ONNX).
- Latencia y throughput: no disponibles. Los requisitos incluyen `onnxruntime`, `soundfile`, `numpy`, `conversion tools-python-reimplemented` y herramientas de fonemas cantonés para el frontend.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas / cobertura | Tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kuih-tts-yeeling-cantonese-9mb-v0.1 | TTS ONNX int8 | Solo cantonés (`yue`) | 9,27 MB | CC-BY-4.0 (frontmatter) / Apache-2.0 en texto | Hugging Face, público, sin token |
| Yeeling (rojak) | TTS de la misma familia | Cantonés mixto con inglés/malayo/mandarín | No disponible | No disponible | Mencionado en la model card del autor |
| Yeelian (hokkien) | TTS de la misma familia | Hokkien | No disponible | No disponible | Mencionado en la model card del autor |
| OmniVoice (`k2-fsa`) | Modelo maestro de voz | Cantonés (`yue`) como idioma soportado | No disponible | No disponible | Fuente del proceso de destilación |
| SenseVoiceSmall | ASR, usado como verificador | yue (entre otros) | No disponible | No disponible | `iic/SenseVoiceSmall` en Hugging Face |

Las alternativas externas a la familia Kuih no han sido documentadas en la información disponible; por tanto, la comparativa se limita a los modelos de la misma familia y a los componentes usados durante el entrenamiento. Los parámetros y rendimiento de Yeeling y Yeelian no están publicados en esta ficha.

## Limitaciones y advertencias

- El modelo solo habla cantonés: no sintetiza inglés, malayo, mandarín ni hokkien.
- La model card indica explícitamente que el audio no ha sido escuchado ni validado por el propietario ("Not yet ear-checked by the owner").
- El error mediano de 0,15 procede de la transcripción automática con SenseVoice; la evaluación perceptual y la naturalidad no están verificadas.
- En líneas de 5 caracteres o menos el error mediano sube a 0,38, lo que indica peor calidad en entradas muy cortas.
- El campo `license` del frontmatter indica CC-BY-4.0, pero la sección de licencia del texto declara Apache-2.0 para pesos y código con salvedades de licencias upstream (por ejemplo, CC BY-SA 4.0 de Wiktionary o fixtures de hokkien, CC BY 4.0 de fuentes cantonas). Conviene revisar `LICENSE` y `NOTICE` en el repositorio de GitHub antes de uso comercial.
- Sin garantía: el modelo se distribuye "AS IS" y el autor declina responsabilidad por su uso.
- El frontend depende de `conversion tools-python-reimplemented` (conversión `s2hk` de OpenCC) y `Cantonese phoneme tools`; versiones desactualizadas o mal instaladas pueden degradar la conversión hanzi → jyutping → IPA.
- Repositorio de 0,0 GB reportado por Hugging Face: el peso int8 es pequeño, pero conviene confirmar la integridad de los archivos antes de integrarlo en producción.
- No se ha publicado información sobre sesgos, seguridad de contenido ni sobre el origen de la voz clonada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1
- Repositorio de código y licencias: https://github.com/suarify/kuih-tts
- Corpus de entrenamiento (`leeduckgo/cantonese-life-scenarios-corpus`, CC-BY-4.0): https://huggingface.co/datasets/leeduckgo/cantonese-life-scenarios-corpus
- SenseVoiceSmall (verificador ASR): https://huggingface.co/iic/SenseVoiceSmall
- OmniVoice (`k2-fsa/OmniVoice`): https://huggingface.co/funasr/OmniVoice
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yeeling-cantonese-9mb-v0.1/resolve/main/samples/01_HK.wav (sustituir 01 por 02-10 para el resto de muestras)
