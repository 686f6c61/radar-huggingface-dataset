# qualcomm/Whisper-Base

## Resumen

Whisper-Base es un modelo de reconocimiento automático del habla (ASR) basado en la arquitectura transformer de OpenAI Whisper, en su variante Base, y redistribuido por Qualcomm como parte de su catálogo Qualcomm AI Hub Models. El modelo original transcribe voz en texto y Qualcomm lo ha optimizado para inferencia en el borde (edge inference) en dispositivos con chips Snapdragon y Dragonwing, sustituyendo la atención multi-cabeza (MHA) por atención de una sola cabeza (SHA) y las capas lineales por capas convolucionales.

El repositorio no contiene los pesos originales en formato estándar, sino artefactos pre-exportados y precompilados para el runtime QNN de Qualcomm (ONNX precompilado y context binaries), listos para desplegar en móviles, PC con Snapdragon X y plataformas IoT. Está pensado para transcripción de audio de hasta 30 segundos por ventana y destaca, según la model card, en entornos ruidosos y transcripción de formato largo.

Su relevancia actual radica en que ofrece una vía de despliegue on-device de ASR con licencia Apache 2.0, sin depender de la nube, sobre el ecosistema de aceleradores de Qualcomm (QNN, QAIRT 2.51 y el Qualcomm Voice AI SDK).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Base) modificado: MHA sustituida por Single-Head Attention (SHA) y capas lineales reemplazadas por capas convolucionales |
| Parametros totales | No disponible en la informacion proporcionada (Whisper Base original: ~74 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto de texto; ventana de audio de hasta 30 segundos por transcripcion |
| Tipos de cuantizacion | Los artefactos publicados son en precision float (PRECOMPILED_QNN_ONNX float y QNN_CONTEXT_BINARY float); no se detallan otras cuantizaciones |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos QNN: ONNX precompilado (PRECOMPILED_QNN_ONNX) y QNN context binary; libreria pytorch en el repo |

## Arquitectura y entrenamiento

El modelo parte de Whisper Base, un transformer encoder-decoder para ASR. Qualcomm aplica una optimizacion estructural orientada a hardware: reemplaza la atencion multi-cabeza por atencion de una sola cabeza y sustituye capas lineales por convolucionales, reduciendo coste computacional y facilitando la compilacion a QNN. La model card indica que el tiempo hasta el primer token corresponde a la latencia del encoder y el tiempo por token adicional a la latencia del decoder, con una longitud maxima de decodificacion configurable.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. El modelo se basa en la implementacion de Whisper en `transformers` v4.42.3 y se compila, perfila y evalua mediante Qualcomm AI Hub Workbench; el repositorio incluye la libreria `ai-hub-models` (v0.70.0) para exportar con configuraciones personalizadas.

## Capacidades

- Transcripcion de voz a texto (ASR) en audio de hasta 30 segundos por ventana.
- Transcripcion de formato largo mediante segmentacion en ventanas.
- Robustez declarada en entornos ruidosos y realistas.
- Inferencia on-device en chipsets Snapdragon y Dragonwing mediante QNN.
- Compatibilidad con el Qualcomm Voice AI SDK para despliegue en dispositivo.
- No se documentan en la informacion disponible capacidades de traduccion, deteccion de idioma, tool calling, agentes ni vision.

## Casos de uso

- Dictado y notas de voz en movil: integracion en aplicaciones Android con Snapdragon 8 Gen 1 o superiores para transcribir audio localmente sin enviar datos a la nube, usando los artefactos QNN precompilados.
- Subtitulado en tiempo real en dispositivos de borde: transcripcion de clips de hasta 30 segundos con baja latencia de encoder y decoder, adecuada para subtitulos en directo en aplicaciones de videollamada o streaming local.
- Asistentes de voz en PC con Snapdragon X: despliegue en portatiles con Snapdragon X Elite, X Plus o X2 Elite mediante ONNX Runtime 1.30.0 y QAIRT 2.51 para comandos de voz y dictado en aplicaciones de escritorio.
- Transcripcion en entornos industriales o IoT: uso en plataformas Dragonwing (QCS8550, IQ-8275, IQ-9075) para registrar ordenes de voz o incidencias en entornos con ruido, donde la model card declara buen rendimiento.
- Accesibilidad: conversion de voz a texto en aplicaciones de asistencia para personas con discapacidad auditiva, ejecutandose completamente en el dispositivo y preservando la privacidad del audio.
- Pipelines de transcripcion por lotes en el borde: procesamiento de grabaciones de llamadas o reuniones en dispositivos locales, segmentando audios largos en ventanas de 30 segundos y encadenando el decoder.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de "performance summary" con metricas por dispositivo, pero los valores concretos no aparecen en el contenido proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Al ser un modelo de ~74 M de parametros en float, la huella de memoria es reducida (del orden de cientos de MB), pero no se confirma en la documentacion.
- GPU recomendadas: no aplica en el sentido tradicional; el modelo esta orientado a NPU/Hexagon de Qualcomm.
- Chipsets soportados segun los artefactos publicados: Snapdragon 8 Elite Gen 5 for Galaxy, Snapdragon 8 Elite for Galaxy, Snapdragon 8 Elite Extreme Gen 6, Snapdragon 8 Elite Gen 6, Snapdragon X2 Elite, Snapdragon X Elite, Snapdragon X Plus 8-Core, Snapdragon 8 Gen 1, Dragonwing IQ-8275, Dragonwing QCS8550 (proxy) e IQ-9075.
- Opciones de despliegue: QNN con QAIRT 2.51, ONNX Runtime 1.30.0, Qualcomm Voice AI SDK (descargable desde Qualcomm Package Manager) y la libreria `ai-hub-models` v0.70.0 para exportacion personalizada.
- Latencia y throughput: no se proporcionan cifras concretas; la model card define el tiempo al primer token como latencia del encoder y el tiempo por token como latencia del decoder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Disponibilidad |
|---|---|---|---|---|
| qualcomm/Whisper-Base | No disponible (~74 M en Whisper Base original) | 30 s por ventana | Apache 2.0 | Artefactos QNN precompilados para chipsets Qualcomm |
| openai/whisper-base | ~74 M | 30 s por ventana | MIT | Pesos PyTorch en Hugging Face, ejecutable en GPU/CPU |
| openai/whisper-small | ~244 M | 30 s por ventana | MIT | Pesos PyTorch en Hugging Face |
| openai/whisper-tiny | ~39 M | 30 s por ventana | MIT | Pesos PyTorch en Hugging Face |

La diferencia principal frente a las variantes originales de OpenAI es el objetivo de despliegue: Whisper-Base de Qualcomm esta compilado para NPU de Qualcomm, mientras que los originales se distribuyen como pesos PyTorch genericos. No hay datos de benchmarks en la informacion disponible para comparar precision entre ambos.

## Limitaciones y advertencias

- Los artefactos publicados estan ligados a chipsets y versiones de runtime concretos (QAIRT 2.51, ONNX Runtime 1.30.0); no son portables a GPU de escritorio sin reexportacion.
- La modificacion arquitectonica (SHA en lugar de MHA, convolucionales en lugar de lineales) puede alterar la precision respecto al Whisper Base original; no se aportan metricas comparativas.
- Ventana de audio limitada a 30 segundos por transcripcion; audios mas largos requieren segmentacion y pueden acumular errores en los bordes.
- No se documentan los idiomas soportados en la informacion disponible, por lo que no se puede garantizar cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del Qualcomm Voice AI SDK y de QAIRT, que se distribuyen por separado.
- No se documentan sesgos, tasas de alucinacion ni comportamiento en dominios especializados (medico, legal, jerga tecnica).
- El repositorio ocupa 18.0 GB, reflejando multiples artefactos por chipset; no es un unico archivo de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Whisper-Base
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/whisper_base
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementacion de Whisper en transformers v4.42.3: https://github.com/huggingface/transformers/tree/v4.42.3/src/transformers/models/whisper
- Qualcomm Package Manager (Voice AI SDK): https://qpm.qualcomm.com/#/main/tools/details/VoiceAI_ASR
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
- Web de Qualcomm: https://www.qualcomm.com/
