# RandumbPerson/qwen4-35b-tokenwing

## Resumen

Qwen4-35B-A3B TokenWing es un reempaquetado del modelo Qwen4-35B-A3B de Alibaba Qwen, preparado por el usuario RandumbPerson para el motor de inferencia TokenWing, que implementa streaming de expertos MoE desde disco. No se trata de una nueva cuantización: los pesos son los bytes originales de la cuantización UD-Q4_K_XL de Unsloth, y TokenWing se limita a reconvertir y reorganizar los tensores de los expertos y a anadir ficheros auxiliares opcionales (sidecars) para correccion de router, asignacion de expertos a VRAM y orden de capas.

El modelo base es un transformer MoE de 40 capas completamente MoE, con 256 expertos por capa y top-8 activos por token, bajo la arquitectura denominada `qwen4exp`. Incluye un shard separado tipo "engram" (`per_layer_token_embd.weight`) en cuantizacion `iq4_nl` con forma `[128,160003584]`, que se lee de forma perezosa mediante mmap en lugar de cargarse en RAM. El repositorio ocupa 36,3 GB repartidos en dos shards.

La relevancia de este paquete es practica: permite ejecutar un modelo MoE grande en hardware modesto descargando solo los expertos enrutados en cada token, en lugar de mantener todos los pesos residentes. Requiere una compilacion de TokenWing que incluya el soporte de Qwen4 (PR #96), ya que llama.cpp estandar falla con el error `unknown pre-tokenizer type: 'qwen4'`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4exp`), 40 capas, all-MoE |
| Parametros totales | 35B (segun denominacion del modelo base) |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible (los ejemplos de uso emplean `-c 4096`) |
| Tipos de cuantizacion | UD-Q4_K_XL (shard 1, expertos y tensores); `iq4_nl` (shard 2, engram) |
| Idiomas soportados | no disponible |
| Licencia | other (sigue la licencia del modelo base Qwen4-35B-A3B; el motor TokenWing es MIT) |
| Formato de pesos | GGUF (dos shards TokenWing) + sidecars `.correction.bin`, `.vram-experts.json`, `.layer-order.json` |
| Expertos por capa | 256, top-8 por token |
| Tamano del repositorio | 36,3 GB (shard 1: 24,7 GB; shard 2: ~10,7 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas, todas ellas MoE, con 256 expertos por capa y enrutamiento top-8 por token. La arquitectura interna se identifica como `qwen4exp`. El paquete TokenWing conserva los pesos de la cuantizacion UD-Q4_K_XL de Unsloth sin recuantizar; el proceso de TokenWing consiste en convertir y reempaquetar los tensores de los expertos para permitir su streaming desde disco, ademas de generar opcionalmente un fichero de correccion del router (`correction.bin`, entrenado a partir de `correction-kinds.json` y `correction-train.txt`), una lista de expertos a mantener en VRAM (`vram-experts.json`) y un orden de capas (`layer-order.json`).

Una particularidad estructural es el "engram": un tensor de embedding por capa (`per_layer_token_embd.weight`) en `iq4_nl` con forma `[128,160003584]`, empaquetado en un segundo shard independiente que no debe fusionarse con el primero ni procesarse con el exportador de TokenWing. Este shard se lee de forma perezosa mediante mmap, de modo que solo se cargan las filas efectivamente utilizadas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento conversacional mediante la plantilla de chat `Qwen4-35B-A3B.jinja`.
- Modo de razonamiento configurable: `reasoning_effort="off"` o `"none"` desactiva el pensamiento; el modelo usa etiquetas think compactas.
- Tool calling / function calling con un formato de llamadas estilo Qwen3-Coder.
- Streaming de expertos MoE desde disco, con soporte opcional de correccion de router, lista de expertos en VRAM y orden de capas.
- Ejecucion en CPU (`-ngl 0`, `--moe-stream-gpu-layers 0`) o con aceleracion GPU parcial.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de un MoE de 35B en estaciones de trabajo con VRAM limitada: el streaming de expertos permite mantener en memoria solo los expertos enrutados por token, reduciendo la huella frente a cargar los 35B completos.
- Servicio de chat en CPU: con `-ngl 0` y `--moe-stream-gpu-layers 0` el modelo funciona sin GPU, adecuado para entornos de desarrollo o servidores sin acelerador.
- Asistentes con tool calling: el formato de llamadas estilo Qwen3-Coder permite integrar el modelo en pipelines que invocan APIs o funciones externas.
- Razonamiento con control de coste: desactivar el pensamiento con `reasoning_effort="off"` reduce tokens generados en tareas simples, mientras que activarlo sirve para problemas de varios pasos.
- Prototipado de agentes multi-paso: la ventana de contexto configurable (los ejemplos usan 4096 tokens) y el soporte de herramientas permiten cadenas de razonamiento con llamadas a funciones.
- Investigacion sobre inferencia MoE eficiente: los sidecars de estadisticas de uso (`usage.json`, `usage-seed.json`) y la lista de expertos en VRAM permiten experimentar con politicas de cache y ordenacion de capas.
- Evaluacion comparativa de cuantizaciones: al conservar los bytes originales de UD-Q4_K_XL, sirve para medir el impacto del streaming frente a la ejecucion con todos los pesos residentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no es un paquete orientado a velocidad y que no se ofrece ninguna afirmacion de rendimiento; la memoria y la velocidad dependen de la maquina, la cuantizacion, el contexto y los flags `--moe-stream*`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el shard 1 ocupa 24,7 GB y el shard 2 unos 10,7 GB, pero el streaming de expertos reduce la residencia en VRAM a los expertos seleccionados mas los tensores no expertos.
- El flag `--moe-stream-vram-experts 8` del ejemplo sugiere mantener 8 expertos en VRAM, aunque el numero optimo depende del hardware.
- GPU recomendadas: no disponibles en la informacion proporcionada; el modelo puede ejecutarse integramente en CPU.
- Cabe en GPU de consumo: no confirmado; depende de cuantos expertos se mantengan en VRAM y del contexto.
- Opciones de despliegue: TokenWing `llama-server` con soporte de Qwen4 (PR #96). llama.cpp estandar falla con `unknown pre-tokenizer type: 'qwen4'`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card no ofrece cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B TokenWing (este) | 35B | 3B | no disponible | UD-Q4_K_XL + iq4_nl | other (base) | Reempaquetado para streaming de expertos en TokenWing |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | multiple | licencia del base | Modelo original de Alibaba Qwen |
| Qwen4-35B-A3B UD-Q4_K_XL (Unsloth) | 35B | 3B | no disponible | UD-Q4_K_XL | licencia del base | Cuantizacion origen de este paquete |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere una compilacion de TokenWing con el PR #96; llama.cpp estandar no es compatible.
- No es un paquete de velocidad: no hay afirmaciones de rendimiento y este depende del hardware, la cuantizacion, el contexto y los flags.
- Los shards no deben fusionarse; el shard 2 es solo engram y debe mantenerse junto al shard 1 con el nombre exacto.
- El exportador de TokenWing debe ejecutarse solo sobre el shard 1.
- No hay soporte de intercambio externo de engram (`--ple`) en esta build.
- Pequenas diferencias de redondeo entre rutas de ejecucion pueden alterar la salida greedy; la validacion se hace con comprobaciones de texto fijo/identidad, no de cambios del modelo.
- La licencia sigue la del modelo base y debe verificarse antes de redistribuir; la licencia MIT del motor TokenWing no modifica la del modelo.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada.
- Idiomas soportados: no disponibles.
- El repositorio no incluye scripts de lanzamiento (`run.bat` / `run-optimized.cmd` excluidos); hay que ajustar rutas y flags manualmente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RandumbPerson/qwen4-35b-tokenwing
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor TokenWing: https://github.com/runmyai/tokenwing
- PR #96 de TokenWing (soporte Qwen4): https://github.com/runmyai/tokenwing/pull/96
