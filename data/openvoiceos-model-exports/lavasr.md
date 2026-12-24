# OpenVoiceOS-Model-Exports/lavasr

## Resumen

LavaSR es un modelo de superresolucion de audio (extensions de banda) especializado en voz, disenado para elevar la frecuencia de muestreo de grabaciones de habla hasta 48 kHz. El original lo desarrolla Yatharth Sharma, y esta ficha corresponde a la exportacion ONNX realizada por OpenVoiceOS-Model-Exports para el motor `lavasr` de la libreria `audiosronnx`. El repo ocupa unos 0,1 GB y contiene tres grafos ONNX con los pesos en float32.

El modelo resuelve un problema concreto de procesado de voz: recuperar el contenido espectral por encima de 8 kHz que se pierde en grabaciones de banda estrecha (telefonia, VoIP, audio historico o datasets de ASR de 8-16 kHz). La arquitectura combina un backbone que opera sobre un espectrograma mel de 80 bandas con una cabeza espectral (inspirada en Vocos) que reconstruye la parte real e imaginaria de un STFT de 2048 puntos, mas un denoiser opcional basado en UL-UNAS.

Es relevante ahora porque la exportacion a ONNX y float32 permite ejecutar la mejora en entornos de produccion sin PyTorch, con un peso total de apenas 57 MB entre los tres grafos. Es especialmente util para pipelines de reconocimiento de voz y sintesis que necesitan normalizar audio de distintas procedencias a 48 kHz antes de alimentar modelos de habla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone neuronal sobre mel-spectrogram + cabeza espectral estilo Vocos (STFT-iSTFT) + denoiser UL-UNAS opcional |
| Parametros totales | No disponible (tamano de pesos: 57,1 MB en float32; backbone 51,8 MB, spec_head 4,2 MB, denoiser_core 1,2 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de audio); procesa la totalidad del clip en frames |
| Tipos de cuantizacion | float32 (unica precision distribuida) |
| Idiomas soportados | No disponibles (el modelo procesa audio, no texto; depende del idioma de la voz de entrada) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17): `backbone.onnx`, `spec_head.onnx`, `denoiser_core.onnx` |

## Arquitectura y entrenamiento

El modelo se divide en tres grafos ONNX independientes. El `backbone.onnx` recibe un mel-spectrogram de 80 bandas (`[batch, 80, frames]`) y produce un vector latente de 512 dimensiones por frame (`[batch, frames, 512]`). El `spec_head.onnx` transforma ese latente en las componentes real e imaginaria de un STFT de 1025 bins (`[batch, 1025, frames]`), es decir, la mitad de un STFT de 2048 puntos, coherente con la transformada de 2048 puntos con hop 512 a 48 kHz. La magnitud de `spec_head` se recorta a 1e3 siguiendo el comportamiento del modelo original. La reconstruccion de la onda se hace con la iSTFT de `real + 1j * imag`.

El denoiser `denoiser_core.onnx`, de 1,2 MB, opera a 16 kHz sobre el STFT de 512 puntos con hop 256 y partes real e imaginaria (`[1, 2, frames, 257]`); se ejecuta sobre el clip completo de una sola pasada. La arquitectura del denoiser es UL-UNAS (MIT) y la del enhancer es Vocos (MIT). El preprocesado del enhancer usa un mel logaritmico de 80 bandas de 0 a 8000 Hz con filterbank de 44,1 kHz y suelo de 1e-5.

La exportacion se genera con `conversion/export_lavasr.py` de `audiosronnx`, que divide el checkpoint upstream en tres grafos y valida cada uno frente a su modulo PyTorch con entrada aleatoria, comparando el error relativo el pico de salida con umbral 1e-3. La model card no aporta detalles sobre el dataset de entrenamiento (numero de tokens/horas, composicion, uso de RLHF/DPO o perdidas de entrenamiento). No consta informacion sobre el entrenamiento.

## Capacidades

- Superresolucion de audio: extension de banda de voz hasta 48 kHz desde entradas de menor frecuencia de muestreo.
- Reconstruccion de contenido espectral por encima de 8 kHz, mediante prediccion de partes real e imaginaria del STFT.
- Denoising opcional de la senal a 16 kHz antes o despues de la extension de banda, segun el flujo de `audiosronnx`.
- Procesamiento audio-to-audio en lote: los grafos admiten dimension de batch en backbone y spec_head.
- Inferencia en ONNX Runtime sin dependencia de PyTorch.
- No incluye capacidades de texto, razonamiento, codigo, vision, tool calling ni agentes.
- No dispone de modo de pensamiento ni de capacidades multilingues en el sentido de texto.

## Casos de uso

- Normalizacion de audio en pipelines de ASR: convertir grabaciones telefonicas (8 kHz) o de microfono (16 kHz) a 48 kHz de forma consistente antes de alimentar un sistema de reconocimiento de voz, garantizando que todos los audios entran con la misma frecuencia de muestreo.
- Mejora de audios historicos o archivisticos: aplicar el denoiser y la extension de banda a grabaciones de voz degradadas para mejorar inteligibilidad y calidad subjetiva.
- Preprocesado para modelos TTS: preparar muestras de referencia de habla a 48 kHz, lo que mejora la fidelidad de sistemas de sintesis que entrenan o condicionan con audio de bancos de voz.
- Restauracion de llamadas y grabaciones VoIP: en un servicio de atencion al cliente, pasar las grabaciones de 8 kHz por el modelo para obtener un audio mas claro antes de almacenarlo o de alimentar modelos de analisis.
- Integracion en asistentes de voz embebidos: al ser ONNX de 57 MB en float32, cabe en dispositivos con poca memoria (Raspberry Pi, moviles, edge) y puede ejecutarse mediante ONNX Runtime sin GPU.
- Validacion de calidad de audio en herramientas de produccion: usar el modelo como paso previo en cadenas de procesado de podcasts o grabaciones de campo para homogeneizar la banda de frecuencia.
- Generacion de datasets aumentados: partir de audio de baja tasa y generar versiones de 48 kHz para entrenar modelos de habla que esperan entradas de banda completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card unicamente menciona la validacion de la exportacion: los tres grafos se comparan frente a sus modulos PyTorch correspondientes con entrada aleatoria, y la exportacion falla si el error maximo relativo al pico de salida supera 1e-3 (el denoiser se valida a 1, 64 y 1876 frames).

## Requisitos de hardware

- VRAM estimada para inferencia: 57 MB de pesos en float32; el pico de memoria depende de la longitud del clip (los tensores de `spec_head` son `[batch, 1025, frames]` en float32, es decir, ~4 KB por frame y batch).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; modelos como RTX 4090, A100 o H100 son mas que suficientes, ya que el cuello de botella es el audio, no el modelo.
- Cabe en GPU consumer: si, cualquier GPU consumer moderna; tambien cabe en CPU sin problemas por el tamano reducido.
- Opciones de despliegue: ONNX Runtime (via `audiosronnx`), con soporte para CPU y GPU; no se distribuye en formato GGUF, vLLM ni Ollama.
- Latencia y throughput estimados: no disponibles en la documentacion; al ser un modelo de 57 MB, se espera inferencia muy rapida, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tasa | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LavaSR (ONNX, este repo) | 57 MB en float32 (backbone + spec_head + denoiser) | Audio hasta 48 kHz, sin limite fijo de frames | Apache-2.0 | ONNX en HF, motor `audiosronnx` | Exportacion de YatharthS/LavaSR, incluye denoiser UL-UNAS |
| YatharthS/LavaSR (original) | No disponible en la informacion | Audio hasta 48 kHz | Apache-2.0 | PyTorch en HF | Modelo base del que deriva esta exportacion |
| no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos de superresolucion en la informacion proporcionada |

No se dispone de benchmarks comparativos publicados para establecer una comparativa de rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo esta especializado en voz; no se garantiza calidad en musica, sonidos ambientales u otros tipos de audio.
- No se han publicado datos de entrenamiento ni evaluacion de sesgos; el rendimiento puede degradarse en idiomas o acentos poco representados en el dataset original.
- Riesgo de artefactos o contenido espectral inventado en frecuencias por encima de las presentes en la entrada original, especialmente en audios muy degradados.
- El denoiser se ejecuta sobre el clip completo de una sola pasada, lo que puede implicar un uso de memoria proporcional a la duracion del audio y limitar el procesado de clips muy largos.
- La magnitud de `spec_head` se recorta a 1e3, lo que puede atenuar picos extremos en la reconstruccion.
- No se proporcionan metricas objetivas (PESQ, STOI, SI-SDR) en la model card; la validacion de la exportacion solo garantiza equivalencia numerica con PyTorch.
- La precision es unicamente float32; no hay versiones cuantizadas (int8, fp16) publicadas en este repo.
- El repo tiene 0 descargas y 0 likes, sin evidencia de uso en produccion; conviene validar el modelo en el caso de uso concreto antes de adoptarlo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las dependencias de arquitectura (Vocos y UL-UNAS) son MIT y deben respetarse sus avisos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/lavasr
- Modelo base: https://huggingface.co/YatharthS/LavaSR
- Repositorio original LavaSR (codigo): https://github.com/ysharma3501/LavaSR
- Libreria audiosronnx: https://github.com/TigreGotico/audiosronnx
- Script de exportacion: https://github.com/TigreGotico/audiosronnx/blob/dev/conversion/export_lavasr.py
- Arquitectura Vocos: https://github.com/gemelo-ai/vocos
- Arquitectura UL-UNAS: https://github.com/Xiaobin-Rong/ul-unas
