# qualcomm/Whisper-Tiny

## Resumen

Whisper-Tiny es la variante mas pequena de la familia Whisper de OpenAI para reconocimiento automatico del habla (ASR), en su version optimizada por Qualcomm para inferencia en dispositivos edge con chips Snapdragon y Dragonwing. El modelo transcribe audio en ingles y otros idiomas a texto, con un maximo de 30 segundos por fragmento de audio, y esta pensado para ejecutarse localmente en moviles, portatiles y plataformas IoT de Qualcomm sin depender de la nube.

Qualcomm parte de la implementacion de Whisper-Tiny en Transformers (v4.42.3) y modifica la arquitectura para adaptarla al hardware: sustituye la atencion multi-cabeza (MHA) por atencion de una sola cabeza (SHA) y reemplaza capas lineales por capas convolucionales. El repositorio distribuye artefactos pre-exportados en formato QNN ONNX y context binary listos para desplegar con QAIRT 2.51 y el Qualcomm Voice AI SDK, con compilacion y perfilado gestionados mediante Qualcomm AI Hub Workbench.

Su relevancia actual radica en que permite ASR de baja latencia y consumo reducido completamente en el dispositivo, sin enviar audio a servidores externos, lo que facilita casos de privacidad y operacion offline. La licencia Apache 2.0 y el soporte de multiples chipsets (desde Snapdragon 8 Gen 1 hasta Snapdragon 8 Elite Gen 6 y Dragonwing IQ-8275/IQ-9075) lo convierten en una opcion practica para integracion en productos de consumo y entornos industriales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) modificado: atencion de una sola cabeza (SHA) en lugar de MHA y capas convolucionales en lugar de lineales |
| Parametros totales | no disponible (variante "Tiny" de Whisper; el conteo exacto no figura en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; audio de hasta 30 segundos por fragmento |
| Tipos de cuantizacion | float (artefactos distribuidos en precision float; no se detallan otras precisiones) |
| Idiomas soportados | no disponible (la informacion de Hugging Face indica "no disponibles"; la model card no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (libreria pytorch); artefactos precompilados PRECOMPILED_QNN_ONNX y QNN_CONTEXT_BINARY |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura encoder-decoder de Whisper, basada en transformer, pero con dos modificaciones orientadas a la inferencia en el Neural Processing Unit (NPU) de Qualcomm: la atencion multi-cabeza se sustituye por atencion de una sola cabeza y las capas lineales se reemplazan por capas convolucionales. Estas sustituciones reducen el coste computacional y mejoran la compatibilidad con los kernels de QNN. El encoder procesa el audio de entrada y el decoder genera los tokens de transcripcion de forma autorregresiva; la model card define el tiempo hasta el primer token como la latencia del encoder y el tiempo por token adicional como la latencia del decoder.

No se proporcionan detalles sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni si hubo etapas de RLHF o DPO en la informacion disponible. Tampoco se documenta el proceso exacto de destilacion o conversion desde el Whisper-Tiny original de OpenAI (identificado en la model card como el modelo base de Hugging Face) ni el coste de la adaptacion a SHA y convoluciones. La model card indica un rendimiento robusto en entornos ruidosos y en transcripcion de audio largo dentro del limite de 30 segundos.

## Capacidades

- Reconocimiento automatico del habla (ASR) en linea: transcripcion de audio de hasta 30 segundos por fragmento.
- Transcripcion de audio en entornos realistas y ruidosos, segun la model card.
- Inferencia en dispositivo (edge) con QNN ONNX y QNN context binary sobre chipsets Snapdragon y Dragonwing.
- Integracion con el Qualcomm Voice AI SDK para despliegue en dispositivos.
- Exportacion con configuraciones personalizadas mediante la libreria Qualcomm AI Hub Models.
- Perfilado y evaluacion en dispositivos Qualcomm alojados a traves de Qualcomm AI Hub Workbench.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento explicito.

## Casos de uso

- Dictado en movil y portatil: el modelo transcribe voz a texto localmente en chipsets Snapdragon 8 Gen 1 o superiores, sin enviar audio a la nube, lo que reduce la latencia y protege la privacidad del usuario.
- Subtitulado en tiempo real de reuniones o clases: al procesar fragmentos de hasta 30 segundos con baja latencia de encoder y decoder, puede alimentar interfaces de subtitulos en directo en dispositivos compatibles.
- Asistentes de voz embebidos: integrado mediante el Qualcomm Voice AI SDK, sirve de front-end ASR en electrodomesticos, coches o wearables con chipsets Dragonwing.
- Transcripcion offline en entornos industriales: en dispositivos con Snapdragon X Elite, X Plus o Dragonwing IQ-9075, permite registrar ordenes de trabajo o incidencias por voz sin conectividad.
- Accesibilidad para personas con movilidad reducida: transcripcion de comandos de voz en aplicaciones Android que requieren procesamiento local y cumplimiento estricto de privacidad.
- Sistemas de atencion al cliente en tienda fisica: en cabinas o terminales con Snapdragon 8 Elite, el modelo puede capturar y transcribir consultas de usuarios para su posterior clasificacion por otro modulo de texto.
- Aplicaciones de campo con ruido ambiental: la model card destaca buen rendimiento en entornos ruidosos, adecuado para registro de voz en obras, fabricas o transporte.
- Telemetria y etiquetado de audio IoT: procesamiento por lotes de grabaciones breves en gateways con chipsets QCS8550 o IQ-8275, sin salida a servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona una seccion de "performance summary" con rendimiento por dispositivo, pero en los datos proporcionados no aparece la tabla con cifras concretas (latencia, throughput, WER u otras metricas). No se inventan numeros.

## Requisitos de hardware

- El repositorio ocupa 10.1 GB y contiene artefactos precompilados por chipset, no un unico peso: cada descarga corresponde a un dispositivo concreto (Snapdragon 8 Elite Gen 5 For Galaxy, Snapdragon 8 Elite, Snapdragon X2 Elite, X Elite, X Plus 8-Core, Snapdragon 8 Gen 1, Dragonwing IQ-8275, QCS8550 Proxy, IQ-9075, Snapdragon 8 Elite Extreme Gen 6, Snapdragon 8 Elite Gen 6).
- VRAM/RAM estimada para inferencia: no disponible. Al ser una variante "Tiny" y ejecutarse en NPU de movil, el consumo esperado es muy bajo, pero la informacion proporcionada no incluye cifras de memoria.
- GPU recomendadas: el modelo no esta pensado para GPU de escritorio; los artefactos estan compilados para NPU de Qualcomm (QAIRT 2.51, ONNX Runtime 1.30.0).
- Compatibilidad con GPU de consumo (RTX 4090, etc.): no documentada en la informacion disponible. Para uso en escritorio habria que recurrir al Whisper-Tiny original de Hugging Face.
- Opciones de despliegue: Qualcomm AI Hub Models (v0.70.0), Qualcomm AI Hub Workbench, Qualcomm Voice AI SDK (disponible en Qualcomm Package Manager), QNN ONNX y QNN context binary. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan valores numericos; la model card define el tiempo al primer token como latencia del encoder y el tiempo por token adicional como latencia del decoder, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| qualcomm/Whisper-Tiny | no disponible (variante Tiny) | 30 s por fragmento | Apache 2.0 | NPU Qualcomm (QNN, Voice AI SDK) | Modificado con SHA y convoluciones |
| Whisper-Tiny original (Hugging Face) | no disponible en esta ficha | 30 s por fragmento | Apache 2.0 | PyTorch / Transformers, CPU/GPU | Base sobre la que se construye esta version |
| Otras variantes Whisper (Small/Medium/Large) | no disponible en esta ficha | 30 s por fragmento | Apache 2.0 / MIT segun variante | PyTorch / Transformers | Mayor calidad, mayor coste; no optimizadas para NPU Qualcomm |

La comparativa se limita a la referencia a la implementacion base de Transformers v4.42.3 citada en la model card, dado que no se han encontrado en la informacion otras variantes con cifras de rendimiento comparables.

## Limitaciones y advertencias

- Ambito de audio limitado: la model card indica transcripcion de fragmentos de audio de hasta 30 segundos; audio mas largo requiere troceado y gestion de solapamientos.
- Idiomas: la informacion de Hugging Face marca los idiomas como "no disponibles" y la model card no lista coberturas; no se puede asumir soporte multilingue sin verificarlo.
- Modificaciones arquitectonicas: la sustitucion de MHA por SHA y de lineales por convoluciones puede degradar la precision respecto al Whisper-Tiny original; no hay datos de WER publicados en la informacion disponible.
- Portabilidad: los artefactos distribuidos estan compilados para chipsets y versiones especificas (QAIRT 2.51, ONNX Runtime 1.30.0); no funcionan fuera del ecosistema Qualcomm sin reexportacion.
- Dependencia de herramientas propietarias de despliegue: el SDK Voice AI SDK se descarga via Qualcomm Package Manager y algunos chipsets son plataformas moviles o industriales, no GPU de proposito general.
- Sesgos: no se documentan sesgos especificos; al derivar de un modelo ASR de gran escala es esperable sesgo por acento, idioma y calidad de microfono, pero no hay datos en la informacion.
- Riesgo de alucinacion en transcripcion: no evaluado en la informacion disponible; es un riesgo conocido en modelos ASR en segmentos silenciosos o ruidosos, pero sin mediciones publicadas aqui.
- Licencia Apache 2.0: permite uso comercial con obligaciones de atribucion; el SDK Voice AI SDK y la infraestructura Qualcomm tienen sus propios terminos no cubiertos por la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Whisper-Tiny
- Libreria Qualcomm AI Hub Models (v0.70.0): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/whisper_tiny
- Implementacion de Whisper en Transformers (v4.42.3): https://github.com/huggingface/transformers/tree/v4.42.3/src/transformers/models/whisper
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Qualcomm Package Manager (Voice AI SDK): https://qpm.qualcomm.com/#/main/tools/details/VoiceAI_ASR
- Qualcomm (sitio corporativo): https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
- Qualcomm en Wikipedia: https://en.wikipedia.org/wiki/Qualcomm
- Artefactos precompilados (ejemplo para Snapdragon 8 Elite Gen 5 For Galaxy): https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/whisper_tiny/releases/v0.70.0/whisper_tiny-precompiled_qnn_onnx-float-qualcomm_snapdragon_8_elite_gen5_for_galaxy.zip
