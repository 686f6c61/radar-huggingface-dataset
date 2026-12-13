# qualcomm/Whisper-Tiny

## Resumen

Whisper-Tiny es un modelo de reconocimiento automatico del habla (ASR) desarrollado originalmente por OpenAI y redistribuido por Qualcomm en su formato optimizado para inferencia en dispositivos edge con aceleradores neuronales de Qualcomm (Hexagon NPU, via QNN). La version de Qualcomm parte del checkpoint Whisper-Tiny de Hugging Face (integrado en `transformers` v4.42.3) y aplica transformaciones estructurales para reducir el coste computacional en hardware movil: sustituye la atencion multi-cabeza (MHA) por atencion de una sola cabeza (SHA) y reemplaza determinadas capas lineales por convoluciones.

El modelo resuelve la transcripcion de voz a texto en entornos con ruido y en formato long-form, con una ventana de audio de hasta 30 segundos por pasada. Su relevancia actual radica en que permite ejecutar ASR de forma completamente local en smartphones, portatiles ARM y plataformas IoT con Snapdragon, sin depender de la nube, lo que reduce latencia y preserva la privacidad del audio.

La publicacion en Hugging Face (repo de 10,1 GB) incluye artefactos precompilados en formato QNN ONNX y QNN context binary para una amplia lista de chipsets (Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, X Elite, X2 Elite, Dragonwing IQ-8275, QCS8550, entre otros), acompanados del SDK Qualcomm Voice AI para despliegue on-device. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) con MHA sustituida por SHA y capas lineales sustituidas por convoluciones |
| Parametros totales | no disponible (el checkpoint original Whisper-Tiny ronda los 39 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio de hasta 30 segundos por transcripcion |
| Tipos de cuantizacion | no disponible; los artefactos publicados son de precision float |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repo base), QNN ONNX precompilado y QNN context binary |

## Arquitectura y entrenamiento

Whisper-Tiny sigue la arquitectura encoder-decoder de la familia Whisper, basada en transformer. La adaptacion de Qualcomm modifica dos componentes clave para mejorar la eficiencia en NPU: la atencion multi-cabeza se reemplaza por atencion de una sola cabeza y las capas lineales se sustituyen por capas convolucionales. Estas transformaciones buscan un mejor aprovechamiento de los aceleradores Hexagon y una reduccion del coste por token decodificado. El modelo conserva la capacidad de transcripcion long-form hasta 30 segundos y mantiene robustez en entornos ruidosos segun la model card.

No se detalla en la informacion proporcionada el volumen de datos de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificacion especulativa o atencion lineal. La latencia se describe en la model card en terminos de tiempo al primer token (latencia del encoder) y tiempo por token adicional (latencia del decoder), con una longitud maxima de decodificacion configurable.

## Capacidades

- Transcripcion de voz a texto (ASR) en formato long-form, con audio de hasta 30 segundos por inferencia.
- Robustez en entornos ruidosos y condiciones realistas de captura, segun la model card.
- Ejecucion on-device en hardware Qualcomm con aceleracion NPU (QNN).
- Despliegue mediante el SDK Qualcomm Voice AI.
- Exportacion personalizada a traves de la libreria Qualcomm AI Hub Models.
- No se documentan en la informacion disponible capacidades de traduccion, deteccion de idioma, tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Transcripcion local en smartphones: integracion en aplicaciones moviles Android para convertir notas de voz en texto sin enviar audio a la nube, aprovechando los artefactos QNN precompilados para Snapdragon 8 Gen 1, 8 Gen 3 y 8 Elite.
- Subtitulado en tiempo real en dispositivos portatiles: uso en portatiles con Snapdragon X Elite o X2 Elite para generar subtitulos de reuniones o videos locales con baja latencia gracias a la ejecucion en NPU.
- Asistentes de voz embebidos: dictado y comandos por voz en dispositivos IoT y plataformas Dragonwing (IQ-8275, IQ-9075, QCS8550), donde el consumo energetico y la ausencia de conectividad son criticos.
- Transcripcion de reuniones en aplicaciones de productividad: procesamiento de clips de hasta 30 segundos de forma iterativa para generar actas o resumenes posteriores en local.
- Accesibilidad: conversion de voz a texto para personas con discapacidad auditiva en aplicaciones moviles, con privacidad garantizada al no salir el audio del dispositivo.
- Automocion y sistemas embebidos: reconocimiento de comandos de voz en cabina o en paneles industriales donde se requiere inferencia determinista y offline sobre hardware Qualcomm.
- Prototipado rapido con Qualcomm AI Hub Workbench: compilacion, perfilado y evaluacion del modelo en dispositivos alojados antes de desplegarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia una seccion de rendimiento por dispositivo (performance summary) y el Qualcomm AI Hub Workbench para perfilado, pero no se incluyen cifras concretas de WER, latencia o throughput en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un modelo Tiny y de despliegue edge, no se publican cifras de VRAM.
- GPU recomendadas: el modelo esta orientado a NPU Hexagon de Qualcomm; no se documentan GPU NVIDIA o AMD en la informacion disponible.
- Compatibilidad con GPU de consumo: no disponible; el foco es movil y edge, no escritorio con GPU discreta.
- Chipsets soportados con artefactos precompilados: Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, 8 Elite Gen 5 for Galaxy, 8 Elite Gen 6, 8 Elite Extreme Gen 6, Snapdragon X Elite, X2 Elite, X Plus 8-Core, Dragonwing IQ-8275, IQ-9075 y QCS8550 (proxy).
- Opciones de despliegue: Qualcomm Voice AI SDK, QNN ONNX Runtime (ONNX Runtime 1.30.0 con QAIRT 2.51 o 2.50 segun chipset), Qualcomm AI Hub Models para exportacion personalizada.
- Latencia y throughput: no disponibles en cifras concretas; la model card define la latencia como tiempo al primer token (encoder) y tiempo por token adicional (decoder), sin valores numericos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (audio) | Licencia | Enfoque |
|---|---|---|---|---|
| qualcomm/Whisper-Tiny | no disponible | 30 s | Apache 2.0 | ASR edge optimizado para NPU Qualcomm |
| openai/whisper-tiny | ~39 M (referencia) | 30 s | MIT (original) | ASR generalista, sin optimizacion edge |
| openai/whisper-base | ~74 M (referencia) | 30 s | MIT (original) | ASR generalista con mayor precision, mas coste |
| qualcomm/Whisper-Base (si existe) | no disponible | 30 s | Apache 2.0 | Variante mayor optimizada por Qualcomm |

No se dispone de datos de rendimiento comparativo (WER, latencia) en la informacion proporcionada para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar de Whisper, cabe esperar los sesgos del modelo original en acentos, dialectos y dominio, pero no se confirman en esta ficha.
- Riesgo de alucinacion: Whisper es conocido por generar texto plausible en segmentos de silencio o ruido; la model card no aborda este comportamiento en la version optimizada.
- Limitaciones de contexto: la ventana de audio esta limitada a 30 segundos por pasada; audios mas largos requieren segmentacion manual o iterativa.
- Idiomas soportados: no se especifican en la informacion disponible; la model card no lista la cobertura linguistica de esta variante.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint original de Whisper y del SDK Qualcomm Voice AI, que puede tener terminos propios.
- Caveat de produccion: los artefactos precompilados estan ligados a versiones concretas de QAIRT y ONNX Runtime y a chipsets especificos; cambiar de chipset o de version de SDK puede requerir recompilacion.
- Dependencia de hardware Qualcomm: el rendimiento optimizado se obtiene en NPU Hexagon; en otros hardware el modelo puede ejecutarse en su forma PyTorch pero sin las ventajas de la optimizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/Whisper-Tiny
- Repositorio Qualcomm AI Hub Models (whisper_tiny): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/whisper_tiny
- Implementacion de referencia en transformers v4.42.3: https://github.com/huggingface/transformers/tree/v4.42.3/src/transformers/models/whisper
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Registro en Qualcomm AI Hub: https://myaccount.qualcomm.com/signup
- SDK Qualcomm Voice AI (Qualcomm Package Manager): https://qpm.qualcomm.com/#/main/tools/details/VoiceAI_ASR
- Sitio corporativo de Qualcomm: https://www.qualcomm.com/
