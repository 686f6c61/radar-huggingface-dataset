# quantilimited/rune-1

## Resumen

Rune 1 es un modelo de codigo de pesos abiertos publicado por Quanti AI (usuario `quantilimited` en Hugging Face) el 17 de diciembre de 2026. Se trata de un modelo de mezcla de expertos (MoE) disperso de 35.000 millones de parametros totales con 3.200 millones de parametros activos por token, disenado especificamente para tareas de programacion a escala de repositorio: lectura de repos completos, edicion entre ficheros, correccion guiada por tests y reparacion de builds.

El modelo se distribuye en dos variantes: un checkpoint fusionado cuantizado en 4 bits (NF4) en el repositorio `quantilimited/rune-1` (64,1 GB en disco, aproximadamente 22 GB en memoria) y una fusion completa en 16 bits (BF16) en `quantilimited/rune-1-bf16` (unos 70 GB). La propuesta de valor es que, gracias a que solo 3,2B de parametros estan activos por token y a la cuantizacion de 4 bits, el modelo cabe en una unica GPU de consumo de 24 GB, algo que un modelo denso de calidad comparable no permitiria.

El modelo esta entrenado sobre un corpus privado de 400.000 ejemplos de trabajo real de software, con supervision unicamente sobre las respuestas y filas empaquetadas de 24.576 tokens. Su licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) disperso; la etiqueta de arquitectura del repositorio es `qwen4_moe` |
| Parametros totales | 35B |
| Parametros activos | 3,2B por token |
| Longitud de contexto | no disponible (el entrenamiento uso filas empaquetadas de 24.576 tokens) |
| Tipos de cuantizacion | 4-bit NF4 (repositorio principal) y 16-bit BF16 (repositorio `rune-1-bf16`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`; requiere `bitsandbytes` para la variante 4-bit) |

## Arquitectura y entrenamiento

Rune 1 es un modelo de mezcla de expertos disperso con 35B de parametros totales y 3,2B activos por token. La model card lo describe como un modelo de codigo "deep-coding" y la etiqueta de arquitectura del repositorio apunta a `qwen4_moe`, es decir, una arquitectura de tipo Qwen4 MoE. No se detalla el numero de expertos, la topologia de enrutamiento ni el modelo base sobre el que se construye la fusion.

El entrenamiento se realizo mediante ajuste fino con LoRA cuantizado en 4 bits (NF4), con rango r=32, alpha=64, aplicado a todas las proyecciones de atencion y de expertos. El corpus es privado y consta de 400.000 ejemplos de trabajo real de software: lecturas de repositorios completos, ediciones entre multiples ficheros, correcciones guiadas por tests y reparacion de builds. Los ejemplos se transmiten en filas empaquetadas de 24.576 tokens y la supervision se aplica unicamente a los tokens de respuesta (response-only labels). El regimen de entrenamiento usa tasa de aprendizaje 1e-4 con decaimiento coseno y tamano de lote efectivo de 32. La cadencia de entrenamiento es mensual: cada ciclo reanuda desde el ultimo checkpoint sobre ejemplos nuevos, por lo que la fraccion entrenada del corpus crece con el tiempo. La unica metrica publicada es la perdida en el conjunto de validacion interno de la distribucion de entrenamiento, que bajo de 0,37 a 0,0144 durante el ciclo 1.

## Capacidades

- Generacion y refactorizacion de codigo en multiples ficheros simultaneamente.
- Razonamiento a escala de repositorio: localizar el fichero, la funcion y la correccion adecuados dentro de un proyecto grande.
- Edicion entre ficheros (cross-file edits) y reparacion de builds.
- Correccion guiada por tests (test-driven fixes).
- Lectura de repositorios completos dentro de filas de hasta 24.576 tokens.
- Conversacion multi-turno mediante plantilla de chat incluida (`chat_template.jinja`).
- Asistencia de programacion local y privada, sin enviar codigo a una API alojada.
- Capacidades de vision: el pipeline declarado en el repositorio es `image-text-to-text`, aunque la model card no describe ninguna capacidad multimodal ni su entrenamiento. No disponible mas detalle.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita (la model card no menciona agentes; el roadmap apunta a evaluar con Terminal-Bench y FrontierCode en el siguiente ciclo).
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Asistencia de programacion local y privada: el modelo puede ejecutarse en una GPU de consumo de 24 GB con la variante 4-bit, lo que permite integrarlo en el puesto de trabajo del desarrollador sin enviar codigo propietario a una API externa.
- Refactorizacion entre ficheros: gracias a su entrenamiento en ediciones cross-file y a filas de hasta 24.576 tokens, es adecuado para tareas como renombrar una API interna y actualizar todos sus consumidores en un repositorio.
- Reparacion de builds en CI: puede recibir el log de error de compilacion junto con los ficheros relevantes y proponer un parche, aprovechando su entrenamiento especifico en "build repair".
- Correccion guiada por tests: el modelo esta entrenado en ciclos de test-driven fixes, por lo que encaja en flujos donde se le proporciona un test que falla y el codigo bajo prueba para que proponga la correccion.
- Localizacion de codigo en repositorios grandes: su capacidad de "repo-scale reasoning" permite usarlo como buscador semantico de la funcion o fichero relevante ante una descripcion de bug o de funcionalidad.
- Generacion de scripts y utilidades: para tareas de un solo fichero (por ejemplo, un script que deduplique un JSONL grande por hash de registros, caso incluido en la propia model card) el modelo responde con generacion de hasta 2.048 tokens nuevos en el ejemplo oficial.
- Despliegue en entornos con VRAM limitada: la variante 4-bit NF4 permite servir el modelo en una RTX 4090 o similar con unos 22 GB en memoria, algo inviable para modelos densos de calidad comparable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de Rune 1 en la informacion disponible. La model card indica explicitamente que no se ha ejecutado ningun benchmark oficial y que las ejecuciones de Terminal-Bench 4.1 y FrontierCode-AA estan pendientes para el siguiente ciclo. La unica senal medida es la perdida en el conjunto de validacion interno, que paso de 0,37 a 0,0144 en el ciclo 1.

La model card incluye, a modo de referencia del estado del campo, la tabla oficial de Terminal-Bench 4.1 (tbench.ai, 18 de diciembre de 2026), en la que Rune 1 figura como pendiente:

| Modelo | Terminal-Bench 4.1 | Harness · esfuerzo | Fuente |
|---|---|---|---|
| Copilot Fusion | 71,2% | GitHub Copilot · max | tbench.ai |
| GPT-6.3 Astra | 68,2% | Codex · max | tbench.ai |
| Claude Opus 5.5 | 65,8% | Claude Code · max | tbench.ai |
| Claude Fable 5.2 | 65,8% | Claude Code · max | tbench.ai |
| Gemini 4 Carbon | 64,5% | Antigravity CLI · high | tbench.ai |
| Claude Sonnet 5.5 | 63,9% | Claude Code · max | tbench.ai |
| DeepSeek V4.1 Flash 1214 | 57,0% | Claude Code · max | tbench.ai |
| Claude Opus 5 | 53,3% | Claude Code · xhigh | tbench.ai |
| Qwen4 Max | 45,2% | mini-swe-agent · xhigh | tbench.ai |
| Claude Haiku 4.5 (Thinking) | 43,8% | Vals AI | Vals AI |
| Claude Haiku 5.5 | 40,0% | Claude Code · max | tbench.ai |
| Qwen3.8-Max-0902 | 27,0% | Claude Code · max | tbench.ai |
| Claude Opus 4.8 | 23,6% | Claude Code · max | tbench.ai |
| Qwen4-35B-A3B | 21,2% | Artificial Analysis · xhigh | Artificial Analysis |
| Rune 1 (ciclo 1) | pendiente | harness oficial: siguiente ciclo | — |

La propia model card advierte de que los harness, el esfuerzo de razonamiento y los agentes difieren por fila, por lo que las comparaciones entre harness son aproximadas. Qwen3.8-27B no tiene fila en Terminal-Bench 4.1; su puntuacion publicada de 73,0% corresponde a Terminal-Bench 2.1 (ejecucion del proveedor Alibaba) sobre un conjunto de tareas distinto y no es comparable.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 22 GB en memoria con la variante 4-bit NF4; la variante 16-bit BF16 ocupa unos 70 GB en disco y requiere una GPU de 80 GB o descarga a CPU (CPU offload).
- GPU recomendadas: la model card indica que la variante 4-bit carga en una GPU de consumo de 24 GB (por ejemplo, RTX 4090 o RTX 3090). La variante 16-bit requiere una GPU de 80 GB (A100 80GB, H100 80GB) o CPU offload.
- Cabe en GPU de consumo: si, con la variante 4-bit NF4 en GPUs de 24 GB.
- Opciones de despliegue: la model card documenta `transformers` con `AutoModelForCausalLM` y `pipeline("text-generation")`; la variante 4-bit requiere `bitsandbytes`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible. El tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Latencia y throughput estimados: no disponibles. La model card afirma que la inferencia es rapida gracias a que solo 3,2B de parametros estan activos por token, pero no publica cifras de latencia ni throughput.
- Nota sobre el ejemplo de codigo: la model card usa `torch_dtype=torch.float16` en el ejemplo de carga; conviene revisar la compatibilidad con `bitsandbytes` y el dtype recomendado para la variante 4-bit.

## Comparativa con modelos similares

| Modelo | Parametros | Activos/token | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rune 1 (4-bit NF4) | 35B | 3,2B | no disponible | Apache 2.0 | Hugging Face, pesos abiertos |
| Rune 1 (BF16) | 35B | 3,2B | no disponible | Apache 2.0 | Hugging Face, pesos abiertos |
| Qwen4-35B-A3B | 35B | 3B (segun denominacion) | no disponible | no disponible | referenciado en Terminal-Bench 4.1 (21,2%) |
| Qwen3.8-27B | 27B | denso (segun denominacion) | no disponible | no disponible | Terminal-Bench 2.1: 73,0% (conjunto distinto) |
| DeepSeek V4.1 Flash 1214 | no disponible | no disponible | no disponible | no disponible | Terminal-Bench 4.1: 57,0% |

La comparativa mas directa es con Qwen4-35B-A3B, que comparte el patron de 35B totales con unos 3B activos y que en Terminal-Bench 4.1 obtiene un 21,2% con harness de Artificial Analysis y esfuerzo xhigh. Rune 1 aun no tiene fila oficial en esa tabla, por lo que no es posible comparar rendimiento de forma directa. Los modelos frontera de la tabla (Copilot Fusion, GPT-6.3 Astra, Claude Opus 5.5) son de escala y despliegue muy superiores y no son alternativas ejecutables en una GPU de consumo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada. El corpus de entrenamiento es privado, por lo que no se puede auditar su composicion ni sus posibles sesgos.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; al ser un modelo de generacion de codigo, existe el riesgo habitual de inventar APIs, ficheros o firmas de funciones.
- Limitaciones de contexto o idioma: el unico idioma declarado es el ingles. La longitud de contexto maxima no se especifica; el entrenamiento uso filas de 24.576 tokens, pero no se confirma que ese sea el limite de inferencia.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; no se indican restricciones adicionales.
- Caveats para produccion: el modelo esta en un ciclo temprano (ciclo 1) y la propia model card reconoce que no se han ejecutado benchmarks oficiales. La cadencia de entrenamiento mensual implica que los checkpoints cambian con frecuencia. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validacion de la comunidad. La etiqueta de pipeline `image-text-to-text` no esta respaldada por ninguna descripcion de capacidades multimodales en la model card, por lo que no debe asumirse vision sin verificacion. La variante 4-bit introduce perdida por cuantizacion; la model card recomienda la variante 16-bit cuando la memoria lo permite. El ejemplo de codigo de la model card usa `torch.float16` junto con un checkpoint NF4, lo que conviene verificar antes de desplegar.

## Enlaces

- Repositorio principal (4-bit NF4): https://huggingface.co/quantilimited/rune-1
- Repositorio 16-bit BF16: https://huggingface.co/quantilimited/rune-1-bf16
- Tabla oficial de Terminal-Bench 4.1: https://tbench.ai (referenciada en la model card con fecha 18 de diciembre de 2026)
- No se han encontrado en la informacion disponible papers, blogs, repositorios de codigo ni demos adicionales.
