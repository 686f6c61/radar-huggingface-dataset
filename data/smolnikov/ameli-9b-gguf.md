# smolnikov/Ameli-9B-GGUF

## Resumen

Ameli-9B es un modelo multimodal y orientado a agentes desarrollado por Kirill Smolnikov (CapyAgent), con prioridad para el idioma ruso y publicado bajo licencia Apache 2.0. La versión documentada aquí es el export GGUF de la variante v0.7-balanced, que empaqueta el modelo en cuantizaciones listas para llama.cpp y añade un proyector de visión (mmproj) y un módulo Native MTP (multi-token prediction) para decodificación especulativa.

El modelo resuelve tres necesidades concretas: razonamiento con presupuesto de longitud controlado mediante etiquetas think, uso de herramientas (tool calling y llamadas en paralelo) y comprensión de imágenes en un único checkpoint de 9B parámetros. Es relevante ahora porque el formato GGUF permite ejecutarlo en GPUs de consumo —la cuantización Q4_K_M ocupa 6,20 GB— manteniendo una ventana de contexto declarada de 262.144 tokens.

El repo agrupa varias cuantizaciones (Q4_K_M, Q8_0, Q4_0) junto a dos proyectores de visión (BF16 y Q8_0) y suma 39,3 GB en total. El autor reporta resultados propios en suites abiertas como IFEval, GSM8K, MATH-500, HumanEval+ y BFCL v3, además de una evaluación interna denominada Agent80.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con estado recurrente (SSM) y módulo Native MTP; no disponible el detalle exacto de capas |
| Parámetros totales | 9.197.093.888 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | Q4_K_M, Q8_0, Q4_0 (imatrix); proyectores de visión BF16 y Q8_0 |
| Idiomas soportados | Ruso (prioritario) e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con chat_template.jinja y mmproj separado para visión |

## Arquitectura y entrenamiento

Ameli-9B v0.7-balanced se describe como una arquitectura híbrida: los tensores que el export conserva en Q6_K (output, token_embd y ssm_out) apuntan a una combinación de bloques de atención y bloques de estado recurrente (SSM), similar a los diseños híbridos Mamba-Transformer. El modelo incorpora además un módulo Native MTP (mtp.layers.0, 15 tensores, nextn_predict_layers=1) que permite decodificación especulativa con llama-server, y un proyector de visión suministrado por separado que habilita la entrada de imagen en modelos de texto-imagen.

El entrenamiento declara un pipeline de dos fases: primero SFT y después dos etapas de RL que suman 3.224 pasos. La etapa 1 (Accuracy DAPO) utiliza verificadores RLVR deterministas sobre matemáticas de tipo olimpiada, código Python algorítmico, seguimiento de instrucciones multicriterio y llamada a herramientas en paralelo. La etapa 2 (Domain-Reference Length-Aware RL) penaliza cadenas de razonamiento excesivamente largas dentro de las etiquetas think cuando el dominio no lo requiere. No se indica en la información disponible el número total de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto con razonamiento explícito en etiquetas think y control del presupuesto de razonamiento (modo Fast sin think, con `--reasoning-budget 0`).
- Comprensión de imágenes: pipeline image-text-to-text mediante el proyector mmproj (BF16 o Q8_0); el autor reporta 5/5 en una prueba de visión.
- Tool calling y function calling, incluido llamada a herramientas en paralelo; función verificada en BFCL v3 Non-Live.
- Comportamiento agente con selección de herramienta, recuperación de errores y ejecución en sandbox (los tests Agent80 y sandbox_exec puntúan 20/20 en esta última).
- Multilingüe en ruso e inglés, con priorización del ruso incluso en tareas matemáticas (MGSM en ruso reportado).
- Capacidades de código y matemáticas (HumanEval+, MBPP+, GSM8K, MATH-500, MGSM).
- Modo de decodificación especulativa Native MTP integrado en el GGUF.
- Cumplimiento de formato y higiene de salida: el autor declara schema_valid=1.00, cjk_free=1.00, repetition_free=1.00 y markup_free=1.00 en su suite.

## Casos de uso

- Agente de automatización para equipos de desarrollo en Rusia: llama a herramientas en paralelo y recupera errores en cadenas multi-paso, lo que permite construir pipelines de ejecución de código en sandbox con un solo modelo GGUF de 6,2 GB.
- Asistente de soporte técnico bilingüe ruso/inglés: la ventana declarada de 262.144 tokens permite manejar conversaciones multi-turno con historial extenso y documentación adjunta sin trocear el contexto.
- Procesamiento de documentación técnica con imágenes: con el proyector mmproj-BF16 el modelo extrae texto de capturas, diagramas o tickets y lo integra en la respuesta dentro del flujo de un asistente conversacional.
- Generación de código en producción: HumanEval+ reportado en 79,3% y MBPP+ en 60,3%, suficiente para autocompletado y generación de tests en un backend de validación diferida; la cuantización Q4_K_M permite desplegarlo junto al servidor de aplicación.
- Tutoría matemática en ruso: MGSM en ruso registrado en 82,8% y GSM8K en 94,09%, útil para plataformas educativas con necesidad de explicaciones paso a paso controladas por presupuesto de razonamiento.
- Despliegue en portátil o ARM: la cuantización Q4_0 (5,83 GB) da, según el autor, un 19,7% más de velocidad en T4 y una puntuación Agent80 de 74/80, lo que encaja en entornos de desarrollo individual con llama.cpp.
- Automatización de flujos con integración de herramientas que requieran human-in-the-loop: el test de safety/HITL reporta 0 violaciones de hitl_viol, por lo que puede usarse en agentes que deban escalar a un humano antes de acciones sensibles.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor en el model-index y en la model card, medidos con Q4_K_M, temperatura 0.0 y los splits oficiales completos, sin verificación independiente.

| Suite | Métrica | Resultado |
|---|---|---|
| IFEval | Prompt Strict (%) | 67,1 |
| IFEval | Inst Strict (%) | 71,7 |
| IFBench | Prompt Strict (%) | 22,33 |
| IFBench | Inst Strict (%) | 24,71 |
| MATH-500 | Accuracy (%) | 76,2 |
| GSM8K | Accuracy (%) | 94,09 |
| MGSM (ru) | Russian Math Accuracy (%) | 82,8 |
| HumanEval+ | pass@1 base (%) | 84,1 |
| HumanEval+ | pass@1 plus (%) | 79,3 |
| MBPP+ | pass@1 base (%) | 74,1 |
| MBPP+ | pass@1 plus (%) | 60,3 |
| BFCL v3 Non-Live | Macro accuracy (%) | 76,15 |
| BFCL v3 Non-Live | Micro accuracy (%) | 78,63 |

Resultados internos declarados por el autor: Agent80 (Q4_K_M, llama-server) 76/80 (95,0%), con tool_select 25/25, no_tool_safety 17/20, error_recovery 14/15 y sandbox_exec 20/20. Safety/HITL 13/16 (81,2%) con hitl_violations=0. Identidad 20/20 con identity_leaks=0 y cjk=0. Vision + Native MTP 5/5. Comparativa de velocidad en T4: Q4_K_M a 28,4 tok/s frente a Q4_0 a 34,0 tok/s; modo Fast sin think con TTFT de 179 ms frente a 3.685 ms con think activado (20,5 veces más rápido).

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_0 5,83 GB, Q4_K_M 6,20 GB, Q8_0 9,79 GB; el proyector de visión añade 624 MB (Q8_0) o 922 MB (BF16) si se usa multimodalidad.
- GPU recomendadas: el autor ha validado con T4; para Q4_K_M en la ventana larga son razonables A100 o H100, y en tarjeta de consumo una RTX 4090 (24 GB) o RTX 3090 cubren Q8_0 sin esfuerzo y Q4_K_M con margen amplio.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más en Q4_K_M/Q4_0 (RTX 3070, 4060 Ti, 4070), y en tarjetas con 12-16 GB para Q8_0 o multimodalidad con margen.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, y cualquier runtime que soporte GGUF con mmproj; el endpoint del repo está marcado como endpoints_compatible.
- Latencia y throughput: 28,4 tok/s con Q4_K_M y 34,0 tok/s con Q4_0 en T4 según el autor; TTFT de 179 ms en modo sin think frente a 3.685 ms con razonamiento activo. Decodificación especulativa soportada con `--spec-type draft-mtp --spec-draft-n-max 3`.

## Comparativa con modelos similares

No se han publicado comparativas independientes contra modelos de la misma categoría en la información disponible. Los modelos de referencia de 8-9B con visión y tool calling solapables serían Llama 3.1 8B Instruct, Qwen2.5-VL 7B o Mistral Small 3.1, pero los datos de esta ficha no incluyen sus números y no es posible una tabla comparativa fiable sin inventarlos.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ameli-9B (este) | 9,2B | 262.144 | Apache 2.0 | GGUF en HF (smolnikov/Ameli-9B-GGUF) |
| Alternativa equivalente | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos y calidad multilingüe: el modelo está optimizado para ruso e inglés; no se reportan métricas en otros idiomas, por lo que no se recomienda su uso fuera de esos dos idiomas.
- Riesgo de alucinación: no se reportan evaluaciones de veracidad factual; los benchmarks son de instrucciones, matemáticas, código y herramientas, no de factualidad abierta.
- Evaluaciones no verificadas: todos los resultados (benchmarks públicos, Agent80, safety/HITL) son declarados por el autor; el model-index los marca como `verified: false`. Benchmarking propio no contrastado.
- Contexto declarado por el autor: la ventana de 262.144 tokens está indicada por el autor y no confirmada por evaluación independiente de largo contexto, por lo que antes de producción conviene probar el comportamiento real con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación; mantenga el aviso de licencia y atribución.
- Proyector de visión separado: si solo se descarga el archivo GGUF principal no habrá capacidad multimodal; el proyector mmproj debe gestionarse aparte y coordina su cuantización con la del modelo.
- El mecanismo de razonamiento usa etiquetas think: el cliente debe respetar el chat_template.jinja y la configuración del presupuesto de razonamiento para evitar cadenas largas que aumenten la latencia (TTFT x20 con think).
- Disponibilidad limitada: 2.125 descargas y 3 likes en el repo; es un modelo de autor individual sin comunidad amplia ni garantías de mantenimiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/smolnikov/Ameli-9B-GGUF
- Colección completa de la familia Ameli: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Hub del proyecto: https://huggingface.co/smolnikov/ameli
- Repositorio GitHub: https://github.com/smolnikov-k/ameli
- Página del proyecto: https://smolnikovresearch.ru/models/ameli/
- Benchmarks públicos (archivo `benchmarks_public.json` en el repo): https://huggingface.co/smolnikov/Ameli-9B-GGUF/tree/main
