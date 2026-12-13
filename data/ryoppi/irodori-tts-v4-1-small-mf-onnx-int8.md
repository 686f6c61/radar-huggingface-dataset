# Ryoppi/Irodori-TTS-v4.1-Small-MF-ONNX-int8

## Resumen

Irodori-TTS v4.1 Small MF ONNX int8 es una conversion a formato ONNX Runtime del modelo de sintesis de voz Irodori-TTS v4.1 Small (MeanFlow) desarrollado por Chihiro Arata (Aratako). El artefacto lo publica el usuario Ryoppi con el objetivo de ejecutar sintesis de voz japonesa directamente en dispositivos Android sobre CPU, sin aceleracion por GPU ni servicios en la nube. Se trata, por tanto, de un artefacto de despliegue y no de nuevos pesos: los pesos subyacentes provienen del modelo original y la cuantizacion se limita a dos componentes.

El modelo original es un TTS basado en flow matching con control de estilo mediante emojis, disenado especificamente para japones. La variante "Small MF" emplea el esquema MeanFlow, una formulacion que reduce el numero de pasos de muestreo necesarios para generar audio. El repositorio ocupa 2,1 GB e incluye el codificador de texto, el paso del DiT, el predictor de duracion, el decodificador DACVAE y el codificador de hablante, ademas de un tokenizer y un manifiesto con digests SHA-256.

Su relevancia practica reside en el rendimiento medido en hardware movil: la cuantizacion int8 reduce el tiempo de sintesis de una frase de 4,9 segundos de 13,7 s a 8,2 s en un Galaxy Z Fold6, y de 40,7 s a 20,9 s en un Android TV box, con una reduccion de memoria pico de aproximadamente 700 MB en ambos casos. Es un caso representativo de optimizacion de TTS para inferencia en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS flow matching (MeanFlow) con DiT, encoder ModernBERT-ja-310m y codec Semantic-DACVAE-Japanese-32dim |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica (QInt8 sobre MatMul y Gemm con MatMulConstBOnly) en text_encoder y dit_step; float32 en duration, context_kv, dacvae_decode y speaker_encoder; opcional Q8_0-style en dacvae_decode_q8.okq8 |
| Idiomas soportados | japones (ja) |
| Licencia | other (componentes MIT, Apache 2.0 y DAC MIT segun LICENSES/ y THIRD_PARTY_NOTICES.md; la cuantizacion de este repo se declara MIT) |
| Formato de pesos | ONNX (int8 y float32), tokenizer y config.json; decodificador ligero binario cifrado |

## Arquitectura y entrenamiento

El modelo subyacente es un TTS de flow matching con control de estilo por emojis. La variante MeanFlow reduce los pasos de muestreo: las mediciones publicadas emplean 4 pasos para una frase de 4,9 segundos. La pila incluye un codificador de texto basado en ModernBERT-ja-310m, un modulo DiT que ejecuta el paso de flow matching, un predictor de duracion, un codificador de hablante y un decodificador DACVAE adaptado al japones (Semantic-DACVAE-Japanese-32dim) que genera audio a 48 kHz.

Este repositorio no reentrena nada: aplica cuantizacion dinamica de ONNX Runtime unicamente a text_encoder y dit_step, con `QuantType.QInt8` y `op_types_to_quantize=["MatMul", "Gemm"]`. El decodificador se mantiene en float32 porque cuantizar sus convoluciones resulto tres veces mas lento en CPU y degradaba la calidad hasta una relacion senal-ruido de 21 dB. Ademas, incluye un decodificador ligero alternativo (`voice_decoder_a.bin`) destilado por conocimiento desde el DACVAE original, con arquitectura Vocos (ConvNeXt con cabeza de STFT inversa), 512 dimensiones, 1536 intermedias, 8 capas y 15,7 M de parametros en float32. Ese fichero esta cifrado y solo es cargable por la aplicacion UltraAlarm.

## Capacidades

- Sintesis de voz en japones a partir de texto, con salida a 48 kHz mediante el decodificador DACVAE.
- Control de estilo mediante emojis, heredado del modelo original Irodori-TTS.
- Prediccion de duracion explicita, lo que permite controlar la longitud de la locucion.
- Codificacion de hablante, lo que habilita el uso de voces de referencia.
- Inferencia en CPU sin GPU, optimizada para ONNX Runtime en Android.
- Generacion en 4 pasos de muestreo gracias al esquema MeanFlow.
- No soporta tool calling, function calling, agentes, vision ni audio de entrada; es exclusivamente text-to-speech.

## Casos de uso

- Alarmas y avisos por voz en aplicaciones Android: el propio autor indica que UltraAlarm lo usa para sus avisos de despertador; la latencia de 8,2 s en un Galaxy Z Fold6 para una frase de 4,9 s es aceptable para avisos pregrabados o generados con antelacion.
- Sintesis offline en dispositivos sin conectividad: al ejecutarse sobre ONNX Runtime en CPU, funciona sin red y sin enviar texto a servidores externos, lo que simplifica el cumplimiento de privacidad.
- Lectura de notificaciones y accesibilidad: el modelo puede convertir texto de notificaciones en voz japonesa en el propio terminal, con un consumo de memoria pico de aproximadamente 1,3 GB en el dispositivo medido.
- Cajas de television y dispositivos de bajo consumo: en el Android TV box KTC la sintesis tarda 20,9 s con 1009 MB de pico, viable para locuciones no interactivas o generadas en segundo plano.
- Prototipado de interfaces de voz en japones: investigadores pueden evaluar el pipeline completo (text encoder, DiT, duracion, codec) sin infraestructura GPU, usando los ficheros float32 e int8 incluidos.
- Generacion por lotes en el borde con el decodificador ligero: el decodificador destilado es unas 40 veces mas rapido que `dacvae_decode.onnx` en el TV box (de 10,1 s a 0,24 s para 6 s de audio) con 178 MB de pico, aunque esta cifrado y restringido a la app UltraAlarm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje. Las unicas metricas publicadas son de latencia, memoria y calidad de audio:

| Metrica | float32 | int8 (este repo) |
|---|---|---|
| Galaxy Z Fold6, frase de 4,9 s, 4 pasos, CPU, 4 hilos | 13,7 s, pico 2012 MB | 8,2 s, pico 1317 MB |
| Android TV box KTC, misma prueba | 40,7 s, pico 1708 MB | 20,9 s, pico 1009 MB |
| Decodificador ligero vs DACVAE en TV box (6 s de audio) | 10,1 s (DACVAE) | 0,24 s (ligero), pico 178 MB |
| CER Whisper en frases retenidas | 1,9 % (teacher DACVAE) | 2,8 % (decodificador ligero) |

La distancia log-mel L1 entre la salida int8 y float32 se situa entre 0,44 y 0,71, mientras que cambiar la semilla de ruido en float32 produce 2,3 a 2,7, lo que indica que la cuantizacion introduce menos variacion que el propio muestreo estocastico. Las transcripciones Whisper de la salida int8 coincidieron con el texto de entrada.

## Requisitos de hardware

- VRAM: no aplica; la inferencia esta pensada para CPU. La memoria RAM pico medida es de 1317 MB en un Galaxy Z Fold6 y 1009 MB en un Android TV box.
- GPU recomendadas: no se requieren ni se documentan; el artefacto esta orientado a ONNX Runtime en CPU Android.
- GPU de consumo: irrelevante para este artefacto; en un PC se podria ejecutar con ONNX Runtime en CPU, pero no hay mediciones publicadas.
- Despliegue: ONNX Runtime (incluido en Android), con los ficheros `text_encoder_int8.onnx`, `dit_step_int8.onnx`, `duration.onnx`, `context_kv.onnx`, `dacvae_decode.onnx` y `speaker_encoder.onnx`. El decodificador opcional `dacvae_decode_q8.okq8` requiere el runtime okq8. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un TTS.
- Latencia y throughput: 8,2 s para 4,9 s de audio en un Galaxy Z Fold6 y 20,9 s en un TV box, con 4 hilos de CPU y 4 pasos de muestreo.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Irodori-TTS v4.1 Small MF ONNX int8 (este) | TTS flow matching con codec DACVAE | ja | ONNX int8/float32 | other (componentes MIT y Apache 2.0) | Optimizado para CPU Android; latencia medida en movil |
| Aratako/Irodori-TTS-v4.1-Small-MF | TTS flow matching | ja | safetensors (presumible, no confirmado) | MIT segun la model card del autor | Modelo original sin cuantizar; requiere mas recursos |
| Aratako/Irodori-TTS-500M-v3 | TTS flow matching con control por emojis | ja | no disponible | no disponible | Version anterior de mayor tamano citada en la bibliografia |
| raratu/Onsei-iOS-Models | Exportacion ONNX del mismo modelo | ja | ONNX | no disponible | Fuente directa de la conversion; orientada a iOS |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones; no hay capacidades multilingues documentadas.
- La licencia es "other" y cada componente mantiene su propia licencia (MIT para pesos Irodori-TTS, encoder ModernBERT-ja-310m y codigo de conversion; Apache 2.0 para los pesos e implementacion DACVAE de Meta; MIT para Descript DAC y Vocos). Es necesario revisar LICENSES/ y THIRD_PARTY_NOTICES.md antes de un uso comercial.
- El decodificador ligero `voice_decoder_a.bin` esta cifrado y solo es cargable por la aplicacion UltraAlarm; no es utilizable fuera de ella.
- El decodificador principal se mantiene en float32 porque la cuantizacion de sus convoluciones degrada la calidad (SNR de 21 dB) y triplica la latencia en CPU.
- La calidad del decodificador ligero es inferior a la del decodificador original: CER de 2,8 % frente a 1,9 %, con diferencias mayoritariamente ortograficas.
- No se anade marca de agua al audio generado; las aplicaciones deben divulgar que la voz es sintetica.
- Riesgo de suplantacion de voz: la model card original pide no clonar voces sin consentimiento explicito, no crear deepfakes enganosos y asumir la responsabilidad legal del uso.
- El texto de entrada puede producir por coincidencia una voz similar a una persona real.
- No hay datos publicados sobre sesgos, robustez ante entradas adversarias ni comportamiento con textos muy largos.
- El autor de esta conversion no esta afiliado ni respaldado por los autores originales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ryoppi/Irodori-TTS-v4.1-Small-MF-ONNX-int8
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small-MF
- Variante Small: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Exportacion ONNX de origen: https://huggingface.co/raratu/Onsei-iOS-Models
- Codec: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Codigo: https://github.com/Aratako/Irodori-TTS
- Arquitectura del decodificador ligero (Vocos): https://github.com/gemelo-ai/vocos
- Citacion del modelo original: https://huggingface.co/Aratako/Irodori-TTS-500M-v3
