# Suarify/kuih-tts-yogeshan-rojak-tamil-9mb-v0.1

## Resumen

Kuih TTS yogeshan v0.1 es un modelo de sintesis de voz (text-to-speech) de codigo abierto desarrollado por Suarify. Se trata de una ruta directa de conversion texto-sonido que combina una etapa de texto con una etapa de generacion de audio basada en GAN, afinada a partir de la voz de referencia v0.2 directamente sobre unas 2.000 muestras clonadas de una hablante llamada Yogeshan (cuenta de Kaggle `seanlon`). El modelo se distribuye como un unico fichero ONNX cuantizado en int8 de 9,27 MB, lo que lo hace extremadamente ligero para despliegue en entornos con recursos limitados.

Su relevancia radica en el soporte para conversaciones multilingues mixtas (rojak) en malayo (BM), ingles local de Malasia (EN_LOCAL), mandarin de Malasia (ZH_MY) y tamil romanizado, con controles de tono ajustables (pitch y range) y filtros de ecualizacion post-proceso. La salida es audio mono a 24 kHz y el modelo se publica bajo licencia Apache-2.0, con fines comerciales y no comerciales permitidos.

Es un modelo orientado a sintesis de voz en castellano de Espana? No: el idioma de salida es exclusivamente rojak malasio (BM/EN/ZH/TA), sin soporte declarado para castellano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Etapa de texto + etapa de sonido basada en GAN (ruta directa, fine-tuned sobre voz de referencia) |
| Parametros totales | No disponible (el fichero ONNX int8 pesa 9,27 MB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (TTS orientado a frases, no a contexto conversacional) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | Malayo (BM), ingles local (EN_LOCAL), mandarin de Malasia (ZH_MY), tamil romanizado y mezclas mixtas (EN/BM/ZH/TA) |
| Licencia | Apache-2.0 (con excepciones por licencias upstream declaradas en LICENSE y NOTICE del repositorio GitHub) |
| Formato de pesos | ONNX (int8); el fichero `yogeshan_v1_int8.onnx` no esta versionado en el repo de git |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de dos etapas: una etapa de texto que procesa ids de vocabulario (v1.1) y produce las representaciones linguisticas, y una etapa de sonido basada en GAN que genera la forma de onda final. El modelo se ha afinado por ruta directa desde la voz de referencia v0.2 sobre aproximadamente 2.000 clips clonados de la hablante Yogeshan, con la etapa de sonido limitada a 110 minutos de entrenamiento (2.651 pasos), reduciendo la `held_spec_loss` de 4,36 a 2,27.

Para el soporte de tamil, el modelo se afino sobre 720 lineas adicionales de tamil mezclado (TA+EN/BM/ZH) clonadas de referencia. Un componente de frontend (`frontend/tamil_layer.py`) convierte escritura tamil a romanizacion de chat malasio (por ejemplo, "என்ன மச்சான்" a "enna machan") y aplica reglas de letras malayas para la lectura de palabras tamil romanizadas, sin modificar el modelo. El entrenamiento no describe uso de RLHF ni DPO; la optimizacion se basa en la perdida de la etapa GAN.

## Capacidades

- Sintesis de voz text-to-speech a 24 kHz mono desde texto en malayo, ingles local malasio, mandarin de Malasia y tamil romanizado.
- Soporte de code-switching y mezclas multilingues ("rojak") en combinaciones EN/BM, ZH/EN, ZH/BM y triple mixta TA+EN+BM/ZH.
- Controles de prosodia: `speed` (1 normal, >1 mas rapido), `pitch` (semitonos, default 0) y `range` (movimiento de tono: 0,5 plano, 1 normal, 1,5 mas vivo).
- Filtros de ecualizacion post-proceso en `synth.py`: `match` (curva por voz ajustada sobre 120 clips), `bright` (realce de ~3 dB alrededor de 3,2 kHz) y `off` (salida cruda).
- Normalizacion de tamil a romanizacion malasia mediante `tamil_layer.py`.
- Inferencia en CPU o GPU mediante `onnxruntime` (no requiere GPU dedicada).
- No soporta vision, audio de entrada, tool calling ni razonamiento multi-paso (es exclusivamente TTS).

## Casos de uso

- Atencion al cliente automatizada en Malasia: el modelo puede sintetizar respuestas habladas en malayo, ingles local o mandarin de Malasia en un unico parlamento, lo que encaja con el perfil multilingue de la atencion al cliente local (ejemplo del propio modelo: "Terima kasih kerana menghubungi kami...").
- Sistemas de megafonia y avisos en comercios: los 9,27 MB del ONNX int8 permiten ejecutar el modelo en dispositivos embebidos o Raspberry Pi para anuncios pregrabados o dinamicos en BM/EN/ZH.
- Asistentes de voz para comercio electronico: dado el soporte de mezclas ZH/EN y BM/EN, es adecuado para notificaciones de pedidos ("Tolong check email dulu, I need the report by petang ni") en plataformas como Shopee o Lazada.
- Integracion en call centers de Malasia con requisitos de privacidad: al ser un modelo local de 9 MB bajo Apache-2.0, se puede desplegar on-premise sin enviar texto a APIs externas.
- Audiolibros y podcasts multilingues de bajo coste: la ligereza permite generar horas de audio por lotes en CPU sin infraestructura de GPU.
- Accesibilidad en aplicaciones de mensajeria: lectura en voz alta de conversaciones multiidioma (mandarin/malayo/ingles) en pantallas para personas con discapacidad visual.
- Prototipado rapido de voicebots: el time-to-first-audio es muy bajo por el tamano del modelo, lo que permite iterar en pruebas de UX sin esperas de carga de modelos grandes.

## Benchmarks y rendimiento

El autor publica una evaluacion ASR (CES en texto held-out, con `eq off`, mediana 0,00) sobre 10 frases:

| Idioma | CER | Ejemplo |
|---|---|---|
| BM | 0,188 | "Saya akan sampai dalam lima belas minit, tunggu sekejap ya." |
| EN_LOCAL | 0,206 | "Eh boss, the parcel already reach or not ah?" |
| ZH_MY | 0,0 | "这个周末我们一起去吃海南鸡饭吧。" |
| MIX_EN_BM | 0,0 | "Tolong check email dulu, I need the report by petang ni." |
| MIX_ZH_EN | 0,0 | "你明天有空吗？我们可以meeting一下。" |
| MIX_ZH_BM | 0,0 | "这个地方很cantik，下次我们再来。" |
| MIX_TRI | 0,056 | "我已经send给你了, tolong semak, then reply me okay?" |
| BUS | 0,0 | "Terima kasih kerana menghubungi kami, ada apa yang boleh saya bantu?" |
| EN_LOCAL | 0,0 | "Can you call me back later? I'm driving now." |
| ZH_MY | 0,0 | "请问你们几点开门？" |

Tabla comparativa adicional de tamil-mix (CER ASR; el ASR no lee tamil, por lo que subestima a Yogeshan frente a Yogesh v1):

| Linea | Yogesh v1 | Yogeshan v1 |
|---|---|---|
| manglish_1 | 0,070 | 0,035 |
| manglish_2 | 0,042 | 0,042 |
| zh_mix_1 | 0,000 | 0,000 |
| zh_mix_2 | 0,000 | 0,000 |
| ta_mix_1 | 0,119 | 0,155 |
| ta_mix_2 | 0,143 | 0,202 |

No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks estandar de LLM (no aplicables a un modelo TTS). Tampoco se reportan MOS (Mean Opinion Score) subjetivos ni evaluaciones por oyentes humanos.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el ONNX int8 ocupa 9,27 MB en disco y se ejecuta en CPU con `onnxruntime`.
- GPU recomendadas: no se requiere GPU. Puede funcionar en CPU sin problemas; cualquier GPU (A100, H100, RTX 4090 o integradas) puede usarse si se desea aceleracion, pero no es necesario.
- Cabida en consumer GPU: si, cabe sobradamente en cualquier GPU consumer (incluso GTX 1050 o iGPU) y en Raspberry Pi o dispositivos embebidos.
- Opciones de despliegue: `onnxruntime` con Python (dependencias: `onnxruntime`, `soundfile`, `numpy`, `misaki==0.9.4` y herramientas de segmentacion/fonemas de mandarin). No se documenta soporte para vLLM, llama.cpp ni TGI, ya que es un modelo TTS y no LLM.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor no publica medidas de tiempo real ni de factor RTF.
- Salida de audio: 24 kHz mono, 16 bits presumiblemente (no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS yogeshan v0.1 | No disponible (int8 9,27 MB) | No aplica (TTS) | BM, EN_LOCAL, ZH_MY, tamil romanizado y mezclas | Apache-2.0 | Hugging Face (publico) |
| Yogesh v1 (mismo repo Suarify) | No disponible (misma arquitectura) | No aplica | mismos idiomas, sin soporte tamil | Apache-2.0 | Hugging Face |
| Modelos TTS genericos (por ejemplo, XTTS, Bark) | No disponible en la informacion | No aplica | Multiples, pero sin mezcla malaya | Diversas | Hugging Face |

No se han encontrado comparativas publicadas con otros modelos TTS rojak malasios en la informacion proporcionada. Los unicos datos comparativos son los del propio laboratorio entre Yogesh v1 y Yogeshan v1 en la tabla de tamil-mix.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo no ha sido verificado de oido por el propietario ("Not yet ear-checked by the owner"), por lo que la calidad subjetiva es incierta.
- Los CER bajos en tamil-mix pueden estar distorsionados: el ASR de evaluacion no lee escritura tamil, de modo que el CER de las lineas `ta_*` subestima a Yogeshan (que habla el texto) frente a Yogesh v1 (que omite palabras en tamil).
- El modelo esta especializado en una unica hablante (Yogeshan, voz femenina) y no se documenta soporte para clonacion de otras voces ni control de hablante.
- No hay datos de evaluacion subjetiva (MOS) ni pruebas humanas de inteligibilidad o naturalidad.
- La licencia Apache-2.0 queda condicionada por licencias upstream declaradas (por ejemplo CC BY-SA 4.0 de Wiktionary o lexicons Hokkien, CC BY 4.0 de fuentes cantonesas), que deben consultarse en `LICENSE` y `NOTICE` del repositorio GitHub antes de uso comercial.
- Sin garantia: el modelo se distribuye AS IS, sin responsabilidad para el autor.
- El fichero ONNX no esta incluido en el repositorio de git (los `*.onnx` estan ignorados), por lo que hay que descargarlo manualmente desde el repositorio de Hugging Face y colocarlo junto a `synth.py`.
- No se especifican longitudes maximas de texto ni limites de caracteres por inferencia; oraciones extremadamente largas pueden fallar o producir artefactos.
- El modelo no soporta castellano ni otras lenguas fuera del ambito malasio (BM/EN/ZH/TA).

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-9mb-v0.1)
- [Repositorio GitHub del proyecto Kuih TTS](https://github.com/suarify/kuih-tts)
- [Muestra de audio BM](https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-9mb-v0.1/resolve/main/samples/01_BM.wav)
- [Muestra comparativa tamil Yogesh vs Yogeshan](https://huggingface.co/Suarify/kuih-tts-yogeshan-rojak-tamil-9mb-v0.1/resolve/main/samples/yogesh_vs_yogeshan_tamil.mp3)
- Cuenta de Kaggle del autor de la voz de referencia: `seanlon` (no se dispone de URL directa en la informacion proporcionada)
