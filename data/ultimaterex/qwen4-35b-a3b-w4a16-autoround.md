# ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound

## Resumen

Qwen4-35B-A3B W4A16 AutoRound es una cuantizacion de tipo W4A16 (pesos INT4, activaciones BF16) del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La cuantizacion la firma el usuario ultimaterex y su objetivo es permitir que un modelo MoE de gran tamano se ejecute en una unica GPU de 24 GB, en concreto una RTX 3090, dentro de vLLM. Emplea AutoRound con 200 iteraciones y calibracion de 128 x 2048 muestras, con grupo de cuantizacion de 128 y escalas simetricas.

La relevancia de esta ficha radica en que demuestra un flujo de despliegue realista para modelos MoE grandes en hardware de consumo: el autor reporta 19,7 GiB de pesos en GPU en modo solo texto y 20,5 GiB con vision activada, con decodificacion especulativa MTP (multi-token prediction) que alcanza unos 200 tok/s en codigo y 168 tok/s en prosa. Ademas, el autor publica una receta alternativa sobre un fine-tune (Swift) y scripts de cuantizacion reproducibles, lo que facilita la auditoria tecnica.

El modelo conserva el tokenizador y las capacidades del base Qwen4-35B-A3B, incluyendo torre de vision en BF16, tabla N-gram (PLE/Engram) en FP8 servida desde NVMe y capa MTP cuantizada. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales mas alla de las del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE) con atencion hibrida, DeltaNet, QSA indexer, hyper-connections y capa MTP |
| Parametros totales | 6.440.814.743 (segun safetensors del repo cuantizado; el modelo base se denomina 35B-A3B, dato no verificado en la informacion) |
| Parametros activos | No disponible (el nombre A3B sugiere ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | 32K por defecto en `launch.sh`; hasta 64K con KV BF16 maxeado; hasta 128K con KV FP8 maxeado |
| Tipos de cuantizacion | W4A16 INT4 (grupo 128, simetrico, AutoRound 200 iters); MTP con grupo 32 y escalas MSE-clipped; routers, gates, DeltaNet a/b, QSA indexer, hyper-connections, shared experts y norms en BF16; tabla N-gram en FP8; torre de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con innovaciones propias de la familia Qwen4: proyecciones DeltaNet, un indexador QSA (sparse indexer) para atencion dispersa, hyper-connections y una tabla N-gram (PLE/Engram) que se usa como mecanismo de recuperacion de contexto. La cuantizacion AutoRound aplica INT4 a los expertos enrutados, la atencion y las proyecciones DeltaNet, manteniendo en BF16 los componentes sensibles (routers, gates, DeltaNet a/b, QSA indexer, hyper-connections, shared experts y normas). La tabla N-gram se conserva en los bytes FP8 originales de Qwen y vLLM la mantiene en NVMe mediante `--engram-config.disk_offload`.

El autor publica scripts reproducibles: `quantize_qwen4.py` (AutoRound, con la tabla N-gram BF16 de 41 GB servida desde un mmap en CPU durante la calibracion), `quantize_mtp.py` (construye `model-mtp.safetensors` a partir de los pesos MTP BF16 de Qwen) y `splice.py` (injerta la tabla N-gram FP8 copiada sin cambios de Qwen/Qwen4-35B-A3B-FP8 y el archivo MTP). No se detalla en la informacion el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento en modo texto, con decodificacion especulativa MTP para acelerar la inferencia.
- Generacion de codigo: el autor reporta ~200 tok/s en codigo con MTP=1 y ~255 tok/s con MTP_N=3 y KV FP8 en una RTX 3090.
- Matematicas: ~250 tok/s con MTP_N=3 y KV FP8 en la misma tarjeta.
- Vision: torre de vision en BF16, probada con una imagen PNG sintetica (circulo rojo, cuadrado azul, numero 43) descrita correctamente; video no probado.
- Capacidad de contexto largo: hasta 128K tokens con KV FP8 maxeado, con recuperacion de aguja (needle retrieval) 5/5 a ~59K y ~117K tokens.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion, aunque el autor menciona un fine-tune Swift orientado a tareas agenticas.
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking: no disponible en la informacion (el fine-tune Swift se describe como "piensa con menos tokens", pero no se detalla el mecanismo).

## Casos de uso

- Asistente de codigo en local sobre una RTX 3090: el modelo cabe en 24 GB con KV BF16 y 32K de contexto, y alcanza ~200 tok/s en codigo, suficiente para autocompletado y generacion de funciones en un IDE sin depender de la nube.
- Razonamiento matematico asistido: con MTP_N=3 y KV FP8 se obtienen ~250 tok/s, lo que permite iterar sobre problemas de varias etapas con latencia baja en una sola GPU de consumo.
- Procesamiento de documentos largos: con KV FP8 y 128K de contexto, el modelo puede resumir o extraer informacion de contratos, informes o bases de codigo extensas, con recuperacion de aguja verificada a ~117K tokens.
- Atencion al cliente automatizada: la ventana de 32K por defecto y la decodificacion de ~168 tok/s en prosa permiten conversaciones multi-turno con historial amplio en un servidor de una sola GPU.
- Analisis de imagenes en pipelines de inspeccion: la torre de vision en BF16, aunque reduce el contexto disponible (17K tokens con `--max-model-len 16384 --kv-cache-memory 900000000`), permite describir y clasificar imagenes en entornos con una unica GPU.
- Despliegue de API compatible con OpenAI en local: `launch.sh` levanta un servidor vLLM en el puerto 8017, lo que facilita integrar el modelo en prototipos y herramientas internas sin infraestructura dedicada.
- Evaluacion de tecnicas de cuantizacion: los scripts y el parche de vLLM publicados permiten reproducir el proceso AutoRound y comparar configuraciones de KV (BF16 vs FP8) y MTP (N=1 vs N=3) en hardware de consumo.

## Benchmarks y rendimiento

Resultados reportados por el autor en 1x RTX 3090:

| Metrica | Valor |
|---|---|
| Decode (MTP=1) | ~200 tok/s codigo, ~168 tok/s prosa, ~80% de aceptacion de draft |
| Decode (MTP_N=3, KV FP8) | ~255 tok/s codigo, ~250 tok/s matematicas, ~141 tok/s prosa |
| Prefill | 4,4K-7,2K tok/s (prompts de 2K-28K) |
| Contexto por defecto | 32K (pool KV de 34,8K tokens) |
| Perplejidad (32K tokens de docs + codigo) | 3,5142 (referencia W4A16 g32 con atencion BF16 en 2x24 GB: 3,4645; round-to-nearest: 3,6172) |
| Recuperacion de aguja | 5/5 a ~59K y ~117K tokens (KV FP8) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 19,7 GiB de pesos en GPU en modo solo texto; 20,5 GiB con vision activada. El pool KV se configura aparte (`--kv-cache-memory`).
- GPU recomendadas: RTX 3090 (probada), Ampere o superior. Turing (2080 Ti) no funciona porque Marlin MoE requiere FP16 y QSA de Qwen4 requiere BF16.
- Cabe en GPU de consumo: si, en RTX 3090 de 24 GB. Con `KV=fp8` y `--kv-cache-memory 2670000000` quedan ~120 MiB libres en una 3090 sin pantalla (PyTorch ve 23,8 GiB); si la tarjeta tambien alimenta un monitor, hay que reducir el presupuesto KV.
- Opciones de despliegue: vLLM con la imagen day-0 `vllm/vllm-openai:qwen4` (soporte upstream en vllm-project/vllm#71659, no fusionado aun) y Docker con runtime NVIDIA. Requiere el parche `vllm-patch/mtp.py` para evitar OOM en la inicializacion del draft MTP.
- Variables relevantes: `VLLM_SPARSE_INDEXER_MAX_LOGITS_MB=128` para el buffer de prefill del indexador QSA, y `--kv-cache-memory` en lugar de `--gpu-memory-utilization`.
- Latencia y throughput: ver tabla de benchmarks. Sin MTP, el decode baja a ~129 tok/s y el pool KV es mayor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B W4A16 AutoRound (este) | 6,44B en safetensors cuantizado (base 35B-A3B) | 32K-128K segun KV | ~200-255 tok/s decode en RTX 3090; PPL 3,5142 | Apache 2.0 | Hugging Face, vLLM day-0 |
| Qwen/Qwen4-35B-A3B-FP8 | No disponible | No disponible | No disponible | Apache 2.0 (presumible, no confirmado) | Hugging Face |
| ultimaterex/Swift-Qwen4-35B-A3B-W4A16-AutoRound | Misma receta y tamano | No disponible | Misma velocidad en la misma tarjeta; piensa 10-25% menos tokens en pruebas del autor y ~50% en benchmarks agenticos de UkisAI | Apache 2.0 | Hugging Face |
| W4A16 g32 con atencion BF16 (referencia del autor) | No disponible | No disponible | PPL 3,4645 en 2x24 GB | No disponible | No disponible |

No se dispone de datos de benchmarks estandar para comparar con modelos de la misma categoria fuera de la familia Qwen4.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion de perplejidad de +1,4% frente a la referencia W4A16 con atencion BF16 en 2x24 GB; es aceptable pero no nula.
- Requiere una imagen Docker day-0 (`vllm/vllm-openai:qwen4`) y un parche no oficial (`vllm-patch/mtp.py`) para funcionar en 24 GB; el soporte upstream (vllm-project/vllm#71659) aun no esta fusionado.
- Turing (2080 Ti) no es compatible: Marlin MoE necesita FP16 y QSA de Qwen4 necesita BF16.
- Con `KV=fp8` y `--kv-cache-memory 2670000000` el margen de VRAM es de ~120 MiB en una 3090 sin pantalla; si la GPU alimenta un monitor hay que reducir el presupuesto KV o el contexto.
- La vision reduce el contexto disponible: con imagenes activadas y `--max-model-len 16384 --kv-cache-memory 900000000` el pool KV baja a 17K tokens. El video no esta probado.
- El offload de prefijos a RAM (`OFFLOAD_GIB=8`) no puede convivir con `expandable_segments`, lo que obliga a bajar el presupuesto KV a 2,3 GB (pool de 147K tokens).
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones idiomaticas ni restricciones comerciales adicionales mas alla de la licencia Apache 2.0.
- El numero de parametros reportado por safetensors (6,44B) no coincide con la denominacion comercial 35B-A3B; conviene verificar el conteo real del modelo base antes de planificar recursos.

## Enlaces

- Modelo cuantizado: https://huggingface.co/ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 del base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Fine-tune Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Cuantizacion alternativa sobre Swift: https://huggingface.co/ultimaterex/Swift-Qwen4-35B-A3B-W4A16-AutoRound
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- PR de soporte upstream en vLLM: https://github.com/vllm-project/vllm/pull/71659
