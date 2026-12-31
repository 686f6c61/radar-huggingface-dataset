# positron-ai/Qwen_Qwen3-30B-A3B-Instruct-2507-ingest-best-gptq

## Resumen

`positron-ai/Qwen_Qwen3-30B-A3B-Instruct-2507-ingest-best-gptq` es una cuantizacion GPTQ de 4 bits del modelo Qwen3-30B-A3B-Instruct-2507, publicada por Positron AI. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, disenado para generacion de texto conversacional e instrucciones en el ecosistema Qwen3.

La relevancia de esta ficha es practica: permite ejecutar un MoE de 30B en hardware con memoria limitada gracias a la cuantizacion a 4 bits con group size 64 y cuantizacion simetrica, manteniendo una fidelidad alta respecto al modelo original en bf16 (94,4 % de coincidencia top-1 y KL media de 0,0378 nats por token segun la propia model card). El repositorio ocupa 17,5 GB, lo que lo hace viable en GPUs de gama alta de consumo y en nodos de inferencia con una sola GPU de 24 GB o superior.

El artefacto esta pensado para inferencia en GPU con runtime compatible con GPTQ (transformers, vLLM, TGI) y se distribuye bajo licencia Apache 2.0, heredada del modelo base. Es un build de terceros, no oficial de Qwen, por lo que conviene validar el comportamiento antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen3_moe) |
| Parametros totales | 30B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo base; recuento no verificado) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GPTQ 4-bit, group size 64, simetrica, activaciones sin cuantizar, desc_act=false |
| Idiomas soportados | no disponible en la informacion proporcionada (la evaluacion de fidelidad cubre ingles, arabe, chino, japones y espanol) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (GPTQ) |
| Tamano del repositorio | 17,5 GB |
| Herramientas de cuantizacion | GPTQModel 5.8.0, transformers 4.57.6, torch 2.9.1, CUDA 12.8 |
| Dataset de calibracion | Conjunto mixto multidominio, 256 muestras, longitud 2048 |
| Fecha de publicacion | 2026-08-25 |

## Arquitectura y entrenamiento

El modelo base, Qwen3-30B-A3B-Instruct-2507, emplea una arquitectura transformer con capas de mezcla de expertos (MoE): de los 30B parametros totales solo se activan unos 3B por token, lo que reduce el coste computacional por paso de decodificacion frente a un modelo denso del mismo tamano. La variante `-Instruct-2507` corresponde a un ajuste de instrucciones del checkpoint Qwen3 publicado en julio de 2025. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

Esta publicacion concreta no reentrena el modelo: aplica cuantizacion post-entrenamiento con GPTQ sobre los pesos en bf16 del modelo original, usando 256 muestras de calibracion de 2048 tokens de un conjunto multidominio. La configuracion es 4 bits, group size 64, simetrica y sin `desc_act`. La model card reporta metricas de fidelidad frente al modelo original: KL media de 0,0378 nats por token, percentil 95 de 0,177 y 94,4 % de coincidencia top-1, medidas sobre 13 prompts fijos y 11.708 posiciones en hardware FPGA de Positron con el runtime tron. Estas cifras miden acuerdo con el original, no precision en tareas.

## Capacidades

- Generacion de texto conversacional e instrucciones en modo multi-turno.
- Razonamiento de varios pasos y soporte de modo "thinking" heredado del modelo base Qwen3 (etiquetas think).
- Generacion de codigo y resolucion de problemas tecnicos, segun la evaluacion de fidelidad que incluye prompts de codigo.
- Soporte de tool calling / function calling, presente en el modelo base y ejercitado en la evaluacion de fidelidad.
- Capacidades multilingues: la evaluacion de fidelidad cubre ingles, arabe, chino, japones y espanol, aunque la lista oficial de idiomas no esta disponible.
- Uso como base para agentes y pipelines de razonamiento multi-paso, siempre que el runtime soporte el formato de chat de Qwen3.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con instrucciones complejas y tool calling para consultar sistemas internos; la cuantizacion 4-bit permite desplegarlo en una sola GPU de 24 GB con throughput razonable para un MoE de 3B activos.
- Generacion de codigo asistida en IDE o CI/CD: puede integrarse como backend de autocompletado o revision de codigo mediante vLLM o TGI, aprovechando el bajo coste por token del MoE y la fidelidad del 94,4 % top-1 respecto al bf16.
- Agentes de automatizacion con function calling: el modelo base soporta tool calling, por lo que este build sirve para orquestar APIs y tareas multi-paso en entornos donde el presupuesto de VRAM es limitado.
- Procesamiento de documentos tecnicos y cientificos en varios idiomas: la evaluacion de fidelidad incluye ingles tecnico y cientifico, arabe, chino, japones y espanol, lo que lo hace adecuado para resumen y extraccion multilingue.
- Chatbot de soporte interno o base de conocimiento: con 30B totales y 3B activos, ofrece calidad de modelo grande a coste de inferencia de modelo mediano, adecuado para despliegues on-premise.
- Evaluacion comparativa de cuantizaciones: el artefacto incluye metricas de KL y acuerdo top-1 frente al bf16, por lo que es util como referencia para decidir entre GPTQ, AWQ u otros formatos antes de desplegar.
- Prototipado en hardware de consumo: con 17,5 GB de pesos, cabe en GPUs de 24 GB (RTX 4090, A5000) dejando margen para KV cache en contextos moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad frente al modelo original en bf16:

| Metrica | Valor |
|---|---|
| Divergencia KL media (nats por token) | 0,0378 |
| Divergencia KL percentil 95 | 0,177 |
| Coincidencia top-1 con el original | 94,4 % |
| Posiciones evaluadas | 11.708 (13 prompts) |

Estas cifras describen el acuerdo con el modelo original, no la precision en tareas, y no son comparables con mediciones de KL sobre otros textos (por ejemplo, WikiText en llama.cpp).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 17,5 GB en 4 bits; con overhead de runtime y KV cache, se recomienda un minimo de 20-24 GB para contextos moderados.
- GPU recomendadas: RTX 4090 (24 GB), RTX 3090 (24 GB), A5000, L40S, A100 40/80 GB, H100.
- Cabe en GPU de consumo: si, en RTX 4090 y RTX 3090 con cuantizacion 4-bit y contextos no muy largos; no cabe en GPUs de 16 GB o menos sin reducir contexto o usar offloading.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI y runtimes compatibles con GPTQ; llama.cpp no soporta GPTQ de forma nativa, por lo que para GGUF habria que buscar otra conversion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Al ser un MoE con 3B activos, el throughput por token es sustancialmente mayor que el de un denso de 30B, pero no hay cifras publicadas para este build.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| positron-ai/Qwen_Qwen3-30B-A3B-Instruct-2507-ingest-best-gptq | 30B totales / 3B activos | no disponible | GPTQ 4-bit | Apache 2.0 | Hugging Face (87 descargas) |
| Qwen/Qwen3-30B-A3B-Instruct-2507 | 30B totales / 3B activos | no disponible | bf16 | Apache 2.0 | Hugging Face (oficial) |
| Otras cuantizaciones GPTQ/AWQ del mismo base | 30B totales / 3B activos | no disponible | GPTQ/AWQ 4-bit | Apache 2.0 | Hugging Face (terceros) |

La comparativa se limita al propio modelo base y a otras cuantizaciones del mismo checkpoint, ya que no se dispone de datos de benchmarks que permitan comparar con modelos de otra familia. Frente al bf16 oficial, este build reduce el tamano de pesos de aproximadamente 60 GB a 17,5 GB con una perdida medida de 0,0378 nats de KL media.

## Limitaciones y advertencias

- Es un build de terceros (Positron AI), no oficial de Qwen; conviene validar el comportamiento en las tareas concretas antes de produccion.
- Las metricas de fidelidad (KL, top-1) miden acuerdo con el original, no precision en tareas; no sustituyen a una evaluacion propia.
- La cuantizacion 4-bit introduce degradacion acumulada en contextos largos y tareas de razonamiento profundo; el percentil 95 de KL (0,177) indica que hay prompts con desviaciones mayores.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no mitigado por la cuantizacion.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- Lista oficial de idiomas no disponible; la evaluacion de fidelidad solo cubre cinco idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las restricciones del modelo base Qwen3.
- El repositorio tiene solo 87 descargas y 0 likes, por lo que la validacion comunitaria es escasa.
- El recuento de parametros no esta verificado; el tamano de 30B/3B proviene del nombre del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/positron-ai/Qwen_Qwen3-30B-A3B-Instruct-2507-ingest-best-gptq
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507/blob/main/LICENSE
