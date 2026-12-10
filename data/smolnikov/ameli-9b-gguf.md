# smolnikov/Ameli-9B-GGUF

## Resumen

Ameli-9B-GGUF es la distribucion cuantizada en formato GGUF del modelo Ameli-9B v0.7-balanced, un modelo multimodal y agentico desarrollado por Kirill Smolnikov (CapyAgent / Smolnikov Research) con prioridad explicita por el idioma ruso. El modelo resuelve el problema de disponer de un agente de codigo abierto con buen rendimiento en ruso, capacidades de vision, tool calling y razonamiento matematico dentro de un tamano de 9B parametros que cabe en hardware de consumo.

La relevancia actual del modelo radica en su pipeline de entrenamiento por refuerzo en dos etapas sobre SFT (3224 pasos), con verificadores deterministas para matematicas olimpicas, codigo Python algoritmico y seguimiento de instrucciones multicriterio, seguido de un RL sensible a la longitud que fomenta cadenas de razonamiento compactas mediante etiquetas think. El resultado es un modelo que combina un contexto declarado de 262144 tokens, vision integrada mediante proyector mmproj y soporte nativo de decodificacion especulativa MTP.

La distribucion GGUF incluye cuantizaciones Q4_K_M, Q4_0 y Q8_0, con imatrix y preservacion de Q6_K en las capas output, token_embd y ssm_out. El modelo esta publicado bajo licencia Apache-2.0 y esta pensado para su uso con llama.cpp y llama-server.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas SSM (hibrida, segun nombres de tensores ssm_out) y cabecera MTP nativa |
| Parametros totales | 9.197.093.888 (9,2B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 262144 tokens (segun model card) |
| Tipos de cuantizacion | Q4_K_M, Q4_0, Q8_0; proyector de vision en BF16 y Q8_0 |
| Idiomas soportados | Ruso (prioritario) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj separado para vision |
| Vision | Proyector mmproj-Ameli-9B-BF16.gguf (922 MB) y mmproj-Ameli-9B-Q8_0.gguf (624 MB) |
| Decodificacion especulativa | MTP nativo (mtp.layers.0, 15 tensores, nextn_predict_layers=1) |
| Plantilla de chat | chat_template.jinja limpia incluida |

## Arquitectura y entrenamiento

La model card describe una arquitectura hibrida: los nombres de tensores incluyen capas ssm_out, lo que sugiere componentes de espacio de estados junto con atencion transformer convencional, ademas de una cabecera de prediccion multi-token (MTP) nativa que habilita decodificacion especulativa dentro de llama.cpp con la opcion --spec-type draft-mtp. La multimodalidad se implementa mediante un proyector de vision separado (mmproj) que se carga junto al modelo base en llama-server.

El entrenamiento parte de una fase SFT seguida de un pipeline de RL en dos etapas de 3224 pasos. La etapa 1 (Accuracy DAPO) emplea verificadores RLVR deterministas sobre matematicas de olimpiada, codigo Python algoritmico, seguimiento de instrucciones multicriterio y llamadas paralelas a herramientas. La etapa 2 (Domain-Reference Length-Aware RL) penaliza cadenas de razonamiento excesivamente largas dentro de un presupuesto de dominio, premiando respuestas correctas y compactas sin degradar tareas complejas. El autor declara que esta segunda etapa mejora el agente en el test Agent80 de 75/80 a 76/80 y el safety test de 12/16 a 13/16.

## Capacidades

- Generacion de texto conversacional en ruso e ingles, con prioridad declarada por el ruso.
- Razonamiento matematico, incluyendo problemas de olimpiada y aritmetica multilingue (MGSM en ruso).
- Generacion de codigo Python con verificacion algoritmica durante el entrenamiento.
- Tool calling y function calling, con soporte de llamadas paralelas a herramientas.
- Comportamiento agentico multi-paso: seleccion de herramientas, recuperacion de errores y ejecucion en sandbox.
- Vision: procesamiento de imagen y texto mediante el proyector mmproj (pipeline image-text-to-text).
- Modo de razonamiento con etiquetas think y presupuesto de razonamiento configurable (--reasoning-budget 0 activa modo Fast sin pensamiento).
- Decodificacion especulativa MTP nativa para acelerar la inferencia.
- Safety y human-in-the-loop: el autor reporta 13/16 en su test de safety con cero violaciones HITL.

## Casos de uso

- Agente de atencion al cliente en ruso: el modelo gestiona conversaciones multi-turno con un contexto declarado de 262144 tokens, lo que permite mantener historiales largos y documentacion de referencia sin truncar, con seleccion de herramientas para consultar sistemas internos.
- Automatizacion de soporte tecnico con tool calling: gracias a su rendimiento en seleccion de herramientas (25/25 en tool_select del test Agent80) y recuperacion de errores (14/15), es adecuado para pipelines que encadenan busquedas, consultas a APIs y reintentos ante fallos.
- Asistente de codigo en produccion: soporta generacion de Python y puede integrarse en pipelines de CI/CD para sugerencias de parches, explicacion de errores o generacion de tests, con la ventaja de ejecutarse en llama.cpp sin dependencias de GPU de datacenter.
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text con proyector mmproj, permite extraer informacion de capturas, formularios o diagramas combinados con texto, util en digitalizacion de documentos en ruso.
- Tutoria matematica en ruso: con 82,8% en MGSM (ru) y 76,2% en MATH-500, es adecuado para asistentes educativos que resuelven y explican problemas paso a paso, con control del presupuesto de razonamiento para equilibrar latencia y calidad.
- Despliegue en portatiles y ARM: la variante Q4_0 (5,83 GB) ofrece un 19,7% mas de velocidad (34,0 frente a 28,4 tok/s en T4) con Agent80 de 74/80, lo que la hace viable para asistentes locales en equipos sin GPU dedicada.
- Moderacion y clasificacion con salvaguardas: el autor reporta cero violaciones HITL en su test de safety, lo que permite usarlo en flujos donde se requiere derivacion a humano ante casos sensibles.
- Modo de baja latencia para chat interactivo: con --reasoning-budget 0 el TTFT se reduce 20,5x (179 ms frente a 3685 ms), adecuado para interfaces conversacionales donde prima la respuesta rapida.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre la cuantizacion Q4_K_M, temperatura 0.0 y splits oficiales completos (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt Strict (%) | 67,1 |
| IFEval | Inst Strict (%) | 71,7 |
| IFBench | Prompt Strict (%) | 22,33 |
| IFBench | Inst Strict (%) | 24,71 |
| MATH-500 | Accuracy (%) | 76,2 |
| GSM8K | Accuracy (%) | 94,09 |
| MGSM (ru) | Accuracy (%) | 82,8 |
| HumanEval+ | pass@1 base (%) | 84,1 |
| HumanEval+ | pass@1 plus (%) | 79,3 |
| MBPP+ | pass@1 base (%) | 74,1 |
| MBPP+ | pass@1 plus (%) | 60,3 |
| BFCL v3 Non-Live | Macro accuracy (%) | 76,15 |
| BFCL v3 Non-Live | Micro accuracy (%) | 78,63 |

Pruebas internas del autor (llama-server en vivo):

| Prueba | Resultado |
|---|---|
| Agent80 (Q4_K_M) | 76/80 (95,0%) |
| Agent80 (Q4_0) | 74/80 (92,5%) |
| Agent80 en batalla A100 Head-to-Head | 77/80 (96,2%), 127,8 tok/s |
| Safety / HITL | 13/16 (81,2%), hitl_violations=0 |
| Identidad | 20/20, identity_leaks=0 |
| Vision + MTP | 5/5 |
| Higiene de salida | schema_valid=1.00, cjk_free=1.00, repetition_free=1.00, markup_free=1.00 |

## Requisitos de hardware

- VRAM estimada: Q4_0 ocupa 5,83 GB; Q4_K_M 6,20 GB; Q8_0 9,79 GB. El proyector de vision anade 624 MB (Q8_0) o 922 MB (BF16).
- GPU recomendadas: A100 para el escenario de referencia del autor (127,8 tok/s en la batalla Head-to-Head); T4 para pruebas de throughput (28,4 tok/s con Q4_K_M y 34,0 tok/s con Q4_0); cualquier GPU consumer con 8 GB o mas de VRAM para Q4.
- Cabe en GPU de consumo: si, con Q4_0 o Q4_K_M en tarjetas de 8 GB o mas (RTX 3060, RTX 4060, RTX 4090 con margen amplio). La variante Q4_0 esta pensada para portatiles y ARM.
- Opciones de despliegue: llama.cpp y llama-server (referencia del autor), con soporte de --spec-type draft-mtp para decodificacion especulativa y --reasoning-budget 0 para modo sin pensamiento. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: TTFT de 179 ms en modo Fast frente a 3685 ms con razonamiento (20,5x de mejora); 28,4 tok/s en T4 con Q4_K_M y 34,0 tok/s con Q4_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Agent80 (autor) | Licencia | Formato |
|---|---|---|---|---|---|
| Ameli-9B v0.7-balanced | 9,2B | 262144 | 76/80 (95,0%) | Apache-2.0 | GGUF |
| T-pro-it-2.1 | no disponible | no disponible | 68/80 | no disponible | no disponible |
| Gi (modelo parcialmente citado) | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona una comparacion directa en la batalla A100 Head-to-Head de modelos rusos, donde Ameli-9B obtiene 77/80 (96,2%) frente a T-pro-it-2.1 con 68/80. El resto de competidores citados aparece truncado en la informacion disponible, por lo que no se puede completar la comparativa con sus especificaciones.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (verified: false en el model-index).
- El modelo esta optimizado para ruso e ingles; el rendimiento en otros idiomas, incluido el castellano, no esta documentado y previsiblemente sera inferior.
- Riesgo de alucinacion inherente a los modelos generativos; el autor reporta buena higiene de salida (schema_valid, markup_free) pero no una eliminacion del riesgo.
- IFBench muestra un rendimiento bajo (22,33% prompt strict), lo que sugiere dificultades con instrucciones novedosas fuera de distribucion.
- La licencia Apache-2.0 permite uso comercial, pero el autor no documenta el origen de los datos de entrenamiento ni posibles restricciones derivadas de los mismos.
- El formato GGUF limita el despliegue a llama.cpp y ecosistemas compatibles; no se documenta soporte para vLLM o TGI.
- El contexto de 262144 tokens es un dato declarado; el rendimiento real en contextos muy largos no se ha validado en la informacion disponible.
- La multimodalidad requiere cargar el proyector mmproj por separado; su omision desactiva la vision.
- El modo sin razonamiento (--reasoning-budget 0) acelera el TTFT pero puede degradar la calidad en tareas complejas de matematicas o agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smolnikov/Ameli-9B-GGUF
- Coleccion de la familia Ameli: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Repositorio de la familia: https://huggingface.co/smolnikov/ameli
- GitHub: https://github.com/smolnikov-k/ameli
- Sitio web del autor: https://smolnikovresearch.ru/models/ameli/
