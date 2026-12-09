# vikasghodke/Supertonic-3-ONNX-INT8

## Resumen

Supertonic-3-ONNX-INT8 es una cuantización dinámica a int8 del modelo de síntesis de voz Supertonic 3, desarrollado originalmente por Supertone, Inc. Este artefacto lo publica el usuario vikasghodke como espejo del repositorio soniqo/Supertonic-3-ONNX-INT8, que a su vez deriva del modelo base Supertone/supertonic-3. El objetivo es ofrecer un TTS de alta calidad que quepa en dispositivos con recursos limitados, manteniendo el mismo pipeline de cuatro grafos ONNX y soporte para 31 idiomas a 44,1 kHz.

El modelo emplea una arquitectura no autorregresiva basada en flow matching, compuesta por cuatro etapas encadenadas: predictor de duración, codificador de texto, estimador de vector (aplicado N veces) y vocoder. Frente al modelo original, los pesos se reducen de 398 MB a 102 MB y el pico de memoria residente en inferencia baja de aproximadamente 1026 MB a 327 MB, lo que supone una reducción de 3,1 veces. Esto lo hace adecuado para ejecución en CPU, móviles y NPUs sin renunciar a la cobertura multilingüe.

La relevancia actual reside en que permite desplegar un sistema TTS multilingüe de calidad en entornos de borde (on-device), sin depender de servicios en la nube. Su front-end de texto es G2P-free (sin espeak ni phonemizer), basado en normalización NFKD y una tabla de índices Unicode, lo que simplifica la integración en aplicaciones embebidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS no autorregresiva con flow matching, pipeline de 4 grafos ONNX (duration_predictor, text_encoder, vector_estimator xN, vocoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica (QInt8) sobre pesos, activaciones en fp32 |
| Idiomas soportados | 31 idiomas: en, ko, ja, ar, bg, cs, da, de, el, es, et, fi, fr, hi, hr, hu, id, it, lt, lv, nl, pl, pt, ro, ru, sk, sl, sv, tr, uk, vi |
| Licencia | BigScience OpenRAIL-M (con restricciones de uso de la licencia original) |
| Formato de pesos | ONNX (int8) con ficheros auxiliares tts.json, unicode_indexer.json y voice_styles/*.json |
| Frecuencia de muestreo | 44,1 kHz |
| Voces incluidas | 10 estilos de voz (voice_styles/*.json) |
| Tamano del repositorio | 0,1 GB (pesos ONNX: 102 MB) |

## Arquitectura y entrenamiento

La arquitectura es un sistema TTS no autorregresivo de flow matching organizado en cuatro grafos ONNX independientes que se ejecutan en secuencia. El predictor de duración estima la longitud temporal de cada fonema o token; el codificador de texto transforma la entrada en representaciones latentes; el estimador de vector refina el campo de flujo durante N pasos (8 pasos en la configuración de referencia); y el vocoder convierte la representación final en audio a 44,1 kHz. Al ser no autorregresivo, evita la acumulación de errores típica de los modelos secuenciales y permite paralelizar el cálculo.

El front-end de texto no utiliza G2P (grapheme-to-phoneme) ni dependencias como espeak o phonemizer: aplica normalización NFKD y consulta un índice Unicode (unicode_indexer.json) para mapear caracteres a tokens. Esta decisión reduce el peso de dependencias y facilita el despliegue multiplataforma. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La cuantización se realizó con onnxruntime.quantization.quantize_dynamic (QInt8) sobre los pesos, manteniendo las activaciones en fp32. Se verificó la calidad de ida y vuelta (roundtrip) en inglés, alemán y coreano.

## Capacidades

- Síntesis de voz multilingüe en 31 idiomas, incluyendo español, inglés, alemán, francés, coreano, japonés, árabe, hindi y vietnamita, entre otros.
- Generación de audio a 44,1 kHz con pipeline no autorregresivo de flow matching.
- Diez estilos de voz predefinidos incluidos en voice_styles/*.json.
- Front-end de texto G2P-free basado en normalización NFKD y tabla de índices Unicode, sin dependencias de espeak ni phonemizer.
- Inferencia en CPU mediante ONNX Runtime, con soporte para despliegue en dispositivos de borde.
- Integración como modelo TTSInterface en la librería C++ speech-core y en el paquete Python supertonic mediante el parámetro model_dir.
- No dispone de tool calling, function calling ni capacidades de agente; es un modelo exclusivamente de texto a voz.
- No se documentan capacidades de clonación de voz, emoción controlable ni modo thinking en la información disponible.

## Casos de uso

- Asistentes de voz en dispositivos móviles: el modelo puede ejecutarse en CPU de smartphones o en NPUs mediante los formatos LiteRT o CoreML, sintetizando respuestas en 31 idiomas sin conexión a la nube y con un pico de memoria de aproximadamente 327 MB.
- Lectura de notificaciones y accesibilidad: integración en sistemas operativos o aplicaciones de lectura de pantalla para convertir texto en audio a 44,1 kHz, con diez voces seleccionables y sin dependencias de phonemizer que compliquen el empaquetado.
- Automatización de atención al cliente por voz: generación de respuestas habladas en múltiples idiomas dentro de un pipeline de voz a voz, donde el TTS se encadena con un ASR (por ejemplo, Parakeet-TDT o Nemotron ASR) y un LLM.
- Sistemas de navegación y avisos en vehículo: síntesis de indicaciones en tiempo real con latencia controlada (RTF aproximado de 0,20 en Apple Silicon con 8 pasos), adecuada para entornos embebidos con CPU ARM.
- Generación de audiolibros y contenido educativo: conversión por lotes de textos largos a voz en varios idiomas, aprovechando la naturaleza no autorregresiva para procesar fragmentos en paralelo.
- Integración en aplicaciones de accesibilidad para personas con discapacidad visual: lectura de contenido web o documentos con voces naturales y soporte de idiomas como español, francés, alemán o árabe.
- Prototipado de agentes conversacionales locales: uso del modelo como componente TTS en la librería speech-core (C++) o speech-swift (Apple Silicon) para construir asistentes de voz que funcionan íntegramente en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de eficiencia:

| Metrica | Modelo base (fp32) | Version int8 |
|---|---|---|
| Tamano de pesos ONNX | 398 MB | 102 MB |
| Pico de RSS en inferencia | ~1026 MB | ~327 MB (3,1x menor) |
| RTF en Apple Silicon (8 pasos) | ~0,20 | ~0,20 (neutro) |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: pico de RSS de aproximadamente 327 MB en CPU con los pesos int8, frente a unos 1026 MB del modelo fp32.
- GPU recomendadas: no se especifican; el modelo está optimizado para CPU y NPU. En GPU se puede ejecutar mediante ONNX Runtime con el proveedor de ejecución correspondiente, pero no se documentan cifras.
- Cabe en GPU de consumo: sí, dado su reducido consumo de memoria, aunque el objetivo principal es la ejecución en CPU y dispositivos de borde.
- Opciones de despliegue: ONNX Runtime (CPU), paquete Python supertonic (parámetro model_dir), librería C++ speech-core, runtime speech-swift para Apple Silicon (MLX + CoreML) y speech-android con bundles LiteRT. Existen formatos alternativos LiteRT (.tflite para Android/Qualcomm NPU) y CoreML (.mlpackage para iOS/Apple Neural Engine).
- Latencia y throughput: RTF aproximado de 0,20 en Apple Silicon con 8 pasos; la ventaja de velocidad del int8 se manifiesta en CPUs ARM más débiles y NPUs, según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supertonic-3-ONNX-INT8 (este) | no disponible | 31 idiomas, 44,1 kHz | ONNX int8 | OpenRAIL-M | Hugging Face |
| Supertonic-3 (base) | no disponible | 31 idiomas, 44,1 kHz | pesos originales | OpenRAIL-M | Hugging Face (Supertone) |
| Kokoro-82M-ONNX | 82 M | no disponible en la informacion | ONNX | no disponible en la informacion | Hugging Face (soniqo) |
| VoxCPM2-ONNX | no disponible | no disponible en la informacion | ONNX | no disponible en la informacion | Hugging Face (soniqo) |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada, por lo que la comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Riesgo de uso indebido para suplantación de identidad o deepfakes: la licencia OpenRAIL-M impone restricciones de uso que prohíben la impersonación no consentida y el contenido generado por máquina no divulgado; estas restricciones deben transmitirse a los usuarios posteriores.
- La licencia OpenRAIL-M incluye restricciones basadas en uso (Attachment A) que condicionan el uso comercial y requieren revisión jurídica antes de producción.
- Al ser una cuantización int8, puede existir una degradación de calidad respecto al modelo fp32 original; la model card solo verifica el roundtrip en inglés, alemán y coreano, no en los 31 idiomas.
- No se documentan sesgos lingüísticos ni de habla específicos; la cobertura de 31 idiomas no garantiza la misma calidad en todos ellos.
- El front-end G2P-free basado en índice Unicode puede tener un comportamiento limitado ante texto con abreviaturas, números o símbolos complejos en comparación con sistemas fonemizadores dedicados.
- Es un artefacto espejo de un repositorio de terceros (soniqo) y no del autor original (Supertone); la trazabilidad de cambios se limita al commit indicado.
- No dispone de capacidades de clonación de voz ni control emocional documentadas, lo que limita su uso en aplicaciones que requieran voces personalizadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vikasghodke/Supertonic-3-ONNX-INT8
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Espejo original: https://huggingface.co/soniqo/Supertonic-3-ONNX-INT8
- Paper: https://arxiv.org/abs/2503.23108
- Version LiteRT (Android/Qualcomm NPU): https://huggingface.co/soniqo/Supertonic-3-LiteRT
- Version CoreML (iOS/Apple Neural Engine): https://huggingface.co/aufklarer/Supertonic-3-CoreML
- Web y explorador de casos de uso: https://soniqo.audio
- Libreria C++ speech-core: https://github.com/soniqo/speech-core
- Runtime Apple Silicon speech-swift: https://github.com/soniqo/speech-swift
- SDK Android speech-android: https://github.com/soniqo/speech-android
- Paquete Python supertonic: https://pypi.org/project/supertonic/
- VoxCPM2 ONNX: https://huggingface.co/soniqo/VoxCPM2-ONNX
- Kokoro-82M ONNX: https://huggingface.co/soniqo/Kokoro-82M-ONNX
- Parakeet-TDT v3 ONNX: https://huggingface.co/soniqo/Parakeet-TDT-v3-ONNX
- Nemotron 3.5 ASR Streaming ONNX INT8: https://huggingface.co/soniqo/Nemotron-3.5-ASR-Streaming-Multilingual-0.6B-ONNX-INT8
- Silero VAD v5 ONNX: https://huggingface.co/soniqo/Silero-VAD-v5-ONNX
