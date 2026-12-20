# pkaniska3000/normspec-4b

## Resumen

NormSpec-4B es un modelo de lenguaje de 4.205.751.296 parametros, derivado de `Qwen/Qwen3.5-4B` mediante un ajuste fino con LoRA gestionado con la herramienta Adaption AutoScientist, y publicado por el usuario pkaniska3000. Su proposito es extraer de forma extractiva los requisitos normativos definidos en RFC 2119 y RFC 8174 (los verbos de modalidad de BCP 14, como MUST, SHOULD o MAY) a partir de parrafos en RFCXML v3 de la IETF, devolviendo un array JSON estricto con los campos `quote`, `modality`, `actor`, `condition` y `action`, sin necesidad de decodificacion restringida por gramatica.

El modelo resuelve un problema muy concreto de ingenieria de protocolos: convertir texto normativo de estandares de Internet en datos estructurados y verificables, algo relevante para equipos que construyen herramientas de conformidad, auditoria o generacion de pruebas sobre especificaciones IETF. Frente al modelo base Qwen3.5-4B, el ajuste eleva el Span Strict F1 de 33,7 a 86,7 y la validez de JSON crudo del 88,3% al 100,0% en un conjunto de evaluacion retenido de 120 parrafos.

La relevancia actual del modelo es acotada pero clara: demuestra que un ajuste fino pequeno y de codigo abierto puede igualar o superar en fiabilidad de formato a modelos mucho mayores (como un Qwen3.5 de 397B en modo alojado) en una tarea de extraccion estructurada muy especifica, a costa de un ligero aumento de falsos positivos en negativos dificiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura `qwen3_5_text`, base Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria transformers); tamano del repo 8,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B`, un transformer de la familia Qwen 3.5, y se ajusta mediante LoRA usando el sistema Adaption AutoScientist. El resultado se publica como pesos fusionados (merged weights) en formato safetensors, con una variante adicional de adaptador PEFT LoRA remapeado (`pkaniska3000/normspec-4b-lora`) y una copia en Kaggle. La tarea de entrenamiento es la extraccion extractiva de requisitos normativos RFC 2119/RFC 8174 desde parrafos RFCXML v3, con salida en JSON estricto y citas verbatim.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni sobre el uso de RLHF o DPO. La evaluacion se realizo sobre un conjunto retenido de 120 parrafos anotado por LLM y auditado por humanos (13 filas borderline), distribuido en cuatro familias RFCXML v3 disjuntas (RFC 9000, 9110, 9421 y 9449), con decodificacion greedy y sin decodificacion restringida por gramatica, usando 2.000 remuestreos bootstrap emparejados.

## Capacidades

- Extraccion de requisitos normativos RFC 2119 / RFC 8174 desde parrafos RFCXML v3.
- Generacion de JSON estricto con los campos `quote`, `modality`, `actor`, `condition` y `action`, sin gramatica forzada.
- Manejo de citas verbatim (span extraction) sobre el texto de entrada.
- Deteccion de clausulas multiples dentro de un mismo parrafo.
- Distincion entre actores activos y pasivos (campo `actor` nulo en construcciones pasivas).
- Deteccion de condiciones y de tokens de condicion no nulos.
- Capacidad conversacional declarada en los tags del modelo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Auditoria de conformidad de especificaciones IETF: el modelo extrae automaticamente los requisitos MUST, SHOULD y MAY de un RFC en RFCXML v3 y los entrega como JSON, lo que permite alimentar un motor de comprobacion de conformidad o una matriz de trazabilidad sin revision manual linea a linea.
- Generacion de pruebas de interoperabilidad: a partir de los campos `modality`, `actor`, `condition` y `action`, un equipo puede generar casos de prueba para validar implementaciones de protocolos como QUIC (RFC 9000) o HTTP (RFC 9110).
- Construccion de bases de conocimiento normativas: indexar requisitos estructurados de cientos de RFC para busquedas semanticas o consultas sobre que debe hacer un implementador en una situacion dada.
- Integracion en pipelines de documentacion tecnica: procesar borradores RFCXML antes de su publicacion para verificar que los verbos normativos estan correctamente marcados y extraidos.
- Revision de cambios entre versiones de un estandar: extraer requisitos de dos revisiones de un RFC y comparar los JSON resultantes para detectar requisitos anadidos, eliminados o modificados.
- Alimentacion de asistentes de desarrollo de protocolos: usar el JSON extraido como contexto estructurado para herramientas que ayudan a implementar o revisar codigo de red.
- Preprocesado para modelos mayores: dado que NormSpec-4B produce JSON valido en el 100% de los casos evaluados, puede actuar como extractor previo que reduce el coste de invocar modelos de mayor tamano en tareas de extraccion.

## Benchmarks y rendimiento

Resultados publicados en el conjunto retenido de 120 parrafos (4 familias RFCXML v3, decodificacion greedy, sin gramatica forzada, 2.000 remuestreos bootstrap):

| Sistema | JSON crudo valido | Clause F1 (IC 95%) | Span Strict F1 (IC 95%) | Span Lenient IoU>=0,5 | Hard-Neg FPR | Boilerplate Acc |
|---|---:|---:|---:|---:|---:|---:|
| Regex Floor | 100,0% | 99,0 (96,9-100,0) | 86,8 (83,4-90,3) | 85,8 (81,9-89,6) | 0,0% | 4/4 (100%) |
| Qwen3.5-4B (base) | 88,3% | 49,1 (36,0-60,4) | 33,7 (24,4-42,6) | 30,6 (21,7-39,6) | 0,0% | 4/4 (100%) |
| Qwen3.5-397B (alojado) | 87,5% | 83,3 (74,7-91,0) | 74,2 (65,8-82,5) | 73,3 (64,6-82,0) | 0,0% | 4/4 (100%) |
| NormSpec-4B | 100,0% | 96,6 (93,5-99,0) | 86,7 (81,8-91,2) | 86,6 (81,5-91,2) | 6,7% | 4/4 (100%) |

Mejoras destacadas frente al modelo base Qwen3.5-4B: Span Strict F1 +53,0 (IC 95% [+42,6, +63,6]), Clause F1 +47,6 (IC 95% [+35,4, +61,5]) y validez de JSON crudo del 88,3% al 100,0%. Por slices: Action Strict +55,5, Active Actor +52,6, Passive Actor Null +52,4, Condition Det +49,1, Non-Null Condition Token F1 +61,5 y Multi-Clause +41,7, todos con IC 95% que excluye el 0. El coste es un aumento de Hard-Neg FPR del 0,0% al 6,7% (3/45 trampas en minusculas).

Frente a Qwen3.5-397B con un presupuesto fijo de 6.144 tokens de salida: NormSpec-4B obtiene 100,0% de JSON valido frente al 87,5% del 397B (los 15 fallos del 397B agotaron el presupuesto de razonamiento y devolvieron salida vacia), Clause F1 96,6 frente a 83,3 (+13,3 [+5,0, +22,3]), Span Strict F1 86,7 frente a 74,2 (+12,5 [+3,6, +21,1]) y Active Actor F1 92,7 frente a 70,3 (+22,4 [+7,7, +35,7]). En cambio, el 397B tiene menor Hard-Neg FPR (0,0% frente a 6,7%) y mayor Condition Detection F1 (73,9 frente a 68,0, delta -5,9 [-25,8, +12,1]); condicionado a sus 105/120 filas con JSON valido alcanza 97,4 de Clause F1 y 86,7 de Span Strict F1.

Frente a la linea base Regex: el regex gana en Clause F1 (99,0 frente a 96,6, delta -2,4 [-4,7, -0,5]) y Hard-Neg FPR (0,0% frente a 6,7%); NormSpec-4B iguala el Span Strict F1 global (86,7 frente a 86,8, delta -0,2 [-4,5, +4,1]) y muestra ventajas direccionales no significativas en Active Actor Strict F1 (92,7 frente a 86,3, +6,3 [-3,7, +17,8]) y Action Strict F1 (92,9 frente a 89,9, +3,1 [-0,7, +6,8]). El autor propone combinar un filtro regex en mayusculas (FPR 0,0%) con la extraccion de spans del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 4,2B parametros en fp16 requiere aproximadamente 8,4 GB solo para pesos, mas memoria para KV cache y activaciones; en cuantizacion de 8 bits rondaria los 4,2 GB y en 4 bits unos 2,1 GB, pero estos valores son estimaciones genericas no publicadas por el autor.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible de forma explicita; por tamano, un modelo de 4,2B es compatible con GPU de gama alta de consumo si se cuantiza, pero no hay confirmacion del autor.
- Opciones de despliegue: transformers (libreria declarada); el modelo es compatible con endpoints segun los tags. vLLM, llama.cpp, Ollama o TGI no se mencionan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Span Strict F1 (eval del autor) | JSON crudo valido | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| NormSpec-4B | 4,2B | No disponible | 86,7 | 100,0% | Apache-2.0 | Hugging Face, Kaggle, demo web |
| Qwen/Qwen3.5-4B (base) | 4,2B | No disponible | 33,7 | 88,3% | No disponible en la informacion | Hugging Face |
| Qwen3.5-397B (alojado) | 397B | No disponible | 74,2 | 87,5% | No disponible en la informacion | Servicio alojado |
| Regex Floor (heuristica) | N/A | N/A | 86,8 | 100,0% | N/A | Codigo propio |

La comparativa se limita a los sistemas evaluados por el autor; no se han publicado comparaciones con otros modelos de extraccion de requisitos RFC.

## Limitaciones y advertencias

- Falsos positivos en negativos dificiles: la tasa de Hard-Neg FPR sube del 0,0% al 6,7% (3/45 trampas en minusculas), por lo que el modelo puede marcar como requisito normativo texto que no lo es cuando los verbos aparecen en minusculas.
- El regex determinista supera al modelo en Clause F1 (99,0 frente a 96,6) y en FPR, por lo que en produccion conviene combinarlo con un filtro lexico en mayusculas.
- El modelo esta entrenado y evaluado solo en ingles; no hay evidencia de rendimiento en otros idiomas.
- El conjunto de evaluacion es pequeno (120 parrafos, 4 familias RFC) y fue anotado por LLM con auditoria humana parcial (13 filas borderline), lo que limita la generalizacion de las cifras.
- Riesgo de alucinacion en citas verbatim: al ser un modelo generativo sin gramatica forzada, no hay garantia formal de que el campo `quote` sea una subcadena exacta del parrafo de entrada, aunque la evaluacion reporta alta fidelidad de span.
- El modelo no dispone de informacion publicada sobre longitud de contexto, cuantizaciones soportadas ni requisitos de hardware, lo que dificulta planificar su despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-19), por lo que no hay historial de uso en produccion.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones de la licencia del modelo base Qwen/Qwen3.5-4B, no detalladas en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pkaniska3000/normspec-4b
- Adaptador LoRA remapeado: https://huggingface.co/pkaniska3000/normspec-4b-lora
- Modelo en Kaggle: https://www.kaggle.com/models/kaniskapraba007/normspec-4b
- Dataset de evaluacion: https://huggingface.co/datasets/pkaniska3000/normspec-rfc-eval
- Repositorio GitHub: https://github.com/kaniska-praba007/normspec-4b
- Interfaz en vivo: https://normspec-4b.adaptionlabs.app
