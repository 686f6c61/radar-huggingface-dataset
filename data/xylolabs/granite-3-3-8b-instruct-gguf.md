# Xylolabs/granite-3.3-8b-instruct-GGUF

## Resumen

Xylolabs/granite-3.3-8b-instruct-GGUF es un conjunto de cuantizaciones GGUF del modelo IBM Granite 3.3 8B Instruct, publicadas por Xylolabs para su uso con llama.cpp. No se trata de un modelo entrenado desde cero, sino de una distribucion de pesos cuantizados calibrados con imatrix a partir del checkpoint oficial de IBM (commit `51dd4bc2`), con el objetivo de reducir el espacio en disco y la memoria necesaria para inferencia manteniendo la mayor fidelidad posible respecto a la referencia BF16.

El modelo subyacente, Granite 3.3 8B Instruct, es un transformer decoder-only denso de aproximadamente 8.170 millones de parametros, disenado por IBM para tareas de generacion de texto, razonamiento, codigo y uso conversacional, con soporte de tool calling. Esta version GGUF ofrece ocho niveles de cuantizacion, desde Q2_K (3,10 GB) hasta Q8_0 (8,87 GB), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo hasta estaciones de trabajo y servidores.

La relevancia actual de esta publicacion radica en que facilita el uso local y el despliegue en produccion ligera de un modelo de 8B con licencia Apache 2.0, sin necesidad de infraestructura de GPU de gran capacidad. La model card incluye una evaluacion de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite elegir el nivel de cuantizacion con criterios cuantitativos de perdida de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base IBM Granite 3.3 8B Instruct) |
| Parametros totales | 8.170.864.640 (aproximadamente 8,17 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); el modelo base original en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de 8,17 mil millones de parametros. La informacion proporcionada no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card del modelo original de IBM y no aparecen en esta ficha de cuantizacion.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: se han generado ocho niveles GGUF calibrados con imatrix (importance matrix), lo que permite preservar mejor la calidad en cuantizaciones agresivas. La model card reporta metricas de divergencia KL media y acuerdo top-1 frente a una referencia BF16 en WikiText-2 y en prosa reservada (held-out), lo que documenta la perdida de fidelidad de cada nivel. El archivo Q8_0 conserva el token embedding atado en BF16. La publicacion se actualizo el 2026-12-09 con una reevaluacion sobre referencias KL BF16 completas en GPU y una reconstruccion de Q8_0 con calibracion imatrix limpia, buscando una escala estrictamente monotona de calidad.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a instrucciones.
- Razonamiento y respuesta a preguntas en formato instruct.
- Generacion y asistencia de codigo (capacidad heredada del modelo base Granite 3.3 8B Instruct).
- Soporte de tool calling / function calling, segun las capacidades del modelo base.
- Uso en pipelines de agentes y razonamiento multi-paso, limitado por el contexto de 32K.
- Capacidades multilingues: no detalladas en la informacion proporcionada.
- Despliegue local con llama.cpp, incluida ejecucion en CPU y GPU.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno en una maquina de sobremesa con una GPU de 24 GB usando Q8_0, o incluso en CPU con Q4_K_M, gracias a la ventana de 32K tokens.
- Generacion de codigo en entornos de desarrollo: se integra en editores y pipelines mediante llama.cpp o servidores compatibles con la API de OpenAI, aprovechando el soporte de tool calling del modelo base.
- Automatizacion de tareas de extraccion y resumen de documentos: con 32K de contexto puede procesar contratos, informes o articulos largos en una sola pasada.
- Despliegue en edge o en portatiles: las variantes Q2_K y Q3_K_M (3,10 GB y 4,00 GB) permiten ejecutar el modelo en equipos con poca VRAM o incluso solo CPU, a costa de una mayor divergencia KL.
- Prototipado rapido de agentes: el formato GGUF y la compatibilidad con llama.cpp permiten levantar un servidor local en minutos para pruebas de razonamiento multi-paso y function calling.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten a un equipo elegir el nivel de cuantizacion segun su presupuesto de memoria y su tolerancia a la perdida de calidad.
- Servicio de atencion al cliente interno: un modelo de 8B con licencia Apache 2.0 puede desplegarse en servidores modestos para respuestas frecuentes, con la ventaja de no depender de APIs externas.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar, publica metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,10 GB | 0,519240 | 74,15% | 0,379258 | 72,79% |
| Q3_K_M | 4,00 GB | 0,257491 | 82,72% | 0,109553 | 84,65% |
| IQ4_XS | 4,43 GB | 0,155124 | 87,53% | 0,041407 | 90,78% |
| Q4_K_S | 4,69 GB | 0,073664 | 89,44% | 0,035161 | 91,00% |
| Q4_K_M | 4,94 GB | 0,073503 | 89,56% | 0,029003 | 91,90% |
| Q5_K_M | 5,80 GB | 0,090813 | 92,86% | 0,008531 | 95,71% |
| Q6_K | 6,71 GB | 0,017088 | 95,61% | 0,004124 | 96,75% |
| Q8_0 | 8,87 GB | 0,017847 | 97,03% | 0,001240 | 98,34% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas el overhead de contexto; con Q8_0 (8,87 GB) y contexto de 32K se recomienda al menos 16-24 GB de VRAM.
- GPU recomendadas segun la model card: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB) y RTX PRO 6000 (96 GB), todas con Q8_0 y contexto de 32K.
- Mac Studio M5 Max (128 GB) tambien aparece como opcion soportada con Q8_0 y 32K de contexto.
- Cabe en GPU de consumo: si, con Q4_K_M (4,94 GB) o Q5_K_M (5,80 GB) en tarjetas de 8-12 GB; Q2_K y Q3_K_M permiten incluso ejecucion en CPU o GPUs con 4-6 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extension cualquier frontend compatible con GGUF como Ollama o interfaces que consuman la API de llama.cpp. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints al estilo de la API de OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Xylolabs/granite-3.3-8b-instruct-GGUF | 8,17B | 32K | Apache 2.0 | GGUF | Cuantizaciones imatrix de Granite 3.3 8B |
| ibm-granite/granite-3.3-8b-instruct | 8,17B | 32K (segun model card del base) | Apache 2.0 | safetensors | Modelo original de IBM, sin cuantizar |
| Alternativas de 7-8B con licencia permisiva (p. ej. familias Llama 3.1 8B, Qwen 2.5 7B) | aproximadamente 7-8B | variable | variable (Llama con licencia propia, Qwen con Apache 2.0 en algunas variantes) | safetensors, GGUF | No se dispone de datos comparativos de rendimiento en la informacion proporcionada |

No se dispone de resultados de benchmarks comparativos en la informacion proporcionada para establecer una comparacion cuantitativa con modelos alternativos.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: Q2_K y Q3_K_M muestran una divergencia KL elevada (0,519 y 0,257 en WikiText-2) y un acuerdo top-1 por debajo del 85%, por lo que no son recomendables para tareas sensibles a la precision.
- Riesgo de alucinacion inherente al modelo base de 8B; no se documentan mitigaciones especificas en esta publicacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; deben consultarse en la model card del modelo original de IBM.
- Idiomas soportados: no especificados en esta ficha; conviene verificar el soporte multilingue en la documentacion del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base de IBM y las condiciones de la licencia del dataset de calibracion imatrix.
- El contexto de 32K consume memoria adicional significativa; en GPUs de 24 GB con Q8_0 puede requerir ajustar el tamano de contexto o usar cuantizaciones menores.
- La model card indica que Q8_0 conserva el token embedding en BF16, lo que explica parte de su tamano; otros niveles pueden presentar diferencias menores de implementacion.
- No se documentan garantias de rendimiento en produccion ni latencias medidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-instruct-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-instruct
- Repositorio de Xylolabs referenciado en la model card (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggerganov/llama.cpp
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs o demos adicionales.
