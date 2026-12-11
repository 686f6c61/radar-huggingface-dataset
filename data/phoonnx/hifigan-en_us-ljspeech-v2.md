# Phoonnx/hifigan-en_us-ljspeech-v2

## Resumen

hifigan-en_us-ljspeech-v2 es un vocoder neuronal HiFi-GAN empaquetado en formato ONNX por Phoonnx para su uso dentro de la biblioteca de sintesis de voz phoonnx. El modelo original procede de Coqui (Coqui TTS, version 0.6.1) y forma parte del sistema `tts_models--en--ljspeech--fast_pitch`, donde actua como la etapa final del pipeline: convierte los espectrogramas generados por el modelo acustico FastPitch en forma de onda de audio. No es un modelo de texto a voz autonomo, sino un componente de sintesis voca.

Su funcion es la de un vocoder condicionado por mel-espectrogramas, entrenado sobre el corpus LJSpeech en ingles estadounidense. Al estar empaquetado en ONNX, se puede ejecutar sin las dependencias pesadas del framework original de Coqui y se integra de forma nativa en phoonnx, que lo descarga automaticamente junto con las voces compatibles (en concreto, `fastpitch-en_us-ljspeech-gruut`).

La relevancia actual es practica: permite montar un pipeline TTS completo en ingles en entornos ligeros (Python u OVOS) con pesos ONNX y licencia Apache 2.0, sin necesidad de GPU dedicada ni de servicios en la nube. El repositorio es de tamano minimo (0.0 GB reportados) y no tiene descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HiFi-GAN (vocoder neuronal generativo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada por espectrograma) |
| Tipos de cuantizacion | no disponible (pesos ONNX empaquetados) |
| Idiomas soportados | en-US |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

HiFi-GAN es un vocoder generativo basado en redes convolucionales que transforma mel-espectrogramas en audio de alta fidelidad. Emplea un generador con bloques de convolucion transpuesta y discriminadores multiperiodo y multiescala durante el entrenamiento, disenados para capturar estructura periodica de la senal y mejorar la calidad perceptual. La model card no detalla el numero de parametros, la configuracion exacta de capas ni la variante concreta (V1, V2 o V3) del vocoder empaquetado.

El modelo se entreno originalmente sobre LJSpeech, un corpus de audio en ingles estadounidense de una unica hablante, con aproximadamente 24 horas de locucion. Esta version es un reempaquetado: Phoonnx exporta los pesos de Coqui TTS v0.6.1 a ONNX para su ejecucion en su propio runtime. No se documenta en la model card ningun proceso de RLHF, DPO ni ajuste adicional; tampoco se especifican detalles sobre el dataset mas alla del corpus de origen.

## Capacidades

- Sintesis de forma de onda a partir de mel-espectrogramas (vocoder), no genera texto ni interpreta texto directamente.
- Produccion de audio de voz en ingles estadounidense condicionado por la salida de un modelo acustico FastPitch.
- Integracion en pipelines TTS completos mediante phoonnx, que lo descarga y empareja automaticamente con las voces compatibles.
- Ejecucion en formato ONNX, lo que permite inferencia con el runtime de ONNX sin dependencias del framework de Coqui.
- Uso en Python y en OVOS a traves de las bibliotecas de Phoonnx.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso.
- No soporta vision, audio de entrada ni otras modalidades.

## Casos de uso

- Sintesis de voz en ingles para asistentes locales: se usa como etapa final de un pipeline FastPitch + HiFi-GAN para generar audio hablado en ingles estadounidense en dispositivos sin GPU, aprovechando el formato ONNX y el tamano reducido del repositorio.
- Integracion en OVOS (Open Voice OS): phoonnx lo descarga automaticamente al instalar la voz `fastpitch-en_us-ljspeech-gruut`, de modo que el vocoder queda operativo sin configuracion manual adicional para asistentes de voz de codigo abierto.
- Generacion de audiolibros y locuciones en ingles: el modelo convierte espectrogramas en audio de forma rapida y con licencia Apache 2.0, lo que permite uso comercial en la produccion de contenido narrado en ingles.
- Prototipado de sistemas TTS en Python: al ser un componente ONNX independiente, se puede insertar en scripts de experimentacion para comparar vocoders o evaluar la calidad de la etapa acustica sin reentrenar el pipeline completo.
- Accesibilidad y lectura de textos en ingles: se puede desplegar en aplicaciones de lectura por voz para personas con discapacidad visual, ejecutandose en local y sin enviar datos a servicios externos.
- Evaluacion y benchmarking de vocoders: sirve como referencia de calidad base (HiFi-GAN sobre LJSpeech) frente a otros vocoders empaquetados en la coleccion de Phoonnx, como punto de comparacion en pruebas de fidelidad perceptual.
- Sistemas embebidos y edge computing: el formato ONNX y la ausencia de dependencias pesadas permiten ejecutarlo en entornos con recursos limitados, siempre que se disponga del modelo acustico que genere los espectrogramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; al ser un vocoder HiFi-GAN de tamano reducido y en formato ONNX, es esperable que quepa en GPUs de gama baja e incluso en CPU, aunque no se aportan cifras oficiales.
- GPU recomendadas: no disponible. Por la naturaleza del modelo, no requiere GPU dedicada; puede ejecutarse en CPU.
- Compatibilidad con GPU de consumo: no se especifica, pero el formato ONNX y el tamano del repositorio (0.0 GB reportados) sugieren que es viable en hardware de consumo.
- Opciones de despliegue: runtime ONNX a traves de phoonnx; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un vocoder).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| hifigan-en_us-ljspeech-v2 (este) | Vocoder HiFi-GAN | no disponible | no aplica | Apache 2.0 | ONNX |
| Otros vocoders de la coleccion Phoonnx | Vocoder | no disponible | no aplica | variable | ONNX |
| HiFi-GAN original (Coqui TTS) | Vocoder HiFi-GAN | no disponible | no aplica | Apache 2.0 | Checkpoint PyTorch |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo genera voz en ingles estadounidense; no soporta otros idiomas ni acentos.
- Depende de un modelo acustico externo (FastPitch) para producir audio; no funciona de forma autonoma con texto de entrada.
- Entrenado sobre LJSpeech, con una unica hablante, por lo que la diversidad vocal es nula y puede reproducir sesgos de prosodia y timbre de esa locutora.
- Riesgo de artefactos y ruido en la sintesis ante espectrogramas fuera de distribucion o de baja calidad.
- No se documentan limitaciones especificas de contexto ni de longitud de audio maximo.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la procedencia y los terminos del modelo original de Coqui TTS antes de desplegarlo en produccion.
- No hay datos publicados de benchmarks, latencia ni requisitos de hardware, lo que dificulta la planificacion de capacidad en produccion.
- El repositorio no registra descargas ni likes, lo que limita la evidencia de uso en la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/hifigan-en_us-ljspeech-v2
- Coleccion de vocoders de Phoonnx: https://huggingface.co/collections/Phoonnx/vocoders-6af8eab202014765d7fce3c9
- Modelo acustico compatible: https://huggingface.co/Phoonnx/fastpitch-en_us-ljspeech-gruut
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Modelo original de Coqui TTS: https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--en--ljspeech--fast_pitch.zip
