# qualcomm/MeloTTS-ZH

## Resumen

MeloTTS-ZH es la variante en chino del sistema de sintesis de voz MeloTTS, exportada y optimizada por Qualcomm para su despliegue en dispositivos con chips Snapdragon y Dragonwing. El modelo original procede del proyecto MeloTTTS de MyShell AI, una libreria TTS multilingue que cubre ingles, chino, coreano, japones y espanol. Esta publicacion en Hugging Face no contiene los pesos en formato generico, sino artefactos pre-exportados y compilados con Qualcomm AI Hub Workbench para ejecutarse en el runtime VOICE_AI de Qualcomm.

La relevancia de esta ficha radica en que el modelo esta disenado para inferencia en el dispositivo (on-device), con enfasis en baja latencia y ejecucion en tiempo real sobre hardware movil y de borde, no en GPU de servidor. Las etiquetas del repositorio (`real_time`, `android`) y el pipeline `text-to-audio` confirman ese enfoque. La licencia es MIT, lo que facilita la integracion comercial, aunque el acceso practico a los binarios esta condicionado al SDK de Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | mixed_with_float, w8a16 (precisones de exportacion para VOICE_AI) |
| Idiomas soportados | chino (variante ZH); el proyecto MeloTTS original soporta ingles, chino, coreano, japones y espanol |
| Licencia | MIT |
| Formato de pesos | artefactos pre-exportados para Qualcomm VOICE_AI SDK (QAIRT 2.50 y 2.51); libreria PyTorch |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de MeloTTS-ZH ni los datos de entrenamiento empleados. Se sabe que el proyecto base MeloTTS es una libreria de sintesis de voz de alta calidad y que esta variante corresponde a la implementacion ZH del repositorio `myshell-ai/MeloTTS`. No se proporcionan datos sobre numero de tokens, composicion del dataset, ni si se aplico RLHF, DPO u otras tecnicas de ajuste.

La innovacion tecnica destacable en esta publicacion no esta en el modelo en si, sino en el proceso de exportacion y optimizacion: Qualcomm AI Hub Workbench compila, perfila y evalua el modelo para distintos chipsets, generando artefactos especificos por plataforma en precisiones `mixed_with_float` y `w8a16`. El despliegue se realiza mediante el Qualcomm Voice AI SDK, descargable desde Qualcomm Package Manager.

## Capacidades

- Sintesis de voz (text-to-audio) en chino.
- Ejecucion en tiempo real en dispositivos Qualcomm (etiqueta `real_time`).
- Compatibilidad con Android y con el runtime VOICE_AI.
- Despliegue on-device en chipsets Snapdragon 8 Elite Gen 5, Snapdragon 8 Elite, Snapdragon X2 Elite, Snapdragon X Elite, Snapdragon X Plus 8-Core, Snapdragon 8 Gen 3, Dragonwing IQ-8275, QCS8550, SA8775P, IQ-9075, SA7255P, entre otros.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision; es un modelo exclusivamente TTS.

## Casos de uso

- Asistentes de voz en dispositivos moviles: el modelo sintetiza respuestas en chino directamente en el terminal, sin depender de la nube, gracias a los artefactos VOICE_AI optimizados para Snapdragon.
- Lectura de notificaciones y mensajes en tiempo real: la etiqueta `real_time` y la ejecucion on-device permiten convertir texto a audio con baja latencia en Android.
- Sistemas de navegacion y automocion: los chipsets Dragonwing y SA8775P estan orientados a vehiculo, donde la sintesis local evita latencia de red y problemas de privacidad.
- Dispositivos IoT y de borde con Qualcomm QCS8550 o IQ-9075: generacion de avisos hablados en chino en entornos industriales o domoticos.
- Accesibilidad: lectura en voz alta de contenido para usuarios con discapacidad visual en dispositivos Snapdragon X Elite (portatiles) y moviles.
- Kioscos y terminales interactivos: respuestas habladas en chino en puntos de atencion con hardware Qualcomm, sin coste de inferencia en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de "Performance Summary" con datos por dispositivo, pero no se incluyen valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo esta orientado a inferencia on-device en NPU/CPU de chipsets Qualcomm, no a GPU de servidor.
- GPU recomendadas: no aplica; el despliegue se realiza sobre Snapdragon 8 Elite Gen 5, Snapdragon 8 Elite, Snapdragon X2 Elite, Snapdragon X Elite, Snapdragon X Plus 8-Core, Snapdragon 8 Gen 3, Dragonwing IQ-8275, QCS8550, SA8775P, IQ-9075 y SA7255P.
- Cabe en consumer GPU: no es el escenario previsto; los artefactos son especificos para VOICE_AI SDK.
- Opciones de despliegue: Qualcomm Voice AI SDK (runtime VOICE_AI, QAIRT 2.50/2.51) y la libreria `qualcomm/ai-hub-models` para exportar con configuraciones personalizadas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MeloTTS-ZH (Qualcomm) | no disponible | no aplica (TTS) | MIT | Artefactos VOICE_AI por chipset en Hugging Face |
| MeloTTS original (MyShell AI) | no disponible | no aplica (TTS) | MIT | GitHub `myshell-ai/MeloTTS`, pesos PyTorch |
| Otros TTS multilingues (p. ej. Piper, Coqui) | no disponible | no aplica (TTS) | variable | Hugging Face / GitHub |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es especifico para chino (ZH); no cubre otros idiomas pese a que el proyecto MeloTTS original si lo hace.
- Los artefactos publicados estan atados a chipsets y versiones de QAIRT concretas; no son pesos genericos portables a cualquier hardware.
- El despliegue requiere el Qualcomm Voice AI SDK, descargable desde Qualcomm Package Manager, lo que anade una dependencia de proveedor.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de calidad subjetiva (MOS) en la informacion disponible.
- La licencia MIT permite uso comercial, pero conviene verificar los terminos del SDK de Qualcomm y del proyecto MeloTTS original.
- Al ser un modelo TTS, no aplican consideraciones de contexto largo ni de razonamiento; los riesgos se centran en calidad de sintesis, prosodia y posibles artefactos de audio.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/MeloTTS-ZH
- Repositorio original MeloTTS: https://github.com/myshell-ai/MeloTTS
- Qualcomm AI Hub Models (melotts_zh): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/melotts_zh
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Qualcomm Package Manager (Voice AI TTS SDK): https://qpm.qualcomm.com/#/main/tools/details/VoiceAI_TTS
- Web de Qualcomm: https://www.qualcomm.com/
