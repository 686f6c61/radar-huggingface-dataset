# Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-NoEngram-GGUF

## Resumen

Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-NoEngram-GGUF es una cuantizacion GGUF "trunk-only" del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Synchopate. Se trata de una variante MoE (Mixture of Experts) de 35.896.231.808 parametros totales segun los metadatos del Hub, con 3B de parametros activos por token, derivada de un modelo upstream de 56,8B del que se han omitido las tablas de lookup Engram (20,5B) y la tabla `per_layer_token_embd.weight` de n-gramas, que debe aportarse como fichero externo mediante el flag `--ple`.

La ficha destaca por dos rasgos: por un lado, ha sido sometida a "abliteration" (atenuacion ortogonal de la direccion de rechazo), lo que elimina los mecanismos de negativa del modelo y lo convierte en un checkpoint sin moderacion; por otro, la omision de las tablas Engram reduce el peso en disco entre 5,4 y 10,1 GiB, permitiendo ejecutar el modelo en equipos de 16, 32 o 64 GB de RAM con contexto de 32K. La licencia es Apache 2.0 y los pesos son GGUF estandar, compatibles con llama.cpp, Ollama y LM Studio sin modificaciones.

Su relevancia actual radica en que demuestra una via practica de inferencia MoE de gran tamano en CPU y entornos hibridos (CUDA, Metal, Vulkan) con decodificacion especulativa integrada, a costa de sacrificar capacidad de memorizacion de hechos del mundo frente a las versiones completas con Engram.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (trunk-only, sin tablas Engram embebidas) |
| Parametros totales | 35.896.231.808 (trunk); 56,8B en el modelo upstream completo |
| Parametros activos | 3B por token |
| Longitud de contexto | 32K declarado en la model card (contextos mayores escalan el consumo de KV) |
| Tipos de cuantizacion | Q8_0 (Q8-Smart), Q6_K (MaxQ-32GB), tipos ggml estandar <=22 (MaxQ-16GB); tabla n-grama externa en BF16, Q8_0, MXFP4 o SignedQ2_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (911 tensores, 100% tipos ggml estandar <=22) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con 35B de parametros en el tronco y 3B activos por token, heredada de Qwen/Qwen4-35B-A3B. La edicion NoEngram elimina la tabla `per_layer_token_embd.weight` (`[128, 160003584]`), que en el modelo completo actua como memoria n-grama por capa; esa tabla debe cargarse por separado con `--ple` desde repositorios compatibles (ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF o Synchopate/Qwen4-35B-A3B-MaxQ-GGUF). Los 911 tensores del tronco son bit-identicos a los de la build single-file del mismo autor.

La cuantizacion se realizo con el esquema MaxQ del autor sobre el checkpoint base, e incluye los pesos actualizados de Multi-Token Prediction (MTP) del 7 de diciembre en `blk.40` (commit `e45bb9529f2e`), que elevan la aceptacion del borrador especulativo en los tokens 2 y 3 entre un 15% y un 22% con `--spec-type routecrack2` o `--spec-type draft-mtp`. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el unico proceso declarado es la atenuacion ortogonal de la direccion de rechazo (abliteration) aplicada al tronco.

## Capacidades

- Generacion de texto conversacional en modo multi-turno.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4-35B-A3B (no se detallan evaluaciones concretas).
- Decodificacion especulativa con MTP integrado en `blk.40`, compatible con `--spec-type routecrack2` y `--spec-type draft-mtp`.
- Soporte opcional de vision mediante `--mmproj` con los ficheros `mmproj-Qwen4-35B-A3B-BF16.gguf` o `F16.gguf` del repo Synchopate/Qwen4-35B-A3B-MaxQ-GGUF.
- Inferencia en CPU pura y entornos hibridos (CUDA, Metal, Vulkan) con llama.cpp b12981+.
- Aceleracion opcional con llama-modchip v4.2.0: kernels AVX-512/AVX2/NEON/Metal, RouteCrack 2.0, SF1Bit LM-head, SealKV nativo en CPU, `--sparse-relu2`, cache MoE en RAM y pooling multi-nodo.
- Comportamiento sin moderacion (abliterated/uncensored): el modelo no aplica negativas por defecto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion de seguridad y red-teaming autorizado: el checkpoint permite estudiar el efecto de la abliteration sobre la geometria de rechazo y comparar respuestas frente al modelo base con moderacion, en entornos controlados.
- Escritura creativa sin filtros: la ausencia de negativas permite generar narrativa, dialogos o guiones en generos donde el modelo base rechazaria ciertos temas, con la responsabilidad legal y etica en el operador.
- Inferencia local en CPU con 16 GB de RAM: la build MaxQ-16GB (10,87 GiB) con tabla n-grama SignedQ2_0 (5,76 GB) permite ejecutar un MoE de 35B en portatiles o servidores sin GPU, a 32K de contexto.
- Servicio de chat autoalojado en 32 GB de RAM o 24 GB de VRAM: la build MaxQ-32GB (19,68 GiB) mas tabla MXFP4 (10,88 GB) encaja en una RTX 4090 o en un host de 32 GB, con `llama-server` exponiendo API compatible con endpoints.
- Despliegue en 64 GB de RAM con alta fidelidad: la build Q8-Smart (35,61 GiB) con tabla BF16 en `mmap` (40,96 GB) prioriza calidad de cuantizacion sobre huella, adecuada para evaluacion offline de razonamiento y codigo.
- Aceleracion de throughput en produccion interna: con llama-modchip v4.2.0 y RouteCrack 2.0 se obtiene decodificacion especulativa sobre CPU, util para entornos sin GPU dedicada donde la latencia importa.
- Analisis multimodal opcional: cargando el `mmproj` correspondiente se pueden procesar imagenes junto a texto, aunque la model card no detalla el alcance de la vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de tamano de fichero y mejoras relativas de aceptacion especulativa (+15-22% en tokens 2 y 3) tras la actualizacion MTP del 7 de diciembre.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (tronco, 32K de contexto, sin contar tabla n-grama): 10,87 GiB (build 16GB), 19,68 GiB (build 32GB) y 35,61 GiB (build Q8-Smart).
- Tabla n-grama externa adicional: BF16 40,96 GB, Q8_0 21,76 GB, MXFP4 10,88 GB o SignedQ2_0 5,76 GB.
- Tramos objetivo declarados: 16 GB de RAM (o 12 GB+ de VRAM), 24-32 GB de RAM (o 24 GB de VRAM) y 48-64 GB de RAM.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona compatibilidad con CUDA, Metal y Vulkan, y la build de 32 GB encaja en 24 GB de VRAM (por ejemplo, RTX 4090).
- Cabe en GPU de consumo: si, la build MaxQ-16GB en tarjetas de 12 GB+ de VRAM y la MaxQ-32GB en 24 GB.
- Opciones de despliegue: llama.cpp b12981+, Ollama, LM Studio (con la build single-file del repo hermano), llama-server, y llama-modchip v4.2.0 para aceleracion CPU/hibrida.
- Latencia y throughput: no disponibles; la model card solo indica mejoras relativas de aceptacion especulativa con MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-NoEngram-GGUF | 35,9B totales / 3B activos | 32K | Apache 2.0 | GGUF trunk-only, requiere `--ple` | Abliterated, sin Engram embebido |
| Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-GGUF | 56,8B totales (upstream) | no disponible | Apache 2.0 | GGUF single-file | Mismos tensores de tronco, con tabla n-grama embebida |
| Qwen/Qwen4-35B-A3B | 56,8B totales / 3B activos | no disponible | no disponible | Modelo base upstream | Sin abliteration; referencia de calidad |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | GGUF con tablas n-grama BF16/Q8_0 | Fuente verificada de tablas `--ple` compatibles |

## Limitaciones y advertencias

- Modelo abliterated: no aplica negativas por defecto; puede producir contenido sensible y requiere guardrails propios en produccion.
- La omision de las tablas Engram reduce la capacidad de recuerdo de hechos del mundo frente a las builds AllInOne completas.
- Requiere el flag `--ple` y un fichero de tabla n-grama externo; no funciona como single-file en LM Studio u Ollama sin la build hermano.
- El contexto declarado de 32K escala el consumo de KV en RAM; contextos mayores no estan cuantificados en la informacion disponible.
- Idiomas soportados no documentados; no hay garantia de comportamiento multilingue fuera del entrenamiento del modelo base.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados para esta cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre las salidas del checkpoint abliterated recae en el usuario.
- Los ficheros previos al 7 de diciembre requieren aplicar el parche `update_mtp_dec07.py` para beneficiarse del MTP actualizado.

## Enlaces

- Hugging Face: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-NoEngram-GGUF
- Repo hermano single-file: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-GGUF
- Tablas n-grama y mmproj: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-GGUF
- Tablas n-grama alternativas (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Acelerador llama-modchip: https://github.com/synchopate/llama-modchip
- Parche MTP 7 de diciembre: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-GGUF/resolve/main/MTP/update_mtp_dec07.py
