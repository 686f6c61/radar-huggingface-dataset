# Xylolabs/granite-3.3-8b-instruct-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo instructivo ibm-granite/granite-3.3-8b-instruct, publicadas por Xylolabs para su uso con llama.cpp. Incluye un rango completo de cuantizaciones calibradas con imatrix, desde Q2_K (3,10 GB) hasta Q8_0 (8,87 GB), lo que permite ejecutar un modelo de 8.170.864.640 parametros en hardware muy diverso, desde equipos de gama media hasta GPU de 24 GB o Macs con Apple Silicon.

El modelo base es un transformer denso de 8B de IBM, orientado a generacion de texto conversacional e instrucciones. La aportacion de este repositorio es la calibracion con imatrix y la publicacion de metricas de fidelidad (divergencia KL y coincidencia top-1) frente a la referencia BF16, lo que permite elegir el nivel de cuantizacion en funcion del presupuesto de memoria y la perdida de calidad aceptable.

Es relevante ahora porque facilita el despliegue local y en servidores modestos de un modelo con licencia Apache 2.0, sin necesidad de GPU de gran formato, manteniendo una degradacion medible y documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base ibm-granite/granite-3.3-8b-instruct) |
| Parametros totales | 8.170.864.640 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32K segun la model card (con Q8_0 en GPU de 24 GB o Apple Silicon) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es ibm-granite/granite-3.3-8b-instruct, un transformer denso de aproximadamente 8.170 millones de parametros. La model card de este repositorio no detalla la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aqui.

La innovacion tecnica de este repositorio es la cuantizacion calibrada con imatrix (importance matrix) para llama.cpp, con verificacion de fidelidad frente a la referencia BF16 en WikiText-2 y en prosa reservada. Se documentan la divergencia KL media y la coincidencia top-1 para cada nivel de cuantizacion, lo que permite cuantificar la perdida de calidad de forma objetiva.

## Capacidades

- Generacion de texto conversacional e instrucciones (pipeline text-generation, etiqueta conversational).
- Razonamiento y respuesta a instrucciones en formato chat, heredado del modelo instructivo base.
- Capacidad de ejecucion en llama.cpp, con soporte para integracion en endpoints compatibles.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, agentes y vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno en un equipo de escritorio con GPU de 8-12 GB usando Q4_K_M (4,94 GB) o Q5_K_M (5,80 GB), manteniendo una fidelidad top-1 superior al 89% frente a BF16.
- Despliegue en servidores sin GPU de gran formato: con Q2_K (3,10 GB) o Q3_K_M (4,00 GB) se puede servir en CPU o GPU de gama baja, aceptando una perdida de fidelidad documentada (74,15% y 82,72% de coincidencia top-1 en WikiText-2).
- Generacion de texto en aplicaciones de escritorio con Apple Silicon: la model card indica que el modelo cabe en Macs con Apple Silicon hasta 32K de contexto usando Q8_0 (8,87 GB).
- Evaluacion y prototipado de pipelines de IA generativa: al ofrecer varios niveles de cuantizacion con metricas de fidelidad, es adecuado para comparar calidad frente a coste de memoria antes de fijar una configuracion de produccion.
- Integracion en herramientas de linea de comandos: mediante `llama-cli -hf Xylolabs/granite-3.3-8b-instruct-GGUF:Q4_K_M` se puede usar directamente en scripts y flujos de trabajo locales.
- Servicio de inferencia con endpoints compatibles: el repositorio esta marcado como endpoints_compatible, lo que facilita su exposicion mediante servidores compatibles con la API de llama.cpp.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL media y coincidencia top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada):

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,10 GB | 0,519240 | 74,15% | 0,379258 | 72,79% |
| Q3_K_M | 4,00 GB | 0,257491 | 82,72% | 0,109553 | 84,65% |
| IQ4_XS | 4,43 GB | 0,155124 | 87,53% | 0,041407 | 90,78% |
| Q4_K_S | 4,69 GB | 0,073664 | 89,44% | 0,035161 | 91,00% |
| Q4_K_M | 4,94 GB | 0,073503 | 89,56% | 0,029003 | 91,90% |
| Q5_K_M | 5,80 GB | 0,090813 | 92,86% | 0,008531 | 95,71% |
| Q6_K | 6,71 GB | 0,017088 | 95,61% | 0,004124 | 96,75% |
| Q8_0 | 8,87 GB | 0,017847 | 97,03% | 0,001240 | 98,34% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,10 GB (Q2_K) y 8,87 GB (Q8_0) solo para los pesos; hay que anadir la memoria del contexto KV, que crece con la longitud de contexto.
- GPU recomendadas: la model card indica que cabe en GPU de 24 GB o superiores y en Macs con Apple Silicon hasta 32K de contexto usando Q8_0.
- Cabe en GPU de consumo: si, con cuantizaciones Q4_K_M (4,94 GB) o Q5_K_M (5,80 GB) en GPU de 8-12 GB, y con Q2_K/Q3_K_M en equipos de menor memoria.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y servidores compatibles con endpoints; el repositorio esta marcado como endpoints_compatible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-3.3-8b-instruct-GGUF | 8.170.864.640 | Hasta 32K (segun model card) | Apache 2.0 | GGUF | Cuantizaciones imatrix con metricas de fidelidad |
| ibm-granite/granite-3.3-8b-instruct | 8B (modelo base) | No disponible en la informacion | Apache 2.0 | Safetensors (modelo base) | Modelo original sin cuantizar |
| Otras cuantizaciones GGUF del mismo modelo base | 8B | Depende de la configuracion | Apache 2.0 | GGUF | No disponibles en la informacion proporcionada |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; dependen del modelo base y de sus datos de entrenamiento.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documenta una evaluacion especifica en este repositorio.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; el contexto maximo documentado es de 32K con Q8_0 en hardware de 24 GB o Apple Silicon, y puede reducirse en configuraciones de menor memoria.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base ibm-granite/granite-3.3-8b-instruct.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K_M presentan una perdida de fidelidad notable (top-1 de 74,15% y 82,72% en WikiText-2); para produccion se recomienda Q4_K_M o superior. Las metricas de fidelidad son de modelado de lenguaje y no garantizan el rendimiento en tareas especificas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Herramienta de inferencia: llama.cpp
