# Ryoppi/Irodori-TTS-v4.1-Small-MF-ONNX-int8

## Resumen

Irodori-TTS v4.1 Small-MF ONNX int8 es un paquete de artefactos de inferencia derivados del modelo de síntesis de voz en japonés Irodori-TTS v4.1 Small (MeanFlow), desarrollado originalmente por Aratako. Este repositorio, publicado por Ryoppi, no contiene pesos nuevos: es una exportación a ONNX Runtime con cuantización dinámica int8 de dos componentes (el codificador de texto y el paso del DiT) pensada para ejecución en CPU de dispositivos Android, como el altavoz de despertador de la aplicación UltraAlarm.

El modelo resuelve la síntesis de voz japonesa totalmente en el dispositivo, sin depender de la nube, con un tamaño de repositorio de 2,1 GB y un pipeline de text-to-speech. La cuantización reduce el tiempo de inferencia de una frase de 4,9 segundos de 13,7 s a 8,2 s en un Galaxy Z Fold6, y de 40,7 s a 20,9 s en un Android TV box, con una reducción de memoria pico de aproximadamente 2000 MB a 1300 MB en el terminal de Samsung.

Su relevancia actual radica en que demuestra una ruta práctica de despliegue de TTS neuronal en hardware móvil de gama media mediante ONNX Runtime, incluyendo decodificadores alternativos (uno destilado por conocimiento y otro rápido a 24 kHz) para reducir la latencia del decodificador de audio, que es el cuello de botella habitual en estos pipelines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal con codificador de texto (ModernBERT-ja-310m), DiT con MeanFlow y decodificador DACVAE semántico (32 dimensiones) |
| Parametros totales | no disponible (el decodificador ligero destilado tiene 15,7 M de parámetros; el resto no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámica (QInt8 en operadores MatMul y Gemm) para `text_encoder` y `dit_step`; float32 para el resto; decodificador opcional `dacvae_decode_q8.okq8` con bloques Q8_0 |
| Idiomas soportados | japonés (ja) |
| Licencia | other (componentes con MIT y Apache 2.0; la cuantización de este repositorio se publica bajo MIT) |
| Formato de pesos | ONNX (int8 y float32), más un archivo `.okq8` y un binario cifrado `voice_decoder_a.bin` |

## Arquitectura y entrenamiento

El pipeline combina un codificador de texto basado en ModernBERT-ja-310m, un módulo DiT con formulación MeanFlow que genera latentes de 32 dimensiones a partir del texto, y un decodificador Semantic-DACVAE-Japanese-32dim que convierte esos latentes en audio a 48 kHz. La exportación a ONNX se realizó con `quantize_dynamic` de ONNX Runtime sobre los operadores MatMul y Gemm de `text_encoder` y `dit_step`; el decodificador se mantuvo en float32 porque cuantizar sus convoluciones resultaba tres veces más lento en CPU y degradaba la calidad (SNR de 21 dB).

El repositorio incluye además dos decodificadores alternativos. El primero, `voice_decoder_a.bin`, es un estudiante destilado por conocimiento con arquitectura Vocos (backbone ConvNeXt con cabeza de STFT inversa, 512 de dimensión, 1536 intermedio, 8 capas, 15,7 M de parámetros), entrenado únicamente con audio generado por Irodori-TTS y cifrado para uso exclusivo de la app UltraAlarm; logra un CER de Whisper del 2,8 % frente al 1,9 % del profesor y es unas 40 veces más rápido que `dacvae_decode.onnx`. El segundo, `fast_decoder_24k.onnx`, es una exportación float32 del decodificador rápido de Aratako que produce audio a 24 kHz, con salida de `[1, T*960]` para una entrada `[1, T, 32]`, opset 17 y longitud variable; su salida coincide con el modelo PyTorch con un SNR superior a 100 dB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Síntesis de voz en japonés a partir de texto, con salida a 48 kHz (decodificador DACVAE) o 24 kHz (decodificador rápido).
- Ejecución totalmente en el dispositivo en CPU mediante ONNX Runtime, sin conexión a red.
- Inferencia con número de pasos configurable (las mediciones se hicieron con 4 pasos).
- Longitud de audio variable: los modelos ONNX aceptan entradas de longitud variable.
- Decodificación rápida opcional con el decodificador destilado o el decodificador rápido a 24 kHz.
- No se documentan capacidades de clonación de voz, control de emociones, tool calling ni razonamiento multi-paso.

## Casos de uso

- Alarmas y avisos de voz en aplicaciones Android: el paquete está diseñado para las indicaciones de despertador de UltraAlarm, donde la latencia de 8,2 s para una frase de 4,9 s en un Galaxy Z Fold6 es aceptable para avisos pregrabados o generados al vuelo.
- Asistentes de voz sin conexión en japonés: al ejecutarse íntegramente en CPU con ONNX Runtime, permite interfaces habladas en dispositivos sin conectividad o con requisitos de privacidad.
- Dispositivos de domótica y electrodomésticos conectados: el Android TV box probado (KTC) completa una frase en 20,9 s con 1009 MB de pico, lo que encaja en hardware de gama baja para mensajes cortos.
- Señalización accesible en comercios o transporte: mensajes de voz dinámicos en japonés generados localmente en terminales Android sin coste de API.
- Juguetes educativos y dispositivos infantiles: la síntesis local evita enviar texto de menores a servicios en la nube.
- Prototipado de pipelines TTS en móvil: sirve como referencia de cuantización selectiva (solo MatMul/Gemm) y de sustitución de decodificadores para reducir latencia en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Las mediciones aportadas por el autor son de latencia y memoria:

| Dispositivo | float32 | int8 (este repositorio) |
|---|---|---|
| Galaxy Z Fold6 | 13,7 s, RSS pico 2012 MB | 8,2 s, RSS pico 1317 MB |
| Android TV box (KTC) | 40,7 s, 1708 MB | 20,9 s, 1009 MB |

Medición sobre una frase de 4,9 s, 4 pasos, CPU, 4 hilos, cargando y liberando cada parte por turnos. La distancia log-mel L1 entre int8 y float32 fue de 0,44 a 0,71, frente a 2,3 a 2,7 al cambiar la semilla de ruido en float32. Las transcripciones con Whisper de la salida int8 coincidieron con el texto.

Decodificadores alternativos (ONNX Runtime CPU, 4 hilos, 6 s de audio): `fast_decoder_24k.onnx` tarda unos 0,08 s en el Galaxy Z Fold6 y 0,12 s en el Android TV box; el decodificador ligero destilado pasa de 10,1 s a 0,24 s en el Android TV box, con 178 MB de pico y CER de Whisper del 2,8 % (profesor: 1,9 %).

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,3 GB de RSS pico en el Galaxy Z Fold6 y 1,0 GB en el Android TV box con la versión int8; unos 2,0 GB y 1,7 GB respectivamente en float32.
- GPU recomendadas: no se documentan; el paquete está orientado a CPU con ONNX Runtime.
- Cabe en hardware móvil de gama media-alta (Galaxy Z Fold6) y en cajas Android TV de gama baja (KTC), siempre en CPU.
- Opciones de despliegue: ONNX Runtime (CPU, 4 hilos en las mediciones), runtime `okq8` para el decodificador int8 opcional y la app UltraAlarm para el decodificador cifrado.
- Latencia y throughput: 8,2 s para 4,9 s de audio en Galaxy Z Fold6 (int8); 20,9 s en Android TV box; decodificador rápido en 0,08-0,12 s para 6 s de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Irodori-TTS v4.1 Small-MF ONNX int8 (este) | no disponible | no disponible | 8,2 s / 4,9 s de audio en Z Fold6 | other (MIT/Apache 2.0 por componente) | Hugging Face, ONNX |
| Aratako/Irodori-TTS-v4.1-Small-MF (original) | no disponible | no disponible | float32: 13,7 s / 4,9 s en Z Fold6 | MIT (según el repositorio) | Hugging Face |
| Aratako/Irodori-TTS-v4.1-Small | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| raratu/Onsei-iOS-Models (exportación ONNX fuente) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta japonés; no hay capacidades multilingües documentadas.
- La cuantización int8 introduce diferencias medibles frente a float32 (log-mel L1 de 0,44 a 0,71), aunque las transcripciones con Whisper coinciden.
- El decodificador `voice_decoder_a.bin` está cifrado y solo es cargable por la app UltraAlarm; no debe usarse fuera de ella.
- El decodificador `dacvae_decode_q8.okq8` requiere el runtime `okq8`, no el ONNX Runtime estándar.
- Licencia "other": cada componente mantiene su propia licencia (MIT, Apache 2.0, Vocos MIT, DACVAE Apache 2.0); es necesario revisar `LICENSES/` y `THIRD_PARTY_NOTICES.md` antes de uso comercial.
- El modelo upstream solicita no clonar ni suplantar voces sin consentimiento explícito, no crear deepfakes engañosos y reconocer que una salida solo de texto puede parecerse casualmente a una voz real.
- Riesgo de alucinación o pronunciación incorrecta en texto no japonés o fuera de dominio; no hay datos sobre robustez ante entradas largas.
- La latencia en hardware de gama baja (20,9 s para 4,9 s de audio) limita su uso a mensajes cortos o pregrabados.
- Estos artefactos no están afiliados ni respaldados por los autores originales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Ryoppi/Irodori-TTS-v4.1-Small-MF-ONNX-int8
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small-MF
- Variante Small: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Exportación ONNX fuente: https://huggingface.co/raratu/Onsei-iOS-Models
- Códec: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Decodificador rápido: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim-Fast-Decoder
- Código: https://github.com/Aratako/Irodori-TTS
- Vocos: https://github.com/gemelo-ai/vocos
