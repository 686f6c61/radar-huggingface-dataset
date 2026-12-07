# Xylolabs/granite-3.3-8b-instruct-GGUF

## Resumen

Granite-3.3-8b-instruct-GGUF es la distribucion cuantizada en formato GGUF del modelo ibm-granite/granite-3.3-8b-instruct, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de 8.170.864.640 parametros desarrollado por IBM Research, disenado para generacion de texto conversacional, razonamiento e instrucciones generales. Esta version no altera los pesos del modelo original: aplica cuantizacion con calibracion imatrix para reducir el peso en disco desde los aproximadamente 16 GB en BF16 hasta 3,10 GB en Q2_K.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8B parametros en hardware de consumo, incluyendo GPUs con 8-12 GB de VRAM en cuantizaciones bajas y GPUs de 24 GB en Q8_0 con contexto completo de 32K. Xylolabs publica una tabla de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite elegir la cuantizacion con criterio de degradacion medible en lugar de a ojo.

La licencia Apache 2.0 del modelo base se mantiene en esta redistribucion, lo que facilita su uso comercial sin restricciones adicionales. El repositorio ocupa 42,4 GB en total porque incluye toda la escalera de cuantizaciones desde Q2_K hasta Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base IBM Granite 3.3) |
| Parametros totales | 8.170.864.640 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de IBM, no una arquitectura MoE ni hibrida. Esta distribucion GGUF no reentrena ni modifica los pesos: aplica cuantizacion de bloques con calibracion imatrix sobre el checkpoint `51dd4bc2` del modelo original y genera ocho variantes con tamanos que van de 3,10 GB (Q2_K) a 8,68 GB (Q8_0). La calibracion imatrix ajusta los factores de cuantizacion usando estadisticas de activacion, lo que en la practica reduce la perdida de calidad respecto a una cuantizacion uniforme, especialmente en las variantes de 4 bits.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO. Tampoco se documentan innovaciones de decodificacion especulativa ni atencion lineal en esta version.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de contexto de 32K tokens.
- Seguimiento de instrucciones en formato chat, heredado del modelo instruct base.
- Razonamiento y respuesta a preguntas de proposito general.
- Generacion de codigo y explicacion de fragmentos de codigo.
- Compatibilidad con endpoints de inferencia (tag `endpoints_compatible` en el repositorio).
- Ejecucion local mediante llama.cpp, sin dependencias de servicios en la nube.
- Capacidades multilingues: no detalladas en la informacion disponible.
- Tool calling y function calling: no confirmado en la informacion proporcionada.
- Vision, audio y modo thinking: no disponibles en esta variante.

## Casos de uso

- Asistente conversacional en local: desplegar la variante Q4_K_M (4,94 GB) en una estacion de trabajo con GPU de 8-12 GB para un chatbot de atencion interna con contexto de hasta 32K tokens, sin enviar datos a terceros.
- Generacion de codigo en entornos aislados: usar Q5_K_M o Q6_K en una maquina sin acceso a internet para autocompletar y explicar codigo, manteniendo el codigo propietario dentro de la red corporativa.
- Procesamiento de documentos largos: con 32K tokens de contexto, resumir contratos, informes o transcripciones de varias decenas de paginas en una sola pasada usando Q8_0 en una RTX 4090.
- Prototipado rapido de aplicaciones LLM: la variante Q2_K (3,10 GB) permite iterar en portatiles con GPU modesta o incluso en CPU, con una calidad top-1 del 74,25% frente a BF16, suficiente para pruebas funcionales.
- Clasificacion y extraccion de entidades en lotes: ejecutar Q4_K_S o IQ4_XS en un servidor con llama.cpp para procesar grandes volumenes de texto con bajo coste por token, aceptando una divergencia KL de 0,04-0,09.
- Despliegue en Apple Silicon: la tabla de hardware del autor indica que Q8_0 corre con contexto de 32K en un Mac Studio con 128 GB de memoria unificada, util para equipos de investigacion sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: usar la tabla de KL y top-1 del repositorio como referencia para decidir el punto de equilibrio entre tamano y calidad en un pipeline de produccion.

## Benchmarks y rendimiento

La model card no incluye benchmarks estandar (MMLU, HumanEval, GSM8K). Incluye metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,10 GB | 0,515055 | 74,25% | 0,381987 | 72,72% |
| Q3_K_M | 4,00 GB | 0,248070 | 82,61% | 0,111249 | 84,48% |
| IQ4_XS | 4,43 GB | 0,155289 | 87,36% | 0,042057 | 90,70% |
| Q4_K_S | 4,69 GB | 0,093909 | 88,57% | 0,038634 | 90,56% |
| Q4_K_M | 4,94 GB | 0,081845 | 89,32% | 0,031220 | 91,50% |
| Q5_K_M | 5,80 GB | 0,098864 | 92,12% | 0,010759 | 95,09% |
| Q6_K | 6,71 GB | 0,017476 | 95,52% | 0,004127 | 96,71% |
| Q8_0 | 8,68 GB | 0,025946 | 96,70% | 0,001354 | 98,41% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo mas el overhead de contexto KV. Q2_K ronda 4 GB en uso real; Q4_K_M, 6-7 GB; Q8_0, 10-11 GB con contexto moderado.
- GPU recomendadas segun el autor: RTX 4090 y RTX 3090 (24 GB) con Q8_0 y contexto 32K; RTX 5090 (32 GB); RTX 6000 Ada (48 GB); H100 (80 GB); RTX PRO 6000 (96 GB).
- Cabe en GPU de consumo: si. Q4_K_M en GPUs de 8 GB, Q5_K_M y Q6_K en GPUs de 12 GB, Q8_0 en GPUs de 16-24 GB.
- Apple Silicon: Q8_0 con contexto 32K en Mac Studio M5 Max con 128 GB de memoria unificada.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por compatibilidad de formato GGUF, tambien Ollama y otros runners basados en llama.cpp. vLLM y TGI no consumen GGUF de forma nativa en su configuracion estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Granite-3.3-8b-instruct-GGUF (Xylolabs) | 8,17B | 32K | GGUF, 8 cuantizaciones | Apache 2.0 | Tabla de KL y top-1 publicada por cuantizacion |
| ibm-granite/granite-3.3-8b-instruct | 8,17B | 32K | safetensors (BF16) | Apache 2.0 | Modelo base sin cuantizar; requiere ~16 GB |
| Alternativas de 7-8B cuantizadas | no disponible | no disponible | GGUF | variable | No se dispone de datos comparativos en la informacion proporcionada |

La comparacion con otras familias de 7-8B (Llama, Mistral, Qwen) no puede completarse con rigor porque la informacion proporcionada no incluye sus especificaciones ni resultados de benchmarks de este modelo.

## Limitaciones y advertencias

- La cuantizacion introduce degradacion medible: Q2_K pierde mas del 25% de acuerdo top-1 frente a BF16 en WikiText-2, por lo que no es recomendable para tareas sensibles a la precision.
- Riesgo de alucinacion inherente a los modelos de 8B; no hay evaluacion de factualidad en la informacion disponible.
- Idiomas soportados no documentados en esta ficha; verificar el comportamiento en castellano antes de desplegar en produccion.
- Tool calling y modo agente no confirmados; no asumir soporte sin probarlo.
- El contexto de 32K incrementa el uso de memoria KV cache de forma proporcional; con contexto completo, la VRAM necesaria supera la del archivo solo.
- Licencia Apache 2.0 permite uso comercial, pero conviene conservar los avisos de atribucion de IBM y de Xylolabs.
- El repositorio tiene 0 likes y 2048 descargas en el momento de la consulta; es una redistribucion de terceros, no oficial de IBM, por lo que la trazabilidad depende del autor.
- No se documentan sesgos especificos; asumir los del modelo base y validar en el dominio de aplicacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Repositorio de la herramienta de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
