# qualcomm/PLaMo-1B

## Resumen

PLaMo-1B es un modelo de lenguaje pequeno (SLM) de 1.000 millones de parametros desarrollado por Preferred Networks (PFN) y distribuido por Qualcomm en un repositorio optimizado para dispositivos con chips Qualcomm. Forma parte de la serie PLaMo Lite y deriva tecnicamente de PLaMo-100B, un LLM de 100.000 millones de parametros creado por Preferred Elements (PFE), filial de PFN.

El modelo ha sido preentrenado con 4 billones de tokens de texto en japones e ingles de alta calidad, generados en parte por PLaMo-100B, y esta disenado para aplicaciones de IA en el borde: moviles, automocion y robotica industrial. Su relevancia actual radica en que ofrece un rendimiento en benchmarks japoneses (como Jaster en configuracion 0-shot y 4-shot) comparable al de LLMs de mayor tamano, con un coste computacional propio de un modelo de 1B.

Qualcomm publica en este repositorio pesos ya exportados y compilados para sus dispositivos mediante Qualcomm AI Hub Workbench, con cuantizacion w4a16 (y w8a16 en algunas capas), lo que permite ejecucion en el dispositivo con una tasa de respuesta de 68,21 tokens por segundo sobre el chipset Qualcomm Dragonwing Q-8750 con contexto de 4096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 1B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (longitud de entrada del prompt processor: 128 tokens) |
| Tipos de cuantizacion | w4a16 y w8a16 (en algunas capas) |
| Idiomas soportados | Japones e ingles |
| Licencia | other (disponible para compra; contacto via ai-hub-support@qti.qualcomm.com) |
| Formato de pesos | Pesos preexportados para Qualcomm AI Hub Models (runtime QNN_CONTEXT_BINARY); libreria pytorch |
| SDK minimo | QNN SDK 2.27.7 |

## Arquitectura y entrenamiento

PLaMo-1B es un modelo de lenguaje de tipo transformer con 1.000 millones de parametros y una ventana de contexto de 4096 tokens. La informacion disponible no detalla el numero de capas, dimensiones de atencion ni si emplea tecnicas como GQA o atencion lineal. El modelo se entrena sobre 4 billones de tokens de texto en japones e ingles, con datos de alta calidad generados por PLaMo-100B, el LLM de 100B de Preferred Elements. No se especifica en la informacion proporcionada si hubo fases de RLHF, DPO u otro ajuste por preferencias.

La innovacion principal del despliegue es la optimizacion para hardware Qualcomm: el modelo se compila con Qualcomm AI Hub Workbench y se ejecuta mediante el runtime QNN_CONTEXT_BINARY con cuantizacion w4a16 (y w8a16 en capas concretas). El flujo de inferencia es en dos fases: un prompt processor con secuencia de entrada de 128 tokens y un token generator para las iteraciones posteriores, lo que refleja un diseno orientado a la generacion incremental en el dispositivo.

## Capacidades

- Generacion de texto autoregresiva en japones e ingles.
- Razonamiento y comprension de lenguaje natural dentro de la ventana de 4096 tokens.
- Buen rendimiento en benchmarks japoneses (Jaster 0-shot y 4-shot) segun la model card.
- Ejecucion en el dispositivo (on-device) sobre chipsets Qualcomm con runtime QNN.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en movil: el modelo puede gestionar conversaciones multi-turno con hasta 4096 tokens de contexto ejecutandose localmente en el dispositivo, lo que evita enviar datos del usuario a la nube y reduce la latencia.
- Automocion: integracion en el sistema de infoentretenimiento para respuestas en japones e ingles sin conexion, aprovechando la cuantizacion w4a16 para ajustarse al presupuesto de memoria y potencia del vehiculo.
- Robotica industrial: generacion de instrucciones o respuestas en el propio robot para tareas de interaccion con operarios, con la ventaja de que el modelo cabe en memoria reducida y funciona sin red.
- Procesamiento de texto en japones en el borde: clasificacion, resumen o extraccion de informacion de documentos en japones en dispositivos con chipset Qualcomm, donde el rendimiento en Jaster es un indicador directo de calidad.
- Aplicaciones de privacidad reforzada: despliegue en moviles para tareas de texto donde los datos no deben salir del dispositivo, gracias a la ejecucion local con QNN.
- Prototipado con Qualcomm AI Hub Models: uso de la libreria ai-hub-models para exportar configuraciones personalizadas y perfilar el modelo en dispositivos Qualcomm alojados en AI Hub Workbench.

## Benchmarks y rendimiento

| Modelo | Runtime | Precision | Chipset | Contexto | Tasa de respuesta (tokens/s) |
|---|---|---|---|---|---|
| PLaMo-1B | QNN_CONTEXT_BINARY | w4a16 | Qualcomm Dragonwing Q-8750 | 4096 | 68,21 |

La model card menciona que PLaMo-1B obtiene resultados en Jaster 0-shot y 4-shot comparables a LLMs de mayor tamano, pero no se incluyen cifras numericas de esos benchmarks en la informacion disponible, por lo que no se reproducen valores concretos.

## Requisitos de hardware

- VRAM/memoria: con 1B de parametros en w4a16, el peso ocupa aproximadamente 0,5 GB (mas overhead de activaciones y KV cache); en w8a16 rondaria 1 GB. Cifras estimadas a partir del tamano y la precision, no publicadas por el autor.
- GPU recomendadas: el modelo esta optimizado para chipsets Qualcomm (Dragonwing Q-8750 y otros dispositivos compatibles con QNN SDK 2.27.7 o superior). Para ejecucion en GPU de escritorio no se documenta soporte especifico.
- GPU de consumo: por tamano (1B) cabria en GPUs de consumo con 4-8 GB de VRAM, pero no hay informacion de que existan pesos GGUF o un flujo de despliegue estandar para ellas.
- Opciones de despliegue: Qualcomm AI Hub Models (libreria ai-hub-models) y Qualcomm AI Hub Workbench con runtime QNN_CONTEXT_BINARY. No se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 68,21 tokens/s en Dragonwing Q-8750 con w4a16 y contexto de 4096, segun la tabla de rendimiento de la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| PLaMo-1B | 1B | 4096 | Japones e ingles | other (compra) | On-device Qualcomm (QNN) |
| Modelos SLM de ~1B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks ni especificaciones de modelos alternativos de la misma categoria, por lo que no se puede establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de 1B; no se publican tasas de alucinacion.
- Cobertura de idiomas limitada a japones e ingles; no se garantiza calidad en castellano ni en otros idiomas.
- La licencia es "other" y el modelo se ofrece para compra mediante contacto con Qualcomm; no es de uso libre y las condiciones comerciales no se detallan en la informacion disponible.
- La model card prohibe explicitamente usos como acceso a servicios esenciales, administracion de justicia, reconocimiento de emociones, sistemas biometricos, educacion, gestion laboral, scoring social, fuerzas de seguridad, infraestructura critica, control migratorio, policia predictiva, identificacion biometrica remota en espacios publicos, recomendadores de redes sociales, scraping de imagenes faciales y manipulacion subliminal.
- Requiere QNN SDK 2.27.7 o superior y hardware Qualcomm compatible; el flujo de inferencia esta dividido en prompt processor (128 tokens de entrada) y token generator, lo que condiciona la integracion.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran llamadas a funciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/PLaMo-1B
- Libreria Qualcomm AI Hub Models (plamo_1b): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/plamo_1b
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Comunidad AI Hub Slack: https://aihub.qualcomm.com/community/slack
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
- Web de Qualcomm: https://www.qualcomm.com/
