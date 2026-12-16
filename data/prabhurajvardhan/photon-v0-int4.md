# prabhurajvardhan/photon-v0-int4

## Resumen
Photon (`v0-beta`) es un modelo de pesos ONNX cuantizados en INT4 de aproximadamente 48,62 MB, desarrollado por Nanoware AI y publicado bajo el identificador `prabhurajvardhan/photon-v0-int4`. Su proposito no es la generacion de texto generalista, sino actuar como un motor de parches local-first especializado en reparar errores de compilador y de runtime en Python y TypeScript. Se distribuye como un unico artefacto autocontenido de 0,1 GB de repositorio, con bloque de cuantizacion de tamano 32, y se ejecuta mediante `onnxruntime`.

El modelo se integra en un ecosistema mas amplio que incluye una CLI de GitHub, un AST Slicer y un servidor MCP (Model Context Protocol), lo que lo orienta a flujos de reparacion automatica de codigo dentro de editores y agentes. Su relevancia actual radica en el despliegue en CPU: con KV cache y hasta 281 tokens decodifica entre 60,0 y 79,0 tok/s en x86_64 con 4 hilos, y alcanza 727,4 tok/s en una NVIDIA T4 en FP16.

La informacion disponible no detalla la arquitectura interna, el numero de parametros ni la longitud de contexto maxima, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona decodificacion con KV cache de hasta 281 tokens) |
| Tipos de cuantizacion | INT4 (block_size=32); el benchmark en GPU usa FP16 |
| Idiomas soportados | en, code (Python y TypeScript) |
| Licencia | photon-weights-v0 (licencia personalizada de Nanoware AI) |
| Formato de pesos | ONNX (runtime `onnxruntime`) |
| Tamano del artefacto | 48,62 MB (repositorio de 0,1 GB) |
| Libreria | onnxruntime |
| Tags | onnxruntime, onnx, int4, code-repair, mcp, python, typescript, nanoware-ai |

## Arquitectura y entrenamiento
No se ha publicado informacion sobre la arquitectura del modelo (tipo de transformer, atencion, capas o dimensiones) ni sobre el proceso de entrenamiento: numero de tokens, composicion del dataset, tecnicas de ajuste como RLHF o DPO, o metodologia de cuantizacion mas alla del bloque INT4 de tamano 32.

Lo unico documentado es el perfil de despliegue: pesos ONNX cuantizados a INT4 con `block_size=32`, ejecutables en CPU x86_64 y en GPU NVIDIA T4. El modelo se presenta como un "patch engine" especializado en errores de compilador y runtime, no como un modelo conversacional general. La innovacion tecnica destacable es su integracion con un AST Slicer y un servidor MCP, que permiten alimentar al modelo unicamente el fragmento de codigo relevante en lugar del fichero completo.

## Capacidades
- Reparacion de errores de compilador y de runtime en Python y TypeScript.
- Generacion de parches aplicables sobre ficheros de codigo (la CLI soporta la opcion `--apply`).
- Integracion con un AST Slicer para seleccionar contexto de codigo relevante.
- Servidor MCP (Model Context Protocol) para su uso desde agentes y editores compatibles.
- CLI de GitHub para ejecucion desde linea de comandos (`photon fix app.py --line 42 --err "..." --apply`).
- Decodificacion local con KV cache en CPU y GPU.
- Capacidad de razonamiento general, matematicas, vision, audio o tool calling generico: no documentada en la informacion disponible.

## Casos de uso
- Reparacion automatica en el editor: el servidor MCP expone el modelo a agentes de codigo que detectan un error de compilador, extraen el fragmento relevante con el AST Slicer y solicitan un parche sin salir del entorno local.
- Correccion de errores en pipelines de CI: la CLI `photon fix` puede invocarse tras un fallo de build para generar y aplicar un parche sobre el fichero y la linea indicados, con la opcion `--apply` para escritura directa.
- Asistencia a desarrolladores en entornos sin conectividad: al ser un artefacto de 48,62 MB ejecutable en CPU, funciona en maquinas aisladas o con politicas de privacidad estrictas donde no se permite enviar codigo a APIs externas.
- Reparacion de errores de runtime en servicios Python: el modelo puede recibir el traceback y la linea afectada para proponer una correccion puntual, por ejemplo la importacion faltante en un `NameError`.
- Migracion y arreglo de codigo TypeScript: los tags del modelo incluyen TypeScript, por lo que es aplicable a errores de tipado y de compilacion en proyectos Node.
- Prototipado de agentes de reparacion: el servidor MCP permite conectar Photon a frameworks de agentes para experimentar con bucles de deteccion de error, generacion de parche y verificacion.
- Despliegue en servidores modestos: con 727,4 tok/s en una T4 FP16 y 60,0-79,0 tok/s en CPU de 4 hilos, es viable atender peticiones de reparacion en infraestructura de bajo coste.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (tipo MMLU, HumanEval o GSM8K) en la informacion disponible. Los unicos datos de rendimiento son de inferencia:

| Metrica | Valor | Entorno |
|---|---|---|
| Decodificacion con KV cache (<=281 tokens) | 60,0 - 79,0 tok/s | CPU x86_64, 4 hilos |
| Throughput en GPU | 727,4 tok/s | NVIDIA T4, FP16 |
| Tamano de pesos | 48,62 MB | INT4, block_size=32 |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el artefacto INT4 ocupa 48,62 MB, por lo que la huella en memoria es muy reducida.
- GPU recomendadas: NVIDIA T4 (medicion oficial en FP16); no se documentan otras GPU.
- CPU: funciona en x86_64 con 4 hilos, con 60,0-79,0 tok/s en decodificacion con KV cache de hasta 281 tokens.
- Cabe en GPU de consumo: si, dado el tamano del artefacto, aunque no hay mediciones publicadas en tarjetas consumer.
- Opciones de despliegue: `onnxruntime` (libreria declarada), CLI `nanoware-photon` instalable con `pip install --pre nanoware-photon`, y servidor MCP.
- Latencia y throughput: los valores anteriores son los unicos publicados.

## Comparativa con modelos similares
No se dispone de datos de modelos comparables en la informacion proporcionada. Photon es un modelo especializado de reparacion de codigo de muy baja huella (48,62 MB), una categoria distinta a la de los modelos generalistas de codigo, y no se han publicado metricas de calidad que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Photon v0-int4 | no disponible | no disponible | photon-weights-v0 | ONNX INT4 |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No hay informacion publicada sobre sesgos del modelo.
- Riesgo de alucinacion en parches de codigo: no se documentan tasas de acierto ni evaluaciones de correccion, por lo que los parches generados deben revisarse antes de aplicarse en produccion.
- Alcance limitado a Python y TypeScript y al idioma ingles; no se documenta soporte de otros lenguajes.
- La longitud de contexto no esta especificada; la unica referencia es la decodificacion con KV cache de hasta 281 tokens, lo que sugiere ventanas de trabajo pequenas.
- Restricciones de licencia: `photon-weights-v0` permite uso personal, academico, open source y desarrollo interno en empresas o agencias, pero la redistribucion comercial, la reventa como API alojada y el white-labeling requieren una licencia comercial de Nanoware AI.
- El modelo esta en estado beta (`v0-beta`) y el repositorio registra 0 descargas en el momento de la consulta.
- No se documenta el pipeline de la tarea en Hugging Face ni el numero de parametros, lo que dificulta estimar su calidad frente a alternativas.

## Enlaces
- Hugging Face: https://huggingface.co/prabhurajvardhan/photon-v0-int4
- Repositorio GitHub (CLI, AST Slicer y servidor MCP): https://github.com/prabhurajvardhan/Photon
- Paquete pip: `pip install --pre nanoware-photon`
- Licencia: `LICENSE.md` en el repositorio de Hugging Face
