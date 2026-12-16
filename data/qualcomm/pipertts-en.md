# qualcomm/PiperTTS-EN

## Resumen

PiperTTS-EN es un modelo de síntesis de voz (text-to-audio) en inglés, derivado de la librería open source PiperTTS de Rhasspy, empaquetado y optimizado por Qualcomm para su despliegue en dispositivos con chips Snapdragon y plataformas Dragonwing. El repositorio no contiene un modelo entrenado desde cero, sino artefactos pre-exportados y compilados con el runtime VOICE_AI de Qualcomm (QAIRT), listos para ejecutarse en hardware Qualcomm con latencia de tiempo real.

El modelo resuelve el problema de la síntesis de voz en el borde (on-device TTS) para aplicaciones Android, automoción e IoT, donde no se puede depender de servicios en la nube. Su relevancia radica en que ofrece una ruta de despliegue reproducible: los pesos se exportan desde los checkpoints originales de Piper y se compilan para cada chipset concreto mediante Qualcomm AI Hub Workbench.

La información pública disponible es limitada: no se detallan parámetros totales, arquitectura interna ni idiomas más allá del inglés que indica el nombre. El tamaño del decodificador CharSiU se reporta en 21,9 MB en float y 6,01 MB en cuantización w8a16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (decodificador CharSiU, segun la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (TTS); longitud maxima de secuencia decodificada: 64 tokens |
| Tipos de cuantizacion | float y w8a16 (tamano del decodificador CharSiU: 21,9 MB en float, 6,01 MB en w8a16) |
| Idiomas soportados | ingles (segun el nombre del modelo; la model card no detalla lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | artefactos pre-exportados para VOICE_AI (QAIRT); checkpoint base rhasspy/piper-checkpoints; libreria pytorch |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. Se sabe que PiperTTS-EN se basa en la implementación de PiperTTS de Rhasspy (https://github.com/rhasspy/piper) y que los checkpoints provienen de rhasspy/piper-checkpoints. La model card menciona un componente denominado CharSiU (charsiu_decoder y charsiu_encoder), que corresponde al módulo de conversión de texto a fonemas del pipeline de Piper.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la optimización para el runtime VOICE_AI de Qualcomm y la compilación con Qualcomm AI Hub Workbench para distintos chipsets.

## Capacidades

- Síntesis de voz (text-to-audio) en inglés a partir de texto.
- Ejecución en tiempo real en dispositivos Qualcomm (etiqueta real_time).
- Despliegue en Android y en plataformas Snapdragon, Dragonwing y SA/QCS de Qualcomm.
- Exportación con configuraciones personalizadas: pesos ajustados (fine-tuned), formas de entrada personalizadas y configuraciones de dispositivo y runtime.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No se documenta soporte multilingüe más allá del inglés implícito en el nombre.

## Casos de uso

- Asistentes de voz en Android: el modelo puede integrarse en aplicaciones móviles para leer respuestas de un asistente o notificaciones sin conexión a la nube, aprovechando la compilación específica para Snapdragon 8 Gen 1, 8 Gen 3 y 8 Elite.
- Navegación y avisos en automoción: los artefactos para SA8295P, SA8775P y SA7255P permiten generar avisos de voz en el vehículo con latencia local y sin depender de conectividad.
- Lectura de contenido en dispositivos IoT: en plataformas Dragonwing IQ-8275 e IQ-9075 se puede sintetizar voz para interfaces de usuario de dispositivos industriales o de campo.
- Accesibilidad: convertir texto de pantalla en audio para usuarios con discapacidad visual en dispositivos con Snapdragon X Elite o X2 Elite (portátiles y equipos de escritorio).
- Prototipado en Qualcomm AI Hub: usar el modelo como referencia para compilar y perfilar TTS en dispositivos alojados mediante Qualcomm AI Hub Workbench antes de llevar la aplicación a producción.
- Personalización de voces: exportar el modelo con checkpoints ajustados propios mediante la librería ai-hub-models para adaptar la voz a una marca o caso de uso concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica que existen métricas de rendimiento por dispositivo en Qualcomm AI Hub (https://aihub.qualcomm.com/models/pipertts_en), pero no se incluyen valores concretos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del decodificador CharSiU es de 21,9 MB en float y 6,01 MB en w8a16, lo que sugiere una huella muy reducida.
- GPU recomendadas: no aplica en el sentido habitual; el modelo está optimizado para NPU/DSP de chipsets Qualcomm.
- Chipsets soportados según los artefactos publicados: Snapdragon 8 Elite Gen 5 for Galaxy, Snapdragon 8 Elite for Galaxy, Snapdragon X2 Elite, Snapdragon X Elite, Snapdragon X Plus 8-Core, Snapdragon 8 Gen 3, Snapdragon 8 Gen 1, Dragonwing IQ-8275, Dragonwing QCS8550 (proxy), SA8775P, Dragonwing IQ-9075, SA7255P, SA8295P, Snapdragon 8 Elite Extreme Gen 6 y Snapdragon 8 Elite Gen 6.
- Opciones de despliegue: runtime VOICE_AI de Qualcomm con QAIRT 2.50 o 2.51; exportación personalizada mediante Qualcomm AI Hub Models (v0.69.0). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; la etiqueta real_time indica que el modelo está pensado para inferencia en tiempo real.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Se puede señalar que el modelo original PiperTTS de Rhasspy es la referencia directa, pero no se han facilitado métricas para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PiperTTS-EN (Qualcomm) | no disponible | 64 tokens de secuencia decodificada | MIT | Artefactos para chipsets Qualcomm |
| PiperTTS (Rhasspy) | no disponible | no disponible | MIT | Repositorio GitHub rhasspy/piper |
| Alternativas de TTS open source | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La información pública es escasa: no se documentan parámetros, arquitectura interna, datos de entrenamiento ni benchmarks.
- El modelo está orientado al inglés; no se garantiza soporte de otros idiomas.
- La longitud máxima de secuencia decodificada es de 64 tokens, lo que limita la longitud de las locuciones generadas por pasada.
- Los artefactos publicados están compilados para chipsets Qualcomm concretos; su uso en otro hardware requeriría reexportar el modelo.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones de los checkpoints originales de rhasspy/piper-checkpoints.
- No se documentan sesgos conocidos ni tasas de alucinación; en TTS el riesgo principal es la pronunciación incorrecta de texto no visto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/PiperTTS-EN
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/pipertts_en
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio ai-hub-models (PiperTTS-EN): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/pipertts_en
- Implementación original PiperTTS: https://github.com/rhasspy/piper
- Checkpoints de Piper: rhasspy/piper-checkpoints
- Qualcomm (web corporativa): https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
