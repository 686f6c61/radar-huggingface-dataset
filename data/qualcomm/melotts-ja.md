# qualcomm/MeloTTS-JA

## Resumen

MeloTTS-JA es una exportación optimizada del modelo de síntesis de voz MeloTTS (texto a audio) para japonés, publicada por Qualcomm en su catálogo Qualcomm AI Hub Models. El modelo original procede de la librería MeloTTS de MyShell, que cubre inglés, chino, coreano, japonés y español, y esta variante concreta se distribuye como artefactos precompilados y cuantizados para ejecutarse en dispositivos con chipsets Snapdragon y Dragonwing de Qualcomm.

El problema que resuelve es la conversión de texto en japonés a voz de forma local (on-device), sin depender de servicios en la nube, con latencia baja y consumo energético reducido. La relevancia actual radica en que la inferencia de TTS en el propio dispositivo permite asistentes de voz offline, accesibilidad y experiencias en tiempo real en móviles, PC con Snapdragon X y plataformas embebidas.

La información disponible no detalla el tamaño del modelo, la arquitectura interna ni la longitud de contexto, por lo que esos datos se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de síntesis de voz texto-a-audio) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | mixed_with_float, w8a16 (runtime VOICE_AI) |
| Idiomas soportados | japonés (JA) |
| Licencia | MIT |
| Formato de pesos | artefactos precompilados para Qualcomm Voice AI SDK (QAIRT 2.51); exportables mediante Qualcomm AI Hub Models |

## Arquitectura y entrenamiento

No se proporcionan detalles sobre la arquitectura interna del modelo (tipo de red, capas, mecanismo de atención ni componentes de vocoder) en la información disponible. Se trata de una exportación de MeloTTS-JA, la implementación de MeloTTS de MyShell, optimizada para dispositivos Qualcomm mediante el flujo de compilación, perfilado y evaluación de Qualcomm AI Hub Workbench.

No hay información sobre el conjunto de datos de entrenamiento, número de tokens, técnicas de ajuste (RLHF, DPO) ni innovaciones técnicas específicas más allá de la cuantización y compilación para NPU/CPU de Qualcomm. Los artefactos se ofrecen en dos precisiones (mixed_with_float y w8a16) para distintos chipsets, con SDK QAIRT 2.51.

## Capacidades

- Síntesis de voz (texto a audio) en japonés.
- Generación de audio en tiempo real (tag `real_time`).
- Ejecución on-device en dispositivos Qualcomm (móviles, PC y plataformas embebidas).
- Compatibilidad con el Qualcomm Voice AI SDK para despliegue en dispositivo.
- Exportación personalizada mediante la librería Qualcomm AI Hub Models.
- No se documentan capacidades de tool calling, agentes, razonamiento ni visión (no aplica a un modelo TTS).

## Casos de uso

- Asistentes de voz offline en móviles: el modelo puede generar respuestas habladas en japonés sin conexión, ejecutándose en la NPU del Snapdragon y reduciendo la latencia frente a soluciones en la nube.
- Accesibilidad en dispositivos: lectura en voz alta de notificaciones, mensajes o contenido de pantalla para usuarios con discapacidad visual, aprovechando la inferencia local.
- Automoción y plataformas embebidas: avisos y navegación por voz en sistemas basados en chipsets Qualcomm (por ejemplo, SA8775P o Dragonwing), donde la privacidad y la ausencia de red son requisitos.
- Atención al cliente en kioscos o dispositivos físicos: respuestas habladas en japonés con baja latencia y sin coste por petición, integradas en el firmware del dispositivo.
- PC con Snapdragon X: integración de TTS en aplicaciones de escritorio para lectura de documentos o asistencia por voz, aprovechando la NPU del chipset.
- Videojuegos y experiencias interactivas: generación de voces en tiempo real para personajes o narración dinámica en dispositivos con Snapdragon.
- Prototipado e investigación: exportación con configuraciones personalizadas mediante Qualcomm AI Hub Models para evaluar el modelo en distintos chipsets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una sección de "performance summary" con datos de rendimiento por dispositivo, pero los valores concretos no se incluyen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el modelo está orientado a ejecución en NPU/CPU de Qualcomm, no a GPU convencional).
- GPU recomendadas: no aplica; el despliegue objetivo son chipsets Qualcomm (Snapdragon 8 Elite Gen 5/Gen 6, Snapdragon 8 Elite, Snapdragon X2 Elite, Snapdragon X Elite, Snapdragon X Plus 8-Core, Dragonwing IQ-8275, Dragonwing QCS8550, SA8775P, Dragonwing IQ-9075, SA7255P).
- Cabe en consumer GPU: no disponible; el modelo está pensado para dispositivos con NPU Qualcomm.
- Opciones de despliegue: Qualcomm Voice AI SDK (descargado desde Qualcomm Package Manager), Qualcomm AI Hub Models para exportación personalizada, Qualcomm AI Hub Workbench para compilar y perfilar.
- Latencia y throughput estimados: no disponibles; la model card indica que hay datos por dispositivo en la sección de rendimiento, pero no se incluyen cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| MeloTTS-JA (Qualcomm) | TTS on-device optimizado para Qualcomm | Japonés | MIT | Artefactos precompilados para chipsets Qualcomm |
| MeloTTS (MyShell, original) | TTS multi-idioma | Inglés, chino, coreano, japonés, español | MIT | Repositorio GitHub de MyShell |
| Otros modelos TTS on-device | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta japonés; no se documentan otros idiomas en esta variante.
- No hay información sobre sesgos, calidad de voz ni riesgo de alucinación (en TTS, errores de pronunciación o prosodia).
- La licencia MIT permite uso comercial, pero el despliegue está condicionado al Qualcomm Voice AI SDK y a los chipsets soportados.
- Los artefactos están ligados a versiones específicas del runtime (QAIRT 2.51) y a chipsets concretos; la portabilidad a otras plataformas no está garantizada.
- No se proporcionan datos de tamaño del modelo ni de requisitos de memoria, lo que dificulta la planificación de recursos.
- La model card indica que hay datos de rendimiento por dispositivo, pero no se incluyen en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/MeloTTS-JA
- Repositorio MeloTTS original (MyShell): https://github.com/myshell-ai/MeloTTS
- Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/melotts_ja
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Qualcomm Package Manager (Voice AI SDK): https://qpm.qualcomm.com/#/main/tools/details/VoiceAI_TTS
- Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
