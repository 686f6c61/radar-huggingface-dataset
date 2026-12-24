# qualcomm/Llama3-TAIDE-LX-8B-Chat-Alpha1

## Resumen

Llama3-TAIDE-LX-8B-Chat-Alpha1 es un modelo de lenguaje de 8.000 millones de parámetros desarrollado por Qualcomm a partir del modelo TAIDE Llama3-TAIDE-LX-8B-Chat-Alpha1, que a su vez deriva de LLaMA 3 8B de Meta y está afinado con datos en chino tradicional y materiales de Taiwán para tareas de oficina y diálogo multiturno. Esta versión del repositorio de Qualcomm contiene ficheros preexportados para su despliegue en dispositivos con aceleradores Qualcomm (Snapdragon, Dragonwing, Genie y GenieX), no un checkpoint de entrenamiento en PyTorch estándar.

El modelo ocupa un nicho concreto: inferencia en el dispositivo (on-device) en hardware Qualcomm, con cuantización w4a16 y una ventana de contexto de 4096 tokens. Su relevancia radica en que permite ejecutar un LLM de 8B en SoCs móviles y de PC con tasas de generación de entre 7 y 23 tokens por segundo según el chipset, sin depender de la nube. La licencia es "other", con restricciones de uso derivadas de la licencia del modelo original.

No se dispone de más datos de arquitectura, entrenamiento o benchmarks en la información proporcionada, por lo que las secciones siguientes marcan esos campos como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de LLaMA 3 8B) |
| Parámetros totales | 8B (8.000 millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantización | w4a16 (4 bits de peso, 16 bits de activación) según los artefactos publicados |
| Idiomas soportados | inglés y chino tradicional |
| Licencia | other (licencia del modelo original enlazada en la model card) |
| Formato de pesos | artefactos preexportados para Qualcomm Genie/GenieX (no se distribuyen pesos exportados por restricciones de licencia); el modelo base está en formato PyTorch |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de LLaMA 3 8B, un transformer decoder-only con atención causal estándar. Sobre esa base, el proyecto TAIDE realizó ajuste fino con datos en chino tradicional y materiales de Taiwán, seguido de instruction tuning para tareas de oficina (resumen automático, redacción de correos y artículos, traducción chino-inglés) y diálogo multiturno. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron RLHF o DPO.

Qualcomm no modifica la arquitectura, sino que reexporta el modelo para su ejecución en sus runtimes (Genie y GenieX/QAIRT) con cuantización w4a16, de modo que el contexto funcional se fija en 4096 tokens en los artefactos medidos. La model card indica que, por restricciones de licencia, no se distribuyen los assets preexportados y que deben generarse con la librería Qualcomm AI Hub Models especificando pesos, formas de entrada y configuración del dispositivo objetivo.

## Capacidades

- Generación de texto en inglés y chino tradicional.
- Diálogo multiturno con ventana de 4096 tokens.
- Tareas de oficina: resumen automático, redacción de correos, artículos y otros textos.
- Traducción entre chino e inglés.
- Despliegue en el dispositivo mediante los runtimes Genie y GenieX de Qualcomm, con inferencia local sin conexión.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Razonamiento multi-paso y modo de pensamiento explícito: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistentes de oficina en local: el modelo redacta correos, artículos y resúmenes en chino tradicional directamente en un PC o móvil con chip Qualcomm, sin enviar los datos a un servidor, gracias a la ventana de 4096 tokens y a su instruction tuning orientado a tareas de oficina.
- Traducción integrada en aplicaciones móviles: traducción chino-inglés en el dispositivo con tasas de 7-23 tokens por segundo según el chipset, adecuada para flujos de traducción interactiva sin coste de API ni latencia de red.
- Chat multiturno embebido en SoC Snapdragon o Dragonwing: uso como asistente conversacional dentro de una app Android, con despliegue mediante GenieX y contexto de 4096 tokens para mantener el hilo de la conversación.
- Prototipado en borde (edge AI): validación de experiencias de IA generativa en hardware Qualcomm antes de llevarlas a producción, usando la librería AI Hub Models para exportar con formas de entrada y configuraciones de dispositivo personalizadas.
- Redacción de contenido en chino tradicional para entornos regulados: equipos que deben mantener los datos en el dispositivo por privacidad pueden generar borradores de textos internos sin salir del terminal.
- Filtrado y resumen de documentos en dispositivos móviles: procesamiento local de notas, actas o informes breves (hasta 4096 tokens) con fines de resumen y extracción de puntos clave.
- Aplicaciones de accesibilidad y productividad local: autocompletado y reescritura de texto en herramientas de escritura en equipos con chipset Snapdragon X Elite/X2 Elite, aprovechando la mayor tasa de generación de esos SoCs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí aporta métricas de rendimiento de inferencia (Response Rate, en tokens por segundo) con contexto de 4096 tokens y precisión w4a16:

| Chipset | Runtime | Tasa (tokens/s) |
|---|---|---|
| Snapdragon X2 Elite | GENIEX_QAIRT | 22,93 |
| Snapdragon X2 Elite | GENIE | 22,24 |
| Qualcomm Dragonwing Q-8750 | GENIE | 15,23 |
| Snapdragon X Elite | GENIEX_QAIRT | 11,60 |
| Qualcomm Dragonwing IQ-X7181 | GENIEX_QAIRT | 11,60 |
| Qualcomm Dragonwing IQ-9075 | GENIEX_QAIRT | 10,31 |
| Snapdragon 8 Elite For Galaxy Mobile | GENIEX_QAIRT | 10,03 |
| Qualcomm Dragonwing Q-8750 | GENIEX_QAIRT | 10,03 |
| Qualcomm Dragonwing IQ-8275 | GENIEX_QAIRT | 9,68 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | GENIEX_QAIRT | 8,61 |
| Snapdragon X Elite | GENIE | 7,20 |
| Qualcomm Dragonwing IQ-X7181 | GENIE | 7,20 |
| Qualcomm Dragonwing IQ-9075 | GENIE | 11,31 |

## Requisitos de hardware

- VRAM/RAM estimada: el modelo se distribuye en cuantización w4a16 (4 bits por peso), lo que sitúa los pesos en torno a 4-5 GB en memoria; los 8B a 16 bits necesitarían unos 16 GB.
- GPU/SoC recomendados: Snapdragon X2 Elite (22,9 tokens/s), Snapdragon X Elite, Qualcomm Dragonwing Q-8750, IQ-9075, IQ-X7181, IQ-8275 y Snapdragon 8 Elite / 8 Elite Gen 5 For Galaxy Mobile.
- GPU consumer (NVIDIA/AMD): no es el destino de estos artefactos; la model card no reporta resultados en GPU de escritorio. Para uso en GPU convencional habría que partir del modelo base TAIDE y exportar a formatos estándar.
- Opciones de despliegue: GenieX (recomendado) y Genie (con soporte que se depreciará), ambos sobre QAIRT; exportación mediante la librería Qualcomm AI Hub Models; Qualcomm AI Hub Workbench para compilar, perfilar y evaluar en dispositivo alojado.
- Latencia y throughput: 7,2-22,9 tokens/s según chipset y runtime; contexto de 4096 tokens en todas las medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Destino | Disponibilidad |
|---|---|---|---|---|---|
| Llama3-TAIDE-LX-8B-Chat-Alpha1 (Qualcomm) | 8B | 4096 | other | Dipositivos Qualcomm (Genie/GenieX) | Requiere exportación propia |
| TAIDE Llama3-TAIDE-LX-8B-Chat-Alpha1 (modelo base) | 8B | no disponible | other | Propósito general, PyTorch | Disponible en Hugging Face |
| LLaMA 3 8B (Meta) | 8B | 8192 | licencia LLaMA 3 | Propósito general | Disponible |

## Limitaciones y advertencias

- Licencia "other" con restricciones: la model card prohíbe usos como acceso a servicios esenciales, administración de justicia, reconocimiento de emociones, biometría, educación, gestión de empleo, explotación de vulnerabilidades, puntuación social, fuerzas de seguridad, infraestructura crítica, migración y control fronterizo, vigilancia predictiva, identificación biométrica remota en espacios públicos y recomendadores, entre otros.
- Por restricciones de licencia no se distribuyen los assets preexportados; el usuario debe compilar el modelo con sus propios pesos y configuraciones.
- Cobertura de idiomas limitada a inglés y chino tradicional; no hay mención de soporte para castellano.
- Contexto reducido a 4096 tokens en los artefactos medidos, insuficiente para documentos largos o conversaciones extensas.
- Riesgo de alucinación y sesgos: no hay evaluación publicada en la información disponible; el ajuste con materiales de Taiwán puede introducir sesgos regionales y culturales.
- No apto para usos de alto riesgo: las prohibiciones de la licencia excluyen varios dominios regulados.
- Genie (frente a GenieX) tiene soporte previsto a deprecarse; conviene planificar sobre GenieX/QAIRT.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/Llama3-TAIDE-LX-8B-Chat-Alpha1
- Modelo base: https://huggingface.co/taide/Llama3-TAIDE-LX-8B-Chat-Alpha1
- Librería Qualcomm AI Hub Models (modelo): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/llama_v3_taide_8b_chat
- Quickstart de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Ejecutar un modelo local con GenieX (CLI): https://geniex.aihub.qualcomm.com/en/run/cli/quickstart/#run-a-local-model
- Tutorial LLM on Genie: https://github.com/qualcomm/ai-hub-apps/tree/main/tutorials/llm_on_genie
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Licencia original: https://drive.google.com/file/d/1ICTxogjS9Bc2O3K1P9ZauQYVoruT13n5/view?pli=1
- Blog de Meta LLaMA 3: https://ai.meta.com/blog/meta-llama-3/
- Comunidad AI Hub (Slack): https://aihub.qualcomm.com/community/slack
- Soporte: ai-hub-support@qti.qualcomm.com
