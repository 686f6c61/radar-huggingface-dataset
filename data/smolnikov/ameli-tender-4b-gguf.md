# smolnikov/Ameli-Tender-4B-GGUF

## Resumen

Ameli-Tender-4B v1.0 (GGUF) es una especializacion vertical del modelo Ameli-4B v1.0.1-soup de Smolnikov Research, ajustada para auditar anuncios de contratacion publica rusa bajo las leyes federales 44-FZ y 223-FZ. A partir de un aviso estructurado publicado en el EIS, el modelo produce una ficha JSON estricta de riesgos y barreras de entrada, clasificando la ley aplicable y el tipo de procedimiento, evaluando indicadores observables de barrera y calculando una puntuacion (`barrier_points`) con su nivel (`low`, `medium`, `high`).

Cuenta con 4.326.350.848 parametros en pesos completos, conserva las 15 matrices de su cabecera MTP nativa y mantiene la capacidad de vision multimodal del modelo base (probada con un resultado de 5/5 en pruebas de humo OCR en ruso e ingles). Su distribucion es en formato GGUF para llama.cpp, con cuantizaciones Q8_0 (4,61 GB) y Q4_K_M (2,88 GB) y proyectores de vision separados, lo que permite desplegarlo en una unica GPU de consumo.

El interes actual radica en que demuestra que un ajuste especifico sobre un modelo pequeno de 4B puede alcanzar el 100 % de validez JSON, esquema, exactitud de ley, tipo de procedimiento y nivel de barrera en un conjunto OOD de 200 casos con `customer_inn` disjunto, superando con holgura al modelo base sin ajustar (que baja al 11,5 % en tipo de procedimiento y al 0,0 % en consistencia aritmetica).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con cabecera MTP nativa (15 tensores); detalles completos no disponibles |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32768 tokens (configuracion recomendada en el ejemplo de llama-server) |
| Tipos de cuantizacion | Q8_0 (4,61 GB) y Q4_K_M (2,88 GB, con imatrix y Q6_K en embed/out/ssm) |
| Idiomas soportados | Ruso (principal); ruso e ingles en vision OCR |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Ameli-4B v1.0.1-soup (4B parametros, Apache-2.0), conservando 15 tensores de MTP nativo (multi-token prediction) para decodificacion especulativa y el proyector de vision multimodal (probado 5/5 en ruso e ingles). El ajuste se ha realizado sobre avisos publicos rusos del EIS (44-FZ y 223-FZ) y datos sinteticos de verificacion documental en ruso.

El conjunto de entrenamiento consta de 1.428 ejemplos: 603 de `eis_44fz`, 565 de `eis_223fz` y 260 de `ru_doc_verify`, con 200 ejemplos OOD de evaluacion y `customer_inn` disjunto. Segun el autor, la auditoria del dataset indica `ACCEPT`, sin solapamiento entre conjuntos, sin advertencias y sin datos privados de clientes. No se detalla el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en ruso orientada a documentos de contratacion publica.
- Clasificacion de la ley aplicable (44-FZ frente a 223-FZ) y del tipo de procedimiento.
- Evaluacion de indicadores de barrera de entrada estrictamente a partir del texto del aviso, sin inventar anexos ausentes.
- Calculo determinista de `barrier_points` y `barrier_level` (`low` / `medium` / `high`).
- Salida estructurada en JSON con esquema estricto.
- Vision multimodal con OCR en ruso e ingles (proyector `mmproj` separado).
- Modo de razonamiento con etiquetas think (compatible con `--reasoning-format deepseek` en llama-server).
- Decodificacion especulativa mediante la cabecera MTP nativa (`--spec-type draft-mtp`).
- Soporte de agentes y salida compatible con endpoints.
- Capacidades multilingues limitadas al ruso (y ruso/ingles en vision).

## Casos de uso

- Auditoria automatizada de avisos del EIS: ingesta de anuncios 44-FZ y 223-FZ para obtener una ficha JSON de riesgo y barreras que alimente un sistema de compliance.
- Monitorizacion de barreras de entrada en licitaciones: evaluar indicadores observables en el texto del aviso para detectar requisitos restrictivos antes de decidir si se presenta oferta.
- Clasificacion y enrutado de expedientes: separar avisos 44-FZ y 223-FZ e identificar el tipo de procedimiento para asignar el flujo interno correspondiente.
- Revision documental con OCR: extraer y auditar contenido de PDF e imagenes escaneadas de pliegos mediante el proyector de vision (`mmproj`), con 5/5 en pruebas de humo en ruso e ingles.
- Pipeline CI/CD de validacion de salidas: verificar que las salidas cumplen esquema JSON y consistencia aritmetica antes de persistir en base de datos (el modelo alcanza 100 % de `schema_ok` en Q8_0).
- Asistente de analisis para licitadores: generar borradores de scorecard de barreras que un analista revisa antes de la presentacion, reduciendo el tiempo de triage de pliegos.
- Despliegue en edge o on-premise con llama.cpp: ejecutar el modelo en una sola GPU de consumo (2,88 GB en Q4_K_M) en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Conjunto OOD de 200 casos con `customer_inn` disjunto, `temperature=0.0`, `max_tokens=1536`, evaluado en `llama-server` con `--reasoning-format deepseek`.

| Modelo / cuantizacion | Tamano | json_valid | schema_ok | law_acc | proc_acc | arith_ok | flags_acc | barrier_points | barrier_level | sesgo / conf | Vision |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Ameli-Tender-4B v1.0 (Q8_0) | 4,61 GB | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 94,0 % | 100,0 % | 100,0 % | 100,0 % | 0 / 0 | 5/5 |
| Ameli-Tender-4B v1.0 (Q4_K_M) | 2,88 GB | 100,0 % | 100,0 % | 100,0 % | 100,0 % | 93,5 % | 99,93 % | 99,5 % | 99,5 % | 0 / 0 | 5/5 |
| Ameli-4B v1.0.1-soup (Q4_K_M, base sin ajustar) | 2,88 GB | 98,5 % | 85,5 % | 98,5 % | 11,5 % | 0,0 % | 27,5 % | 33,0 % | 31,0 % | 0 / 0 | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 4,61 GB para Q8_0 y 2,88 GB para Q4_K_M, mas el proyector de vision (367 MB en Q8_0 o 676 MB en BF16). Con overnight de contexto y cache KV en q8_0 (`-ctk q8_0 -ctv q8_0`), el total se situa en torno a 5-6 GB para Q8_0 y 3,5-4,5 GB para Q4_K_M.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3070, RTX 4060 Ti 16 GB, RTX 4090); en datacenter, A100 y H100 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares; en Q4_K_M incluso en GPUs de 6 GB con contexto reducido.
- Opciones de despliegue: `llama-server` de llama.cpp (recomendado por el autor, con `--jinja`, `--reasoning-format deepseek`, `--spec-type draft-mtp --spec-draft-n-max 3`, `-fa on`); no se documenta soporte en vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput estimados: no disponibles; el uso de MTP nativo y `-fa on` sugiere mejora en generacion frente a decodificacion autoregresiva pura, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ameli-Tender-4B v1.0 | 4,326 M | 32768 | Auditoria 44-FZ / 223-FZ en JSON | Apache-2.0 | GGUF en HF |
| Ameli-4B v1.0.1-soup (base) | 4B | no disponible | Multimodal generalista en ruso | Apache-2.0 | GGUF en HF |
| Otros modelos de contratacion rusa | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de otros modelos comparables en la informacion proporcionada; la comparativa se limita al modelo base sin ajustar que aparece en los benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el entrenamiento se limita a avisos rusos publicos y datos sinteticos, por lo que el dominio queda restringido a contratacion publica rusa.
- Riesgo de alucinacion: el modelo esta disenado para no inventar anexos ausentes en el texto del aviso, pero no se aportan garantias formales; conviene revisar salidas en produccion.
- Consistencia aritmetica: 94,0 % en Q8_0 y 93,5 % en Q4_K_M, es decir, en torno al 6 % de los casos puede contener errores de calculo en `barrier_points`.
- Contexto e idiomas: ventana de 32768 tokens; solo ruso (y ruso/ingles en vision), sin pruebas en otros idiomas.
- Licencia Apache-2.0: permite uso comercial sin restricciones relevantes, salvo las obligaciones de atribucion y aviso de licencia.
- Advertencias de produccion: no hay metricas de latencia ni de throughput; la model card recomienda llama.cpp y no documenta otros motores; el modelo es de dominio muy especifico y no debe usarse como asistente general.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smolnikov/Ameli-Tender-4B-GGUF
- Hub del proyecto Ameli: https://huggingface.co/smolnikov/ameli
- Coleccion de modelos multimodales y agenticos en ruso: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Modelo base: https://huggingface.co/smolnikov/Ameli-4B-GGUF
- Informe de evaluacion (en el repositorio): benchmarks_tender.json
- Licencia (en el repositorio): LICENSE y NOTICE
- Checksums (en el repositorio): sha256sums.txt
