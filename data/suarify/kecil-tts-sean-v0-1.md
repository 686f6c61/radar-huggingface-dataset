# Suarify/kecil-tts-sean-v0.1

## Resumen

kecil-tts-sean-v0.1 es un modelo de sintesis de voz (text-to-speech) en malayo (Bahasa Melayu) desarrollado por Suarify, correspondiente a la voz "Sean" del sistema Kecil TTS. El modelo se distribuye empaquetado en formato ONNX con el layout que esperan los cargadores de Kecil en JavaScript (paquete npm `@suarify/kecil-tts`) y Python, de modo que puede cargarse directamente con `StyleTextToSpeech2Model.from_pretrained()`.

Se trata de un modelo de voz especializado y ligero, orientado a la generacion de audio a 24 kHz mono a partir de identificadores de fonemas, con una longitud maxima de secuencia de 402 tokens. No es un modelo de lenguaje generico: su unica tarea es convertir texto (previamente fonemizado mediante un front-end G2P) en onda de audio. Su relevancia radica en que cubre un nicho poco atendido, el TTS en malayo, con licencia Apache 2.0 y despliegue sencillo en entornos web y de servidor via ONNX.

La informacion publicada es escasa: no se detallan parametros, arquitectura interna ni datos de entrenamiento, y el propio autor lo califica como una version temprana ("early release").

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de pipeline `style_text_to_speech_2`, exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no aplica; secuencia de entrada limitada a T <= 402 identificadores de fonema |
| Tipos de cuantizacion | modelo cuantizado (`onnx/model_quantized.onnx`); no se especifica el esquema exacto |
| Idiomas soportados | malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`), acompanado de `config.json` y `tokenizer.json` |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo sigue el pipeline `style_text_to_speech_2` y se exporta a ONNX con un grafo de dos entradas: `input_ids` (int64, forma `[1, T]`, identificadores de fonema con 0 en ambos extremos y T <= 402) y `speed` (float32, forma `[1]`). La salida es `waveform` (float32, forma `[1, samples]`) muestreada a 24000 Hz en mono. El modelo se empaqueta junto con `config.json` y `tokenizer.json` para permitir su carga mediante `StyleTextToSpeech2Model.from_pretrained()`.

El front-end de texto a fonemas (G2P) usa la configuracion `{"stress": false, "r": "r", "diph": "glide", "final_a": "a"}`, que coincide con la implementada en el paquete JavaScript `@suarify/kecil-tts`. No se han publicado datos sobre el numero de parametros, la arquitectura interna (capas, dimensiones, mecanismo de atencion), el volumen de datos de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Sintesis de voz (text-to-speech) en malayo a partir de texto fonemizado.
- Generacion de audio a 24 kHz mono en formato WAV.
- Control de velocidad mediante la entrada `speed`.
- Integracion con el ecosistema Kecil TTS en JavaScript (`@suarify/kecil-tts`) y Python.
- Carga directa en ONNX Runtime y en `transformers.js` (etiqueta `transformers.js`).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo de pensamiento; el modelo es exclusivamente TTS.

## Casos de uso

- Narracion de contenido en malayo: el modelo permite generar locuciones para articulos, blogs o audiolibros en Bahasa Melayu a partir de texto fonemizado, con control de velocidad para ajustar la duracion al formato.
- Asistentes de voz en aplicaciones web: al cargarse via `transformers.js` y ONNX, puede integrarse en el navegador para leer respuestas o avisos en malayo sin depender de un servicio externo.
- Sistemas de atencion al cliente con respuestas habladas: se puede usar para sintetizar mensajes pregrabados o dinamicos en malayo en flujos de IVR o chatbots de voz, siempre que el texto se preprocese con el G2P adecuado.
- Accesibilidad en interfaces: lectura en voz alta de notificaciones, formularios o mensajes de error para usuarios malayoparlantes, aprovechando el bajo coste de despliegue en ONNX.
- Prototipado de voces para videojuegos o aplicaciones interactivas: la voz "Sean" sirve como base para dialogos de personajes en malayo en fases de prototipo, dado el caracter temprano del lanzamiento.
- Generacion de avisos y anuncios en kioscos o paneles: sintesis de mensajes breves en malayo para sistemas embebidos o de bajo consumo, gracias a la cuantizacion del modelo ONNX.
- Investigacion en TTS para lenguas de bajos recursos: el modelo y su empaquetado sirven como referencia reproducible para experimentar con G2P y evaluacion CER/WER en malayo.

## Benchmarks y rendimiento

El autor publica una evaluacion sobre 60 filas reservadas (held-out), usando Scicom Tiny Malaysian STT (sin Whisper) y sin VC en fp32:

| Scorer | CER | WER |
|---|---:|---:|
| Transducer E2E | 5.83% | 14.26% |
| CTC E2E | 7.28% | 18.64% |

No se han publicado resultados de benchmarks adicionales (como MMLU, HumanEval o GSM8K, no aplicables a un modelo TTS) en la informacion disponible. La similitud de hablante no ha sido medida segun el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0.0 GB y el modelo se distribuye cuantizado en ONNX, lo que sugiere un consumo bajo, pero no se publican cifras.
- GPU recomendadas: no disponible; al ser un modelo ONNX cuantizado de voz, es probable que funcione en CPU y en GPU consumer, pero no hay datos confirmados.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: ONNX Runtime, `transformers.js` (JavaScript), paquete npm `@suarify/kecil-tts`, y cargadores Python compatibles con `StyleTextToSpeech2Model.from_pretrained()`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, existirian otros sistemas TTS multilingues o para lenguas del sudeste asiatico, pero no se han incluido parametros, contexto, rendimiento ni licencia de alternativas en la documentacion disponible, por lo que la comparativa cuantitativa queda como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kecil-tts-sean-v0.1 | no disponible | T <= 402 fonemas | CER 5.83% / WER 14.26% (Transducer E2E) | Apache 2.0 | Hugging Face, npm |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor la califica explicitamente como una version temprana ("early release").
- Limitaciones conocidas declaradas: numeros, fechas, nombres propios, terminos poco frecuentes y code-switching.
- Artefactos de calidad: colas de palabra leves, sonido "acuoso" y roboticidad.
- No soporta Singlish ni Manglish.
- La similitud de hablante no ha sido medida.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si en errores de pronunciacion o fonemizacion en los casos limite citados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribucion y el estado temprano del modelo antes de usarlo en produccion.
- Caveat para produccion: la evaluacion se realizo sobre solo 60 filas y con un scorer concreto (Scicom Tiny Malaysian STT), por lo que las cifras de CER/WER deben tomarse como indicativas y no como garantia de calidad en dominios abiertos.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kecil-tts-sean-v0.1
- Paquete npm `@suarify/kecil-tts`: https://www.npmjs.com/package/@suarify/kecil-tts
