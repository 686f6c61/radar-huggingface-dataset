# webbrain-one/WebBrain-LingLoop-2-8B-A1.3B

## Resumen

WebBrain-LingLoop-2-8B-A1.3B es un modelo de lenguaje multimodal con arquitectura transformer con bucles (looped transformer) y mezcla de expertos (MoE), desarrollado por webbrain-one. Se construye como un merge sobre tres modelos base de inclusionAI y antdigital-ai: Ling-3.0-tiny, Ling-3.0-flash-VL y LingDT-Decision-Fast-1.0. El modelo esta disenado especificamente para procesar documentos largos en hardware local, combinando una ventana de contexto de 131.072 tokens con un consumo de memoria de 7.496 MiB tras la carga.

La innovacion principal reside en su esquema de atencion hibrida: 18 capas KDA (recurrentes) y solo 6 capas MLA (con cache KV comprimida), lo que mantiene el coste de cache en 11.520 bytes por token. Ademas, 16 capas nucleares se ejecutan dos veces con un adaptador cruzado de 12,63M de parametros, generando 40 capas virtuales a partir de 24 fisicas. Esto permite un razonamiento mas profundo sin incrementar proporcionalmente el coste computacional.

El modelo incorpora vision integrada mediante una torre congelada de 27 capas proveniente de Ling-3.0-flash-VL, junto con un proyector de 18,88M de parametros. Tambien incluye cabeceras de decision y extraccion de spans que permiten responder sin generar tokens, devolviendo directamente una eleccion, una puntuacion o un fragmento de texto. Es relevante ahora porque ofrece capacidades de agente, tool calling y procesamiento multimodal en un formato que cabe en GPUs de consumo, con builds GGUF y MLX disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles y MoE (bailing_moe_v3), atencion hibrida KDA + MLA |
| Parametros totales | 7.651.955.232 (7,65B) |
| Parametros activos | 1,3B por token |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q6_K, IQ3_M (builds disponibles) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

LingLoop-2 emplea una arquitectura de transformer con profundidad en bucle sobre una base MoE. De las 24 capas fisicas, 16 capas nucleares (capas 4 a 19) se ejecutan dos veces, pasando el estado a traves de un adaptador cruzado de 12,63M de parametros, lo que resulta en 40 capas virtuales efectivas. La atencion es hibrida: 18 capas usan KDA (atencion recurrente con estado recurrente) y 6 capas usan MLA (atencion con cache KV comprimida), manteniendo estados separados para cada pase. El coste de cache resultante es de 11.520 bytes por token.

El modelo integra una torre de vision congelada de 27 capas procedente de Ling-3.0-flash-VL, junto con un proyector de 18,88M de parametros, lo que habilita la entrada de imagenes y PDFs. Ademas, incorpora dos cabeceras especializadas: una cabecera de decision destilada y una cabecera de extraccion de slots, que leen directamente el estado oculto final para producir una eleccion, una puntuacion o un span sin generar tokens. Segun la model card, ambas cabeceras superan al modelo profesor del que fueron destiladas en datos retenidos. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de decision sin generacion de tokens para eleccion, puntuacion o extraccion de spans.
- Procesamiento multimodal: lectura de imagenes y PDFs a traves de la torre de vision integrada y los ficheros mmproj en el repositorio GGUF.
- Tool calling y function calling, con resultados reportados en el benchmark BFCL durante la evaluacion de LingLoop-1.
- Soporte para agentes y razonamiento multi-paso, orientado a tareas de automatizacion de navegador y extraccion de informacion.
- Procesamiento de documentos largos gracias a la ventana de 131.072 tokens con coste de cache reducido.
- Capacidades de codigo y matematicas (HumanEval, MMLU-Pro, GPQA Diamond reportados).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 131.072 tokens y su bajo coste de cache (11.520 bytes por token), lo que permite mantener historiales extensos sin agotar la memoria de la GPU.
- Analisis de documentos largos en local: con 7.496 MiB para una ventana completa de 131k tokens, es adecuado para procesar contratos, informes o expedientes completos en una estacion de trabajo con GPU de consumo, sin depender de servicios en la nube.
- Extraccion de informacion estructurada: la cabecera de extraccion de slots permite obtener spans y campos concretos de documentos o paginas web sin generar texto libre, reduciendo latencia y riesgo de alucinacion en tareas de parsing.
- Automatizacion de navegador y agentes web: el soporte de tool calling y el modo de decision de un solo pase lo hacen adecuado para agentes que deben elegir acciones, puntuar opciones o decidir el siguiente paso en flujos de navegacion automatizada.
- Procesamiento de PDFs e imagenes en pipelines de back-office: la vision integrada permite extraer informacion de facturas, formularios escaneados o capturas de pantalla dentro de un flujo de digitalizacion documental.
- Clasificacion y enrutamiento de tickets: la cabecera de decision (83,25% de precision macro en un pase forward) permite clasificar consultas o asignar prioridades sin generar respuestas completas, lo que reduce coste y latencia en sistemas de triaje.
- Asistente de codigo en local: con HumanEval reportado en 75,61, puede integrarse en entornos de desarrollo con GPUs de consumo para autocompletado y explicacion de codigo, manteniendo los datos en la maquina del desarrollador.

## Benchmarks y rendimiento

| Benchmark | LingLoop-2 | LingLoop-1 | Ling-3.0-tiny (backbone) |
|---|---|---|---|
| MMLU-Pro | 59,40 | 48,40 | 50,80 |
| GPQA Diamond | 54,04 | 37,88 | 36,87 |
| HumanEval | 75,61 | 68,29 | 85,37 |
| BFCL (tool calling, protocolo LingLoop-1) | no disponible para v2 | 61,2% | no disponible |

Datos adicionales de rendimiento reportados en la model card: tiempo hasta la respuesta de 0,75x respecto a Nanbeige4.3-3B, siendo mas rapido en 9 de 10 divisiones; suite de 10 divisiones completada en 98 minutos frente a 147 minutos de Nanbeige4.3-3B. Precision macro de la cabecera de decision: 83,25% en un solo pase forward. Consumo de memoria: 7.496 MiB para una ventana de 131k tokens, 8.968 MiB para dos ventanas, y 6.652 MiB con `-cmoe` (expertos MoE en RAM del host).

## Requisitos de hardware

- VRAM estimada para inferencia: 7.496 MiB para una ventana completa de 131.072 tokens tras la carga; 8.968 MiB para dos ventanas completas; 6.652 MiB con `-cmoe` (expertos en RAM del host).
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; el consumo de 7,5 GiB sugiere compatibilidad con GPUs de consumo de 8-12 GB de VRAM.
- Cabe en GPU de consumo: si, segun los datos de memoria reportados (7,5 GiB para una ventana completa).
- Opciones de despliegue: llama.cpp (rama parcheada `feat/bailingmoe3-loop`), builds GGUF (Q4_K_M, Q6_K, IQ3_M), MLX, transformers con `custom_code` y el parche de motor incluido en el repositorio (1.411 lineas).
- Latencia y throughput: 0,75x el tiempo hasta la respuesta de Nanbeige4.3-3B; suite de 10 divisiones en 98 minutos frente a 147 minutos del comparable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | GPQA Diamond | HumanEval | Licencia |
|---|---|---|---|---|---|---|
| WebBrain-LingLoop-2-8B-A1.3B | 7,65B totales / 1,3B activos | 131.072 | 59,40 | 54,04 | 75,61 | other |
| LingLoop-1 (8B-A1.3B) | 8B totales / 1,3B activos | no disponible | 48,40 | 37,88 | 68,29 | other |
| Ling-3.0-tiny (backbone) | no disponible | no disponible | 50,80 | 36,87 | 85,37 | no disponible |
| Nanbeige4.3-3B | 3B (aprox.) | no disponible | no disponible | no disponible | no disponible | no disponible |

Nanbeige4.3-3B se incluye como referencia de eficiencia: LingLoop-2 reporta 0,75x su tiempo hasta la respuesta y 98 frente a 147 minutos en la suite de 10 divisiones, aunque no se aportan sus resultados de benchmarks de calidad en la informacion disponible.

## Limitaciones y advertencias

- Licencia "other": no se detallan los terminos exactos en la informacion disponible; es imprescindible revisar las condiciones del autor antes de uso comercial.
- El modelo requiere un motor parcheado (rama `feat/bailingmoe3-loop` de llama.cpp o el parche de 1.411 lineas incluido en el repositorio); no funciona con versiones estandar de llama.cpp ni con transformers sin `custom_code`.
- Los resultados de BFCL de LingLoop-1 (61,2%) usan un protocolo distinto (700 casos en ocho suites mas la muestra BFCL) y no son directamente comparables con la tabla de benchmarks de LingLoop-2.
- El rendimiento en HumanEval de LingLoop-2 (75,61) es inferior al del backbone Ling-3.0-tiny (85,37), lo que sugiere una posible regresion en tareas de codigo tras el merge y el bucle.
- No se dispone de informacion sobre sesgos conocidos, composicion del dataset de entrenamiento ni idiomas soportados; esto limita la evaluacion de riesgos en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; las cabeceras de decision y extraccion de spans pueden mitigar el riesgo en tareas de clasificacion y extraccion, pero no en generacion libre.
- El modelo base es un merge de tres checkpoints, lo que puede introducir comportamientos inconsistentes no documentados.
- La fecha de creacion del repositorio (2026-12-08) y el reducido numero de descargas (193) indican que se trata de un modelo reciente con validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/WebBrain-LingLoop-2-8B-A1.3B
- Repositorio GGUF: https://huggingface.co/webbrain-one/WebBrain-LingLoop-2-8B-A1.3B-GGUF
- Build VL (LingLoop-VL): https://huggingface.co/webbrain-one/WebBrain-LingLoop-VL-8B-A1.3B
- GGUF de LingLoop-1: https://huggingface.co/webbrain-one/WebBrain-LingLoop-8B-A1.3B-GGUF
- Rama parcheada de llama.cpp: https://github.com/esokullu/llama.cpp/tree/feat/bailingmoe3-loop
- Parche del motor: https://huggingface.co/webbrain-one/WebBrain-LingLoop-2-8B-A1.3B/blob/main/engine/llama.cpp-bailingmoe3-loop.patch
- WebBrain (agente de navegador): https://webbrain.one/
- Modelo base Ling-3.0-tiny: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Modelo base Ling-3.0-flash-VL: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Modelo base LingDT-Decision-Fast-1.0: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.0
