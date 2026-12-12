# qualcomm/Whisper-Small-Quantized

## Resumen

Whisper-Small-Quantized es una variante optimizada del modelo Whisper Small de OpenAI para reconocimiento automatico del habla (ASR), publicada por Qualcomm en su repositorio de Hugging Face. El modelo parte de la arquitectura transformer encoder-decoder de Whisper y ha sido modificado para inferencia en el borde (edge): se sustituye la atencion multi-cabeza (MHA) por atencion de una sola cabeza (SHA) y las capas lineales por capas convolucionales, ademas de aplicarse cuantizacion de pesos en 8 bits con activaciones en 16 bits (w8a16).

El objetivo es desplegar transcripcion de voz en dispositivos con chipsets Snapdragon y Dragonwing de Qualcomm, incluyendo moviles, portatiles y plataformas IoT. Qualcomm distribuye artefactos precompilados en formato QNN ONNX para multiples SoCs, lo que permite ejecutar el modelo sobre la NPU Hexagon sin necesidad de conversion adicional. La licencia es Apache 2.0 y el repositorio ocupa 22,6 GB, aunque el peso real del modelo es mucho menor; el tamano se debe a los multiples artefactos precompilados por chipset.

El modelo esta pensado para transcripcion de audio de hasta 30 segundos por segmento, con soporte de transcripcion de formato largo mediante segmentacion. Es relevante para desarrolladores que necesiten ASR local, de baja latencia y sin dependencia de la nube en hardware Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) con MHA sustituida por SHA y capas lineales por convolucionales |
| Parametros totales | no disponible (Whisper Small original: ~244 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio de hasta 30 segundos por segmento |
| Tipos de cuantizacion | w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | QNN ONNX precompilado (PRECOMPILED_QNN_ONNX); exportable mediante Qualcomm AI Hub Models |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper Small: un encoder que procesa espectrogramas Mel y un decoder autorregresivo que genera tokens de texto. Qualcomm ha modificado la topologia para inferencia en el borde: la atencion multi-cabeza se reemplaza por atencion de una sola cabeza y las capas lineales por convoluciones, lo que reduce el coste computacional y facilita el mapeo a la NPU Hexagon. Sobre esta topologia se aplica cuantizacion w8a16, con pesos en 8 bits y activaciones en 16 bits, para reducir el ancho de banda de memoria y acelerar la inferencia.

No se detallan en la informacion disponible los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o ajuste fino adicional. El modelo base Whisper Small fue entrenado por OpenAI con 680.000 horas de audio supervisado multilingue, pero Qualcomm no confirma en la model card si el proceso de cuantizacion incluyo recalibracion o ajuste fino. La innovacion principal es la exportacion precompilada por chipset mediante Qualcomm AI Hub Workbench, que compila, perfila y evalua el modelo para cada SoC.

## Capacidades

- Reconocimiento automatico del habla (ASR) en audio de hasta 30 segundos por segmento.
- Transcripcion de formato largo mediante segmentacion del audio en ventanas.
- Robustez en entornos ruidosos segun la model card.
- Inferencia en dispositivo sobre NPU Hexagon de Qualcomm.
- Compatibilidad con Qualcomm Voice AI SDK para despliegue en produccion.
- Exportacion personalizada mediante la libreria Qualcomm AI Hub Models.
- No se documentan capacidades de traduccion, deteccion de idioma, tool calling ni agentes.

## Casos de uso

- Transcripcion de notas de voz en moviles: el modelo procesa segmentos de hasta 30 segundos en la NPU del Snapdragon 8 Gen 3 o superior, sin enviar audio a la nube y con latencia de primer token igual a la latencia del encoder.
- Subtitulado en tiempo real de reuniones: la segmentacion por ventanas permite transcribir flujos continuos en portatiles con Snapdragon X Elite, manteniendo la privacidad del audio.
- Asistentes de voz para IoT industrial: sobre Dragonwing QCS6490 o IQ-8275, el modelo puede transcribir comandos y dictado en entornos de planta con ruido de fondo.
- Aplicaciones de accesibilidad: dictado por voz en dispositivos moviles para usuarios con movilidad reducida, ejecutado localmente y sin coste de API.
- Transcripcion de entrevistas y podcasts en portatiles ARM: el formato precompilado para Snapdragon X Plus 8-Core permite procesar audio por lotes con bajo consumo energetico.
- Registro clinico o legal con requisitos de privacidad: al ejecutarse en dispositivo, el audio no sale del terminal, lo que facilita el cumplimiento de normativas de proteccion de datos.
- Integracion en pipelines de CI para evaluacion de ASR: los artefactos QNN ONNX permiten reproducir mediciones de latencia y precision en hardware Qualcomm dentro de un flujo automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de rendimiento por dispositivo, pero los valores concretos no se incluyen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo se ejecuta en NPU Hexagon de SoCs Qualcomm, no en GPU de escritorio.
- Chipsets soportados: Snapdragon 8 Elite Gen 5 for Galaxy, Snapdragon 8 Elite for Galaxy, Snapdragon X2 Elite, Snapdragon X Elite, Snapdragon X Plus 8-Core, Snapdragon 8 Gen 3, Snapdragon 8 Gen 1, Dragonwing QCS6490, IQ-8275, QCS8550 (proxy), Q-6690 e IQ-9075.
- GPU de escritorio: no es el objetivo del modelo; no se documentan requisitos para A100, H100 o RTX 4090.
- Despliegue: Qualcomm Voice AI SDK, QNN ONNX Runtime 1.30.0 con QAIRT 2.51 (o 2.50 en Snapdragon 8 Gen 3), y exportacion mediante Qualcomm AI Hub Models v0.68.0.
- Latencia y throughput: no disponibles en los datos proporcionados; la model card indica que el tiempo al primer token equivale a la latencia del encoder y el tiempo por token adicional a la latencia del decoder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Whisper-Small-Quantized (Qualcomm) | ~244 M (base) | 30 s por segmento | w8a16 | Apache 2.0 | NPU Qualcomm (QNN ONNX) |
| Whisper Small (OpenAI) | ~244 M | 30 s por segmento | fp16/fp32 | MIT | GPU/CPU (PyTorch, GGML) |
| Whisper Base | ~74 M | 30 s por segmento | fp16/fp32 | MIT | GPU/CPU |
| Whisper Medium | ~769 M | 30 s por segmento | fp16/fp32 | MIT | GPU/CPU |

La comparativa se limita a variantes de la familia Whisper porque no se dispone de datos de benchmarks de esta version cuantizada frente a alternativas como Distil-Whisper o modelos ASR de NVIDIA. La ventaja diferencial es el despliegue en NPU Qualcomm con artefactos precompilados; la desventaja es la dependencia del ecosistema QAIRT y la ausencia de pesos en formato generico como safetensors o GGUF.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para hardware Qualcomm; no se proporcionan pesos en safetensors ni GGUF para uso en GPU generica.
- La cuantizacion w8a16 puede degradar la precision respecto al Whisper Small original, especialmente en audio con ruido o acentos no representados en el entrenamiento.
- No se documentan los idiomas soportados; Whisper Small original es multilingue, pero la model card no confirma el mantenimiento de esa capacidad tras la cuantizacion.
- Riesgo de alucinacion en pasajes de silencio o audio ininteligible, comportamiento conocido de la familia Whisper.
- La ventana de 30 segundos obliga a segmentar audio largo, lo que puede introducir errores en los limites de segmento.
- Dependencia de versiones especificas de QAIRT y ONNX Runtime; la incompatibilidad de versiones puede impedir el despliegue.
- Licencia Apache 2.0 permite uso comercial, pero el uso de los artefactos precompilados puede estar sujeto a los terminos del Qualcomm Package Manager y del SDK Voice AI.
- No se documentan sesgos especificos; se heredan los del corpus de entrenamiento de Whisper Small.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Whisper-Small-Quantized
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/whisper_small_quantized
- Implementacion de referencia Whisper en Transformers: https://github.com/huggingface/transformers/tree/v4.42.3/src/transformers/models/whisper
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Qualcomm Package Manager (Voice AI SDK): https://qpm.qualcomm.com/#/main/tools/details/VoiceAI_ASR
- Qualcomm (sitio corporativo): https://www.qualcomm.com/
