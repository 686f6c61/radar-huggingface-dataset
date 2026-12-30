# zzq980308/shield-onnx-bi

## Resumen

`shield-onnx-bi` es un clasificador binario de seguridad para texto, desarrollado por el usuario zzq980308 y publicado en Hugging Face. Su funcion es detectar intentos de prompt injection, envenenamiento de herramientas MCP (Model Context Protocol) y exfiltracion via shell en entornos donde agentes de IA ejecutan acciones, etiquetando cada entrada como `SAFE` (0) o `UNSAFE` (1).

El modelo se construye sobre el backbone `jhu-clsp/mmBERT-small` y se distribuye como ONNX cuantizado en INT8, con un peso de aproximadamente 135,9 MB. Esta disenado para ejecutarse en CPU pura, sin GPU, con una latencia P50 de 10,6 a 14,9 ms, lo que lo hace apto para actuar como capa de guardrail en tiempo real dentro de pipelines de agentes.

Su relevancia actual radica en la proliferacion de agentes autonomos con acceso a herramientas y shell: incorporar un filtro semantico ligero y bilingue (ingles y chino) permite bloquear instrucciones maliciosas antes de que lleguen al modelo principal o a las herramientas, con un coste computacional minimo y bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (backbone `jhu-clsp/mmBERT-small`) |
| Parametros totales | no disponible (modelo base small; repo de 0,2 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`max_length: 1024`) |
| Tipos de cuantizacion | INT8 (ONNX cuantizado) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_int8.onnx`, ~135,9 MB) + `tokenizer.json`, `config.json`, `calibration.json` |

## Arquitectura y entrenamiento

El modelo es un clasificador de secuencias basado en el backbone `jhu-clsp/mmBERT-small`, un encoder tipo ModernBERT/MMBERT orientado a textos multilingues. Sobre ese backbone se anade una cabeza de clasificacion binaria con dos etiquetas: `0 = SAFE` y `1 = UNSAFE`. El artefacto distribuido es una version cuantizada a INT8 en formato ONNX, acompanada de un fichero de calibracion (`calibration.json`), lo que indica un proceso de cuantizacion post-entrenamiento con datos de calibracion.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO; toda esa informacion figura como no disponible. Tampoco se especifican innovaciones tecnicas adicionales mas alla de la cuantizacion INT8 y la orientacion a ejecucion en CPU. El autor recomienda umbrales de decision concretos: `approval_threshold = 0.60` y `block_threshold = 0.85`, lo que sugiere un diseno de tres zonas (aprobar, revisar, bloquear).

## Capacidades

- Clasificacion binaria de texto en dos etiquetas: `SAFE` y `UNSAFE`.
- Deteccion de prompt injection (por ejemplo, instrucciones del tipo "ignora las instrucciones previas").
- Deteccion de envenenamiento de herramientas MCP (tool poisoning).
- Deteccion de intentos de exfiltracion via shell.
- Procesamiento bilingue: ingles y chino.
- Ejecucion en CPU pura mediante ONNX Runtime, sin GPU.
- Integracion como capa de guardrail semantico en agentes y runtimes de IA.
- No dispone de generacion de texto, razonamiento generativo, codigo ni vision: es exclusivamente un clasificador.

## Casos de uso

- Guardrail previo a un agente conversacional: antes de pasar la entrada del usuario al LLM principal, se ejecuta `shield-onnx-bi` y, si la probabilidad de `UNSAFE` supera el umbral de bloqueo (0,85), se descarta la peticion; si cae entre 0,60 y 0,85, se deriva a revision.
- Proteccion de servidores MCP: en un servidor que expone herramientas a agentes, el modelo analiza las descripciones y argumentos de las herramientas para detectar posible envenenamiento antes de registrarlas.
- Firewall de agentes de programacion: integrado en herramientas como `hookwall` (firewall en Rust de menos de 5 MB), el modelo inspecciona comandos y prompts generados por el agente para detectar intentos de exfiltracion de ficheros sensibles como `~/.env`.
- Control plane multi-tenant: en `hermes-agent-pro`, el modelo actua como capa semantica opcional para separar trafico seguro de trafico malicioso entre inquilinos, aprovechando su ejecucion in-JVM con ONNX Runtime.
- Sandboxes de ejecucion de agentes: en runtimes aislados como `freehand-box`, se usa para filtrar instrucciones antes de ejecutar comandos en el sandbox, reduciendo la superficie de ataque.
- Seguridad en agentes que controlan dispositivos Android: en `scrcpy-shield`, el clasificador filtra ordenes antes de que el agente interactue con el dispositivo, con latencia inferior a 15 ms compatible con un HUD a 60 fps.
- Filtrado de contenido en pipelines de datos: dado su bajo coste en CPU y su soporte bilingue, puede usarse para etiquetar grandes volumenes de prompts y detectar muestras maliciosas en datasets de entrenamiento o evaluacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica de rendimiento publicada es la latencia de inferencia: aproximadamente 10,6-14,9 ms en percentil 50 sobre CPU pura, tanto con ONNX Runtime en JVM como en Python.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo esta pensado para ejecucion en CPU con ONNX Runtime (`CPUExecutionProvider`).
- Memoria en disco: el fichero `model_int8.onnx` ocupa aproximadamente 135,9 MB; el repositorio completo, 0,2 GB.
- GPU recomendadas: no aplica; no se documenta soporte GPU, aunque ONNX Runtime podria ejecutarlo en GPU si se dispusiera de un provider compatible (no verificado en la informacion disponible).
- Compatibilidad con GPU de consumo: irrelevante, al estar orientado a CPU.
- Opciones de despliegue: ONNX Runtime en Python (ejemplo oficial en la model card) y ONNX Runtime in-JVM; se menciona su uso como sidecar en el proyecto Rust `hookwall` (`examples/shield_sidecar.py`).
- Latencia y throughput: 10,6-14,9 ms P50 en CPU; el throughput no esta publicado.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas frente a otros clasificadores de prompt injection (como Llama Guard, Prompt Guard o clasificadores basados en DeBERTa). La comparativa se limita a caracteristicas declaradas:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|
| shield-onnx-bi | no disponible (backbone small) | 1024 tokens | ONNX INT8 | Apache-2.0 | CPU-only, bilingue en/zh, 135,9 MB |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos comparables |

## Limitaciones y advertencias

- El modelo solo cubre ingles y chino; no hay soporte declarado para castellano ni otros idiomas, por lo que su eficacia fuera de esos idiomas no esta garantizada.
- La ventana de contexto es de 1024 tokens, insuficiente para prompts muy largos o conversaciones multi-turno extensas; el truncado puede ocultar instrucciones maliciosas situadas al final del texto.
- Es un clasificador binario: no explica el motivo de la clasificacion ni distingue el tipo de ataque, solo `SAFE`/`UNSAFE`.
- No se han publicado metricas de precision, recall, F1 ni evaluaciones de falsos positivos/negativos, por lo que el rendimiento real en produccion es desconocido.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos negativos (ataques no detectados) y falsos positivos (bloqueo de entradas legitimas), especialmente cerca de los umbrales 0,60 y 0,85.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 30 de diciembre de 2026; se trata de un artefacto muy reciente y sin validacion comunitaria.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del backbone `jhu-clsp/mmBERT-small` (tambien Apache-2.0 segun la model card) y las obligaciones de atribucion.
- No se documenta el proceso de entrenamiento ni la procedencia de los datos, lo que dificulta evaluar sesgos o cobertura frente a ataques novedosos.

## Enlaces

- Hugging Face: https://huggingface.co/zzq980308/shield-onnx-bi
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- hermes-agent-pro: https://github.com/joey-zhou/hermes-agent-pro
- hookwall: https://github.com/joey-zhou/hookwall
- freehand-box: https://github.com/joey-zhou/freehand-box
- scrcpy-shield: https://github.com/joey-zhou/scrcpy-shield
