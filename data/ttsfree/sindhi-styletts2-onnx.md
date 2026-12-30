# ttsfree/sindhi-styletts2-onnx

## Resumen

`ttsfree/sindhi-styletts2-onnx` es una conversion a ONNX en precision fp16 de un modelo StyleTTS2 para sintesis de voz en sindhi, publicado por el proyecto TTSFree4U. El modelo original es `sahillatif0/sindhi-tts`, entrenado sobre el corpus AI4Bharat Rasa Sindhi y con inicializacion de pesos (warm start) desde StyleTTS2-LibriTTS. La conversion la realiza el propio proyecto para habilitar inferencia WebGPU en navegador, mientras que en CPU/WASM se emplea el grafo int8 del modelo upstream.

El artefacto esta pensado para servir una voz en sindhi dentro de una aplicacion web: el navegador descarga un fichero fijado y verificado con SHA-256, lo que aporta reproducibilidad en produccion. El repositorio ocupa 0,2 GB y se distribuye bajo licencia Apache 2.0, aunque los derechos sobre los pesos subyacentes permanecen en los autores originales segun el texto de la model card.

Su relevancia radica en cubrir un idioma de bajos recursos (sindhi) con un pipeline TTS ejecutable en el cliente, sin GPU dedicada, mediante ONNX Runtime Web. No obstante, la ficha publica carece de datos de evaluacion, y el modelo tiene 0 descargas y 0 likes en Hugging Face a fecha de creacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (modelo de sintesis neuronal de voz; conversión a ONNX, grafo fp16) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo TTS, no texto generativo) |
| Tipos de cuantizacion | fp16 (grafo ONNX para WebGPU); int8 en el grafo upstream para CPU/WASM |
| Idiomas soportados | sindhi (segun el nombre del modelo original y el dataset de entrenamiento) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

StyleTTS2 es una arquitectura de sintesis de voz basada en un modelo de voz neuronal que separa el encoder de texto, el módulo de estilo y el decoder de audio, con una etapa de vocoder integrada. El modelo base `sahillatif0/sindhi-tts` fue entrenado con el corpus AI4Bharat Rasa Sindhi (licencia CC BY 4.0) y inicializado desde StyleTTS2-LibriTTS, cuyo corpus de voz LibriTTS se distribuye tambien bajo CC BY 4.0. La conversión a ONNX fp16 se ha realizado para ejecutar la inferencia en WebGPU, mientras que el grafo int8 del proyecto original se utiliza en rutas CPU/WASM.

No se han publicado en la informacion disponible datos sobre numero de tokens de audio, composicion exacta del dataset, horas de entrenamiento ni si se aplico fine-tuning adicional sobre el modelo LibriTTS. El codigo de StyleTTS2 es MIT y los pesos originales son Apache 2.0, aunque la model card remite a los autores originales para los derechos de los pesos.

## Capacidades

- Sintesis de texto a voz (TTS) en sindhi con el estilo de voz aprendido del modelo StyleTTS2.
- Inferencia ejecutable en navegador mediante ONNX (grafo fp16 para WebGPU y grafo int8 para CPU/WASM).
- Generacion de audio de una sola pasada sin necesidad de servidor dedicado.
- No se informa de soporte de tool calling, function calling ni agentes.
- No se informa de capacidades multilingues mas alla del sindhi.
- No se informa de modo think, vision, audio input ni otras capacidades especiales.

## Casos de uso

- Accesibilidad web: el modelo puede sintetizar texto en sindhi directamente en el navegador del usuario, lo que permite leer contenido de paginas sin enviar el texto a un servidor externo.
- Aplicaciones educativas para sindhi: generacion de locuciones para lecciones, ejercicios de lectura y contenidos de audio a partir de texto, con descarga verificada del fichero ONNX.
- Contenido informativo en zonas de baja conectividad: al empaquetar el modelo junto a la aplicacion, el dispositivo puede sintetizar noticias o avisos locales en sindhi sin red.
- Prototipado rapido de voces: investigadores pueden integrar el modelo ONNX en demos web con ONNX Runtime Web y comparar resultados con el grafo int8 en CPU.
- Sistemas de ayuda por voz en comercios o servicios publicos de habla sindhi: mensajes breves predefinidos sintetizados bajo demanda.
- Evaluacion de TTS de bajos recursos: uso como referencia reproducible (hash SHA-256 fijado) en experimentos de comparacion de voces y calidad percibida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con exactitud; el repositorio ocupa 0,2 GB, lo que sugiere un consumo de memoria en el rango de cientos de megabytes para el grafo fp16.
- GPU recomendadas: no disponible; la model card indica inferencia WebGPU, compatible con GPUs integradas y dedicadas que soporten WebGPU en navegador.
- Cabe en GPU de consumo: si, siempre que el navegador soporte WebGPU; en CPU/WASM se usa el grafo int8.
- Opciones de despliegue: ONNX Runtime (WebGPU, WASM/CPU) y, en general, cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ttsfree/sindhi-styletts2-onnx | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, ONNX fp16 |
| sahillatif0/sindhi-tts (upstream) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, pesos originales |
| StyleTTS2-LibriTTS | no disponible | no disponible | no disponible | Apache 2.0 | Referencia (modelo base en ingles) |

No se dispone de datos de rendimiento ni de parametros para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- El modelo solo cubre sindhi; no se indica soporte de otros idiomas.
- No hay datos publicados de calidad, MOS ni benchmarks, por lo que no se puede certificar su rendimiento en produccion.
- El repositorio tiene 0 descargas y 0 likes; no hay evidencia de uso en produccion ni de validacion independiente.
- Los derechos sobre los pesos originales permanecen en los autores de `sahillatif0/sindhi-tts`; la licencia Apache 2.0 se aplica al artefacto, pero conviene revisar las condiciones del dataset AI4Bharat Rasa Sindhi (CC BY 4.0) si se redistribuye.
- El modelo está orientado a WebGPU; entornos sin WebGPU requieren el grafo int8 en CPU/WASM, con latencia potencialmente mayor.
- Riesgo de sesgos y alucinaciones acusticas no evaluado en la informacion disponible.
- La ejecucion en navegador depende de la disponibilidad de ONNX Runtime Web y de la capacidad del dispositivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ttsfree/sindhi-styletts2-onnx
- Modelo original: https://huggingface.co/sahillatif0/sindhi-tts
- Proyecto TTSFree4U: https://ttsfree4u.vercel.app
- TTSFree: https://ttsfree.com/
- TTSFree.net: https://ttsfree.net/en
- TTSFree India: https://ttsfree.in/
