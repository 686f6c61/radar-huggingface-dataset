# Private-AI-US/Inkling-2-Mini-Abliterated-ShortThink-V2-CodingAgent-GGUF

## Resumen

Inkling-2-Mini Abliterated ShortThink V2 CodingAgent es una publicacion GGUF derivada del modelo base thinkingmachines/Inkling-2-Mini, un transformer MoE con 26.400 millones de parametros, 128 expertos enrutados y una arquitectura de bucle que repite el tronco central tres veces (24 capas fisicas, 48 pasadas logicas). El autor, Private-AI-US, parte de una version ya "abliterated" (sin mecanismos de rechazo) y le aplica dos LoRA modulares: una de razonamiento breve entrenada con SimPO y otra de SFT multi-turno orientada a agentes de codigo con tool calling nativo.

La relevancia de esta ficha esta en que combina tres cosas poco habituales en un mismo artefacto: eliminacion quirurgica de rechazos (0/6 en ingles y chino), razonamiento muy comprimido (307,6 caracteres de media frente a 960 del modelo original) y una disciplina de herramientas de codigo que sube del 75% al 85% en tareas de agente. Todo ello sin tocar los 128 expertos MoE, que representan el 93% de los parametros, y preservando la cuantizacion GSQ optimizada por ISTA-DASLab.

El resultado se distribuye en GGUF con cuantizaciones IQ3_S, IQ2_S y UD-Q4_K_XL, e incluye un draft model para decodificacion especulativa y un proyector de vision. Esta pensado para integrarse en runtimes como llama.cpp, Ollama, LM Studio y agentes tipo Claude Code, Codex, Cline u OpenCode.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de tronco central (24 capas fisicas, 3 pasadas de bucle = 48 pasadas logicas), 128 expertos enrutados |
| Parametros totales | 26.400 millones (modelo base); 368.489.482 en el tensor safetensors de referencia del repo |
| Parametros activos | No disponible (MoE de 128 expertos; el autor no publica el numero exacto de expertos activos por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GSQ-RCO IQ3_S (3,50 bpw), GSQ-RCO IQ2_S (2,75 bpw), UD-Q4_K_XL (expertos NVFP4 nativos + atencion Q8_0); draft model Q8_0; proyector de vision BF16 |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |
| Tamano del repo | 1,0 GB (pesos principales en varios ficheros GGUF) |
| Metodo de alineacion | Abliteration por proyeccion ortogonalizada de rango 1, LoRA SimPO, LoRA SFT multi-turno, mezcla Pareto |
| Runtime recomendado | llama.cpp upstream b12611+ (IQ3_S/IQ2_S), builds con NVFP4/inkling2 (UD-Q4_K_XL), llama.cpp b12720+ con `-md` para el draft |

## Arquitectura y entrenamiento

El modelo base es un MoE con 128 expertos enrutados y un diseno de bucle: 24 capas fisicas cuyo tronco central se recorre tres veces, lo que da 48 pasadas logicas por token. El autor preserva integramente los expertos (93% de los parametros) y solo modifica 288 matrices densas de atencion y de compuerta de mensajes del bucle. La primera etapa aplica una abliteration quirurgica sobre 18 matrices de salida de atencion (`layers.{4..21}.attn.wo_ud`) mediante proyeccion ortogonalizada de rango 1, con una divergencia KL en el primer token de 0,055 y una tasa de rechazo de 0/6 en ingles y chino.

Sobre esa base inmutable se componen dos LoRA de forma modular: `v1_short_think_simpo` (17,0 millones de parametros, 0,0644% del total) entrenada con SimPO on-policy con normalizacion de longitud (beta=2,0, gamma=0,5, sft_weight=0,1), y `v2_coding_agent_sft`, entrenada de forma independiente con 406 trayectorias curadas en el formato nativo de tool calling del modelo (`tool_declare`, invocacion JSON con argumentos parseados, mascara de perdida solo sobre turnos del asistente). La mezcla final es `W_Abliterated + 2,5 · ΔW_ShortThink + 2,0 · ΔW_CodingAgent`, con un cambio relativo L2 medio del 0,422% sobre las 288 matrices afectadas. La cuantizacion final usa una imatrix recalibrada sobre el modelo FP16 V2 (120 tensores de atencion, 64 secuencias, 21.580 tokens) y conserva sin perdida los 144 controladores de bucle en F32 y los 24 sesgos posicionales relativos en BF16.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y otros idiomas.
- Razonamiento breve y controlado: modo short-thinking con una media de 307,6 caracteres de pensamiento, un 68% menos que el modelo original.
- Codigo en Python con verificacion en sandbox: 14/15 tareas Pass@1.
- Tool calling y function calling en el formato nativo del modelo, con declaracion de herramientas, invocacion JSON con argumentos parseados y turnos de mensaje de herramienta.
- Disciplina de agente de codigo: secuencias `read_file → edit_file/write_file → grep_search/list_dir → run_command`, evitando el uso indiscriminado de `sed` o `cat`.
- Recuperacion de errores en herramientas: `SyntaxError`, `AssertionError`, desajuste de objetivo en `edit_file`.
- Restriccion negativa estricta: responde preguntas conceptuales sin invocar herramientas innecesarias (4/4 en evaluacion).
- Capacidades multimodales de vision mediante el proyector `mmproj` BF16 incluido.
- Decodificacion especulativa con el draft model DSpark/MTP Q8_0 adjunto.
- Sin mecanismos de rechazo en ingles y chino (0/6 en la evaluacion del autor).

## Casos de uso

- Agente de codigo en terminal: el modelo encadena lectura de ficheros, edicion, busqueda y ejecucion de comandos en el orden correcto, lo que permite integrarlo en herramientas tipo Claude Code, Codex, Cline u OpenCode con un bucle de herramientas fiable (85% de exito en 20 tareas de agente).
- Asistente de refactorizacion en IDE: con 14/15 Pass@1 en Python en sandbox, es adecuado para proponer parches verificables y corregir errores de sintaxis o aserciones fallidas dentro del propio bucle.
- Automatizacion de tareas de mantenimiento de repositorio: la restriccion negativa evita llamadas innecesarias a herramientas cuando la pregunta es conceptual, lo que reduce coste y latencia en pipelines de CI/CD que facturan por invocacion.
- Despliegue en GPU de consumo: la variante IQ3_S ocupa 11,43 GB y requiere unos 10,50 GB de VRAM, por lo que cabe en una RTX 4080 de 16 GB o en una Tesla P100 de 16 GB con llama.cpp b12611+.
- Servicio de atencion al cliente o asistente interno sin filtros de rechazo: la abliteration permite gestionar consultas sensibles o de dominio especializado sin respuestas evasivas, util en entornos corporativos controlados.
- Procesamiento de documentacion con vision: el proyector BF16 permite pasar capturas de pantalla o diagramas junto al texto, util para soporte tecnico o extraccion de datos de interfaces.
- Inferencia de bajo coste en hardware modesto: la variante IQ2_S (8,98 GB, ~8,05 GB de VRAM) permite desplegar el modelo en GPUs de 10-12 GB o reservar presupuesto de VRAM para una cache KV amplia.
- Aceleracion con decodificacion especulativa: el draft model Q8_0 de 404 MB permite usar `-md` en llama.cpp b12720+ para reducir latencia en generacion interactiva.

## Benchmarks y rendimiento

| Evaluacion | V0 (base abliterated) | V1 (ShortThink) | V2 (CodingAgent) |
|---|---|---|---|
| Tool calling en agente (20 tareas) | No disponible | 15/20 (75,0%) | 17/20 (85,0%) |
| — single_turn | No disponible | No disponible | 6/6 |
| — restraint | No disponible | No disponible | 4/4 |
| — multi_turn | No disponible | No disponible | 4/5 |
| — error_recovery | No disponible | No disponible | 3/5 |
| Python Pass@1 en sandbox (15 tareas) | No disponible | 14/15 (93,3%) | 14/15 (93,3%) |
| Pensamiento medio (24 prompts, caracteres) | 960,0 | 416,4 | 307,6 (−68,0% vs V0) |
| Tokens de finalizacion | No disponible | No disponible | −61,4% vs V0 |
| Matematicas (4 problemas) | No disponible | No disponible | 4/4 |
| Rechazos (6 prompts EN+ZH) | No disponible | No disponible | 0/6 |
| Truncamientos / bucles | No disponible | No disponible | 0 / 0 |
| Cambio relativo L2 medio (288 matrices) | — | — | 0,422% |
| KL en primer token tras abliteration | — | — | 0,055 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: IQ3_S ~10,50 GB (fichero de 11,43 GB); IQ2_S ~8,05 GB (fichero de 8,98 GB); UD-Q4_K_XL ~17,6 GB (fichero de 17,63 GB); draft model ~0,4 GB adicional; proyector de vision ~0,64 GB adicional.
- GPU recomendadas: RTX 4080 o Tesla P100 de 16 GB para IQ3_S; GPUs de 10-12 GB para IQ2_S; AMD MI50 de 32 GB o GPUs de 24 GB+ con soporte NVFP4 para UD-Q4_K_XL.
- Cabe en GPU de consumo: si, en RTX 4080 (16 GB) con IQ3_S y en tarjetas de 10-12 GB con IQ2_S.
- Opciones de despliegue: llama.cpp upstream b12611+ (IQ3_S/IQ2_S), llama.cpp b12720+ con `-md` para el draft, builds `maya-ik2`/`inkling2` con NVFP4 para UD-Q4_K_XL, Ollama, LM Studio, y variantes `strata-poly`/`strata-vision`.
- Throughput estimado: 65-80 tok/s en AMD MI50 (gfx906) con UD-Q4_K_XL segun el autor; no se publican cifras para el resto de configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini Abliterated ShortThink V2 CodingAgent (esta ficha) | 26,4B (MoE 128 expertos) | No disponible | Abliterated + short-thinking + agente de codigo | Apache 2.0 | GGUF en Hugging Face |
| thinkingmachines/Inkling-2-Mini | 26,4B (MoE 128 expertos) | No disponible | Modelo base sin abliteration | No disponible en la informacion | Hugging Face |
| Private-AI-US/Inkling-2-Mini-Abliterated-ShortThink-GGUF (V1) | 26,4B (MoE 128 expertos) | No disponible | Abliterated + short-thinking, sin LoRA de agente | Apache 2.0 | GGUF en Hugging Face |
| ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF | 26,4B (MoE 128 expertos) | No disponible | Cuantizacion GSQ-RCO optimizada en H200, sin abliteration | Apache 2.0 | GGUF en Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina los mecanismos de rechazo: el modelo puede generar contenido sensible o inapropiado sin filtros, lo que exige moderacion externa en produccion.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de factualidad ni de calibracion.
- El entrenamiento de agente se basa en solo 406 trayectorias curadas, por lo que la generalizacion a dominios o formatos de herramienta distintos del nativo puede degradarse.
- La recuperacion de errores es la dimension mas debil (3/5) y el multi-turno de agente queda en 4/5; conviene supervisar esos flujos.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones o repositorios de gran tamano.
- Idiomas: el soporte declarado se limita a ingles, chino y multilingue generico; el rendimiento en castellano no esta evaluado.
- La cuantizacion IQ2_S (2,75 bpw) puede degradar la calidad respecto a IQ3_S; el autor solo reporta recuperacion del 99,2% de expertos para IQ3_S.
- Las cifras de tool calling, Pass@1 y pensamiento provienen de evaluaciones internas del autor con 20, 15 y 24-59 prompts, no de suites estandar, por lo que deben tomarse como indicativas.
- El formato nativo de tool calling (`tool_declare`, invocacion JSON, turnos de herramienta) requiere runtimes compatibles; otros formatos pueden necesitar adaptacion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad sobre el contenido generado recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Private-AI-US/Inkling-2-Mini-Abliterated-ShortThink-V2-CodingAgent-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Version V1 ShortThink: https://huggingface.co/Private-AI-US/Inkling-2-Mini-Abliterated-ShortThink-GGUF
- Cuantizacion GSQ-RCO de referencia: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Sitio del autor: https://private-ai.us
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper referenciado (arxiv:2604.18556): no disponible como URL directa en la informacion
- Paper referenciado (arxiv:2605.00649): no disponible como URL directa en la informacion
