# Phoonnx/vocoders-coqui-ljspeech-hifigan-v2

## Resumen

Phoonnx/vocoders-coqui-ljspeech-hifigan-v2 es un vocoder HiFi-GAN empaquetado en formato ONNX por el proyecto Phoonnx, derivado del modelo original de Coqui TTS (release v0.6.1). No es un modelo de lenguaje ni un TTS completo: es la etapa final de sintesis que convierte espectrogramas en forma de onda de audio. Su funcion es generar la senal acustica a partir de las representaciones mel que produce un modelo acustico como FastPitch.

El modelo esta pensado para integrarse en la libreria phoonnx (Python y OVOS), que lo descarga automaticamente junto con las voces que lo utilizan, de modo que el usuario final no necesita gestionarlo por separado. En el indice de voces de phoonnx, este vocoder se empareja con el modelo acustico fastpitch-en_us-ljspeech-gruut para sintesis en ingles estadounidense.

Su relevancia es practica: permite ejecutar un pipeline TTS completo en ONNX Runtime, lo que facilita el despliegue en entornos sin PyTorch, incluidos dispositivos de borde. El repositorio tiene un tamano declarado de 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HiFi-GAN (vocoder generativo, familia de la coleccion Vocoders de Phoonnx) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (el repo se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en-US (idioma de las voces que lo usan) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card identifica el modelo como un vocoder HiFi-GAN de Coqui, empaquetado para phoonnx. HiFi-GAN es una red generativa adversarial que transforma espectrogramas mel en audio de alta fidelidad mediante un generador con bloques de upsampling y discriminadores multiperiodo y multiescala durante el entrenamiento. El modelo original forma parte del paquete tts_models--en--ljspeech--fast_pitch de Coqui TTS v0.6.1, entrenado sobre el corpus LJSpeech (ingles estadounidense, voz femenina unica).

No se dispone de informacion detallada sobre el numero de tokens, la composicion exacta del dataset, el regimen de entrenamiento (RLHF/DPO no aplica a un vocoder) ni innovaciones adicionales mas alla de la propia arquitectura HiFi-GAN. El empaquetado en ONNX es la aportacion de Phoonnx: permite inferencia sin dependencia de PyTorch y facilita su uso en OVOS y en pipelines de Python.

## Capacidades

- Conversion de espectrogramas mel en forma de onda de audio (sintesis de voz).
- Integracion directa con el modelo acustico fastpitch-en_us-ljspeech-gruut dentro del indice de voces de phoonnx.
- Ejecucion en ONNX Runtime, sin necesidad de PyTorch en tiempo de inferencia.
- Descarga y uso automaticos a traves de la libreria phoonnx; no requiere un paso de configuracion propio.
- Soporte en Python y en el asistente OVOS.
- Normalizacion de texto y fonemizacion delegadas en el proyecto scriptconv (fuera del vocoder).
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades distintas del audio.

## Casos de uso

- Sintesis de voz en asistentes OVOS: el vocoder se descarga junto con la voz fastpitch y genera el audio final de las respuestas del asistente sin intervencion manual.
- Pipeline TTS en Python sin PyTorch: al estar en ONNX, se puede desplegar en entornos donde instalar PyTorch no es viable (contenedores minimos, sistemas embebidos).
- Generacion de audio para lectura de textos en ingles estadounidense: combinado con fastpitch-en_us-ljspeech-gruut, produce locuciones a partir de texto normalizado.
- Prototipado de interfaces de voz: permite construir demos de TTS en ingles con un stack ligero y reproducible.
- Integracion en aplicaciones de accesibilidad: lectura de contenido en voz alta en ingles con un pipeline ONNX de bajo peso.
- Evaluacion de vocoders en investigacion: sirve como referencia HiFi-GAN preentrenada para comparar calidad perceptual frente a otros vocoders de la coleccion Phoonnx.
- Despliegue en dispositivos de borde: la ausencia de dependencia de PyTorch y el formato ONNX facilitan la ejecucion en hardware con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un vocoder HiFi-GAN de tamano reducido, la huella es baja, pero no se documentan cifras.
- GPU recomendadas: no disponibles. Cualquier GPU compatible con ONNX Runtime (CUDA o CPU) puede ejecutarlo.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano tipico de un vocoder HiFi-GAN, aunque no se confirma con datos.
- Opciones de despliegue: ONNX Runtime (via phoonnx); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un vocoder.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vocoders-coqui-ljspeech-hifigan-v2 | Vocoder HiFi-GAN | ONNX | en-US | Apache 2.0 | Hugging Face (Phoonnx) |
| Vocoders de la coleccion Phoonnx | Vocoder | ONNX | segun voz | Apache 2.0 (segun upstream) | Hugging Face (Phoonnx) |
| HiFi-GAN original de Coqui TTS | Vocoder HiFi-GAN | PyTorch | en-US | Apache 2.0 | GitHub coqui-ai/TTS |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo genera audio en ingles estadounidense, limitado por las voces con las que se empareja.
- No es un TTS autonomo: requiere un modelo acustico (FastPitch) que produzca los espectrogramas de entrada.
- No se documentan sesgos especificos; al derivar de LJSpeech (una unica voz femenina), la diversidad de voces es nula.
- Riesgo de artefactos acusticos inherente a los vocoders generativos; no se han publicado evaluaciones de calidad (MOS) en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la declaracion de licencia del upstream en Coqui TTS antes de produccion.
- El repositorio no registra descargas ni likes, y no hay evidencia de validacion por parte de la comunidad.
- El campo de idiomas del repo figura como no disponible; el unico idioma documentado es el de las voces asociadas (en-US).

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vocoders-coqui-ljspeech-hifigan-v2
- Upstream (Coqui TTS v0.6.1): https://github.com/coqui-ai/TTS/releases/download/v0.6.1_models/tts_models--en--ljspeech--fast_pitch.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Vocoders: https://huggingface.co/collections/Phoonnx/vocoders-6af8eab202014765d7fce3c9
- Voz asociada fastpitch-en_us-ljspeech-gruut: https://huggingface.co/Phoonnx/fastpitch-en_us-ljspeech-gruut
