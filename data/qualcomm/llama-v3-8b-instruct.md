# qualcomm/Llama-v3-8B-Instruct

## Resumen

Llama-v3-8B-Instruct (Qualcomm) es una exportación optimizada del modelo Meta-Llama-3-8B-Instruct de Meta, publicada por Qualcomm en su Hugging Face bajo el identificador `qualcomm/Llama-v3-8B-Instruct`. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión del checkpoint original de Meta cuantizado a w4a16 (pesos de 4 bits, activaciones de 16 bits) y parcialmente a w8a16, pensada para ejecutarse en dispositivos con hardware Qualcomm (Snapdragon y Dragonwing) mediante el runtime Genie/GenieX y el compilador QAIRT.

El problema que resuelve es la inferencia local de un LLM de 8.000 millones de parámetros en teléfonos, portátiles y plataformas embebidas con NPU Qualcomm, sin depender de la nube. La model card reporta latencias de generación (tokens por segundo) para distintos chipsets, con contextos de 4.096 tokens y una tasa de respuesta que va desde 8,1 tok/s en Snapdragon X Elite hasta 22,2 tok/s en Snapdragon X2 Elite con el runtime GENIE.

Es relevante ahora porque el despliegue de LLMs en el dispositivo (on-device) se ha convertido en una prioridad para privacidad y latencia, y Qualcomm está publicando artefactos listos para su cadena de herramientas (AI Hub Models, GenieX). Conviene subrayar que el repositorio no distribuye los pesos pre-exportados por restricciones de licencia: el usuario debe compilar y exportar el modelo con la librería `ai-hub-models` a partir del checkpoint original de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3, basada en Meta-Llama-3-8B-Instruct) |
| Parametros totales | 8.000 millones (8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (en la exportación Qualcomm; el modelo base soporta 8.192) |
| Tipos de cuantizacion | w4a16 (mayoría de capas) y w8a16 (parte del modelo) |
| Idiomas soportados | inglés (según model card) |
| Licencia | llama3 (Llama 3 Community License) |
| Formato de pesos | artefactos pre-exportados para runtime Qualcomm (no se distribuyen); exportables desde el checkpoint original de Meta en safetensors vía `ai-hub-models` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3: un transformer decoder-only con atención causal, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE), con 8.000 millones de parámetros y un vocabulario de 128.256 tokens. El modelo original de Meta fue preentrenado sobre aproximadamente 15 billones de tokens y posteriormente ajustado con instrucciones y preferencias (SFT + RLHF/DPO) para dar lugar a la variante Instruct. Qualcomm no aporta detalles adicionales sobre el entrenamiento porque no reentrena el modelo: solo lo convierte.

La innovación técnica de esta ficha está en la cadena de despliegue, no en el entrenamiento. Qualcomm aplica cuantización post-entrenamiento (PTQ) a w4a16 y w8a16, divide el modelo en dos componentes (PromptProcessor para el prefill y TokenGenerator para la decodificación autorregresiva) y lo compila con QAIRT para las NPU Hexagon de sus chipsets. El resultado se ejecuta con los runtimes Genie (en proceso de deprecación) y GenieX, y se puede reexportar con formas de entrada personalizadas y pesos afinados mediante la librería `ai-hub-models` (versión de referencia v0.68.0).

## Capacidades

- Generación de texto e instrucciones en inglés, heredadas del ajuste Instruct de Llama 3.
- Razonamiento de propósito general y respuesta a preguntas multi-turno.
- Generación de código y asistencia de programación (capacidad del modelo base; no validada específicamente en la exportación Qualcomm).
- Matemáticas básicas y resolución de problemas textuales.
- Ejecución local en dispositivo con NPU Qualcomm, sin conexión a la nube.
- Inferencia con contexto de hasta 4.096 tokens en la configuración reportada.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think) en esta exportación.

## Casos de uso

- Asistentes de texto en el dispositivo: un teléfono o portátil Snapdragon puede ejecutar el modelo localmente con GenieX para resumir, redactar o responder consultas sin enviar datos a la nube, gracias a la cuantización w4a16 que reduce la huella de memoria.
- Privacidad en el procesamiento de documentos: al ejecutarse en la NPU local, el modelo permite resumir correos, notas o contratos sin que el contenido salga del dispositivo, lo que es adecuado para entornos con requisitos de confidencialidad.
- Aplicaciones de accesibilidad: dictado y reescritura de texto en tiempo real en móviles y portátiles, donde la latencia de 8-22 tok/s reportada es suficiente para interacción conversacional.
- Prototipado de funciones de IA generativa en hardware embebido: desarrolladores que evalúan el rendimiento de un LLM de 8B en plataformas Dragonwing (IoT industrial, robótica) pueden usar la exportación para medir latencia y consumo antes de fijar la arquitectura.
- Educación y demostraciones: ejecutar un modelo Instruct de 8B en un portátil Snapdragon X para talleres o demos sin GPU dedicada.
- Evaluación comparativa de runtimes: comparar GENIE frente a GENIEX_QAIRT sobre el mismo chipset para decidir qué pila de despliegue usar en producción; la model card ofrece cifras para ambos.
- Generación de texto offline en field devices: dispositivos sin conectividad estable (logística, campo, automoción) que necesitan respuestas de texto locales.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K). Sí incluye una tabla de rendimiento de inferencia (tokens por segundo) por chipset y runtime, con contexto de 4.096 tokens y precisión w4a16:

| Chipset | Runtime | Tokens/s |
|---|---|---|
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | GENIE | 15,08 |
| Snapdragon 8 Elite For Galaxy Mobile | GENIE | 13,72 |
| Snapdragon X2 Elite | GENIE | 22,20 |
| Snapdragon X Elite | GENIE | 8,10 |
| Dragonwing IQ-8275 | GENIE | 9,48 |
| Dragonwing IQ-9075 | GENIE | 8,13 |
| Dragonwing IQ-X7181 | GENIE | 8,10 |
| Dragonwing Q-8750 | GENIE | 13,72 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | GENIEX_QAIRT | 12,84 |
| Snapdragon 8 Elite For Galaxy Mobile | GENIEX_QAIRT | 11,45 |
| Snapdragon X2 Elite | GENIEX_QAIRT | 21,06 |
| Snapdragon X Elite | GENIEX_QAIRT | 10,73 |
| Dragonwing IQ-8275 | GENIEX_QAIRT | 9,00 |
| Dragonwing IQ-9075 | GENIEX_QAIRT | 8,50 |
| Dragonwing IQ-X7181 | GENIEX_QAIRT | 10,73 |
| Dragonwing Q-8750 | GENIEX_QAIRT | 11,45 |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon de chipsets Qualcomm Snapdragon (8 Elite, X Elite, X2 Elite) y Dragonwing (IQ-8275, IQ-9075, IQ-X7181, Q-8750).
- VRAM/RAM estimada: con cuantización w4a16, los pesos de un modelo de 8B ocupan aproximadamente 4-5 GB; el modelo completo con overhead de activaciones y KV cache para 4.096 tokens requiere del orden de 6-8 GB de memoria unificada, cifra estimada y no confirmada por el autor.
- GPU dedicadas (A100, H100, RTX 4090): no es el objetivo de esta exportación; no se reportan cifras para ellas.
- Consumer GPU: no aplica directamente; el artefacto está compilado para NPU Qualcomm, no para CUDA.
- Opciones de despliegue: GenieX (recomendado), Genie (en deprecación), QAIRT, y exportación vía `ai-hub-models` v0.68.0. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos artefactos.
- Latencia y throughput: ver tabla de benchmarks; el tiempo hasta el primer token corresponde al PromptProcessor y el tiempo medio por token al TokenGenerator, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Llama-v3-8B-Instruct (Qualcomm) | 8B | 4.096 (exportación) | llama3 | On-device NPU Qualcomm, w4a16/w8a16 |
| Meta-Llama-3-8B-Instruct | 8B | 8.192 | llama3 | Checkpoint original en safetensors, propósito general |
| Llama 3.1 8B Instruct | 8B | 128.000 | llama3.1 | Versión posterior de Meta con contexto extendido |
| Mistral 7B Instruct | 7,3B | 32.000 | Apache 2.0 | Alternativa abierta de propósito general |

La comparación de rendimiento de calidad con estas alternativas no está disponible en la información proporcionada. La diferencia clave de la variante Qualcomm es su orientación a hardware móvil y embebido, no su calidad de generación, que hereda del checkpoint de Meta.

## Limitaciones y advertencias

- Idiomas: la model card declara únicamente inglés; el uso en castellano no está validado en esta exportación.
- Contexto reducido: 4.096 tokens en la configuración reportada, la mitad del contexto nativo del modelo base.
- Licencia Llama 3: permite uso comercial con condiciones (atribución, política de uso aceptable, umbral de 700 millones de usuarios mensuales para licencia adicional). Revisar el texto completo antes de producción.
- Restricciones de distribución: Qualcomm no puede distribuir los pesos pre-exportados por la licencia; hay que exportarlos uno mismo con `ai-hub-models`, lo que añade fricción al despliegue.
- Uso prohibido: la model card enumera aplicaciones vetadas (servicios esenciales, justicia, biometría, empleo, policía predictiva, infraestructura crítica, control de fronteras, identificación biométrica remota en espacios públicos, entre otras).
- Riesgo de alucinación: inherente a los LLM de 8B; no se reportan evaluaciones de fiabilidad específicas para esta exportación.
- Sesgos: no se documentan evaluaciones de sesgo para esta conversión; se heredan los del checkpoint original de Meta.
- Dependencia de hardware: el artefacto solo funciona en chipsets Qualcomm compatibles con Genie/GenieX; no es portable a GPU NVIDIA o AMD sin reexportación.
- Genie en deprecación: la ruta de despliegue con Genie se eliminará pronto; se recomienda GenieX.
- Cuantización agresiva: w4a16 puede degradar la calidad respecto al checkpoint original en tareas sensibles (matemáticas, código); no se publican métricas de esa degradación.
- Sin datos de benchmarks de calidad ni de tool calling en esta exportación.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Llama-v3-8B-Instruct
- Modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct
- Licencia del modelo base: https://huggingface.co/meta-llama/Meta-Llama-3-8B-Instruct/blob/main/LICENSE
- Repositorio AI Hub Models (Llama-v3-8B-Instruct): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/llama_v3_8b_instruct
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Quickstart de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Ejecución local con GenieX: https://geniex.aihub.qualcomm.com/en/run/cli/quickstart/#run-a-local-model
- Tutorial LLM-on-Genie: https://github.com/qualcomm/ai-hub-apps/tree/main/tutorials/llm_on_genie
- Blog de Meta Llama 3: https://ai.meta.com/blog/meta-llama-3/
- Comunidad AI Hub (Slack): https://aihub.qualcomm.com/community/slack
- Contacto de soporte: mailto:ai-hub-support@qti.qualcomm.com
- Qualcomm (sitio corporativo): https://www.qualcomm.com/
