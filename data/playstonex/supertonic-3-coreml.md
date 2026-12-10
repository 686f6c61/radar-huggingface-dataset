# playstonex/Supertonic-3-CoreML

## Resumen

Supertonic-3-CoreML es la exportación a CoreML del modelo de síntesis de voz Supertonic-3, desarrollado originalmente por Supertone Inc. y publicado en el paper arXiv:2503.23108. Esta versión concreta, mantenida por el usuario playstonex, convierte los cuatro grafos que componen el sistema (predictor de duración, estimador vectorial, vocoder y encoder de texto) a formato `.mlpackage` en FP32, pensada para ejecución en dispositivo en iOS y en la Apple Neural Engine.

El modelo resuelve el problema de la síntesis de voz no autorregresiva basada en flow matching, permitiendo generar audio en local sin depender de servicios en la nube. La exportación mantiene paridad numérica con la implementación original en ONNX Runtime, con diferencias máximas del orden de 1e-3 en el estimador vectorial y el vocoder, y errores medios de 2.5e-4 en el encoder de texto.

Es relevante porque demuestra un flujo de conversión reproducible desde pesos ONNX a CoreML (`mlprogram`, iOS 18+) y porque habilita TTS privado y de baja latencia en hardware Apple, un nicho tradicionalmente dominado por soluciones en servidor. El repositorio ocupa 0.4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching no autorregresivo con cuatro grafos (predictor de duracion, estimador vectorial ODE, vocoder, encoder de texto) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; encoder de texto con T fijo de 128 tokens |
| Tipos de cuantizacion | FP32 en esta exportacion; existe variante FP16 mixta (vocoder y duracion en FP16, texto y estimador en FP32) |
| Idiomas soportados | no disponible |
| Licencia | OpenRAIL-M (heredada de Supertone/supertonic-3) |
| Formato de pesos | `.mlpackage` (CoreML mlprogram) |

## Arquitectura y entrenamiento

El sistema es un TTS no autorregresivo organizado en cuatro módulos independientes. El encoder de texto transforma la entrada con atención relativa posicional y longitud fija de 128 tokens; el predictor de duración estima la longitud de audio; el estimador vectorial actúa como denoiser dentro de un bucle ODE de flow matching que ejecuta el host; y el vocoder convierte el latente final en forma de onda. Los grafos CoreML no contienen flujo de control: el bucle ODE lo orquesta la aplicación anfitriona iterando el estimador vectorial `total_steps` veces, con longitud latente dinámica mediante `RangeDim` en vocoder y estimador.

La exportación se realizó partiendo de los inicializadores ONNX del modelo base, reconstruyendo un `nn.Module` en PyTorch y compilando con `coremltools` a `mlprogram` FP32 para iOS 18 o superior. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens utilizados ni si hubo fases de RLHF o DPO en el modelo base. La innovación destacable de esta ficha es la paridad numérica verificada frente a ONNX Runtime y la inclusión de los assets necesarios para el despliegue: `tts.json`, `unicode_indexer.json` (tabla de tokenización sin G2P) y estilos de voz en `voice_styles/*.json`.

## Capacidades

- Síntesis de voz a partir de texto (text-to-speech) en dispositivo, sin conexión a red.
- Generación de audio con control de duración mediante el predictor de duración dedicado.
- Estilos de voz intercambiables cargando ficheros JSON de `voice_styles`.
- Tokenización sin G2P (grafema a fonema), usando una tabla de índices Unicode precomputada.
- Ejecución del bucle de flow matching en el host, lo que permite ajustar el número de pasos ODE.
- Aceleración potencial en Apple Neural Engine mediante la variante FP16 mixta.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es un modelo puramente de síntesis.

## Casos de uso

- Lectura de notificaciones y contenido en apps iOS: el modelo se integra como `.mlpackage` y sintetiza texto en local, preservando la privacidad del usuario y funcionando sin conectividad.
- Audiolibros y lectura asistida: la ventana fija de 128 tokens del encoder permite segmentar párrafos y encadenar síntesis por bloques con el predictor de duración para mantener prosodia coherente.
- Asistentes de voz embebidos: al no requerir servidor, se puede desplegar en apps de accesibilidad o navegación que necesitan baja latencia y operación offline.
- Síntesis por lotes en macOS con Apple Silicon: la variante FP16 mixta facilita residencia en ANE para generación de grandes volúmenes de audio sin GPU dedicada.
- Prototipado de interfaces conversacionales: el estilo de voz se cambia sustituyendo JSON en `voice_styles`, útil para pruebas A/B de voces en producto.
- Investigación en TTS en dispositivo: el repositorio documenta paridad numérica y permite comparar FP32 frente a FP16 mixta como referencia para estudios de precisión en ANE.

## Benchmarks y rendimiento

| Modulo | mlpackage | Paridad max\|Δ\| frente a ONNX Runtime |
|---|---|---|
| Predictor de duracion | `DurationPredictor.mlpackage` | 7.2e-06 |
| Estimador vectorial (denoiser ODE) | `VectorEstimator.mlpackage` | 2.5e-03 |
| Vocoder | `Vocoder.mlpackage` | 3.0e-04 |
| Encoder de texto | `TextEncoder.mlpackage` | media 2.5e-04 (max 2.5e-2 en posiciones aisladas) |

La variante FP16 mixta reporta una SNR mag-STFT de 47 a 51 dB, descrita como transparente. No se han publicado resultados de benchmarks de calidad de voz (MOS, WER, etc.) en la información disponible.

## Requisitos de hardware

- Espacio en disco: 0.4 GB para el repositorio completo en FP32.
- VRAM: no aplica; el modelo está pensado para memoria unificada de Apple Silicon y para la Neural Engine.
- GPUs/dispositivos recomendados: iPhone y iPad con iOS 18 o superior y chip A-series reciente; Macs con Apple Silicon (M1 en adelante) para ejecución en ANE o GPU integrada.
- Cabe en hardware de consumo Apple; no está pensado para GPUs NVIDIA.
- Opciones de despliegue: CoreML directamente, con las librerías de orquestación `speech-core` (C++), `speech-swift` (MLX + CoreML) y `speech-android` (vía LiteRT) del ecosistema soniqo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supertonic-3-CoreML (esta ficha) | no disponible | 128 tokens de texto fijos | `.mlpackage` FP32 | OpenRAIL-M | Hugging Face |
| Supertonic-3-CoreML-FP16 | no disponible | 128 tokens de texto fijos | `.mlpackage` mixto | OpenRAIL-M | Hugging Face |
| Supertonic-3-ONNX-INT8 | no disponible | 128 tokens de texto fijos | ONNX INT8 | OpenRAIL-M | Hugging Face |
| Supertonic-3-LiteRT | no disponible | 128 tokens de texto fijos | `.tflite` | OpenRAIL-M | Hugging Face |
| Kokoro-82M-CoreML | 82 M | no disponible | `.mlpackage` | no disponible | Hugging Face |

Las alternativas de la misma familia (FP16, ONNX INT8, LiteRT) comparten arquitectura y licencia, diferenciándose únicamente en el runtime y la precisión. Kokoro-82M-CoreML es un TTS de menor tamaño también exportado a CoreML, aunque no se dispone de datos de rendimiento comparables en la información consultada.

## Limitaciones y advertencias

- El encoder de texto exige longitud fija de 128 tokens: hay que segmentar o rellenar el texto, lo que puede afectar a la prosodia en frases largas.
- La paridad del encoder de texto presenta picos de error de 2.5e-2 en posiciones aisladas, superior al resto de módulos.
- La licencia OpenRAIL-M impone restricciones de uso: prohibición de suplantación no consentida, deepfakes y otros usos recogidos en las cláusulas del modelo base.
- No se especifican los idiomas soportados, por lo que no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación acústica y artefactos en entradas fuera de distribución; no hay benchmarks de calidad publicados.
- El bucle ODE debe implementarse en el host; los `.mlpackage` no incluyen control de flujo, lo que añade complejidad de integración.
- Repositorio sin descargas ni likes: no hay evidencia de uso en producción ni validación comunitaria.
- Para ANE se recomienda la variante FP16 mixta; ejecutar FP32 en ANE puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/playstonex/Supertonic-3-CoreML
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Paper: https://arxiv.org/abs/2503.23108
- Variante FP16: https://huggingface.co/aufklarer/Supertonic-3-CoreML-FP16
- Variante ONNX INT8: https://huggingface.co/soniqo/Supertonic-3-ONNX-INT8
- Variante LiteRT: https://huggingface.co/soniqo/Supertonic-3-LiteRT
- Web del ecosistema: https://soniqo.audio
- Repositorio speech-core: https://github.com/soniqo/speech-core
- Repositorio speech-swift: https://github.com/soniqo/speech-swift
- Repositorio speech-android: https://github.com/soniqo/speech-android
- Kokoro-82M CoreML: https://huggingface.co/aufklarer/Kokoro-82M-CoreML
- VoxCPM2 MLX: https://huggingface.co/aufklarer/VoxCPM2-MLX-bf16
- Coleccion CoreML Speech Models: https://huggingface.co/collections/aufklarer/coreml-speech-models-69b52fb6987dffb06fd47570
