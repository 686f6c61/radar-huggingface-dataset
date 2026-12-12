# qualcomm/IndusQ-1.1B

## Resumen

IndusQ-1.1B es una versión optimizada para dispositivos Qualcomm del modelo Project Indus, un modelo de lenguaje de aproximadamente 1.100-1.200 millones de parámetros desarrollado originalmente por Tech Mahindra y ajustado con supervisión (SFT) para hindi y sus dialectos. Qualcomm publica esta variante en su repositorio de Hugging Face como parte de Qualcomm AI Hub Models, con pesos pre-exportados y compilados para ejecutarse sobre la NPU Hexagon de los chipsets Qualcomm mediante el runtime QNN.

El modelo resuelve el problema de desplegar generación de texto en dispositivos móviles y edge con aceleración hardware nativa. Frente a la implementación original en PyTorch, esta versión incorpora cuantización de pesos a 4 y 8 bits (w4a16 y w8a16 en algunas capas) y está empaquetada para el flujo de trabajo de Qualcomm AI Hub Workbench, que permite compilar, perfilar y evaluar el modelo en dispositivos Qualcomm alojados en la nube.

Es relevante ahora porque representa uno de los pocos modelos de lenguaje de tamaño ~1B con soporte oficial de Qualcomm para inferencia on-device acelerada, con una tasa de generación reportada de 74,6 tokens por segundo en el chipset Dragonwing Q-8750. Su licencia es propietaria ("other") y el modelo está a la venta, lo que condiciona su uso a la negociación de una licencia comercial con Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (no se detalla la variante exacta en la model card) |
| Parametros totales | ~1.1B (la model card cita 1B y 1.2B en distintas secciones) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 1024 tokens en la configuración base; 4096 tokens en la medición de rendimiento sobre Dragonwing Q-8750; longitud de prompt del procesador: 128 tokens |
| Tipos de cuantizacion | w4a16 y w8a16 (algunas capas) |
| Idiomas soportados | Hindi (y dialectos) e inglés |
| Licencia | other (propietaria, modelo a la venta) |
| Formato de pesos | Pesos PyTorch pre-exportados para QNN (runtime Qualcomm); compatible con exportación mediante Qualcomm AI Hub Models |
| Runtime | QNN_CONTEXT_BINARY |
| Version mínima de QNN SDK | 2.27.7 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que es un modelo de generación de texto tipo LLM de aproximadamente 1B de parámetros. La información disponible indica que el modelo base Project Indus fue desarrollado por Tech Mahindra como modelo fundacional para lenguas indias y posteriormente ajustado con supervisión (SFT) para hindi y dialectos. No se especifica en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta variante no está en el modelo en sí, sino en el pipeline de despliegue: Qualcomm AI Hub Workbench compila el modelo para la NPU Hexagon, aplica cuantización mixta w4a16 con algunas capas en w8a16, y separa el flujo en un procesador de prompt (128 tokens de entrada) seguido de un generador de tokens iterativo. El resultado es un binario de contexto QNN que se ejecuta de forma nativa en el chipset, sin necesidad de un runtime de PyTorch en el dispositivo.

## Capacidades

- Generación de texto conversacional en hindi e inglés, con ajuste específico para hindi y sus dialectos.
- Inicio de conversación mediante un procesador de prompt dedicado y generación iterativa de tokens posterior.
- Inferencia on-device acelerada por hardware en chipsets Qualcomm compatibles con QNN SDK 2.27.7 o superior.
- Cuantización mixta de pesos para reducir el uso de memoria y aumentar el throughput en dispositivos móviles.
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso, visión, audio ni modo de pensamiento extendido.
- Capacidades multilingües limitadas a hindi e inglés según la model card.

## Casos de uso

- Asistentes conversacionales on-device en hindi e inglés: el modelo puede gestionar diálogos multi-turno dentro de una ventana de contexto de 1024 tokens, adecuada para interacciones breves en aplicaciones móviles donde la privacidad y la latencia importan.
- Traducción y asistencia lingüística hindi-inglés en aplicaciones de mensajería: su ajuste específico para hindi y dialectos lo hace adecuado para sugerencias de texto y respuestas rápidas sin enviar datos a la nube.
- Generación de texto en aplicaciones Android: al estar empaquetado para QNN y la NPU Hexagon, puede integrarse en apps nativas que aprovechen la aceleración hardware sin depender de servidores externos.
- Procesamiento de texto en dispositivos edge con conectividad limitada: la inferencia local elimina la dependencia de red en escenarios de campo, zonas rurales o entornos con conectividad intermitente.
- Prototipado y evaluación de modelos on-device: Qualcomm AI Hub Workbench permite compilar, perfilar y medir el rendimiento en dispositivos alojados, útil para equipos que evalúan viabilidad antes de comprometerse con una licencia comercial.
- Aplicaciones de accesibilidad y lectura asistida en hindi: generación de resúmenes cortos o reformulaciones de texto en dispositivos de gama media con chipset Qualcomm, gracias al bajo requisito de memoria de la cuantización w4a16.
- Automatización de respuestas en atención al cliente de bajo volumen: para consultas simples en hindi o inglés donde una ventana de 1024 tokens sea suficiente y se priorice la ejecución local por motivos de privacidad.

## Benchmarks y rendimiento

La model card únicamente reporta datos de throughput en un chipset concreto. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Modelo | Runtime | Precision | Chipset | Longitud de contexto | Tasa de respuesta (tokens/s) |
|---|---|---|---|---|---|
| IndusQ-1.1B | QNN_CONTEXT_BINARY | w4a16 | Qualcomm Dragonwing Q-8750 | 4096 | 74,6 |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional, ya que el modelo se ejecuta en la NPU Hexagon del chipset, no en una GPU. Con cuantización w4a16, el peso teórico de los pesos ronda los 0,55-0,6 GB, más overhead de activaciones y del runtime QNN.
- GPU recomendadas: no aplica; el modelo está optimizado para chipsets Qualcomm con NPU Hexagon, no para GPU convencionales.
- Compatibilidad con GPU de consumo: no está diseñado para ejecutarse en GPU de consumo (RTX 4090, etc.) mediante este paquete. La implementación original en PyTorch (ProjectIndus) podría ejecutarse en GPU, pero no es el objetivo de esta variante.
- Chipsets compatibles: requiere QNN SDK 2.27.7 o superior; el rendimiento reportado corresponde a Dragonwing Q-8750.
- Opciones de despliegue: runtime QNN mediante Qualcomm AI Hub Models; exportación con configuraciones personalizadas a través de la librería `qai_hub_models`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta variante.
- Latencia y throughput: 74,6 tokens por segundo en Dragonwing Q-8750 con contexto de 4096 tokens y precisión w4a16, según la model card.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables que permitan una comparación rigurosa. Se indica a continuación una comparación estructural con alternativas de tamaño similar, marcando los campos sin datos como "no disponible".

| Modelo | Parametros | Contexto | Licencia | Despliegue on-device Qualcomm | Rendimiento reportado |
|---|---|---|---|---|---|
| IndusQ-1.1B | ~1.1B | 1024 (base) / 4096 (medido) | other (propietaria, a la venta) | Sí, nativo vía QNN | 74,6 tok/s en Dragonwing Q-8750 |
| ProjectIndus (original) | ~1.2B | no disponible | no disponible | No (PyTorch) | no disponible |
| Alternativas ~1B (p. ej. TinyLlama, Qwen2.5-1.5B) | ~1-1.5B | 2048-32768 | Apache 2.0 en varios casos | Parcial, vía runtimes de terceros | no disponible en esta ficha |

La comparación directa de calidad no es posible con los datos disponibles; la ventaja diferencial de IndusQ-1.1B es el soporte oficial de Qualcomm para NPU Hexagon y el ajuste específico para hindi.

## Limitaciones y advertencias

- Licencia propietaria ("other"): el modelo está a la venta y requiere contactar con Qualcomm (ai-hub-support@qti.qualcomm.com) para negociar opciones de licencia. No es apto para uso comercial sin acuerdo previo.
- La model card impone restricciones de uso explícitas que prohíben aplicaciones como acceso a servicios esenciales, administración de justicia, reconocimiento de emociones, sistemas biométricos, educación, empleo, puntuación social, fuerzas de seguridad, infraestructura crítica, control migratorio, vigilancia predictiva, identificación biométrica remota en espacios públicos, recomendadores de redes sociales, scraping de imágenes faciales y manipulación subliminal.
- Ventana de contexto limitada: 1024 tokens en la configuración base, lo que restringe conversaciones largas y documentos extensos.
- Cobertura lingüística reducida a hindi e inglés; no se documentan otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño; no se han publicado evaluaciones de fidelidad factual.
- No se documentan en la información disponible sesgos conocidos, pero al ser un modelo ajustado sobre hindi y dialectos, es esperable un sesgo hacia el dominio y registro de los datos de ajuste.
- Dependencia de hardware Qualcomm y QNN SDK 2.27.7 o superior: no es portable a otros aceleradores sin reexportación.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- El número de parámetros aparece como 1B y 1.2B en distintas secciones de la model card, lo que introduce ambigüedad sobre el tamaño exacto.

## Enlaces

- [Hugging Face: qualcomm/IndusQ-1.1B](https://huggingface.co/qualcomm/IndusQ-1.1B)
- [Implementación original: nickmalhotra/ProjectIndus](https://huggingface.co/nickmalhotra/ProjectIndus)
- [Qualcomm AI Hub Models (repositorio)](https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/indus_1b)
- [Qualcomm AI Hub Workbench](https://workbench.aihub.qualcomm.com)
- [Project Indus: A Foundational Model for Indian Languages (Tech Mahindra)](https://www.techmahindra.com/makers-lab/indus-project/)
- [Comunidad AI Hub Slack](https://aihub.qualcomm.com/community/slack)
- [Qualcomm: sitio corporativo](https://www.qualcomm.com/)
- [Qualcomm en Wikipedia](https://en.wikipedia.org/wiki/Qualcomm)
