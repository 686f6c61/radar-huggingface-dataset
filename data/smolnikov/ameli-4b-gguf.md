# smolnikov/Ameli-4B-GGUF

## Resumen

Ameli-4B es un modelo multimodal y orientado a agentes desarrollado por Kirill Smolnikov (CapyAgent), con prioridad explícita por el ruso y el inglés. Se distribuye en este repositorio como cuantizaciones GGUF listas para `llama.cpp`, con un total de 4.326.350.848 parámetros (~4,3B). El modelo resuelve el problema de disponer de un agente capaz de razonar, invocar herramientas y procesar imágenes en entornos con recursos limitados, incluyendo GPUs de consumo y portátiles.

La versión publicada combina los linajes v0.6-flagship y v0.7 Edge, e incorpora un proyector de visión independiente (`mmproj`) y soporte nativo de MTP (multi-token prediction) para decodificación especulativa. El contexto declarado en el formato GGUF es de 262.144 tokens, lo que lo sitúa en un rango poco habitual para un modelo de este tamaño.

Su relevancia actual radica en la combinación de licencia Apache-2.0, soporte de tool calling verificado (BFCL v3 Non-Live con 80,93% macro), capacidades de visión y un rendimiento en ruso que, según el autor, supera en su test Agent80 a modelos mucho mayores. Todo ello en ficheros de entre 2,72 GB y 4,61 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con proyector de visión y cabezas MTP nativas |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 262.144 tokens (declarado en el GGUF) |
| Tipos de cuantizacion | Q4_K_M, Q8_0, IQ4_XS (imatrix v7); proyector de visión en BF16 y Q8_0 |
| Idiomas soportados | Ruso (prioritario) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión en GGUF separado (`mmproj`) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura transformer multimodal con pipeline `image-text-to-text`: un codificador de visión conectado mediante un proyector (`mmproj-Ameli-4B-BF16.gguf` de 676 MB, o su variante Q8_0 de 367 MB) a un decodificador de lenguaje de ~4,3B parámetros. Incorpora MTP nativo (`mtp.layers.0`, 15 tensores, `nextn_predict_layers=1`), lo que habilita decodificación especulativa con `--spec-type draft-mtp` en `llama-server` sin necesidad de un modelo borrador externo.

El entrenamiento declarado consiste en LoRA SFT (1.800 pasos) seguido de GRPO (150 pasos, fusionados en los pesos finales). Los objetivos de entrenamiento citados son el razonamiento en ruso mediante etiquetas think, la selección e invocación de herramientas, la recuperación tras errores y la resistencia a inyección indirecta de prompts. No se especifica el número de tokens de entrenamiento ni la composición del dataset. El repositorio incluye una plantilla de chat limpia (`chat_template.jinja`) y variantes con presupuesto de razonamiento configurable (`--reasoning-budget 0` para modo sin razonamiento).

## Capacidades

- Generación de texto conversacional multi-turno en ruso e inglés.
- Razonamiento matemático: GSM8K, MGSM-ru y MATH-500 evaluados; modo de razonamiento con etiquetas think activable o desactivable.
- Generación de código: HumanEval/HumanEval+ y MBPP/MBPP+ evaluados.
- Tool calling y function calling: BFCL v3 Non-Live con 80,93% macro y 82,10% micro.
- Comportamiento agéntico multi-paso: selección de herramienta, seguridad ante no-uso, recuperación de errores y ejecución en sandbox (test Agent80).
- Capacidades de visión: entrada de imagen junto con texto, validada con 5/5 en las pruebas del autor.
- Resistencia a inyección indirecta de prompts (declarada como objetivo de entrenamiento).
- Decodificación especulativa nativa vía MTP, con aceleración medida del +52,9% en L4 y +19,9% en T4.
- Modo rápido sin razonamiento (`--reasoning-budget 0`) con TTFT de 137 ms en las pruebas del autor.
- Compatible con endpoints (tag `endpoints_compatible`) y con `llama.cpp`/`llama-server`.

## Casos de uso

- Agentes de atención al cliente en ruso: el modelo gestiona conversaciones multi-turno con contexto de hasta 262.144 tokens, lo que permite mantener historiales largos y documentación de referencia en la misma ventana sin truncar.
- Automatización de soporte técnico con herramientas: gracias a BFCL v3 (80,93% macro) puede seleccionar y encadenar llamadas a APIs internas (consulta de pedidos, estado de tickets) y recuperarse de errores de argumentos.
- Asistente de escritorio o portátil con visión: con IQ4_XS (2,72 GB) más el proyector Q8_0 (367 MB) ocupa unos 3,08 GB, lo que permite desplegarlo en equipos sin GPU dedicada y procesar capturas de pantalla o documentos escaneados.
- Extracción de datos de documentos con imagen: el pipeline image-text-to-text permite enviar facturas, formularios o tickets y obtener campos estructurados, útil en back office con volumen moderado.
- Generación y revisión de código en pipelines de CI/CD: con HumanEval+ en 72,6% pass@1 puede emplearse para sugerencias, generación de tests unitarios o reparación de parches, integrado vía `llama-server` con tool calling.
- Enrutado y clasificación de consultas con salida estructurada: el modo sin razonamiento (`--reasoning-budget 0`) ofrece respuestas en ~996 ms completas y TTFT de 137 ms, adecuado para clasificadores o routers de baja latencia.
- Agentes de investigación con navegación web: la resistencia declarada a inyección indirecta de prompts y la recuperación de errores lo hacen apto para entornos donde el contenido de terceros puede ser hostil.
- Evaluación de matemáticas y tutoría en ruso: MGSM-ru en 73,2% permite usarlo como tutor con explicaciones paso a paso en ruso.

## Benchmarks y rendimiento

Datos declarados por el autor (modelo Ameli-4B v0.7, Q4_K_M, temperatura 0,0, splits oficiales completos). No verificados de forma independiente.

| Benchmark | Métrica | Resultado |
|---|---|---|
| BFCL v3 Non-Live (1.240 tareas) | Macro / Micro | 80,93% / 82,10% |
| GSM8K (1.319 tareas) | Accuracy | 85,82% (1132/1319) |
| MGSM-ru (250 tareas) | Accuracy | 73,20% (183/250) |
| HumanEval / HumanEval+ (164) | pass@1 | 78,7% / 72,6% |
| MBPP / MBPP+ (378) | pass@1 | 64,3% / 55,8% |
| IFEval (541) | Prompt / Inst Strict | 59,70% / 69,54% |
| MATH-500 (500 tareas) | Accuracy | 52,80% (264/500) |
| IFBench (300) | Prompt / Inst Strict | 19,00% / 21,51% |

Pruebas internas del autor:

| Prueba | Configuración | Resultado |
|---|---|---|
| Agent80 | Q4_K_M | 75/80 (93,8%): tool_select 24/25, no_tool_safety 19/20, error_recovery 14/15, sandbox_exec 18/20 |
| Agent80 | IQ4_XS + mmproj Q8_0 | 74/80 (92,5%): error_recovery 15/15, tool_select 24/25 |
| Identidad | Q4_K_M | 20/20, 0 fugas, 0 CJK |
| Visión + MTP | normal y `--spec-type draft-mtp` | 5/5 en ambos modos |
| Modo Fast (no-think) | `--reasoning-budget 0` | 6/6 (100%), TTFT 137 ms, respuesta completa 996 ms |
| Throughput MTP + FA + KV q8_0 | L4 | 71,0 → 108,6 tok/s (+52,9%) |
| Throughput MTP + FA + KV q8_0 | T4 | 50,5 → 60,5 tok/s (+19,9%) |

El autor reporta además un tercer puesto en un enfrentamiento A100 contra modelos rusos, con 169,1 tok/s y superando a T-pro-it-2.1 (68/80) y GigaChat3.1 (48/80) en el test Agent80.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,1 GB con IQ4_XS + proyector Q8_0 (3,08 GB en total según el autor); ~2,9 GB con Q4_K_M sin proyector; ~5,0 GB con Q8_0 más proyector BF16.
- GPU recomendadas: NVIDIA L4 y T4 son las plataformas donde el autor ha medido el rendimiento con MTP (108,6 tok/s y 60,5 tok/s respectivamente); A100 para el enfrentamiento reportado; cualquier GPU con al menos 4 GB de VRAM para las cuantizaciones pequeñas.
- GPU de consumo: cabe en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070 y superiores; también en iGPU con memoria unificada suficiente para IQ4_XS.
- Despliegue: `llama.cpp` / `llama-server` (formato nativo del repo), con soporte de `--spec-type draft-mtp`, Flash Attention y KV cache en q8_0. No se documentan otros motores (vLLM, TGI) en la información disponible.
- Latencia y throughput: TTFT de 137 ms en modo sin razonamiento; 996 ms de respuesta completa en tareas rutinarias; 169,1 tok/s reportados en A100; 108,6 tok/s en L4 con MTP.
- Almacenamiento: repo de 11,3 GB; ficheros individuales entre 367 MB y 4,61 GB.

## Comparativa con modelos similares

Datos del enfrentamiento Agent80 reportado por el autor, más parámetros y licencia. Los resultados de los competidores provienen de la model card y no han sido verificados de forma independiente.

| Modelo | Parámetros | Contexto | Agent80 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ameli-4B (IQ4_XS) | ~4,3B | 262.144 | 74/80 (92,5%) | Apache-2.0 | Hugging Face (GGUF) |
| Ameli-4B (Q4_K_M) | ~4,3B | 262.144 | 75/80 (93,8%) | Apache-2.0 | Hugging Face (GGUF) |
| T-pro-it-2.1 | 32B | no disponible | 68/80 | no disponible | no disponible |
| GigaChat3.1 | no disponible | no disponible | 48/80 | no disponible | no disponible |

No se dispone de comparativas con modelos de tamaño similar (Qwen, Gemma, Llama) en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente; la model card los marca explícitamente como no verificados.
- El soporte lingüístico se limita a ruso e inglés; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- IFBench es bajo (19,00% prompt strict), lo que indica dificultad con instrucciones complejas o composicionales fuera del conjunto de IFEval.
- MATH-500 en 52,80% sugiere un techo moderado en matemáticas de competición; el modelo es más fiable en aritmética escolar (GSM8K 85,82%).
- Riesgo de alucinación inherente a modelos de 4B; no se documentan mecanismos de abstención más allá del entrenamiento para no invocar herramientas.
- El contexto de 262.144 tokens es el valor declarado en el GGUF; el rendimiento real a longitudes extremas no se documenta y la memoria KV crece de forma significativa (el autor recomienda KV en q8_0).
- El modo sin razonamiento reduce la calidad en tareas complejas; está pensado para rutinas, SQL, Python y comprobaciones de seguridad.
- Aunque la licencia es Apache-2.0, conviene revisar las licencias del modelo base y de los datos de entrenamiento (no detallados) antes de un uso comercial a gran escala.
- El ecosistema de despliegue documentado es únicamente `llama.cpp`; no hay soporte oficial declarado para vLLM o TGI.
- El modelo está entrenado con prioridad en ruso; las respuestas en inglés pueden mostrar calcos o un registro menos natural.
- La aceleración por MTP requiere flags específicas (`--spec-type draft-mtp --spec-draft-n-max 3`) y no está garantizada en todas las versiones de `llama.cpp`.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/smolnikov/Ameli-4B-GGUF
- Hub de la familia Ameli: https://huggingface.co/smolnikov/ameli
- Colección Ameli (2B / 4B / 9B / 27B): https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Repositorio GitHub: https://github.com/smolnikov-k/ameli
- Resultados públicos completos: `benchmarks_public.json` en este repositorio
- IFEval: https://huggingface.co/datasets/google/IFEval
- IFBench: https://huggingface.co/datasets/allenai/IFBench_test
- MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
- MGSM: https://huggingface.co/datasets/juletxara/mgsm
- HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
- MBPP+: https://huggingface.co/datasets/evalplus/mbppplus
- BFCL v3: https://github.com/gorilla-llm/Berkeley-Function-Calling-Leaderboard
