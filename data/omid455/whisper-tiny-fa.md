# omid455/whisper-tiny-fa

## Resumen

Whisper Tiny FA es una variante del modelo de reconocimiento automatico del habla Whisper Tiny de OpenAI, empaquetada en formato LiteRT-LM (antes TensorFlow Lite) y configurada con el persa (`fa`) como idioma por defecto en el decodificador. Lo publica el usuario omid455 en Hugging Face y su unico cambio respecto al bundle original es la modificacion del prefijo del decodificador en los metadatos ASR: no hay reentrenamiento ni ajuste fino.

El modelo hereda la arquitectura transformer encoder-decoder de Whisper Tiny, con unos 39 millones de parametros, cuantizados a INT8. Esta pensado para inferencia en dispositivos de borde y moviles mediante el runtime LiteRT-LM y el componente MediaPipe Audio Transcriber, no para despliegues en servidor con frameworks convencionales.

Su relevancia es limitada pero concreta: demuestra como adaptar un bundle ya cuantizado para un idioma especifico sin tocar los pesos, algo util para quien necesite transcripcion de persa en Android, iOS o escritorio con recursos muy restringidos. El autor advierte que la muestra en persa produjo errores de reconocimiento y que la carga en Google AI Edge Gallery aun no se ha verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Tiny), empaquetado LiteRT-LM |
| Parametros totales | no disponible (Whisper Tiny tiene aproximadamente 39 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventanas de audio de 30 s segun el nombre del artefacto upstream `whisper_tiny_30s_i8.litertlm`) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | persa (`fa`) como idioma por defecto; el modelo base Whisper Tiny es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (grafo TFLite + tokenizer comprimido) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper Tiny: un transformer encoder-decoder con atencion completa, disenado originalmente por OpenAI para transcripcion y traduccion de voz. El artefacto publicado es el bundle `whisper_tiny_30s_i8.litertlm` de la comunidad LiteRT, en su revision `9d0bc311`, con los pesos cuantizados a INT8 y el tokenizer comprimido.

No ha habido entrenamiento ni ajuste fino por parte del autor. Segun la model card, las comprobaciones SHA-256 confirman que el grafo TFLite, sus pesos y el tokenizer coinciden byte a byte con el bundle upstream. La unica edicion es el prefijo del decodificador en los metadatos ASR, que fija el token `50300` correspondiente a `fa` en modo Transcribe. El SHA-256 del bundle publicado es `a1cd07a9d225e7c3c120d6e71a4f8c49ee4a25e8fe1a0555a8869aa35e6a3bbf`.

## Capacidades

- Reconocimiento automatico del habla (ASR) en persa con el idioma fijado por defecto en el decodificador.
- Transcripcion de audio en ventanas de hasta 30 segundos, segun el artefacto upstream.
- Salida en escritura persa; el autor reporta errores de reconocimiento en la muestra de prueba.
- Ejecucion en dispositivos de borde mediante LiteRT-LM y MediaPipe Audio Transcriber 1.2.3.
- No se documenta soporte de tool calling, agentes, vision, audio adicional ni modo de razonamiento.
- Capacidad multilingue heredada del modelo base no verificada en esta build; el prefijo fija persa.

## Casos de uso

- Transcripcion offline en moviles Android e iOS: el bundle INT8 y el runtime LiteRT-LM permiten ejecutar ASR sin conexion en telefonos de gama media, aunque la integracion con Google AI Edge Gallery esta pendiente de verificar.
- Aplicaciones de escritorio en Apple Silicon: probado con MediaPipe Audio Transcriber 1.2.3 en CPU, sirve para prototipos de dictado o subtitulado en persa.
- Subtitulado de clips cortos: la ventana de 30 segundos encaja con fragmentos de video breves o notas de voz.
- Preprocesado de audio para pipelines de datos: transcripcion masiva de grabaciones en persa en entornos con recursos limitados.
- Asistentes de voz embebidos: al ser un modelo pequeno y cuantizado, puede integrarse en aplicaciones de toma de notas por voz sin infraestructura de servidor.
- Investigacion sobre adaptacion de bundles: sirve como referencia de como cambiar el idioma por defecto de un artefacto LiteRT sin reentrenar, util para experimentos de localizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo indica que la muestra en persa produjo escritura persa con errores de reconocimiento y que la prueba se hizo en un Mac con Apple Silicon usando CPU.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo de aproximadamente 39 millones de parametros en INT8, la huella es de decenas de megabytes, apta para memoria unificada o RAM movil.
- GPU recomendadas: no aplica; el runtime LiteRT-LM esta orientado a CPU y aceleradores de borde (NPU/GPU moviles).
- Cabe en GPU de consumo: si, con margen amplio, aunque el formato `.litertlm` no es directamente compatible con stacks de GPU de escritorio convencionales.
- Opciones de despliegue: LiteRT-LM, MediaPipe Audio Transcriber 1.2.3; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| omid455/whisper-tiny-fa | aprox. 39 M (INT8) | ventanas de 30 s | persa por defecto | Apache 2.0 | `.litertlm` |
| litert-community/whisper-tiny | aprox. 39 M (INT8) | ventanas de 30 s | multilingue | Apache 2.0 | `.litertlm` |
| openai/whisper-tiny | aprox. 39 M | 30 s de audio | multilingue | Apache 2.0 | safetensors, PyTorch |
| openai/whisper-small | aprox. 244 M | 30 s de audio | multilingue | Apache 2.0 | safetensors, PyTorch |

La diferencia practica frente al bundle de la comunidad LiteRT es unicamente el idioma por defecto del decodificador; frente a los pesos originales de OpenAI, el formato y la cuantizacion INT8, que facilitan el despliegue en borde pero limitan la integracion con frameworks de servidor.

## Limitaciones y advertencias

- El autor reconoce errores de reconocimiento en la muestra en persa; la calidad no esta validada con metricas.
- No hay ajuste fino: el rendimiento en persa depende de la capacidad multilingue original de Whisper Tiny, que es el modelo mas pequeno de la familia.
- La carga en Google AI Edge Gallery en Android e iOS no se ha verificado.
- El formato `.litertlm` restringe el despliegue a LiteRT-LM y MediaPipe; no es compatible con vLLM, llama.cpp u otros runtimes habituales.
- Posibles sesgos y alucinaciones heredados del modelo base y de sus datos de entrenamiento, no documentados en esta ficha.
- Ventana de audio limitada a 30 segundos por segmento.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del bundle upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omid455/whisper-tiny-fa
- Bundle upstream LiteRT: https://huggingface.co/litert-community/whisper-tiny
- Revision upstream: https://huggingface.co/litert-community/whisper-tiny/tree/9d0bc311c487b282cd37dc846a0a75624e0bcd74
- Modelo base original: https://huggingface.co/openai/whisper-tiny
