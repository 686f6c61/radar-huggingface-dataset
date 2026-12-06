# Phoonnx/matcha-gl_es-icia_phonemes_ljspeech

## Resumen

Matcha-gl_es-icia_phonemes_ljspeech es un modelo de sintesis de voz (text-to-speech) en gallego desarrollado por Proxecto Nos y empaquetado por Phoonnx para su biblioteca de inferencia ONNX homonima. Se basa en la arquitectura Matcha-TTS, un modelo de sintesis neuronal no autorregresivo que combina un decodificador basado en flow matching con un vocoder externo, y que fue entrenado originalmente sobre el corpus LJSpeech adaptado al gallego con fonemas del alfabeto Cotovia. El modelo se distribuye como pesos ONNX listos para produccion, con un tamano de repositorio de 0,1 GB, lo que lo hace extremadamente ligero para despliegue en entornos con recursos limitados.

La relevancia de este modelo radica en su especializacion: no es un TTS multilingue generico, sino un sistema afinado especificamente para gallego (codigo `gl-ES`) con un front-end fonemico dedicado (Cotovia) que normaliza y convierte el texto de entrada antes de la sintesis. Esto lo hace adecuado para aplicaciones de accesibilidad, asistentes de voz y preservacion linguistica en gallego, donde la mayoria de los TTS comerciales no ofrecen cobertura de calidad.

El modelo se integra en el ecosistema OVOS (Open Voice OS) mediante el plugin `ovos-tts-plugin-phoonnx`, y su licencia Apache 2.0 permite uso comercial sin restricciones significativas. Al estar empaquetado como ONNX, puede ejecutarse en CPU sin necesidad de GPU, lo que reduce barreras de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (sintesis neuronal no autorregresiva con flow matching) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | gallego (`gl`, `gl-ES`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | Fonemas Cotovia (alfabeto Cotovia) |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |
| Autor upstream | Proxecto Nos |
| Modelo upstream | proxectonos/Nos_TTS-icia-matcha-phonemes-ljspeech |

## Arquitectura y entrenamiento

Matcha-TTS es una arquitectura de sintesis de voz no autorregresiva que emplea un decodificador basado en flow matching para generar espectrogramas mel a partir de fonemas de entrada, que posteriormente son convertidos a forma de onda por un vocoder (tipicamente HiFi-GAN, aunque la informacion proporcionada no especifica el vocoder exacto utilizado en este empaquetado). A diferencia de los modelos autorregresivos como Tacotron 2, Matcha-TTS genera la salida en un numero fijo de pasos, lo que reduce la latencia y mejora la estabilidad en produccion.

El modelo upstream fue entrenado por Proxecto Nos sobre el corpus LJSpeech adaptado al gallego, con entrada fonemica en alfabeto Cotovia. No se dispone en la informacion proporcionada de datos sobre el numero de horas de audio, tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o fine-tuning preferencial. El empaquetado de Phoonnx consiste en la conversion de los pesos a formato ONNX y la integracion con el front-end `scriptconv`, que utiliza el fonemizador `CotoviaPhonemizer` para normalizar el texto y convertirlo a la secuencia de fonemas esperada por el modelo.

## Capacidades

- Sintesis de voz en gallego (`gl-ES`) a partir de texto escrito.
- Conversion texto-a-fonemas mediante el fonemizador Cotovia integrado en `scriptconv`.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Inferencia sobre ONNX Runtime, lo que permite ejecucion en CPU sin GPU.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion de texto de entrada (numeros, abreviaturas, simbolos) a traves de `scriptconv`.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso (es un modelo TTS puro).

## Casos de uso

- **Accesibilidad para personas con discapacidad visual en gallego**: el modelo puede convertir articulos, documentos o interfaces en audio inteligible, aprovechando su front-end fonemico Cotovia para pronunciar correctamente toponimos y palabras gallegas.
- **Asistentes de voz en OVOS**: integrado mediante `ovos-tts-plugin-phoonnx`, permite dotar a un asistente domotico de voz en gallego sin depender de servicios cloud, con inferencia local en CPU.
- **Preservacion linguistica y divulgacion**: generacion de audiolibros, podcasts o material didactico en gallego a partir de texto, con una licencia Apache 2.0 que permite redistribucion.
- **Sistemas de anuncios publicos y transporte**: sintesis de mensajes dinamicos en gallego para paneles informativos, con latencia baja gracias a la naturaleza no autorregresiva de Matcha-TTS.
- **Prototipado rapido de aplicaciones TTS**: al pesar solo 0,1 GB y ejecutarse en ONNX, es adecuado para entornos de desarrollo con recursos limitados, contenedores ligeros o dispositivos embebidos.
- **Investigacion en TTS de bajos recursos**: sirve como linea base para experimentos de fine-tuning o evaluacion de fonemizadores en lenguas minorizadas, dado su caracter abierto y su licencia permisiva.
- **Integracion en pipelines de generacion de contenido**: sintesis por lotes de textos gallegos para videojuegos, aplicaciones educativas o contenido web accesible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: al ser un modelo ONNX de 0,1 GB, la huella de memoria es inferior a 1 GB en la mayoria de configuraciones; puede ejecutarse en CPU.
- **GPU recomendadas**: no requiere GPU. En caso de usarse, cualquier GPU con soporte ONNX Runtime (GTX 1050, RTX 3060, A100, H100) es suficiente; el modelo no aprovecha GPUs de gama alta por su tamano reducido.
- **Consumer GPU**: si, cabe en cualquier GPU consumer e incluso en CPU y dispositivos embebidos (Raspberry Pi, moviles con ONNX Runtime).
- **Opciones de despliegue**: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, ONNX Runtime directamente. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a TTS).
- **Latencia y throughput estimados**: no disponibles en la informacion proporcionada; la arquitectura Matcha-TTS es no autorregresiva, lo que tipicamente resulta en latencias bajas y constantes, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/matcha-gl_es-icia_phonemes_ljspeech | Matcha-TTS | Gallego | no aplica | Apache 2.0 | ONNX | Hugging Face |
| proxectonos/Nos_TTS-icia-matcha-phonemes-ljspeech | Matcha-TTS | Gallego | no aplica | Apache 2.0 | no disponible | Hugging Face |
| Otros modelos Matcha-TTS de la coleccion Phoonnx | Matcha-TTS | Multiples | no aplica | Apache 2.0 | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- **Cobertura linguistica restringida**: el modelo solo sintetiza gallego (`gl-ES`); no soporta castellano, portugues ni otros idiomas.
- **Dependencia del front-end fonemico**: requiere el fonemizador Cotovia (`scriptconv[gl]`) para funcionar correctamente; un texto mal normalizado o fuera del alfabeto Cotovia puede degradar la calidad de sintesis.
- **Riesgo de alucinacion acustica**: como todo modelo generativo de audio, puede producir artefactos, prosodia incorrecta o pronunciaciones erroneas en palabras fuera del dominio de entrenamiento (neologismos, prestamos, nombres propios).
- **Sesgos del corpus**: al entrenarse sobre LJSpeech adaptado, puede heredar sesgos de locutor unico (una sola voz, un solo estilo), limitando la variabilidad de voces y registros.
- **Licencia**: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo upstream y del corpus LJSpeech original, que puede tener restricciones propias.
- **Falta de documentacion tecnica**: no se publican detalles sobre numero de parametros, horas de audio de entrenamiento, vocoder utilizado ni metricas de calidad (MOS), lo que dificulta la evaluacion rigurosa antes de produccion.
- **Sin soporte para control de emocion, velocidad o estilo**: no se documentan parametros de control prosodico mas alla del texto de entrada.
- **Mantenimiento**: el modelo fue creado en noviembre de 2026 y actualizado dos dias despues; con 96 descargas y 0 likes, la comunidad es practicamente inexistente, lo que implica poco soporte y validacion externa.

## Enlaces

- [Hugging Face: Phoonnx/matcha-gl_es-icia_phonemes_ljspeech](https://huggingface.co/Phoonnx/matcha-gl_es-icia_phonemes_ljspeech)
- [Modelo upstream: proxectonos/Nos_TTS-icia-matcha-phonemes-ljspeech](https://huggingface.co/proxectonos/Nos_TTS-icia-matcha-phonemes-ljspeech)
- [Coleccion Matcha-TTS de Phoonnx](https://huggingface.co/collections/Phoonnx/matcha-tts-6af8ea8f6a5b1af4d985d2ad)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
