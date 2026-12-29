# Suarify/kuih-tts-yashini-rojak-tamil-9mb-v0.1

## Resumen
kuih-tts-yashini-rojak-tamil-9mb-v0.1 es un modelo de sintesis de voz (TTS) text-to-speech desarrollado por Suarify. Se trata de un modelo ligero de 9,27 MB en formato ONNX cuantizado a int8, derivado del modelo base Kuih TTS y ajustado especificamente para la voz femenina "Yashini", una voz de referencia en malayo coloquial (rojak) con mezcla de ingles, bahasa melayu, chino mandarin y tamil. El modelo resuelve el problema de generar voz sintetica natural para contextos multilingues de Malasia y Singapur, donde los hablantes alternan entre idiomas en una misma frase.

El modelo se entrena mediante una ruta directa de dos etapas (texto y sonido con GAN) partiendo del modelo base v0.2 y afinado sobre aproximadamente 2.000 clips clonados de la voz Yashini. Su tamano reducido (menos de 10 MB) lo hace especialmente adecuado para despliegue en dispositivos con recursos limitados, aplicaciones moviles o entornos de produccion con requisitos estrictos de latencia y memoria.

La relevancia actual del modelo radica en su capacidad para manejar codigo mezclado (code-mixing) entre varios idiomas y scripts, incluyendo soporte experimental para tamil, con una licencia Apache-2.0 permisiva y sin necesidad de token o acceso privado en Hugging Face.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | TTS de dos etapas: etapa de texto + etapa de sonido (GAN); modelo base Kuih TTS |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase, no modelo de lenguaje) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | Malayo (BM), ingles local (EN), chino mandarin (ZH), tamil (TA), con soporte de mezcla EN/BM/ZH y TA+EN/BM/ZH |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (int8) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura de dos etapas para TTS: una etapa de texto que procesa los ids de vocabulario (input_ids int64) y una etapa de sonido basada en GAN (generative adversarial network) que genera la forma de onda. El modelo se ha afinado directamente desde la voz de referencia v0.2 sobre aproximadamente 2.000 clips clonados de Yashini (cuenta de Kaggle "seanlon"), con la etapa de sonido limitada a 110 minutos de entrenamiento (2.651 pasos, con la perdida held_spec_loss reduciendose de 4,36 a 2,27).

La innovacion principal es el soporte de mezcla de idiomas con control fino de la prosodia: el modelo acepta como entradas adicionales los parametros `speed` (velocidad de habla), `pitch` (tono en semitonos, por defecto 0) y `range` (movimiento del tono, 1 normal). El soporte de tamil se implementa mediante un frontend (`frontend/tamil_layer.py`) que convierte texto en tamil a romanizacion de chat malaya antes de alimentar el modelo, sin cambios en los pesos. Para el ajuste del timbre se aplica un post-filtro `--eq` en el script de sintesis (`synth.py`) con tres modos (match, bright, off), calibrado sobre 120 clips retenidos.

## Capacidades
- Sintesis de voz femenina (Yashini) a 24 kHz mono.
- Generacion de voz a partir de texto en malayo, ingles local, chino mandarin y tamil.
- Soporte de codigo mezclado (code-mixing): EN+BM, ZH+EN, ZH+BM y mezcla triple EN+BM+ZH (rojak).
- Soporte experimental de tamil mediante romanizacion automatica (script tamil → romanizacion malaya).
- Control de prosodia: velocidad, tono (pitch en semitonos) y rango de movimiento tonal.
- Ajuste de ecualizacion post-proceso: match (curva por voz calibrada), bright (lift de ~3 dB en 3,2 kHz) u off (salida cruda).
- Ejecucion en ONNX Runtime, compatible con despliegue ligero en CPU o GPU.

## Casos de uso
- Atencion al cliente automatizada en Malasia/Singapur: el modelo puede generar respuestas habladas a partir de texto en frases que mezclan malayo, ingles y chino, como "我已经send给你了, tolong semak, then reply me okay?", con CER medido de 0,056 en mezcla triple.
- Sistemas de megafonia y anuncios en espacios publicos: con salida a 24 kHz mono y control de velocidad, puede generar avisos como "Saya akan sampai dalam lima belas minit, tunggu sekejap ya" (CER 0,0 en BM) para entornos con publico multilingue.
- Asistentes de voz embebidos en movil o IoT: el modelo de 9,27 MB cabe en memoria de dispositivos con recursos limitados y se ejecuta con onnxruntime, sin GPU dedicada.
- Audiolibros y contenido narrado en malayo coloquial y chino malasio: permite generar locuciones con la voz Yashini con control de tono y rango para adaptar la entonacion al genero del texto.
- Generacion de avisos bancarios y financieros: frases como "Terima kasih kerana menghubungi kami, ada apa yang boleh saya bantu?" (CER 0,0) muestran un caso de uso en atencion telefonica automatizada.
- Integracion en chatbots con salida de voz: el modelo se puede encadenar a un LLM para convertir las respuestas textuales en audio bidireccional, especialmente en escenarios de mezcla ZH+EN como "你明天有空吗？我们可以meeting一下".
- Pruebas de accesibilidad y prototipado de interfaces de voz: el script `synth.py` permite generar audios de prueba rapidamente con diferentes ajustes de EQ y pitch.

## Benchmarks y rendimiento
Evaluacion de CER (character error rate) en 10 frases solo texto, con EQ en modo off (mediana 0,00), proporcionada por el autor:

| Idioma/Linea | CER | Texto de ejemplo |
|---|---|---|
| BM | 0,0 | Saya akan sampai dalam lima belas minit, tunggu sekejap ya. |
| EN_LOCAL | 0,088 | Eh boss, the parcel already reach or not ah? |
| ZH_MY | 0,067 | 这个周末我们一起去吃海南鸡饭吧。 |
| MIX_EN_BM | 0,068 | Tolong check email dulu, I need the report by petang ni. |
| MIX_ZH_EN | 0,0 | 你明天有空吗？我们可以meeting一下。 |
| MIX_ZH_BM | 0,0 | 这个地方很cantik，下次我们再来。 |
| MIX_TRI | 0,056 | 我已经send给你了, tolong semak, then reply me okay? |
| BUS | 0,0 | Terima kasih kerana menghubungi kami, ada apa yang boleh saya bantu? |
| EN_LOCAL | 0,0 | Can you call me back later? I'm driving now. |
| ZH_MY | 0,0 | 请问你们几点开门？ |

Comparativa con Yamini v1 en lineas de mezcla tamil (CER con ASR; el ASR no lee tamil, por lo que el CER en lineas ta_* infravalora a Yashini):

| Linea | Yamini v1 | Yashini v1 |
|---|---|---|
| manglish_1 | 0,000 | 0,018 |
| manglish_2 | 0,083 | 0,042 |
| zh_mix_1 | 0,000 | 0,000 |
| zh_mix_2 | 0,000 | 0,000 |
| ta_mix_1 | 0,083 | 0,095 |
| ta_mix_2 | 0,226 | 0,214 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) porque no es un modelo de lenguaje.

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja; el modelo pesa 9,27 MB en int8 ONNX y se ejecuta con onnxruntime, por lo que cabe holgadamente en CPU o GPU de gama baja.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1050 o superior) es suficiente.
- Cabe en consumer GPU: si, y tambien en CPU y dispositivos embebidos.
- Opciones de despliegue: onnxruntime (Python), integracion con el repositorio GitHub suarify/kuih-tts; no se menciona soporte nativo para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo TTS ONNX).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kuih-tts-yashini-rojak-tamil-9mb-v0.1 | no disponible (peso 9,27 MB int8) | no disponible | BM, EN, ZH, TA (mezcla) | Apache-2.0 | Hugging Face, abierto |
| Yamini v1 (modelo base del mismo autor) | no disponible | no disponible | BM, EN, ZH (sin tamil silencioso) | Apache-2.0 (presumible, misma familia) | Hugging Face |
| Yashini v0.2 (voz de referencia base) | no disponible | no disponible | BM, EN, ZH | Apache-2.0 (presumible) | Hugging Face |

No se dispone de otros modelos comparables en la informacion proporcionada (por ejemplo, XTTS-v2 o Bark, que son modelos TTS genericos de mayor tamano).

## Limitaciones y advertencias
- La salida del modelo no ha sido validada auditivamente por el propietario ("Not yet ear-checked by the owner"), por lo que no hay garantia de calidad perceptual subjetiva.
- El ASR no reconoce tamil, por lo que las metricas CER en lineas ta_* no reflejan fielmente la calidad de la sintesis en ese idioma.
- El modelo se ha afinado sobre aproximadamente 2.000 clips clonados de una unica voz de referencia (Yashini); no es un modelo TTS multi-voz generico.
- El soporte de tamil es experimental y depende de un frontend de romanizacion; el resultado final puede diferir de una pronunciacion nativa.
- El modelo no es un modelo de lenguaje: no soporta razonamiento, generacion de codigo ni tool calling.
- No se puede confirmar la longitud maxima de texto por sintesis ni el numero exacto de parametros; no estan documentados.
- Aunque la licencia es Apache-2.0, la model card advierte de posibles derechos de terceros derivados de fuentes linguisticas (Wiktionary CC BY-SA 4.0, fuentes cantonas CC BY 4.0), segun se detalla en el fichero NOTICE del repositorio GitHub.
- El modelo se distribuye "AS IS" sin garantia de ningun tipo; Suarify no asume responsabilidad por el uso.

## Enlaces
- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-9mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestras de audio: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-9mb-v0.1/resolve/main/samples/01_BM.wav (y 02_EN_LOCAL.wav, 03_ZH_MY.wav, 04_MIX_EN_BM.wav, 05_MIX_ZH_EN.wav, 06_MIX_ZH_BM.wav, 07_MIX_TRI.wav, 08_BUS.wav, 09_EN_LOCAL.wav, 10_ZH_MY.wav)
- Perfil del creador: https://huggingface.co/Suarify
