# qualcomm/IndusQ-1.1B

## Resumen

IndusQ-1.1B es una variante optimizada por Qualcomm del modelo Project Indus (1.2 mil millones de parametros aproximadamente, referido como 1.1B en el nombre del repositorio), un modelo de lenguaje para generacion de texto desarrollado originalmente por Tech Mahindra (Makers Lab) con supervision especifica para hindi y sus dialectos. Qualcomm publica en su repositorio de Hugging Face los ficheros ya exportados y compilados para sus plataformas, de modo que puedan ejecutarse en dispositivos con chipsets de la compania mediante el runtime QNN.

El modelo resuelve el problema de ejecutar un LLM de tamanio reducido en hardware movil de Qualcomm, con cuantizacion w4a16 (pesos de 4 bits, activaciones de 16 bits) y algunas capas en w8a16. Qualcomm no distribuye los pesos libremente: el modelo se ofrece mediante compra o licencia comercial y el repositorio actua como punto de acceso a los artefactos optimizados y a la herramienta de exportacion Qualcomm AI Hub Models.

Es relevante para desarrolladores que trabajan en inferencia on-device dentro del ecosistema Qualcomm (Snapdragon, Dragonwing), porque documenta un flujo completo de prompt processor + token generator con metricas de rendimiento por chipset, aunque con una ventana de contexto corta (1024 tokens de contexto maximo, 128 tokens de entrada para el prompt processor) y soporte solo para hindi e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de tipo transformer, segun la implementacion base Project Indus; no se detalla en la model card) |
| Parametros totales | 1B (aproximadamente 1.2B segun la model card; el nombre del modelo indica 1.1B) |
| Parametros activos | no aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 1024 tokens (contexto maximo); 128 tokens de entrada para el prompt processor; 4096 en la fila de rendimiento para Dragonwing Q-8750 |
| Tipos de cuantizacion | w4a16 con algunas capas en w8a16 |
| Idiomas soportados | hindi e ingles |
| Licencia | other (licencia comercial; disponibles opciones de compra, contacto con Qualcomm AI Hub Support) |
| Formato de pesos | artefactos compilados para QNN (QNN_CONTEXT_BINARY); implementacion base en PyTorch |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento del modelo. Se sabe que IndusQ-1.1B deriva de Project Indus, un modelo fundacional para lenguas indias de Tech Mahindra, y que la version publicada por Qualcomm es una reexportacion optimizada de esa implementacion base (disponible en el repositorio nickmalhotra/ProjectIndus). La model card indica que Indus es un modelo de 1.2 mil millones de parametros supervisado con fine-tuning (SFT) para hindi y dialectos.

La innovacion tecnica del repositorio de Qualcomm no reside en el entrenamiento sino en el despliegue: los pesos se han exportado a formato QNN con cuantizacion w4a16 (y w8a16 en unas pocas capas) y se ejecutan con un patron de prompt processor + token generator, con un requisito minimo de QNN SDK 2.27.7. La compilacion, perfilado y evaluacion se realizan mediante Qualcomm AI Hub Workbench.

## Capacidades

- Generacion de texto en hindi e ingles.
- Conversacion de tipo chat: el uso documentado consiste en iniciar la conversacion con el prompt processor y despues iterar con el token generator.
- Fine-tuning supervisado orientado a hindi y dialectos, segun la model card del modelo base.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistentes conversacionales on-device en hindi e ingles: el modelo puede integrarse en aplicaciones moviles que corran sobre chipsets Qualcomm para generar respuestas de texto sin conexion, con un contexto limitado a 1024 tokens.
- Autocompletado o generacion de texto en aplicaciones de escritorio movil (teclados, notas): el modelo encaja en dispositivos con memoria restringida gracias a la cuantizacion w4a16 y a su tamanio de 1B parametros.
- Traduccion y generacion de contenido bilingue hindi-ingles: el soporte documentado de ambos idiomas permite tareas de reescritura o generacion de texto en aplicaciones locales.
- Prototipado de inferencia en el ecosistema Qualcomm: el flujo exportado a QNN y el requisito de QNN SDK 2.27.7 permiten probar en el chipset real mediante Qualcomm AI Hub Workbench antes de integrar en produccion.
- Widgets o funciones de generacion de texto en aplicaciones de terceros para dispositivos Snapdragon/Dragonwing, mediante licencia comercial del modelo.
- Investigacion comparativa de modelos pequenos multilingues (hindi/ingles) en entornos on-device, dado que se publican metricas de tasa de respuesta por chipset (74,6 tokens por segundo en Dragonwing Q-8750 con contexto de 4096).

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros). Solo se publica una metrica de rendimiento de generacion:

| Modelo | Runtime | Precision | Chipset | Contexto | Tasa de respuesta (tokens/s) |
|---|---|---|---|---|---|
| IndusQ-1.1B | QNN_CONTEXT_BINARY | w4a16 | Qualcomm Dragonwing Q-8750 | 4096 | 74,6 |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 1B parametros en w4a16, el peso ocuparia aproximadamente 0,5-0,7 GB, y con capas w8a16 un poco mas, pero la model card no ofrece cifras de memoria.
- GPU recomendadas: hardware Qualcomm con soporte QNN SDK 2.27.7 o superior. La unica metrica publicada corresponde a Qualcomm Dragonwing Q-8750.
- No se indica compatibilidad con GPU de consumo (NVIDIA, AMD); el modelo se orienta al ecosistema Qualcomm.
- Opciones de despliegue: QNN_CONTEXT_BINARY, Qualcomm AI Hub Workbench y la libreria Qualcomm AI Hub Models para exportar con configuraciones personalizadas.
- Latencia y throughput: 74,6 tokens por segundo en Dragonwing Q-8750 con contexto de 4096, segun la tabla de rendimiento.
- Requisitos de software: QNN SDK 2.27.7 como version minima.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndusQ-1.1B (Qualcomm) | ~1B (1.2B en model card) | 1024 (4096 en fila de rendimiento) | Hindi, ingles | other (comercial, compra) | Repositorio de artefactos en HF bajo licencia comercial |
| Project Indus (nickmalhotra) | 1.2B | no disponible | Hindi y dialectos | no disponible | Hugging Face |
| Alternativas de ~1B para movil | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de Project Indus u otros modelos equivalentes en la informacion proporcionada, por lo que la comparativa de calidad no puede realizarse.

## Limitaciones y advertencias

- Licencia restrictiva: el modelo esta bajo licencia "other" y se distribuye mediante compra; el uso comercial requiere contactar con Qualcomm para conocer las condiciones.
- La model card prohibe explicitamente aplicaciones como servicios esenciales publicos y privados, administracion de justicia, reconocimiento emocional, biometria, educacion, empleo, explotacion de vulnerabilidades, puntuacion social, fuerzas de seguridad, infraestructura critica, control fronterizo, vigilancia predictiva, identificacion biometrica remota en espacios publicos, sistemas de recomendacion en redes sociales, scraping de imagenes faciales y manipulacion subliminal.
- Contexto muy limitado: 1024 tokens maximo y 128 tokens de entrada para el prompt processor, lo que restringe tareas de contexto largo.
- Soporte linguistico reducido: solo hindi e ingles; no se documentan otros idiomas.
- Riesgo de alucinacion no cuantificado: no se publican benchmarks ni evaluaciones de fiabilidad.
- El modelo es una reexportacion de Project Indus; la calidad de la version base no se detalla en esta model card.
- Dependencia de la cadena de herramientas de Qualcomm: se requiere QNN SDK 2.27.7 o superior y hardware compatible con QNN.

## Enlaces

- [Hugging Face: qualcomm/IndusQ-1.1B](https://huggingface.co/qualcomm/IndusQ-1.1B)
- [Implementacion base: nickmalhotra/ProjectIndus](https://huggingface.co/nickmalhotra/ProjectIndus)
- [Qualcomm AI Hub Models (libreria de exportacion)](https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/indus_1b)
- [Qualcomm AI Hub Workbench](https://workbench.aihub.qualcomm.com)
- [Project Indus: A Foundational Model for Indian Languages (Tech Mahindra)](https://www.techmahindra.com/makers-lab/indus-project/)
- [Comunidad AI Hub Slack](https://aihub.qualcomm.com/community/slack)
- [Contacto AI Hub Support](mailto:ai-hub-support@qti.qualcomm.com)
