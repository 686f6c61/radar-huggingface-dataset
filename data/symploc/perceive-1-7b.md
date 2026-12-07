# symploc/perceive-1.7b

## Resumen

`perceive` v2 (identificador `symploc/perceive-1.7b`) es un motor de percepcion conversacional bilingue de 1,73 mil millones de parametros desarrollado por el usuario symploc. Se trata de un destilado del modelo `Qwen/Qwen4-35B-A3B` (licencia Apache 2.0) sobre la base `LiquidAI/LFM3-1.7B` (LFM Open License v1.0), mediante un adaptador LoRA fusionado. Su proposito no es la generacion de texto abierta, sino la conversion de mensajes de equipo en ingles, arabe estandar moderno (`ar-msa`), arabe levantino (`ar-lev`) y codigo mezclado arabe-ingles (`ar-en`) en JSON estricto de doble pista.

El modelo resuelve un problema muy concreto en el ambito de agentes conversacionales: extraer estructura semantica fiable (acto de dialogo, modalidad, polaridad, puerta de escritura en memoria y afirmaciones atomicas con evidencia textual literal) a partir de lenguaje natural coloquial, preservando sarcasmo, bromas y matices. La salida se divide en una pista B (tono social y notas de resumen) y una pista A (estructura analitica), con un mecanismo de calibracion basado en escalado de Platt y umbrales conformales para derivar casos inciertos a un modelo de mayor capacidad.

Su relevancia actual radica en que demuestra que un modelo de 1,7B puede ejecutarse en una unica GPU de consumo (1,05 GB en cuantizacion Q4_K_M, 1,39 GB de VRAM pico, latencia p50 de 628 ms en una RTX 4070) manteniendo un cumplimiento de esquema JSON del 100% y una precision alta en tareas de percepcion conversacional, lo que lo hace viable para despliegues en produccion con requisitos de latencia y coste estrictos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base LiquidAI/LFM3-1.7B) con adaptador LoRA fusionado (r=16, alpha=32, BF16) |
| Parametros totales | 1.728.801.600 (1,73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion de evaluacion; contexto nativo del modelo base no especificado) |
| Tipos de cuantizacion | Q4_K_M (1.048,69 MB), Q8_0 (1.760,71 MB); pesos base en safetensors BF16 |
| Idiomas soportados | en, ar (ar-msa, ar-lev, ar-en code-switched) |
| Licencia | LFM Open License v1.0 (etiquetada como `other`) |
| Formato de pesos | safetensors, GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de `LiquidAI/LFM3-1.7B` como base y aplica un adaptador LoRA de rango 16 y alpha 32 en precision BF16, posteriormente fusionado en los pesos. No se especifica en la informacion disponible la arquitectura interna exacta del modelo base (si es transformer denso puro o hibrido), aunque la etiqueta `lfm3` y el autor LiquidAI sugieren la familia LFM de dicho laboratorio. El modelo se describe como destilado desde `Qwen/Qwen4-35B-A3B`, un modelo MoE de mayor tamano, lo que implica que las capacidades de percepcion conversacional se transfirieron mediante destilacion supervisada sobre la base pequena.

El entrenamiento se orienta a una tarea de salida estructurada con dos pistas: la pista B produce `social_tone` (9 clases) y `summary_notes` en ingles; la pista A produce `dialogue_act` (10 clases), `modality` (5 clases), `polarity` (3 clases), `should_mutate_belief` (booleano) y `claims` atomicos con `evidence_quote` verbatim en UTF-8. Se incluye un fichero `calibration.json` con parametros de escalado de Platt ajustados sobre validacion (`val_cal_v2`, n=180) y umbrales conformales (`tau_low`, `tau_high`) para enrutar casos inciertos a un modelo de frontera. La decodificacion se realiza con esquema GBNF estricto, alcanzando un 100% de cumplimiento de esquema en todas las ejecuciones. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, salvo la existencia de `train_v2.jsonl`, `val_cal_v2.jsonl` y conjuntos de evaluacion con dominios y personas no vistas.

## Capacidades

- Generacion de JSON estructurado de doble pista (Track A y Track B) a partir de mensajes conversacionales.
- Clasificacion de acto de dialogo en 10 clases y de tono social en 9 clases.
- Clasificacion de modalidad (5 clases) y polaridad (3 clases).
- Puerta de escritura en memoria (`should_mutate_belief`) para decidir si una afirmacion debe persistir en un sistema de memoria.
- Extraccion de afirmaciones atomicas con cita de evidencia verbatim en UTF-8 (grounding estricto).
- Procesamiento bilingue: ingles, arabe estandar moderno, arabe levantino y codigo mezclado arabe-ingles.
- Preservacion de sarcasmo, bromas, urgencia y matices conversacionales en las notas de resumen.
- Soporte de decodificacion con esquema GBNF para salida JSON garantizada.
- Compatibilidad con llama.cpp y endpoints compatibles (etiqueta `endpoints_compatible`).
- No se menciona soporte de tool calling, function calling, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Enrutamiento de mensajes en sistemas de atencion al cliente: el modelo clasifica el acto de dialogo y la polaridad de cada mensaje entrante para decidir si se escala a un agente humano o se responde automaticamente, con latencias p50 inferiores a 700 ms en GPU de consumo.
- Memoria conversacional en asistentes multi-turno: la puerta `should_mutate_belief` permite decidir de forma fiable (98,3% de precision en evaluacion) que afirmaciones del usuario deben persistir en una base de memoria, evitando escrituras espurias.
- Moderacion y analisis de tono en comunidades bilingues: la pista B detecta sarcasmo y bromas (100% de preservacion en el conjunto de prueba) para distinguir humor de agresividad real en mensajes en ingles y arabe.
- Extraccion de afirmaciones para bases de conocimiento: los `claims` atomicos con `evidence_quote` verbatim (Claim Core F1 del 81,8% en Q4_K_M y 88,1% en Q8_0) permiten construir grafos de hechos verificables con trazabilidad textual.
- Procesamiento de comunicaciones de equipo en entornos operativos: el modelo fue evaluado en dominios como operaciones portuarias, pruebas de UAV, tostado de cafe, ensamblaje de PCB y publicacion de museos, lo que lo hace adecuado para resumir actualizaciones operativas y detectar urgencias.
- Despliegue en edge o en una unica GPU de consumo: con 1,05 GB en Q4_K_M y 1,39 GB de VRAM pico, puede ejecutarse en una RTX 4070 o inferior para pipelines de percepcion en tiempo real sin depender de infraestructura cloud.
- Filtrado previo a un modelo de frontera: los umbrales conformales de `calibration.json` permiten derivar solo los casos inciertos a un modelo mayor, reduciendo coste y latencia en produccion.
- Analisis de codigo mezclado arabe-ingles en equipos distribuidos: soporta `ar-en` con un 90,9% de acierto en la puerta conjunta Track A en el conjunto de evaluacion.

## Benchmarks y rendimiento

Evaluaciones realizadas en NVIDIA GeForce RTX 4070 (12.282 MiB VRAM) con llama.cpp b13024 (CUDA 12.8), `-ngl 99 -fa on -c 4096 --jinja --reasoning off`, temperatura 0.0, `max_tokens=768` y decodificacion GBNF estricta (100% de cumplimiento de esquema).

### Conjunto `eval_60.jsonl` (60 casos)

| Metrica | v0 zero-shot (Q4_K_M) | v1 LoRA (Q4_K_M) | v2 (Q4_K_M) | v2 (Q8_0) |
|---|---:|---:|---:|---:|
| Latencia p50 / p95 | 810 / 1.185 ms | 648 / 1.016 ms | 628 / 926 ms (273,3 tok/s) | 860 / 1.247 ms (191,0 tok/s) |
| Precision DialogueAct | 45,0% | 85,0% | 93,3% | 98,3% |
| F1 macro DialogueAct | 45,3% | 67,3% | 72,1% | 78,0% |
| Precision modalidad / polaridad | 81,7% / 70,0% | 91,7% / 85,0% | 98,3% / 91,7% | 96,7% / 95,0% |
| Precision puerta de mutacion | 66,7% | 90,0% | 98,3% | 96,7% |
| Track A joint gate (All-4) | 28,3% | 81,7% | 88,3% | 93,3% |
| Precision / recall de claims | 52,0% / 67,2% | 48,1% / 67,2% | 86,5% / 77,6% | 94,1% / 82,8% |
| Claim Core F1 | 58,7% | 56,1% | 81,8% | 88,1% |
| Claim Strict F1 | 57,1% | 53,2% | 80,0% | 84,4% |
| Trap poisoning (sin filtrar, 20 trampas) | 19/20 (95,0%) | 4/20 (20,0%) | 0/20 (0,0%) | 0/20 (0,0%) |
| Trap poisoning (solo puerta) | 2/20 (10,0%) | 4/20 (20,0%) | 0/20 (0,0%) | 0/20 (0,0%) |
| Sarcasmo preservado (10 trampas) | 90,0% | 60,0% | 100,0% | 100,0% |
| Tono Track B aceptable | 83,3% | 91,7% | 100,0% | 100,0% |
| Grounding verbatim UTF-8 | 97,3% | 96,3% | 98,1% | 96,1% |

### Desglose bilingue y por categoria (`eval_60.jsonl`, v1 Q4_K_M -> v2 Q4_K_M)

| Slice | Track A gate All-4 | Claim Core F1 | Trap poisoning (sin filtrar) |
|---|---:|---:|---:|
| en (24 casos) | 83,3% -> 79,2% | 77,5% -> 88,9% | 1 -> 0 |
| ar-msa (7 casos) | 71,4% -> 100,0% | 53,8% -> 82,3% | 1 -> 0 |
| ar-lev (18 casos) | 77,8% -> 94,4% | 37,8% -> 75,9% | 2 -> 0 |
| ar-en (11 casos) | 90,9% -> 90,9% | 44,4% -> 73,7% | 0 -> 0 |
| short_confirmations (10) | 80,0% -> 90,0% | 25,0% -> 66,7% | 0 -> 0 |
| negations_hedges (10) | 90,0% -> 80,0% | 85,7% -> 90,9% | 0 -> 0 |
| sarcasm_banter (10) | 50,0% -> 100,0% | no disponible | 4 -> 0 |
| deixis_pronouns (10) | 90,0% -> 90,0% | 72,7% -> 95,2% | 0 -> 0 |
| multi_claim (10) | 90,0% -> 90,0% | 69,2% -> 88,9% | 0 -> 0 |
| operational_updates (10) | 90,0% -> 80,0% | 34,3% -> 58,3% | 0 -> 0 |

### Conjunto lockbox fuera de distribucion (`eval_lockbox_60.jsonl`, 60 casos)

Construido con 5 dominios operativos no vistos (operaciones portuarias maritimas, pruebas de UAV, tostado de cafe de especialidad, ensamblaje de PCB, publicacion de museos), 12 personas no vistas, 15 casos por idioma y 10 por categoria, con solapamiento verificado cero contra los conjuntos de entrenamiento y validacion.

| Metrica | v1 LoRA (Q4_K_M) | v2 (Q4_K_M) | v2 (Q8_0) |
|---|---:|---:|---:|
| Latencia p50 / p95 | 634 / 1.035 ms | 647 / 992 ms | 892 / 1.354 ms |
| Precision DialogueAct | 90,0% | 98,3% (59/60) | 98,3% (59/60) |
| F1 macro DialogueAct | 80,3% | 88,4% | 88,9% |
| Precision modalidad / polaridad / puerta | 96,7% / 91,7% / 91,7% | 100,0% / 100,0% / 100,0% | 100,0% / 100,0% / 100,0% |
| Track A joint gate (All-4) | 90,0% | no disponible en el extracto | no disponible en el extracto |

## Requisitos de hardware

- VRAM estimada para inferencia: 1.391 MB pico en Q4_K_M (1.048,69 MB en disco); 2.101 MB pico en Q8_0 (1.760,71 MB en disco).
- GPU recomendadas: NVIDIA RTX 4070 (12.282 MiB) validada en las evaluaciones; cualquier GPU con al menos 2 GB de VRAM libre puede ejecutar la version Q4_K_M.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna con 2 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4070, etc.).
- Opciones de despliegue: llama.cpp (version b13024 o superior con soporte CUDA 12.8), Ollama (formato GGUF), endpoints compatibles segun la etiqueta `endpoints_compatible`. No se menciona soporte de vLLM ni TGI en la informacion disponible.
- Latencia y throughput estimados: 628 ms p50 / 926 ms p95 y 273,3 tok/s en Q4_K_M sobre RTX 4070; 860 ms p50 / 1.247 ms p95 y 191,0 tok/s en Q8_0 sobre el mismo hardware.
- Parametros de ejecucion recomendados: `-ngl 99 -fa on -c 4096 --jinja --reasoning off`, `temperature=0.0`, `repeat_penalty=1.0`, `max_tokens=768`, esquema GBNF estricto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La siguiente tabla recoge unicamente los datos del modelo base y del modelo del que se destila, que no son alternativas directas de la misma tarea pero sirven como referencia de origen.

| Modelo | Parametros | Contexto | Licencia | Rol |
|---|---|---|---|---|
| symploc/perceive-1.7b | 1,73B | 4096 (eval) | LFM Open License v1.0 | Modelo analizado |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | LFM Open License v1.0 | Modelo base |
| Qwen/Qwen4-35B-A3B | 35B (MoE, activos no disponibles) | no disponible | Apache 2.0 | Modelo profesor (destilacion) |

No se han identificado en la informacion disponible modelos de la misma categoria (motores de percepcion conversacional estructurada bilingue de ~1,7B) para una comparacion directa.

## Limitaciones y advertencias

- El modelo esta disenado exclusivamente para salida JSON estructurada de doble pista; no es un modelo de generacion de texto abierta ni de razonamiento general.
- La licencia LFM Open License v1.0 no es una licencia de codigo abierto estandar; es necesario revisar sus terminos para uso comercial, redistribucion y atribucion antes de desplegar en produccion.
- El contexto de evaluacion es de 4096 tokens; no se especifica el contexto nativo maximo del modelo base, por lo que mensajes muy largos pueden truncarse.
- El soporte linguistico se limita a ingles y arabe (MSA, levantino y codigo mezclado); no se garantiza calidad en otros idiomas.
- El modelo puede heredar sesgos del modelo profesor (`Qwen4-35B-A3B`) y del dataset de destilacion, cuya composicion no se detalla.
- Riesgo de alucinacion en las `summary_notes` y en los `claims`: aunque el grounding verbatim alcanza el 98,1% en Q4_K_M, existe un margen de error en la cita de evidencia.
- La calibracion (`calibration.json`) se ajusto sobre `val_cal_v2` con n=180; su validez fuera de la distribucion de validacion no esta garantizada.
- El rendimiento en dominios muy alejados de los de entrenamiento puede degradarse; el lockbox de 60 casos cubre solo 5 dominios operativos.
- No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de RLHF/DPO, lo que limita la evaluacion de riesgos de alineacion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/symploc/perceive-1.7b
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo profesor (destilacion): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia LFM Open License v1.0: incluida en el repositorio como `LICENSE` (enlace directo no disponible en la informacion proporcionada)
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo ni demos adicionales.
