# Taephom/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-NVFP4-Q8PLE.basalt

## Resumen

Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-NVFP4-Q8PLE.basalt es una conversion cuantizada del modelo dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1, un modelo de lenguaje de arquitectura Qwen4 con 35B de parametros totales y 3B activos (MoE) y una ventana de contexto de hasta 128.000 tokens. La ficha la publica el usuario Taephom en Hugging Face y no es un modelo entrenado desde cero, sino un empaquetado en formato Basalt (version 2, fichero unico) de pesos NVFP4 calibrados originalmente en `compressed-tensors`.

El objetivo del empaquetado es doble: por un lado, conservar sin perdida los pesos NVFP4 de los expertos enrutados (E2M1 + escalas UE4M3) y, por otro, mejorar la tabla PLE (per-layer token embedding, de dimension [128, 160003584]) sustituyendo su cuantizacion IQ4_NL por Q8_0, lo que eleva su tamano de 11,52 GB a 21,76 GB. El resultado es un unico fichero de 41,05 GiB que incluye tambien un drafter MTP nativo y una torre de vision, pensado para inferencia local en GPU de consumo.

Es relevante ahora porque demuestra un flujo de conversion de checkpoints NVFP4 a un formato de empaquetado unico con cuantizacion mixta por tipo de tensor (NVFP4 nativo para expertos, int8 para backbone y cabeza, FP8 para hiperconexiones, Q8_0 para la tabla PLE) y porque reporta una medicion real de rendimiento en una RTX 5060 Ti de 16 GB, un perfil de hardware muy extendido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Qwen4 (attention, Gated DeltaNet, shared experts, hyper-connections, drafter MTP y torre de vision) |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | 128.000 tokens (configuracion de referencia; `max-context: 128000`) |
| Tipos de cuantizacion | NVFP4 (E2M1 + escalas UE4M3) en expertos enrutados; int8 en backbone y `lm_head`; FP8 en matrices de hiperconexion; Q8_0 en tabla PLE; q2_0 en expertos del drafter MTP; BF16 en tensores pequenos |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | other (sin detalle adicional en la informacion disponible) |
| Formato de pesos | Basalt `format version 2` (fichero unico `.basalt` de 44.073.094.894 bytes / 41,05 GiB) |

## Arquitectura y entrenamiento

El modelo sigue la familia Qwen4 en variante MoE de 35B totales y 3B activos. La conversion describe 40 capas con 256 expertos enrutados por capa, ademas de expertos compartidos, mecanismos de attention y Gated DeltaNet (attention lineal), matrices de hyper-connection y una tabla PLE de grandes dimensiones (`per_layer_token_embd.weight`, forma [128, 160003584]). El paquete incorpora tambien un drafter MTP (`mtp/*`, 31 tensores BF16 con expertos q2_0 y `draft_vocab`) para decodificacion especulativa, y una torre de vision (`vision/*`, `mmproj` + `text_vocab`) procedente de `model.visual.*`.

El proceso de construccion tiene dos etapas. La primera importa el checkpoint NVFP4 calibrado (`nvfp4-pack-quantized`, con `requires_calibration_data: true` y capas sensibles no-expertas en BF16) mediante `convert.py` de Basalt: los expertos enrutados (16,875 GiB) se transfieren bit a bit a bloques NVFP4 nativos de Basalt sin descomprimir ni recuantizar, archivando `1.0 / weight_global_scale` en el tail FP32 `{s_gate, s_up, s_down, 0}`; el backbone no-experto se cuantiza una sola vez desde BF16 (`dense_i8` 1,323 GiB; `head_i8` 0,475 GiB; `hc_fp8` 0,329 GiB; `dense`/`dense.index` 0,121 GiB). La segunda etapa sustituye la tabla PLE IQ4_NL (11,52 GB) por Q8_0 (21,76 GB) extraida byte a byte de `Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-Q4_K_M-imatrix.gguf`. No se incluye DFlash2 (`Has DFlash2: False`).

Se trata, por tanto, de un fine-tune con orientacion NSFW (la ficha esta marcada como `not-for-all-adults`) del que no se dispone en la informacion proporcionada de datos sobre volumen de entrenamiento, composicion del dataset ni uso de RLHF o DPO. La receta upstream de sampling recomienda `reasoning_effort: low`, `temperature: 0.72`, `top_p: 0.92`, `top_k: 40`, `min_p: 0.05`, `repetition_penalty: 1.03` y `presence_penalty: 0.05`.

## Capacidades

- Generacion de texto autoregresiva en chino e ingles, con modo de razonamiento estructurado (etiquetas think) controlado por `reasoning_effort`.
- Razonamiento multi-turno con ventana de hasta 128.000 tokens y cache KV en int8.
- Decodificacion especulativa mediante drafter MTP nativo (tasa de aceptacion reportada de ~40 %).
- Capacidades multimodales de vision, con torre de vision empaquetada y modo `vision: dynamic`.
- Soporte de cuantizacion selectiva por tensor que reduce huella de memoria manteniendo los expertos en NVFP4.
- Capacidad de ajuste del formato de razonamiento mediante parche en el codificador de chat de Basalt (consistencia de las etiquetas think en turnos historicos).
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling ni uso como agente.

## Casos de uso

- Inferencia conversacional local en GPU de consumo: el paquete cabe en 16 GB de VRAM con `kv: int8`, `drafter: mtp` y `vision: dynamic` (19,9 GiB cargados con 32 GB de RAM del sistema), lo que lo hace adecuado para escritorios con RTX 5060 Ti o similares.
- Chat multi-turno con contexto largo: con 128.000 tokens de ventana se pueden mantener sesiones extensas o procesar documentos largos en chino o ingles sin truncar el historial.
- Generacion de rol y narrativa interactiva: el modelo esta ajustado con orientacion NSFW y la model card menciona clientes como SillyTavern, por lo que encaja en aplicaciones de roleplay donde la consistencia de las etiquetas think entre turnos es critica.
- Fine-tunes y desarrollos sobre Qwen4: al mantener expertos en NVFP4 bit-exactos y backbone en int8, sirve como base cuantizada para experimentos de investigacion o ajustes que partan de un checkpoint ligero.
- Evaluacion de formatos de cuantizacion mixta: util para investigadores que comparan NVFP4 nativo frente a GGUF Q4_K_M en el mismo modelo, dado que la tabla PLE Q8_0 se extrajo del empaquetado GGUF.
- Prototipado multimodal: la torre de vision incluida permite probar escenarios que combinen texto e imagen, aunque no se detallan las tareas visuales soportadas.
- Comparacion de decodificacion especulativa: permite medir el efecto del drafter MTP y ajustar la tasa de aceptacion en pipelines de estudio de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de rendimiento reportado es de inferencia:

| Metrica | Valor | Hardware y ajustes |
|---|---|---|
| Memoria cargada | 19,9 GiB | RTX 5060 Ti 16 GB + 32 GB RAM + i5-12600KF |
| Tiempo de carga | 16 s | Con `kv: int8`, `drafter: mtp`, `vision: dynamic` |
| Velocidad de decodificacion | ~120 tok/s | 128K de contexto maximo |
| Aceptacion del drafter MTP | ~40 % | - |

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 41,05 GiB en disco, pero con la configuracion reportada se cargan 19,9 GiB ocupando parte en VRAM (16 GB de GPU) y el resto en RAM del sistema (32 GB).
- GPU de referencia del autor: RTX 5060 Ti 16 GB. No se documentan pruebas en A100, H100 u otras GPU de datacenter.
- Cabe en GPU de consumo, pero no de forma holgada: se necesita una GPU de 16 GB acompanada de al menos 32 GB de RAM del sistema.
- Opciones de despliegue: Basalt 0.8.0 o superior es obligatorio para el formato `.basalt`; la model card menciona tambien clientes GGUF/llama.cpp/LM Studio con una plantilla Jinja equivalente (sin desarrollo completo en la informacion disponible). No se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: ~120 tok/s de decodificacion en la configuracion de referencia; no se reportan cifras de prefill ni de latencia de primera token.
- Cache KV: recomendada cuantizacion `int8`; el contexto maximo probado es de 128.000 tokens.
- Parche necesario: el codificador de chat `serve/models/qwen4_encoding.py` de Basalt debe modificarse en tres puntos (fijar `reasoning_effort = "low"`, anadir salto de linea tras la etiqueta think de apertura y omitir bloques think vacios en turnos historicos), dejando `serve/models/qwen4.py` sin cambios.

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | Cuantizacion/formato | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-NVFP4-Q8PLE.basalt | 35B / 3B MoE | 128K | Basalt v2, NVFP4 + int8 + FP8 + Q8_0 | other | ~120 tok/s en RTX 5060 Ti 16 GB | 0 descargas, 0 likes (reciente) |
| dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1 (modelo base) | 35B / 3B MoE | no disponible | compressed-tensors NVFP4 calibrado | other | no disponible | modelo origen de la conversion |
| Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-Q4_K_M-imatrix.gguf | 35B / 3B MoE | no disponible | GGUF Q4_K_M con tabla PLE IQ4_NL | other | no disponible | fuente de la tabla PLE Q8_0 |

No se dispone de datos sobre modelos comparables de otras familias en la informacion proporcionada, por lo que la comparativa se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- Contenido NSFW: la ficha esta marcada como `not-for-all-audiences`; el modelo esta ajustado para contenido sensible y no es apropiado para uso general sin controles de contenido.
- Licencia `other` sin texto explicito en la informacion disponible: no se puede confirmar si permite uso comercial ni que restricciones adicionales impone; es necesario consultar la licencia del modelo base antes de produccion.
- Solo chino e ingles: no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion no medido: no hay benchmarks publicados de calidad ni de evaluacion de sesgo.
- Requiere Basalt 0.8.0 o superior y un parche manual en `serve/models/qwen4_encoding.py` para que el formato de razonamiento sea consistente en turnos historicos; sin el parche el modelo puede omitir el razonamiento estructurado tras el primer turno.
- La tabla PLE Q8_0 procede de un GGUF Q4_K_M-imatrix, no del checkpoint original, por lo que su fidelity respecto al modelo base en BF16 no esta verificada.
- No se documenta soporte de tool calling ni de agentes; no asumir estas capacidades sin validacion.
- Documentacion de la ficha escasa y recien creada (0 descargas y 0 likes en el momento de la consulta).
- La version de Qwen4 sobre la que se construye el modelo base no esta detallada en la informacion disponible, lo que dificulta la busqueda de referencias externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Taephom/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-NVFP4-Q8PLE.basalt
- Modelo base: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1
- SHA256 del fichero: 50f726371afdaf07a9b142ae2d43d9eadf6c716dba2164ecbe2f23623fa5b92a
