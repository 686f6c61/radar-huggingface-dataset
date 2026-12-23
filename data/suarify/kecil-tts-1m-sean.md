# Suarify/kecil-tts-1m-sean

## Resumen

Sean es una voz sintetica masculina en malayo de Malasia (bahasa Melayu) publicada por Suarify dentro de la familia Kecil TTS. Se distribuye como un unico fichero ONNX cuantizado en INT8 de 987.473 bytes (aproximadamente 1 MB), un 88,4 % mas pequeno que la variante de 8 MB (8.488.128 bytes) de la misma familia. El modelo deriva de `Suarify/kecil-sean2-malay` y esta pensado para sintesis de voz en el navegador mediante transformers.js, sin necesidad de audio de referencia en inferencia.

El modelo resuelve el problema de generar voz malaya con una huella de almacenamiento minima, lo que permite integrar TTS en aplicaciones web, moviles o entornos con recursos limitados. La arquitectura combina un frontend de texto compartido (normalizador y diccionarios de pronunciacion malayos) con un decodificador convolucional de 58 canales que estima internamente el timing y la entonacion; el modelo no incluye el frontend ni el runtime, que se descargan por separado.

Su relevancia actual radica en el despliegue en cliente: el paquete npm `@suarify/kecil-tts-1m` y la demo en Hugging Face Spaces permiten probar la voz directamente en el navegador. La evaluacion publicada mide error de caracteres sobre 46 prompts malayos con un STT local, no la naturalidad percibida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador convolucional de 58 canales (TTS neuronal compacto, estilo VITS/flow-matching no especificado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada por secuencia de fonemas; sin ventana de contexto textual) |
| Tipos de cuantizacion | INT8 (fichero `onnx/model_quantized.onnx`, 987.473 bytes) |
| Idiomas soportados | Malayo de Malasia (`ms`, bahasa-melayu) |
| Licencia | no disponible (la model card remite a `NOTICE` y a contactar con Suarify para permisos de reutilizacion) |
| Formato de pesos | ONNX cuantizado (compatible con transformers.js) |

Datos adicionales de inferencia:

| Tensor | Tipo | Forma |
|---|---|---|
| input_ids | int64 | [1, tokens] |
| speed | float32 | [1] |
| waveform | float32 | [1, samples] a 24 kHz mono |

## Arquitectura y entrenamiento

El modelo es un TTS neuronal compacto con decodificador convolucional de 58 canales. El timing y el pitch se estiman dentro del grafo, y el preset de consonantes C esta integrado en la voz. No requiere audio de referencia en inferencia, a diferencia de enfoques de clonacion de voz zero-shot. El frontend de texto es compartido con el resto de la familia Kecil: normalizador malayo, diccionarios de pronunciacion, preservacion de la `r` y de la `a` final, diptongos con glide y desactivacion de marcas de acento. Cada secuencia de tokens debe envolverse con un cero en ambos extremos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplicaron tecnicas de RLHF o DPO, ni sobre innovaciones adicionales como decodificacion especulativa o atencion lineal. La model card solo indica que el modelo deriva de `Suarify/kecil-sean2-malay` y que la cuantizacion INT8 reduce el tamano un 88,4 % respecto a la variante de 8 MB. El repositorio ocupa 0,0 GB segun los metadatos de Hugging Face.

## Capacidades

- Sintesis de voz (text-to-speech) en malayo de Malasia con voz masculina sintetica.
- Entrada basada en IDs de fonemas Kecil, no en texto crudo: requiere el normalizador y los diccionarios de pronunciacion compartidos.
- Control de velocidad mediante el tensor `speed` (valor inicial recomendado: 1.0).
- Salida de audio a 24 kHz mono en formato WAV.
- Ejecucion en navegador mediante transformers.js y paquete npm `@suarify/kecil-tts-1m`.
- Ejecucion en Python mediante el loader `kecil_tts` (`KecilTTS`).
- Overrides de nombre integrados en la demo: `sean` = `ʃon` y `suarify` = `suarifaj`.
- Enfasis de consonantes integrado en la voz (preset C).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada.
- Capacidad multilingue limitada al malayo de Malasia; no se declaran otros idiomas.

## Casos de uso

- Aplicaciones web de lectura en voz alta: el modelo se integra via npm (`@suarify/kecil-tts-1m`) y sintetiza frases malayas directamente en el navegador, con un fichero de 1 MB que no penaliza el tiempo de carga.
- Asistentes de voz para atencion al cliente en malayo: la voz Sean puede locutar respuestas generadas por un LLM en un pipeline TTS separado, usando frases cortas y velocidad 1.0 para mantener la inteligibilidad.
- Anuncios y avisos en comercios o transporte: locucion de mensajes breves en malayo de Malasia (por ejemplo, avisos de apertura, recordatorios o instrucciones) con despliegue en dispositivos de bajo consumo.
- Sistemas de navegacion o kioscos interactivos: sintesis de indicaciones en tiempo real en entornos con poca memoria, aprovechando que no requiere audio de referencia ni GPU dedicada.
- Prototipado de interfaces conversacionales en malayo: la demo en Hugging Face Spaces permite evaluar la voz antes de integrarla en un producto, seleccionando SEAN en la barra de voces.
- Educacion y accesibilidad: lectura de contenidos en malayo para usuarios con discapacidad visual o para material didactico, siempre que se informe a los oyentes de que la voz es sintetica.
- Generacion de locuciones para videos o podcasts en malayo: sintesis por lotes de guiones cortos con el loader de Python y exportacion a WAV a 24 kHz.

## Benchmarks y rendimiento

La model card publica una evaluacion de inteligibilidad basada en transcripcion automatica con el STT local Scicom-intl Tiny Malaysian STT Transducer sobre 46 prompts malayos de desarrollo, usando el frontend compartido antes de los overrides de nombre.

| Modelo | Error medio de caracteres | Transcripciones exactas |
|---|---:|---:|
| Modelo de 8 MB | 7,48 % | 22 de 46 |
| Modelo de 1 MB (este modelo) | 9,86 % | 18 de 46 |

Un error de caracteres menor indica mayor acuerdo con el texto de entrada. La model card advierte de que el formateo de numeros y los errores de reconocimiento pueden afectar a las puntuaciones, y que estas pruebas no miden la naturalidad percibida. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero ONNX cuantizado ocupa 987.473 bytes, por lo que la huella de memoria es minima y cabe en CPU.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecucion en navegador y en CPU, sin necesidad de GPU dedicada.
- Cabe en GPU de consumo: si, en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en CPU; no se publican requisitos minimos.
- Opciones de despliegue: transformers.js (navegador), paquete npm `@suarify/kecil-tts-1m`, loader Python `kecil_tts`, y ejecucion directa de ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS ONNX.
- Latencia y throughput estimados: no disponible. La model card recomienda frases cortas y velocidad 1.0, pero no publica cifras de latencia ni de throughput.
- Salida de audio: 24 kHz mono, formato WAV.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Suarify/kecil-tts-1m-sean (este) | 987.473 bytes ONNX INT8 | no aplica (TTS) | 9,86 % CER, 18/46 exactas | no disponible | Hugging Face, npm, GitHub |
| Modelo Kecil de 8 MB (misma familia) | 8.488.128 bytes | no aplica (TTS) | 7,48 % CER, 22/46 exactas | no disponible | GitHub `suarify/kecil-tts-js` |
| Otros modelos TTS malayos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a la variante de 8 MB de la misma familia, que obtiene mejor error de caracteres (7,48 % frente a 9,86 %) a cambio de un fichero 8,6 veces mayor. No se dispone de datos de otros modelos TTS en malayo de Malasia en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: la model card remite a `NOTICE` y a contactar con Suarify para permisos de reutilizacion; no se puede asumir uso comercial libre sin confirmacion.
- Ambito linguistico restringido al malayo de Malasia; no se declaran otros idiomas ni variantes regionales.
- El modelo no acepta texto crudo: requiere el frontend Kecil (normalizador y diccionarios de pronunciacion) y el envoltorio de tokens con ceros en ambos extremos.
- La evaluacion publicada mide error de caracteres con un STT local, no naturalidad percibida; la model card recomienda escuchar con atencion nombres, cantidades de dinero y frases en ingles antes de usar el modelo.
- El error de caracteres del modelo de 1 MB (9,86 %) es superior al de la variante de 8 MB (7,48 %), lo que implica mayor riesgo de pronunciacion incorrecta en textos complejos.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si puede haber artefactos de audio o pronunciaciones erroneas en nombres propios y cifras.
- La model card pide informar a los oyentes de que la voz es sintetica.
- No se publican sesgos conocidos ni datos de composicion del dataset de entrenamiento.
- El repositorio ocupa 0,0 GB y el frontend y el runtime se descargan por separado; hay que verificar el digest SHA-256 (`SHA256SUMS.txt`) tras la descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kecil-tts-1m-sean
- Fichero ONNX cuantizado: https://huggingface.co/Suarify/kecil-tts-1m-sean/blob/main/onnx/model_quantized.onnx
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Suarify/kecil-tts-1mb?voice=sean
- Repositorio GitHub del paquete JS: https://github.com/suarify/kecil-tts-1m-js
- Paquete npm: https://www.npmjs.com/package/@suarify/kecil-tts-1m
- Demo en GitHub Pages: https://suarify.github.io/kecil-tts-1m-js/
- Voces originales de 8 MB: https://github.com/suarify/kecil-tts-js
- Modelo base: https://huggingface.co/Suarify/kecil-sean2-malay
