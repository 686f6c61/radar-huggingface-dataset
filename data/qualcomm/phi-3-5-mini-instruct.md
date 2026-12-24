# qualcomm/Phi-3.5-mini-instruct

## Resumen

Phi-3.5-mini-instruct es un modelo de lenguaje de 3.800 millones de parametros desarrollado originalmente por Microsoft y exportado por Qualcomm para su ejecucion optimizada en dispositivos con chips Snapdragon. Se basa en un transformer denso entrenado con datos sinteticos y contenido web filtrado de alta calidad, con enfasis en razonamiento denso, y esta disenado para generacion de texto en entornos de recursos limitados.

La version de Qualcomm no modifica los pesos originales, sino que proporciona artefactos pre-exportados y cuantizados (w4a16 con algunas capas en w8a16) compilados con el runtime GENIE de Qualcomm AI Hub, listos para desplegar en Snapdragon X Elite, Snapdragon X2 Elite y Dragonwing IQ-X7181. La ventana de contexto gestionada por estos binarios es de 4.096 tokens, muy inferior a los 128.000 tokens que soporta el modelo original.

Su relevancia actual reside en que permite ejecutar inferencia local de un modelo de calidad razonable directamente en portatiles y dispositivos ARM sin GPU dedicada, con tasas de generacion de entre 10,2 y 34,25 tokens por segundo segun el chipset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only) |
| Parametros totales | 3,8 mil millones (3.8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en los binarios Qualcomm (512, 1024, 2048, 3072, 4096); 128K en el modelo original de Microsoft |
| Tipos de cuantizacion | w4a16 y w8a16 (capas seleccionadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Artefactos GENIE/QNN pre-exportados (los originales en safetensors en el repo de Microsoft) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 3.800 millones de parametros. Segun la model card, fue entrenado sobre los mismos conjuntos de datos que la familia Phi-3: datos sinteticos y webs publicas filtradas, con foco en contenido de alta calidad y razonamiento denso. El proceso de mejora incluyo ajuste supervisado (SFT), optimizacion de politica proximal (PPO) y optimizacion de preferencias directas (DPO) para mejorar el seguimiento de instrucciones y la seguridad.

Qualcomm no aporta detalles adicionales sobre la arquitectura ni sobre el entrenamiento; la exportacion consiste en la compilacion del grafo a QNN con cuantizacion de pesos a 4 bits (activaciones a 16 bits) y un procesador de prompt con longitud de entrada de 128 tokens. El runtime empleado es GENIE y el SDK minimo requerido es QAIRT 2.43.1.

## Capacidades

- Generacion de texto e instrucciones en formato conversacional.
- Razonamiento y resolucion de tareas de logica y matematicas basicas, segun el entrenamiento orientado a razonamiento denso del modelo original.
- Generacion y comprension de codigo (heredadas del modelo base de Microsoft).
- Capacidades multilingues: la model card no especifica los idiomas concretos.
- Uso local en dispositivos ARM con runtime GENIE de Qualcomm.
- No se documenta soporte de tool calling, function calling, agentes, vision ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistentes conversacionales locales en portatiles Snapdragon: el modelo se integra mediante GENIE con contexto de hasta 4.096 tokens, adecuado para dialogos cortos sin enviar datos a la nube.
- Autocompletado y generacion de texto en aplicaciones Android nativas: los binarios precompilados evitan la gestion manual de la cuantizacion y exponen un runtime de bajo nivel optimizado para NPU/CPU Snapdragon.
- Resumen de documentos breves en escenarios con requisitos de privacidad: los datos permanecen en el dispositivo y la ventana de 4.096 tokens permite procesar notas, correos o fichas cortas.
- Prototipado de aplicaciones de IA generativa on-device: Qualcomm AI Hub Workbench permite compilar, perfilar y evaluar el modelo en dispositivos alojados sin disponer de hardware fisico.
- Generacion de codigo en entornos de desarrollo sobre dispositivos ARM: el modelo puede invocarse localmente para autocompletado o explicacion de fragmentos, siempre que la tarea encaje en 4.096 tokens.
- Evaluacion comparativa de rendimiento entre chipsets: las metricas de tokens por segundo (10,2 en X Elite, 34,25 en X2 Elite) permiten dimensionar aplicaciones desplegables en distintos modelos de portatil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unicamente se incluyen metricas de velocidad de inferencia en dispositivos Qualcomm:

| Runtime | Precision | Chipset | Contexto | Tokens/s |
|---|---|---|---|---|
| QNN_CONTEXT_BINARY | w4a16 | Snapdragon X2 Elite | 4096 | 34,25 |
| QNN_CONTEXT_BINARY | w4a16 | Snapdragon X Elite | 4096 | 10,2 |
| QNN_CONTEXT_BINARY | w4a16 | Dragonwing IQ-X7181 | 4096 | 10,2 |

## Requisitos de hardware

- Dispositivos objetivo: Snapdragon X2 Elite, Snapdragon X Elite y Snapdragon X Plus 8-Core (artefactos GENIE para QAIRT 2.43), ademas de Dragonwing IQ-X7181.
- SDK minimo: QAIRT 2.43.1.
- VRAM estimada: no disponible; el despliegue es sobre NPU/CPU integrada en el chipset, con pesos cuantizados a 4 bits (w4a16) y algunas capas a 8 bits.
- GPU dedicada: no requerida; el modelo no se distribuye aqui para CUDA, A100, H100 ni RTX 4090.
- Consumidor: cabe en portatiles y mini-PCs con Snapdragon X, sin GPU discreta.
- Opciones de despliegue: runtime GENIE de Qualcomm, compilacion mediante Qualcomm AI Hub Workbench (qai_hub_models) y tutorial LLM on-device de ai-hub-apps. Para el modelo original de Microsoft existen formatos GGUF/llama.cpp y otros, pero no forman parte de este repositorio.
- Rendimiento: entre 10,2 y 34,25 tokens por segundo en generacion, segun chipset, con longitud de prompt de 128 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Phi-3.5-mini-instruct (Qualcomm) | 3,8B | 4.096 en binarios GENIE | MIT | Hugging Face y Qualcomm AI Hub |
| Phi-3.5-mini-instruct (Microsoft) | 3,8B | 128K | MIT | Hugging Face |
| Otros modelos de ~3-4B de la misma categoria | no disponible | no disponible | no disponible | no disponible |

La comparativa con otras alternativas de tamano equivalente no puede completarse con la informacion proporcionada; la diferencia principal frente a la version original de Microsoft es el contexto reducido (4.096 frente a 128K) a cambio de compilacion especifica para Snapdragon.

## Limitaciones y advertencias

- Contexto efectivo limitado a 4.096 tokens en los binarios Qualcomm, frente a los 128K del modelo original; no sirve para tareas de contexto largo.
- Prompt de entrada limitado a 128 tokens en el procesador de prompt, lo que restringe la longitud del mensaje inicial.
- Riesgo de alucinacion propio de un modelo de 3,8B entrenado con datos sinteticos; se recomienda verificacion en aplicaciones sensibles.
- Sesgos: no se documentan sesgos concretos, pero los datos de entrenamiento incluyen web filtrada, con los sesgos habituales de este tipo de corpus.
- Idiomas soportados no especificados en la ficha; no conviene asumir un multilingue equilibrado.
- Licencia MIT, pero la model card del original y las restricciones de uso listadas por el autor prohiben aplicaciones como vigilancia biometrica, puntuacion social, reconocimiento de emociones, seleccion laboral, educacion, justicia, aplicaciones criticas o manipulacion subliminal.
- Dependencia estricta de hardware Qualcomm y del SDK QAIRT 2.43.1; no es portable a otros entornos sin reexportar el modelo.
- El repo indica tamano de 0.0 GB y 0 descargas, lo que sugiere que los artefactos se distribuyen principalmente mediante enlaces externos de Qualcomm AI Hub.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Phi-3.5-mini-instruct
- Modelo original en Hugging Face: https://huggingface.co/microsoft/Phi-3.5-mini-instruct
- Licencia original: https://huggingface.co/microsoft/Phi-3.5-mini-instruct/blob/main/LICENSE
- Articulo tecnico de Phi-3: https://arxiv.org/abs/2404.14219
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/phi_3_5_mini_instruct
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio qai_hub_models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/phi_3_5_mini_instruct
- Tutorial de despliegue LLM on-device: https://github.com/quic/ai-hub-apps/tree/main/tutorials/llm_on_genie
- Comunidad en Slack: https://aihub.qualcomm.com/community/slack
