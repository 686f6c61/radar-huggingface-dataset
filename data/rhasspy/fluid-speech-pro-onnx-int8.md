# rhasspy/fluid-speech-pro-onnx-int8

## Resumen

Fluid Speech Pro (ONNX, int8, fast CPU kernels) es una compilacion optimizada del modelo de reconocimiento automatico del habla Fluid Speech Pro de FluidVoice, publicado por rhasspy (Open Home Foundation). Se trata de un modelo FastConformer-TDT de 0,6 mil millones de parametros construido sobre NVIDIA Parakeet TDT 0.6B v3 y Moondream Parakeet Ultra, que cubre 25 idiomas europeos y detecta el idioma a partir del audio. La version aqui descrita modifica unicamente los grafos ONNX para anadir el atributo `accuracy_level=4` a los nodos `MatMulNBits`, lo que permite a ONNX Runtime usar sus kernels int8 nativos en lugar de descomprimir los pesos a fp32 en cada llamada.

El cambio, aparentemente menor, produce una mejora de velocidad de aproximadamente 4x en CPU sin alterar los pesos (los ficheros `.onnx.data` son byte a byte identicos al modelo original) ni la calidad de transcripcion (WER identico del 4,7 % en comandos cortos). Es el modelo de voz a texto por defecto para ingles y otros idiomas europeos en wyoming-faster-whisper, lo que lo convierte en una pieza relevante para asistentes de voz locales y despliegues en hardware de bajo consumo como Raspberry Pi 5.

Su relevancia actual radica en que demuestra que ajustes de metadatos en el grafo ONNX pueden multiplicar el rendimiento en inferencia CPU, un escenario critico para asistentes de voz embebidos, domotica local y aplicaciones de privacidad donde no se puede depender de GPUs ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (transducer, encoder-decoder-joiner) |
| Parametros totales | 0,6B (600 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de ASR por utterance, no de contexto textual) |
| Tipos de cuantizacion | int8 (unica variante publicada en este repo) |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder, decoder, joiner / decoder_joint) con ficheros `.onnx.data`; tokens en `tokens.txt` y `vocab.txt` |

## Arquitectura y entrenamiento

El modelo es un FastConformer-TDT (Token-and-Duration Transducer) de 0,6B parametros. La arquitectura combina un encoder FastConformer (variante de Conformer con atencion subsampleada) con un decoder y un joiner que predicen simultaneamente tokens y duraciones, lo que acelera la decodificacion frente a transducers clasicos. Deriva de NVIDIA Parakeet TDT 0.6B v3 y de Moondream Parakeet Ultra, y FluidVoice lo ha adaptado para cubrir 25 idiomas europeos con deteccion automatica de idioma a partir del audio.

La modificacion de este repositorio es puramente de grafo: se anade `accuracy_level=4` a los 267 nodos `MatMulNBits` del encoder y a los 3 del joiner y del decoder/joiner combinado. Sin ese atributo, ONNX Runtime descomprime los pesos int8 y multiplica en fp32 en cada llamada; con el, emplea kernels int8. Los pesos no cambian. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 25 idiomas europeos con deteccion automatica del idioma.
- Transcripcion de comandos cortos y frases completas con decodificacion greedy.
- Ejecucion eficiente en CPU gracias a los kernels int8 (hasta 4x mas rapido que el int8 original).
- Integracion con sherpa-onnx y onnx-asr mediante grafos separados (encoder, decoder, joiner).
- Uso como backend por defecto en wyoming-faster-whisper con `--stt-library auto`.
- No soporta tool calling, agentes, vision ni audio generation; es exclusivamente un modelo de voz a texto.
- No dispone de modo thinking ni de capacidades multimodales mas alla del audio de entrada.

## Casos de uso

- Asistentes de voz locales: el modelo transcribe comandos en menos de 0,4 s en Raspberry Pi 5 (comando de 3 s), lo que permite interaccion por voz en tiempo real sin conexion a internet y con privacidad total.
- Domotica y Home Assistant: wyoming-faster-whisper lo usa automaticamente para ingles, aleman, espanol, frances, hungaro, italiano, neerlandes, polaco, portugues y rumano, facilitando el control por voz de dispositivos en el hogar.
- Subtitulado y transcripcion de reuniones: con 25 idiomas y deteccion automatica, puede transcribir audio multilingue en servidores CPU sin GPU dedicada.
- Atencion al cliente por voz en entornos con restricciones de privacidad: al ejecutarse en local con ONNX Runtime, evita enviar audio a servicios externos y cumple requisitos de proteccion de datos.
- Despliegue en dispositivos embebidos y edge computing: el consumo de memoria (~1 GB pico) y la velocidad en Raspberry Pi 5 lo hacen viable en hardware de bajo coste para kioscos, wearables o electrodomesticos.
- Investigacion en ASR multilingue: sirve como linea base int8 reproducible para comparar WER y latencia en 25 idiomas europeos con licencia CC BY 4.0.
- Pipelines de transcripcion por lotes en CPU: con sherpa-onnx y 4 hilos, procesa comandos de 2,6 s en 0,15 s en un Ryzen 9 5950X, adecuado para procesar grandes volumenes de audio sin GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card (4 hilos, decodificacion greedy, conjunto de benchmark de wyoming-faster-whisper):

| Escenario | int8 original | Este repositorio |
|---|---:|---:|
| Raspberry Pi 5, onnx-asr, comando de 3 s | 1,65 s | 0,38 s |
| Raspberry Pi 5, onnx-asr, frase de 9 s | 3,3 s | 1,09 s |
| x86 (Ryzen 9 5950X), sherpa-onnx, comando de 2,6 s | 0,51 s | 0,15 s |
| WER, 964 comandos cortos en 13 idiomas | 4,7 % | 4,7 % |
| WER, mismos comandos con ruido de cocina/cafe a 0 dB | 12,2 % | 12,3 % |

En Raspberry Pi 5 con sherpa-onnx queda a un 4-10 % de Parakeet TDT v2/v3 int8 (0,33 s frente a 0,30 s para un comando en ingles de 2,6 s), con un pico de memoria similar (~1 GB). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K no aplican a un modelo ASR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica (modelo CPU-first); pico de memoria RAM de aproximadamente 1 GB.
- GPU recomendadas: no disponibles; el modelo esta optimizado para CPU con kernels int8 de ONNX Runtime.
- Cabe en GPU consumer: si, aunque no es su objetivo; puede ejecutarse via ONNX Runtime con CUDA si se compila el runtime adecuado, pero no se documentan cifras.
- Opciones de despliegue: sherpa-onnx 1.13.5 o superior, onnx-asr con ONNX Runtime 1.23 o superior (1.22.0 falla con `MatMulNBits` de 8 bits), wyoming-faster-whisper con `--stt-library auto`.
- Latencia y throughput: 0,38 s para comando de 3 s en Raspberry Pi 5; 0,15 s para comando de 2,6 s en Ryzen 9 5950X con 4 hilos.
- Hardware validado: Raspberry Pi 5 y CPU x86 Ryzen 9 5950X.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| rhasspy/fluid-speech-pro-onnx-int8 (este) | 0,6B | 25 europeos | ONNX int8 | CC BY 4.0 | 4x mas rapido que el int8 original en CPU |
| FluidVoice-Labs/fluid-speech-pro-onnx (base) | 0,6B | 25 europeos | ONNX int8 | CC BY 4.0 | Mismo WER, ~4x mas lento en CPU |
| NVIDIA Parakeet TDT 0.6B v3 | 0,6B | no disponible en la informacion | NeMo / ONNX | no disponible | Base del modelo; referencia en sherpa-onnx |
| Moondream Parakeet Ultra | no disponible | no disponible | no disponible | no disponible | Base del modelo segun la model card |

## Limitaciones y advertencias

- Es exclusivamente un modelo ASR: no genera texto libre, no razona, no hace codigo ni soporta tool calling.
- El WER sube del 4,7 % al 12,3 % con ruido de cocina/cafe a 0 dB, lo que limita su uso en entornos ruidosos sin preprocesado.
- La cobertura linguistica se limita a 25 idiomas europeos; no soporta arabe, chino, japones, coreano ni idiomas africanos o indigenas.
- Requiere ONNX Runtime 1.23 o superior para onnx-asr; versiones anteriores fallan con `MatMulNBits` de 8 bits.
- La licencia CC BY 4.0 exige atribucion a FluidVoice, NVIDIA y Moondream; es compatible con uso comercial pero obliga a citar la autoria.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su adopcion en produccion es aun incipiente.
- No se documentan sesgos especificos por acento, edad o genero; el WER de 4,7 % se midio sobre 964 comandos cortos en 13 idiomas, no sobre habla espontanea.
- Al ser una modificacion de grafo, cualquier actualizacion del modelo base requerira regenerar los atributos `accuracy_level` para mantener la ventaja de velocidad.

## Enlaces

- Hugging Face: https://huggingface.co/rhasspy/fluid-speech-pro-onnx-int8
- Modelo base en Hugging Face: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro-onnx
- Model card original de Fluid Speech Pro: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro
- NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Moondream Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra
- wyoming-faster-whisper (Open Home Foundation): https://github.com/OHF-Voice/wyoming-faster-whisper
- FluidVoice: https://fluidvoice.com
