# Suarify/kuih-tts-yeeling-rojak-1mb-fast-0.1

## Resumen

Kuih TTS Yeeling Rojak 1MB Fast 0.1 es un modelo de texto a voz (TTS) compacto desarrollado por Suarify, publicado en Hugging Face el 24 de diciembre de 2026 bajo licencia Apache-2.0. Su grafo ONNX ocupa exactamente 987.449 bytes (menos de 1 MB) y genera audio mono a 24 kHz, lo que lo convierte en una propuesta orientada a despliegues con huella minima de almacenamiento y computo.

El modelo deriva de Suarify/kuih-tts-yeeling-rojak-1mb-v0.1 y esta disenado para leer texto en singlish, manglish, malayo, mandarin y mezclas de estos idiomas, un caso de uso poco cubierto por las soluciones TTS convencionales. La version Fast 0.1 conserva los pesos del hablante pero sustituye el banco armonico explicito por una suma en forma cerrada, precalcula la normalizacion de solapamiento y simplifica la interpolacion del limitador, con el objetivo de acelerar la inferencia sin cambiar la voz.

Es relevante ahora porque propone TTS multilingue y de codigo mezclado con requisitos de recursos minimos y licencia permisiva, lo que facilita integrarlo en aplicaciones en el borde o en entornos con almacenamiento muy restringido. No obstante, la informacion publicada no incluye metricas de calidad perceptual ni datos de arquitectura detallados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (grafo ONNX derivado de Kuih TTS compacto; se menciona una "bank" armonica reemplazada por suma en forma cerrada y un limitador) |
| Parametros totales | No disponible (el peso del grafo ONNX es de 987.449 bytes) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No aplica (modelo TTS; no se especifica longitud maxima de texto de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), malayo (ms), chino mandarin (zh); incluye singlish, manglish y texto mezclado |
| Licencia | Apache-2.0 (con excepciones puntuales indicadas para recursos upstream, como Wiktionary bajo CC BY-SA 4.0 y fuentes en cantonés bajo CC BY 4.0) |
| Formato de pesos | ONNX |
| Frecuencia de salida | 24 kHz mono |
| Libreria | onnx |

## Arquitectura y entrenamiento

El modelo es un TTS compacto cuya implementacion publica es un unico grafo ONNX de 987.449 bytes. Segun la model card, la version Fast 0.1 parte de la version rojak 1mb v0.1 y aplica tres optimizaciones de grafo: conserva los pesos del hablante, sustituye el banco armonico explicito por una suma en forma cerrada, precalcula la normalizacion de solapamiento y simplifica la interpolacion del limitador. El numero de version "Fast" es independiente del numero de version de entrenamiento.

No se detalla la arquitectura interna de la red (tipo de decoder, vocoder o modelo acustico), ni el numero de parametros mas alla del tamano del fichero, ni los datos de entrenamiento, el numero de tokens o si se aplicaron tecnicas de RLHF o DPO. Si se indica que la version anterior Yeeling v0.3 fue destilada en la familia compacta y que esta release usa el grafo compacto rojak v0.1. El runtime y los recursos de pronunciacion requieren almacenamiento adicional.

## Capacidades

- Sintesis de voz (texto a voz) a 24 kHz mono a partir de un grafo ONNX.
- Lectura de texto en ingles, malayo y mandarin, con soporte especifico para singlish, manglish y texto mezclado entre estos idiomas.
- Control de prosodia en la linea de comandos: pitch en semitonos, rango que escala el movimiento de tono y velocidad que acorta la lectura (parametros `--pitch`, `--range`, `--speed`).
- Streaming gestionado por separado en la demo de navegador.
- No se documentan capacidades de razonamiento, generacion de texto, codigo, vision, tool calling ni agentes: el modelo es exclusivamente TTS.
- No se documenta modo thinking ni procesamiento de audio de entrada.

## Casos de uso

- Lectura de avisos y mensajes en singlish o manglish: el modelo esta entrenado para mezclar ingles y malayo con vocabulario coloquial, por lo que puede locutar mensajes del estilo "Already close meh? Can wait lah." de forma natural para hablantes de Singapur y Malasia.
- Sistemas embebidos con memoria limitada: al ocupar el grafo ONNX menos de 1 MB, encaja en dispositivos con flash o RAM muy restringidos donde otros modelos TTS no caben.
- Atendimiento automatizado en comercios locales de Singapur y Malasia: puede locutar respuestas en malayo, mandarin o ingles segun el idioma del cliente, cubriendo los tres idiomas declarados.
- Prototipado rapido de interfaces de voz: la ejecucion local con `synth.py` y la demo de navegador permiten validar un flujo de TTS con pocas dependencias (Python, spaCy `en_core_web_sm` y ONNX Runtime).
- Generacion de locuciones para prototipos de videojuegos o aplicaciones: el control de pitch, rango y velocidad permite ajustar la prosodia de personajes sin reentrenar el modelo.
- Aplicaciones edge o de bajo consumo: la huella minima del grafo facilita despliegues en dispositivos embebidos o en contenedores con limite de almacenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una validacion interna de 60 pruebas de sintesis que produjeron salida finita, no silenciosa y por debajo de escala completa, con longitudes de demo iguales a las de la version compacta de origen; se indica expresamente que esas comprobaciones no establecen precision de pronunciacion, equivalencia perceptual ni velocidad especifica por dispositivo.

## Requisitos de hardware

- El grafo ONNX ocupa 987.449 bytes; el runtime y los recursos de pronunciacion requieren almacenamiento adicional (el tamano del repo figura como 0.0 GB).
- No se especifica VRAM ni RAM estimada. Dado el tamano del modelo, es previsible que pueda ejecutarse en CPU y en GPUs de consumo, aunque la informacion disponible no lo confirma.
- No se indican GPU recomendadas (A100, H100, RTX 4090, etc.) ni si cabe en consumer GPU.
- Opciones de despliegue documentadas: ejecucion local con `synth.py` (Python, spaCy `en_core_web_sm`, ONNX Runtime) y demo de navegador con streaming. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible: la informacion publicada no incluye modelos comparables de la misma categoria (TTS compacto ENE/SNG/Manglish) ni tablas de comparacion con alternativas.

## Limitaciones y advertencias

- La validacion reportada no establece precision de pronunciacion ni equivalencia perceptual con la version compacta de origen.
- No se han publicado benchmarks de calidad objetiva (MOS, WER, etc.) ni evaluaciones por idioma.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero no hay datos sobre errores de pronunciacion o insercion de artefactos en ciertos fonemas o codigos mezclados.
- La cobertura de idiomas se limita a ingles, malayo, mandarin y sus variantes coloquiales; no se documentan otros idiomas.
- Restricciones de licencia: el modelo se distribuye bajo Apache-2.0, con excepciones indicadas para recursos upstream (por ejemplo Wiktionary bajo CC BY-SA 4.0, fuentes canonesas bajo CC BY 4.0 y lexicones Hokkien). Hay que revisar `LICENSE` y `NOTICE` del repositorio de GitHub antes de redistribuir.
- El modelo es de version 0.1 y no se documentan garantias de estabilidad ni soporte continuado.
- El repositorio de Hugging Face figura con 0 descargas y 0 likes y un tamano de repo de 0.0 GB, por lo que el estado de los ficheros publicados conviene verificarlo directamente.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-fast-0.1
- Modelo base (v0.1): https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-v0.1/tree/7a5a11c3d56989e8aca3ce723d319623411c0901
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Pesos ONNX: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-fast-0.1/blob/main/kuih-tts-yeeling-rojak-1mb-fast-0.1.onnx
- Muestra de audio (preview): https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-fast-0.1/blob/main/samples/preview.wav
- Comparativa de audio: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-fast-0.1/blob/main/samples/comparison.wav
- Validacion: https://huggingface.co/Suarify/kuih-tts-yeeling-rojak-1mb-fast-0.1/blob/main/validation.json
