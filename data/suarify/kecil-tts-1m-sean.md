# Suarify/kecil-tts-1m-sean

## Resumen

Kecil TTS 1M v2 (voz Sean) es un modelo de sintesis de voz (text-to-speech) en malayo malasio, desarrollado por Suarify. Se trata de una adaptacion cuantizada del modelo base Suarify/kecil-sean2-malay, disenada para ocupar menos de 1 MB en disco (987.473 bytes, un 88,4 % menos que el original INT8 de 8.488.128 bytes) y ejecutarse en el navegador mediante transformers.js y ONNX, o en una sola hebra de CPU.

El modelo genera una voz masculina sintetica en malayo a partir de identificadores de fonemas (phoneme IDs) producidos por un frontend de texto compartido que se descarga por separado. La salida es un waveform mono a 24 kHz. Su relevancia radica en el despliegue extremadamente ligero: permite TTS en cliente (WebGPU o CPU) sin necesidad de grabaciones de referencia en inferencia.

No se dispone de informacion sobre arquitectura detallada, numero de parametros ni licencia en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (decodificador convolucional de 58 canales segun la model card; generador de waveform y preset de consonantes C integrados en el grafo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada por secuencia de phoneme IDs con un cero a cada extremo) |
| Tipos de cuantizacion | ONNX cuantizado (model_quantized.onnx); modelo base en INT8 |
| Idiomas soportados | malayo (ms, bahasa-melayu), variante de Malasia |
| Licencia | no disponible |
| Formato de pesos | ONNX (transformers.js) |

## Arquitectura y entrenamiento

La model card indica que esta adaptacion empaqueta los pesos originales, estima timing y pitch a partir de caracteristicas del encoder y utiliza un decodificador convolucional de 58 canales entrenado sobre representaciones intermedias. Una segunda pasada empleo el decodificador original como objetivo. El generador de waveform original y el preset de consonantes C forman parte del grafo final. No se requiere grabacion de referencia en inferencia.

El modelo fuente se entreno con una voz aprobada por el propietario y voz sintetica en malayo. No se especifican el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO. Las entradas son tensores `input_ids` (int64, forma [1, tokens]) y `speed` (float32, [1]); la salida es `waveform` (float32, [1, samples]) a 24 kHz mono.

## Capacidades

- Sintesis de voz en malayo malasio con voz masculina sintetica (Sean).
- Generacion de audio a 24 kHz mono a partir de phoneme IDs.
- Control de velocidad mediante el parametro `speed` (valor inicial recomendado: 1.0).
- Ejecucion en navegador con transformers.js (WebGPU o una hebra de CPU).
- Inferencia sin grabacion de referencia.
- Soporte de overrides de nombre en el frontend de demo: `sean` = `ʃon` y `suarify` = `suarifaj`.
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Lectura de texto en aplicaciones web en malayo: el modelo se integra via transformers.js y genera audio en el cliente con WebGPU o CPU, sin enviar texto a un servidor.
- Asistentes de voz en dispositivos con recursos limitados: el archivo ONNX de menos de 1 MB permite empaquetar TTS en moviles o navegadores.
- Avisos y notificaciones habladas en malayo: frases cortas con velocidad ajustable para mensajes de sistema.
- Pruebas de accesibilidad: lectura de contenido en malayo para usuarios con discapacidad visual en entornos web.
- Prototipado de interfaces conversacionales: generacion rapida de clips de voz sintetica para demos y validacion de UX.
- Sintesis offline en entornos sin conexion: al ser un modelo pequeno y autocontenido en inferencia, puede ejecutarse localmente sin servicios externos.

## Benchmarks y rendimiento

| Modelo | Error medio de caracteres | Transcripciones exactas |
|---|---:|---:|
| Sean2 INT8 | 7,48 % | 22 de 46 |
| Sean 1M v2 | 9,86 % | 18 de 46 |

Ambos modelos leyeron las mismas 46 prompts de desarrollo en malayo con el frontend original antes de los overrides de nombre. Las transcripciones se generaron con el STT local Scicom-intl Tiny Malaysian STT Transducer. Un error de caracteres menor indica mayor acuerdo con el texto de entrada. El formateo de numeros y los errores de reconocimiento pueden afectar las puntuaciones. Estas pruebas no miden el parecido de la voz con Sean.

## Requisitos de hardware

- VRAM estimada: no disponible; el archivo ONNX ocupa 987.473 bytes, por lo que el modelo cabe en memoria muy reducida.
- GPU recomendadas: no se especifican; la model card menciona ejecucion en WebGPU o en una sola hebra de CPU.
- Cabe en GPU de consumo: si, al tratarse de un modelo de menos de 1 MB; no se detallan modelos concretos.
- Opciones de despliegue: transformers.js (navegador), ONNX Runtime, loader Python `kecil_tts` (KecilTTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (CER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sean 1M v2 | no disponible | no disponible | 9,86 % (46 prompts) | no disponible | Hugging Face, ONNX |
| Sean2 INT8 | no disponible | no disponible | 7,48 % (46 prompts) | no disponible | Hugging Face |
| Otros modelos TTS en malayo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El error de caracteres es mayor que en Sean2 INT8 (9,86 % frente a 7,48 %), con menos transcripciones exactas (18 frente a 22 de 46).
- Las pruebas de evaluacion no miden la fidelidad de la voz; se recomienda escuchar nombres, cantidades de dinero y frases en ingles antes de usar el modelo.
- El modelo esta orientado al malayo de Malasia; no se documenta soporte para otros idiomas.
- No se especifica la licencia; la model card remite a NOTICE y a contactar con Suarify para permisos de reutilizacion.
- La model card solicita indicar a los oyentes cuando el habla es sintetica.
- Requiere el frontend de texto y los diccionarios de pronunciacion compartidos, que se descargan por separado.
- Se recomienda verificar el digest SHA-256 tras la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kecil-tts-1m-sean
- Modelo base: https://huggingface.co/Suarify/kecil-sean2-malay
- Demo en navegador: https://huggingface.co/spaces/Suarify/kecil-tts-1mb?voice=sean
- Archivo ONNX: https://huggingface.co/Suarify/kecil-tts-1m-sean/blob/main/onnx/model_quantized.onnx
- NOTICE: https://huggingface.co/Suarify/kecil-tts-1m-sean/blob/main/NOTICE
- SHA-256: https://huggingface.co/Suarify/kecil-tts-1m-sean/blob/main/SHA256SUMS.txt
