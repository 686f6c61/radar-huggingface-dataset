# qualcomm/Llama3-TAIDE-LX-8B-Chat-Alpha1

## Resumen
Llama3-TAIDE-LX-8B-Chat-Alpha1 es un modelo de lenguaje de 8.000 millones de parámetros derivado de Meta Llama 3 8B, ajustado por TAIDE sobre datos en chino tradicional y posteriormente adaptado por Qualcomm para su despliegue en dispositivos con chips Snapdragon y Dragonwing. El modelo base está orientado a tareas de oficina, resumen automático, redacción de correos y artículos, diálogo multiturno y traducción entre chino e inglés.

Esta ficha corresponde al repositorio de Qualcomm, que no redistribuye los pesos preexportados por restricciones de licencia, sino que proporciona el flujo de trabajo (Qualcomm AI Hub Models) para compilar y exportar el modelo con pesos y formas de entrada personalizados. La inferencia se ejecuta con precisión w4a16 (pesos en 4 bits, activaciones en 16 bits) sobre el runtime Genie/GenieX y una longitud de contexto de 4096 tokens.

Su relevancia actual radica en que ejemplifica el despliegue de un LLM de 8B completamente en dispositivo (on-device) en hardware móvil y de borde de Qualcomm, con tasas de generación medidas entre 7 y 23 tokens por segundo según el chipset, lo que permite casos de uso sin conexión y con privacidad de datos local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3 8B) |
| Parametros totales | 8.000 millones (8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion evaluada en Qualcomm) |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits) en los artefactos de Qualcomm |
| Idiomas soportados | ingles y chino tradicional |
| Licencia | other (licencia de la implementacion original de TAIDE/Llama 3; no redistribuible por Qualcomm) |
| Formato de pesos | artefactos exportados para Qualcomm AI Hub / Genie (no se distribuyen pesos preexportados); el modelo fuente esta en formato PyTorch/safetensors en el repositorio de TAIDE |

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de 8.000 millones de parámetros basado en Llama 3 8B de Meta. TAIDE realizo un ajuste fino sobre datos en chino tradicional y un ajuste por instrucciones orientado a tareas de oficina y diálogo multiturno, incorporando materiales de diversos ámbitos de Taiwán para mejorar la respuesta en chino tradicional en tareas como resumen automático, redacción de correos y artículos y traducción chino-inglés. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO.

La contribución de Qualcomm no es de entrenamiento sino de compilación y perfilado: el modelo se exporta mediante la librería Qualcomm AI Hub Models y se ejecuta en los runtimes Genie y GenieX (QAIRT) con cuantización w4a16. La información disponible no detalla innovaciones de arquitectura adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades
- Generación de texto en inglés y chino tradicional.
- Diálogo multiturno con instrucciones (instruction tuning).
- Tareas de oficina: resumen automático, redacción de correos y artículos.
- Traducción entre chino e inglés.
- Razonamiento y respuesta a instrucciones generales heredadas de Llama 3 8B.
- Ejecución en dispositivo (on-device) sobre hardware Qualcomm con contexto de 4096 tokens.
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Asistentes de oficina en dispositivo: el modelo puede resumir documentos, redactar correos y artículos en chino tradicional sin enviar datos a la nube, gracias a su ajuste específico en tareas de oficina y su ejecución local en chips Snapdragon.
- Traducción chino-inglés en movilidad: adecuado para aplicaciones de traducción sin conexión en teléfonos y portátiles con Snapdragon, con contexto de 4096 tokens para párrafos y conversaciones.
- Chatbots de atención al cliente en chino tradicional: el ajuste por instrucciones y el diálogo multiturno permiten gestionar conversaciones multi-turno en local, con tasas de 7 a 23 tokens por segundo según el chipset.
- Privacidad de datos en aplicaciones empresariales: al ejecutarse íntegramente en el dispositivo con w4a16, permite procesar texto confidencial (correos, informes) sin salida a servidores externos.
- Aplicaciones de borde en vehículos o infraestructura (Dragonwing): el modelo puede integrarse en dispositivos industriales con los chipsets Dragonwing IQ-9075, IQ-X7181 o Q-8750, con tasas medidas de 7 a 15 tokens por segundo.
- Prototipado y evaluación de LLM en hardware Qualcomm: mediante Qualcomm AI Hub Workbench y la librería ai-hub-models, los desarrolladores pueden compilar, perfilar y evaluar el modelo con pesos y formas de entrada personalizados antes de desplegarlo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo incluye métricas de rendimiento de inferencia (Response Rate, tokens por segundo) con precisión w4a16 y contexto de 4096:

| Runtime | Chipset | Tokens/s |
|---|---|---|
| GENIE | Snapdragon X2 Elite | 22,24 |
| GENIE | Snapdragon X Elite | 7,20 |
| GENIE | Dragonwing IQ-9075 | 11,31 |
| GENIE | Dragonwing IQ-X7181 | 7,20 |
| GENIE | Dragonwing Q-8750 | 15,23 |
| GENIEX_QAIRT | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 8,61 |
| GENIEX_QAIRT | Snapdragon 8 Elite For Galaxy Mobile | 10,03 |
| GENIEX_QAIRT | Snapdragon X2 Elite | 22,93 |
| GENIEX_QAIRT | Snapdragon X Elite | 11,60 |
| GENIEX_QAIRT | Dragonwing IQ-8275 | 9,68 |
| GENIEX_QAIRT | Dragonwing IQ-9075 | 10,31 |
| GENIEX_QAIRT | Dragonwing IQ-X7181 | 11,60 |
| GENIEX_QAIRT | Dragonwing Q-8750 | 10,03 |

## Requisitos de hardware
- VRAM/RAM estimada: no disponible de forma explícita; con cuantización w4a16 un modelo de 8B ocupa del orden de 4-5 GB de pesos, aunque la información proporcionada no confirma la cifra exacta.
- GPU recomendadas: no aplica en el sentido habitual; el modelo está optimizado para chipsets Qualcomm Snapdragon X2 Elite, Snapdragon X Elite, Snapdragon 8 Elite (Gen 5) For Galaxy Mobile, Dragonwing IQ-8275, IQ-9075, IQ-X7181 y Q-8750.
- Cabe en hardware de consumo: sí, en portátiles y móviles con los chipsets Snapdragon/Dragonwing citados; no se documenta soporte para GPU NVIDIA/AMD en esta información.
- Opciones de despliegue: runtime Genie y GenieX (QAIRT) mediante la librería Qualcomm AI Hub Models y Qualcomm AI Hub Workbench; el tutorial LLM-on-Genie está disponible, aunque se indica que el soporte de Genie se deprecará próximamente. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: tasas de generación medidas entre 7,20 y 22,93 tokens por segundo según chipset y runtime (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama3-TAIDE-LX-8B-Chat-Alpha1 (Qualcomm) | 8B | 4096 (config. evaluada) | other (no redistribuible por Qualcomm) | Artefactos vía compilación propia con ai-hub-models |
| Llama3-TAIDE-LX-8B-Chat-Alpha1 (TAIDE, fuente) | 8B | no disponible en esta ficha | other (licencia enlazada por TAIDE) | Pesos en Hugging Face (taide/Llama3-TAIDE-LX-8B-Chat-Alpha1) |
| Llama 3 8B (Meta) | 8B | 8192 (según Llama 3) | Llama 3 Community License | Pesos públicos en Hugging Face |

No se dispone en la información proporcionada de comparativas de rendimiento (benchmarks) frente a estos u otros modelos.

## Limitaciones y advertencias
- Restricciones de licencia: Qualcomm no puede distribuir los artefactos preexportados por restricciones de licencia; el usuario debe compilar y exportar el modelo con sus propios pesos y configuraciones.
- La licencia "other" remite a la licencia de la implementación original de TAIDE/Llama 3; es necesario revisar sus términos antes de cualquier uso comercial.
- Usos prohibidos explícitos en la model card: acceso a servicios esenciales públicos y privados, administración de justicia y procesos democráticos, evaluación del estado emocional, sistemas biométricos, educación, gestión laboral, explotación de vulnerabilidades, puntuación social, fuerzas de seguridad, infraestructura crítica, control migratorio y fronterizo, vigilancia predictiva y identificación biométrica remota en tiempo real en espacios públicos.
- Idiomas limitados a inglés y chino tradicional; no se documenta soporte de otros idiomas, incluido el español.
- Riesgo de alucinación no cuantificado en la información disponible; al ser un modelo de 8B ajustado por instrucciones, es esperable en tareas abiertas, pero no hay datos publicados en esta ficha.
- El soporte de Genie se marcará como obsoleto próximamente, lo que afecta a la hoja de ruta de despliegue.
- No se documentan capacidades de tool calling, agentes ni visión, lo que limita su uso en pipelines complejos.
- La evaluación de rendimiento se limita a tokens por segundo en hardware Qualcomm; no hay métricas de calidad publicadas en la información disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/qualcomm/Llama3-TAIDE-LX-8B-Chat-Alpha1
- Implementación fuente (TAIDE): https://huggingface.co/taide/Llama3-TAIDE-LX-8B-Chat-Alpha1
- Librería Qualcomm AI Hub Models (v0.69.0): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/llama_v3_taide_8b_chat
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Quickstart de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Tutorial LLM-on-Genie: https://github.com/qualcomm/ai-hub-apps/tree/main/tutorials/llm_on_genie
- Licencia de la implementación original: https://drive.google.com/file/d/1ICTxogjS9Bc2O3K1P9ZauQYVoruT13n5/view?pli=1
- Blog de Meta Llama 3: https://ai.meta.com/blog/meta-llama-3/
- Comunidad AI Hub Slack: https://aihub.qualcomm.com/community/slack
- Contacto de soporte: mailto:ai-hub-support@qti.qualcomm.com
