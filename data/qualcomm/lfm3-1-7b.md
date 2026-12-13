# qualcomm/LFM3-1.7B

## Resumen

LFM3-1.7B es un modelo de lenguaje de la familia LFM3 desarrollada por Liquid AI, distribuido en este repositorio por Qualcomm en una version pre-exportada y optimizada para su despliegue en dispositivos con chipsets Snapdragon y Dragonwing. Se trata de un modelo de 1.700 millones de parametros disenado para inferencia en el propio dispositivo (on-device), con enfasis en instrucciones, chat y uso de herramientas (tool use). La relevancia actual radica en la creciente demanda de asistentes locales que no dependan de la nube, con latencias bajas y privacidad de datos.

El modelo base es un transformer hibrido segun la model card del autor original, aunque esta ficha se centra en la version empaquetada por Qualcomm, que incluye pesos ya compilados para el runtime GenieX (basado en llama.cpp) en cuantizacion q4_0. La longitud de contexto evaluada en las pruebas de rendimiento publicadas alcanza los 4.096 tokens, y el modelo esta afinado para seguir instrucciones, mantener conversaciones y ejecutar llamadas a funciones.

Este repositorio no contiene los pesos originales en safetensors, sino artefactos listos para desplegar en hardware Qualcomm, lo que lo hace especialmente util para desarrolladores de aplicaciones moviles y de borde (edge computing) que necesiten integrar un LLM local sin depender de infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (familia LFM3 de Liquid AI); empaquetado para runtime GenieX/llama.cpp |
| Parametros totales | 1.700 millones (1.7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens (evaluado en las pruebas de rendimiento publicadas); contexto maximo no disponible |
| Tipos de cuantizacion | q4_0 (unica precision pre-exportada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | other (licencia personalizada; consultar terminos en el repositorio original de Liquid AI) |
| Formato de pesos | GGUF (LFM3-1.7B-QAD-Q4_0.gguf); exportacion personalizada via Qualcomm AI Hub Models |

## Arquitectura y entrenamiento

La model card indica que LFM3 es una familia de modelos de lenguaje hibridos de Liquid AI, disenada para despliegue rapido y de alta calidad en dispositivo. El modelo de 1.7B esta ajustado para seguimiento de instrucciones, chat y uso de herramientas. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal de este repositorio no reside en el entrenamiento, sino en el proceso de exportacion: Qualcomm AI Hub Workbench compila, perfila y evalua el modelo para chipsets concretos, generando artefactos GGUF en cuantizacion q4_0 listos para el runtime GenieX. Ademas, la libreria Qualcomm AI Hub Models permite reexportar el modelo con pesos personalizados (por ejemplo, checkpoints afinados), formas de entrada personalizadas y configuraciones de dispositivo y runtime a medida.

## Capacidades

- Generacion de texto y conversacion multi-turno (chat).
- Seguimiento de instrucciones (instruction following).
- Uso de herramientas y llamadas a funciones (tool use).
- Razonamiento de varios pasos orientado a agentes (segun la descripcion del modelo base).
- Despliegue local en dispositivo sin conexion a la nube.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio o modo de razonamiento explicito (thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistentes moviles sin conexion: el modelo puede ejecutarse integramente en un smartphone con Snapdragon 8 Elite o superior, ofreciendo respuestas de chat con latencias de decenas de tokens por segundo sin enviar datos a la nube.
- Atencion al cliente en aplicaciones de borde: con 4.096 tokens de contexto puede gestionar conversaciones multi-turno y consultar bases de conocimiento locales mediante tool calling.
- Automatizacion de tareas en PC con Snapdragon X Elite/X2 Elite: integracion en asistentes de escritorio que resumen documentos, redactan correos o extraen datos estructurados, con velocidades de 33 a 85 tokens por segundo segun contexto y chipset.
- Procesamiento de lenguaje natural en dispositivos industriales (Dragonwing IQ-8275, IQ-9075, IQ-X7181): clasificacion de texto, extraccion de entidades y generacion de informes en entornos sin conectividad.
- Privacidad y cumplimiento normativo: al ejecutarse localmente, el modelo evita el envio de datos personales a terceros, lo que facilita el cumplimiento de RGPD en aplicaciones sensibles.
- Prototipado rapido de agentes locales: el soporte de tool calling y la posibilidad de reexportar con pesos personalizados permiten iterar sobre asistentes especializados sin reentrenar desde cero.
- Integracion en pipelines de CI/CD para pruebas en dispositivo: la libreria Qualcomm AI Hub Models permite automatizar la compilacion y el perfilado del modelo en hardware real.

## Benchmarks y rendimiento

La model card proporciona una tabla de rendimiento (Response Rate, en tokens por segundo) medida con el runtime GENIEX_LLAMACPP en precision q4_0. Se muestran los valores representativos por chipset y longitud de contexto:

| Chipset | Contexto | Response Rate (tokens/s) |
|---|---|---|
| Snapdragon 8 Elite Gen 5 for Galaxy Mobile | 512 | 44,72 - 51,07 |
| Snapdragon 8 Elite Gen 5 for Galaxy Mobile | 4096 | 38,82 - 45,53 |
| Snapdragon 8 Elite for Galaxy Mobile | 512 | 41,24 - 52,56 |
| Snapdragon 8 Elite for Galaxy Mobile | 4096 | 34,53 - 39,92 |
| Snapdragon X2 Elite | 512 | 57,83 - 85,88 |
| Snapdragon X2 Elite | 4096 | 55,78 - 70,41 |
| Snapdragon X Elite | 512 | 35,66 - 68,13 |
| Snapdragon X Elite | 4096 | 33,50 - 47,87 |
| Dragonwing IQ-8275 | 512 | 7,67 - 28,53 |
| Dragonwing IQ-8275 | 4096 | 7,09 - 25,24 |
| Dragonwing IQ-9075 | 512 | 18,36 - 44,73 |
| Dragonwing IQ-X7181 | 512 | 35,66 - 68,13 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: con cuantizacion q4_0, un modelo de 1.7B ocupa aproximadamente 1 GB de pesos, mas overhead de contexto y runtime; no se especifica el consumo exacto en la informacion disponible.
- GPU/chipsets recomendados: Snapdragon 8 Elite Gen 5, Snapdragon 8 Elite, Snapdragon X2 Elite, Snapdragon X Elite, Dragonwing IQ-8275, IQ-9075 e IQ-X7181 (todos ellos con aceleracion Qualcomm).
- Cabe en dispositivos de consumo: si, el modelo esta disenado especificamente para moviles y portatiles con Snapdragon; no se menciona soporte para GPU de escritorio NVIDIA/AMD en este repositorio.
- Opciones de despliegue: runtime GenieX (basado en llama.cpp) mediante el quickstart oficial; exportacion personalizada via Qualcomm AI Hub Models; pesos en formato GGUF compatibles con llama.cpp en teoria, aunque la optimizacion oficial es para hardware Qualcomm.
- Latencia y throughput: ver tabla de benchmarks; el throughput varia entre 7 y 86 tokens/s segun chipset y longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM3-1.7B (Qualcomm) | 1.7B | 4.096 (evaluado) | other | Repositorio Qualcomm, GGUF q4_0 |
| LFM3-1.7B (Liquid AI original) | 1.7B | no disponible | other | Hugging Face (LiquidAI/LFM3-1.7B) |
| Alternativas de ~1-2B para on-device | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo con modelos de la misma categoria (por ejemplo, Gemma 2B, Phi-2, Qwen2-1.5B), por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- La licencia es "other": es imprescindible revisar los terminos del modelo original de Liquid AI antes de cualquier uso comercial.
- El repositorio solo incluye la cuantizacion q4_0; otras precisiones requieren reexportacion manual.
- El contexto evaluado es de 4.096 tokens; no se especifica el contexto maximo soportado por el modelo base.
- No se detallan los idiomas soportados, lo que limita la evaluacion de su calidad en castellano.
- No se han publicado datos sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El rendimiento depende fuertemente del chipset; en plataformas Dragonwing IQ-8275 el throughput puede caer por debajo de 10 tokens/s en contexto largo.
- La optimizacion esta ligada al ecosistema Qualcomm (GenieX, AI Hub); el despliegue en otras plataformas no esta garantizado ni documentado en este repositorio.
- Al ser un modelo de 1.7B, su capacidad de razonamiento complejo y conocimiento factual es limitada en comparacion con modelos de mayor tamano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/LFM3-1.7B
- Modelo original de Liquid AI: https://huggingface.co/LiquidAI/LFM3-1.7B
- Pesos GGUF: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/resolve/main/LFM3-1.7B-QAD-Q4_0.gguf
- Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/lfm3_1_7b
- Ficha en Qualcomm AI Hub: https://aihub.qualcomm.com/models/lfm3_1_7b
- Quickstart de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Registro en Qualcomm: https://myaccount.qualcomm.com/signup
