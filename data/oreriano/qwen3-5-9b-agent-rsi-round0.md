# oreriano/qwen3.5-9b-agent-rsi-round0

## Resumen

`oreriano/qwen3.5-9b-agent-rsi-round0` es un checkpoint experimental publicado por el usuario oreriano sobre el modelo base Qwen/Qwen3.5-9B. No se trata de un modelo entrenado desde cero ni de un ajuste fino convencional orientado a produccion, sino de un archivo de investigacion ("Round 0") que congela el checkpoint original de Qwen3.5-9B junto con el denominado H0: el agente nativo Pi 1.4.0, su configuracion de herramientas y proveedores, y el prompt de issue utilizado en los experimentos. El repositorio incluye ademas el harness de ejecucion, un runtime de Node/Pi capturado para Linux x86-64, las fuentes originales del runner y metadatos de procedencia.

El interes del artefacto es metodologico: forma parte de una linea de trabajo sobre "recursive self-improvement" (RSI) aplicado a agentes de codigo, donde cada ronda archiva el estado exacto del sistema (modelo + harness + configuracion) para permitir comparaciones reproducibles entre rondas. La model card reporta, para la ronda 1, una comparacion interna de 42 tareas con el mismo H1: 17/42 para M0+H1 frente a 24/42 para A+H1, si bien el propio autor advierte que son comparaciones de adaptacion/historicas y no resultados independientes en held-out.

Arquitectura y tamano: el checkpoint contiene 9.653.104.368 parametros en safetensors (aproximadamente 9,65 mil millones), con pipeline declarado image-text-to-text, lo que sugiere que el Qwen3.5-9B subyacente es multimodal. El contexto de servicio documentado es de 131.072 tokens. La licencia es Apache-2.0, manteniendo la licencia upstream de Qwen. Es relevante ahora porque ejemplifica una practica emergente: publicar no solo pesos, sino el sistema agente completo y su cadena de procedencia como artefacto de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, segun modelo base); detalles internos no disponibles |
| Parametros totales | 9.653.104.368 (~9,65 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (perfil de servicio documentado) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (reteniendo licencia upstream de Qwen) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint es el modelo base Qwen/Qwen3.5-9B sin modificaciones de pesos en esta ronda ("Round 0: original Qwen3.5-9B + native Pi H0"). La model card indica explicitamente que el checkpoint original y el H0 se archivan aqui, y que `provenance.json` registra el linaje y la configuracion real de entrenamiento. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO; esos datos corresponderian al modelo base Qwen3.5-9B, no a este repositorio.

La innovacion tecnica del artefacto no esta en los pesos sino en el empaquetado del sistema: el directorio `harness/` contiene el Harness correspondiente, un runtime Linux x86-64 de Node/Pi capturado con sus dependencias, las fuentes originales del runner/entrypoint, la configuracion de proveedores y un lanzador portable de ejemplo. `files.sha256` y `artifact_manifest.json` vinculan los bytes archivados. El perfil de servicio capturado usa SGLang con parsing de razonamiento qwen3, parsing de herramientas qwen3_coder y backend de atencion triton; el paralelismo de tensor dependia del hardware asignado. Los parametros de generacion documentados son: contexto 131.072, maximo de tokens nuevos 32.768, thinking high, temperatura 1.0, top_p 0.95 y presence_penalty 1.5.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3.5-9B.
- Procesamiento image-text-to-text (pipeline declarado), lo que implica capacidad de entrada de imagenes ademas de texto.
- Razonamiento con modo thinking (perfil de servicio con "thinking high" y parsing de razonamiento qwen3).
- Tool calling / function calling: el perfil de servicio usa parsing de herramientas qwen3_coder, lo que indica soporte de llamadas a herramientas en formato compatible con Qwen3-Coder.
- Comportamiento agentico: el artefacto esta disenado para ejecutar tareas de issue resolution en repositorios mediante el agente Pi, con workspace, repo y fichero de issue como entradas.
- Codigo: orientado a tareas de ingenieria de software (el harness ejecuta sobre checkouts de tareas y produce trayectorias en JSONL).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en recursive self-improvement de agentes de codigo: el repositorio sirve como punto de partida reproducible (Round 0) para comparar rondas posteriores con el mismo harness y configuracion, permitiendo atribuir cambios de rendimiento a modificaciones concretas del sistema.
- Reproduccion de trayectorias agenticas: usando `harness/run_agent.py` con un workspace, un repo y un fichero de issue, se generan trayectorias en JSONL que pueden auditarse o compararse entre rondas.
- Evaluacion de harness y configuracion de herramientas: al aislar la configuracion y desactivar extensiones locales, MCP y skills no relacionadas, el lanzador portable permite estudiar el efecto del harness sobre el rendimiento del mismo modelo.
- Auditoria de procedencia de artefactos: `provenance.json`, `files.sha256` y `artifact_manifest.json` permiten verificar la integridad de pesos, runtime y configuracion, util en entornos de investigacion que exigen trazabilidad.
- Desarrollo de agentes de issue resolution: el modelo base, con contexto de 131.072 tokens y tool calling, es adecuado para tareas que requieren leer ficheros, ejecutar comandos y razonar sobre codigo en repositorios de tamano medio.
- Prototipado de pipelines de codigo con entrada multimodal: al ser image-text-to-text, puede emplearse en escenarios donde el issue incluye capturas de pantalla o diagramas junto al texto.
- Servicio de inferencia con SGLang: el perfil documentado (parsing qwen3/qwen3_coder, backend triton) sirve como referencia para desplegar el modelo en un stack compatible.

## Benchmarks y rendimiento

La model card reporta una comparacion interna de la ronda 1, no de este checkpoint:

| Comparacion (ronda 1, mismo H1) | Resultado |
|---|---|
| M0 + H1 | 17/42 |
| A + H1 | 24/42 |

El autor advierte que los resultados posteriores de evolution400 son comparaciones de adaptacion/historicas, no resultados independientes en held-out, y que no se reclama ninguna ganancia final en protected-test100. Los diez resultados desconocidos de full400 permanecen desconocidos. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para este checkpoint en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9,65 B de parametros, en FP16/BF16 se situaria en torno a 19-20 GB solo para pesos, mas overhead de KV cache para contexto largo; en cuantizaciones de 8 bits o 4 bits seria sustancialmente menor, aunque el repositorio no distribuye variantes cuantizadas.
- GPU recomendadas: no especificadas; el perfil de servicio capturado uso SGLang con paralelismo de tensor dependiente del hardware asignado, lo que sugiere despliegues multi-GPU en el entorno original.
- Cabe en GPU consumer: no confirmado en la informacion disponible; el tamano del repo (19,4 GB) es coherente con pesos en BF16/FP16, lo que exigiria GPUs de 24 GB o mas para inferencia sin cuantizar.
- Opciones de despliegue: SGLang (perfil documentado con parsing qwen3 y qwen3_coder, backend triton); el modelo es compatible con transformers y con endpoints compatibles (tag endpoints_compatible). Otras opciones como vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| oreriano/qwen3.5-9b-agent-rsi-round0 | ~9,65 B | 131.072 tokens (servicio documentado) | Apache-2.0 | Hugging Face, checkpoint experimental |
| Qwen/Qwen3.5-9B (modelo base) | ~9,65 B (segun este checkpoint) | no disponible en la informacion proporcionada | Apache-2.0 (upstream) | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento comparables entre estos modelos ni de otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Checkpoint experimental: el autor lo etiqueta como "experimental-checkpoint" y archivo de investigacion por ronda; no esta pensado como modelo de produccion.
- Los pesos de esta ronda son el modelo base original sin ajuste; cualquier mejora reportada corresponde a rondas posteriores y a comparaciones internas, no a resultados independientes en held-out.
- Los resultados de evolution400 son comparaciones de adaptacion/historicas; no se reclama ganancia en protected-test100 y diez resultados de full400 permanecen desconocidos.
- El archivo no contiene tareas de benchmark, trayectorias crudas, tests privados, ejemplos de entrenamiento ni credenciales de API, por lo que no es autosuficiente para reproducir puntuaciones de SWE-bench: se requieren revisiones de tareas, entornos, grading oficial y presupuestos coincidentes.
- El runtime Node/Pi incluido es el runtime capturado de test5, no necesariamente los bytes historicos originales; el autor indica que el binario/dependencias historicos exactos de Pi 1.4.0 no fueron atestiguados de forma independiente.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser el modelo base sin ajuste, aplican los riesgos generales de los LLM, no caracterizados aqui.
- Idiomas soportados: no disponibles.
- Licencia: Apache-2.0 para el checkpoint, reteniendo la licencia upstream de Qwen; el paquete Pi incluido declara MIT y las dependencias de runtime conservan sus avisos y licencias upstream. El archivo no relicencia dependencias de terceros, lo que debe verificarse antes de uso comercial.
- El lanzador portable es un adaptador de conveniencia, no el orquestador original de evaluacion de SWE-bench.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio upstream de Pi: https://github.com/earendil-works/pi
