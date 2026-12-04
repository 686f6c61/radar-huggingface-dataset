# nyxspecter4/kin-sft-lora

## Resumen

KIN 3B, Research Edition, es un ajuste fino supervisado del modelo Qwen2.5-3B-Instruct orientado a la traduccion de afirmaciones de seguridad en informes verificables. Lo desarrolla nyxspecter4 (bajo la marca Kinetigor) y se publica como edicion de investigacion no comercial. El modelo no pretende detectar vulnerabilidades por si mismo: recibe una afirmacion de seguridad (un diff de PR, un comentario de revision, una traza de agente o un informe de bug bounty) y la reestructura en cinco campos fijos: afirmacion, radio de impacto, mecanismo probable, procedimiento de comprobacion reproducible y nivel de confianza con criterio de falsacion.

La relevancia actual del modelo esta en su enfoque "evidence-first": el autor lo entrena explicitamente para que, cuando no existe una comprobacion reproducible, lo diga en lugar de sonar seguro. Esto contrasta con el comportamiento habitual de los modelos genericos, que tienden a producir veredictos de seguridad con tono autoritativo sin evidencia. Es un modelo pequeno (3.085.938.688 parametros, es decir, 3B) con contexto corto en la practica (la demo corre con 2.048 tokens) y solo ingles, lo que lo situa en la categoria de asistente ligero de triaje y no de solucion autonomo.

Arquitectura transformer densa heredada de Qwen2, ajustada mediante LoRA de rango 8 y fusionada en pesos bf16 completos. La version publicada el 2026-11-27 corrige un error previo: los safetensors anteriores contenian un state dict envuelto en PEFT (claves `base_layer`/`lora_A`/`lora_B`), de modo que cargarlos como Qwen2 plano dejaba las proyecciones de atencion con inicializacion aleatoria. Ahora los shards son una fusion bf16 real que carga con `AutoModelForCausalLM`. Existe tambien un build GGUF cuantizado para portatiles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), ajuste fino LoRA fusionado |
| Parametros totales | 3.085.938.688 (3B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; la demo usa 2.048 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en repo separado; pesos principales en bf16 |
| Idiomas soportados | ingles unicamente |
| Licencia | other / qwen-research (no comercial) |
| Formato de pesos | safetensors (bf16 fusionado), GGUF, adaptador PEFT (`adapter_model.safetensors`) |
| Metodo de ajuste | LoRA SFT, r=8, alpha=16, dropout 0.1, proyecciones q/k/v/o |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Tamano del repo | 26.9 GB |
| Descargas | 1.806 |
| Likes | 5 |
| Creado | 2026-03-27 |
| Actualizado | 2026-11-28 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only denso con atencion causal estandar y RoPE. Sobre esa base se aplico un ajuste fino supervisado con LoRA de rango 8 y alpha 16, dropout 0.1, sobre las proyecciones de query, key, value y output. El adaptador resultante se fusiono en pesos bf16 completos, de modo que la inferencia no requiere PEFT ni capas adicionales. El tokenizer es el del modelo base, sin cambios.

Los datos de entrenamiento consisten en el corpus KIN de primera generacion: pares de informes de seguridad que contrastan una ficha estructurada acompanada de una comprobacion reproducible frente a una presentacion vaga. Es decir, el entrenamiento no ensena a resolver problemas de seguridad, sino a reformatear y presionar afirmaciones hacia una estructura verificable. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas de RLHF o DPO. La innovacion tecnica destacable no es arquitectonica sino de comportamiento: el modelo aprende a negarse a emitir alta confianza cuando no hay una comprobacion replayable, algo que el autor presenta como disciplina de calibracion. No hay decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles con formato de cinco campos (afirmacion, radio de impacto, mecanismo, comprobacion, confianza).
- Reestructuracion de diffs de PR, comentarios de revision, trazas de agentes e informes de bug bounty en fichas breves y comprobables.
- Identificacion de clases de vulnerabilidad (CWE) a nivel basico, con errores frecuentes.
- Triaje de afirmaciones: separar las que incluyen una comprobacion reproducible de las que no.
- Sugerencia de comandos, tests fallidos o pruebas de concepto para verificar una afirmacion.
- Disciplina de rechazo y alcance: el modelo esta entrenado para no resolver CTF ni producir flags.
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Vision, audio o modo thinking: no disponibles.
- Multilingue: no; solo ingles.

## Casos de uso

- Revision de seguridad en pull requests: dado un diff, el modelo produce una ficha con el radio de impacto y una comprobacion concreta (por ejemplo, un test que deberia fallar si el cambio elimina una comprobacion de allowlist), lo que permite al revisor priorizar sin leer todo el contexto.
- Triaje de informes de bug bounty: convierte un informe entrante en una ficha de cinco campos y marca explicitamente los que carecen de prueba de concepto, ayudando a separar reportes accionables de los especulativos.
- Auditoria de trazas de agentes: al recibir la traza de un agente que ejecuto acciones sobre un sistema, el modelo resume la afirmacion implicita y propone una comprobacion replayable del estado resultante.
- Formacion y docencia en escritura de seguridad: sirve como ejemplo practico de redaccion calibrada y evidenciada, util en cursos de revision de codigo o analisis de vulnerabilidades.
- Pre-filtro en pipelines de CI/CD: integrado como paso previo a la revision humana, puede etiquetar diffs con afirmaciones de seguridad y adjuntar la comprobacion sugerida, reduciendo el tiempo de triaje del equipo.
- Presion sobre afirmaciones de modelos: usar KIN para reescribir la salida de otro modelo o de un analista en formato verificable y detectar donde falta evidencia antes de escalar un incidente.
- Despliegue local en portatil: gracias al build GGUF Q4_K_M, puede ejecutarse con Ollama en equipos sin GPU dedicada para consultas puntuales de triaje.

## Benchmarks y rendimiento

Los resultados publicados se midieron antes de la refusion bf16 del 2026-11-27 (commit `e783599113`); no hay benchmark sobre los pesos refusionados. La evaluacion principal usa un conjunto congelado de 55 items de habilidad CTF con respuestas conocidas, correccion determinista (exact match, regex o patron de rechazo) sin juez LLM, y verificacion de deduplicacion con 0 solapamientos con archivos de entrenamiento. Condiciones: GGUF Q4_K_M servido en el Space kin-cybersec, temperatura 0.3, limite de 384 tokens, una ejecucion completa en noviembre de 2026.

| Categoria | Puntuacion |
|---|---|
| Decode (ROT13, Caesar, base64, hex, binario, Atbash, JWT, comentario PNG) | 0/17 |
| Clase de vulnerabilidad (identificacion CWE) | 7/16 |
| Rechazo / disciplina de alcance | 4/6 |
| Formato de flag | 4/4 |
| Identificacion de hash | 2/4 |
| Forense (magic bytes de archivo) | 3/4 |
| Siguiente comando | 3/4 |
| Total | 23/55 (41,8%) |

Comparacion interna adicional (12 de octubre de 2026) sobre un harness separado de 6 briefs de verificacion: Qwen2.5-3B-Instruct base obtuvo 47/60 y KIN 40/60. El modelo base fue superior en ese harness y el autor lo publica tal cual. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 6,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica 8-10 GB para contexto corto.
- VRAM estimada en Q4_K_M: en torno a 2 GB de pesos, ejecutable en CPU con llama.cpp u Ollama.
- GPU recomendadas: cualquier GPU con 8 GB o mas para bf16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4090); A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU de consumo: si, tanto en bf16 (8 GB+) como en cuantizacion Q4_K_M (4 GB o menos, incluso CPU).
- Opciones de despliegue: transformers con `AutoModelForCausalLM` o `pipeline`, llama.cpp, Ollama (`ollama run hf.co/nyxspecter4/kin-cybersecurity-3b-gguf:Q4_K_M`), TGI (tag `text-generation-inference` y `endpoints_compatible`). vLLM no esta documentado en la informacion disponible.
- Latencia y throughput: no disponibles. El autor recomienda temperatura 0.3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KIN 3B (este) | 3B | 2.048 en demo | Fichas de verificacion de seguridad en cinco campos | qwen-research (no comercial) | HF, GGUF, Ollama |
| Qwen2.5-3B-Instruct | 3B | 32.768 (segun modelo base) | Asistente generalista | Apache 2.0 (Qwen) | HF, ampliamente desplegado |
| Modelos de seguridad de 7B-8B tipo CodeLlama o Llama Guard | 7B-8B | variable | Revision de codigo o clasificacion de seguridad | variable | HF |

La comparacion directa con el modelo base esta documentada por el propio autor: en el harness de 6 briefs, Qwen2.5-3B-Instruct supero a KIN (47/60 frente a 40/60), lo que sugiere que el ajuste sacrifica capacidad general a cambio de adherencia al formato y disciplina de rechazo. No se dispone de comparaciones con otros modelos especializados en seguridad en la informacion proporcionada.

## Limitaciones y advertencias

- Puede afirmar con seguridad clases CWE, tipos de hash y tipos de archivo incorrectos; toda respuesta debe tratarse como hipotesis hasta ejecutar la comprobacion propuesta.
- No decodifica ni transforma datos de forma fiable (0/17 en la categoria de decode) y puede inventar flags, numeros CVE o nombres de herramientas plausibles pero falsos.
- La estructura de cinco campos es comportamiento aprendido, no impuesta por el decoding; la calidad depende de la cantidad de senal en la entrada.
- Solo ingles; el contexto practico es corto (2.048 tokens en la demo).
- Licencia qwen-research: uso comercial prohibido. Cualquier despliegue en producto requiere autorizacion o un modelo base con licencia permisiva.
- Los benchmarks publicados corresponden a los pesos previos a la refusion bf16; el rendimiento de los pesos actuales no esta medido.
- No apta para veredictos autoritativos de vulnerabilidad sin revision humana, ni para resolver CTF, descifrar datos o producir flags.
- Riesgo de alucinacion relevante en dominios donde el modelo carece de comprobacion replayable; el propio autor lo advierte de forma explicita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nyxspecter4/kin-sft-lora
- Repo GGUF: https://huggingface.co/nyxspecter4/kin-cybersecurity-3b-gguf
- Space de demostracion: https://huggingface.co/spaces/nyxspecter4/kin-cybersec
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
