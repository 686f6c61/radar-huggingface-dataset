# ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound-24GB

## Resumen

Qwen4-35B-A3B-W4A16-AutoRound-24GB es una cuantizacion INT4 del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario ultimaterex. El objetivo es claro y muy concreto: hacer que un modelo MoE de 35.000 millones de parametros totales (3.000 millones activos por token) quepa y funcione en una unica GPU de 24 GB, en concreto una RTX 3090, mediante vLLM. Para ello se aplica AutoRound en formato W4A16 (pesos INT4, activaciones BF16) con grupo de 128 y calibracion de 128 muestras de 2048 tokens durante 200 iteraciones.

La receta de cuantizacion es selectiva: se cuantizan a INT4 los expertos enrutados, la atencion y las proyecciones DeltaNet, mientras que routers, gates, proyecciones a/b de DeltaNet, el indexador QSA, las hyper-connections, los expertos compartidos y las normas se mantienen en BF16. La tabla N-gram (PLE/Engram) conserva los bytes FP8 originales de Qwen y se sirve desde NVMe mediante el offload de disco de vLLM. La torre de vision queda intacta en BF16.

El resultado son 19,7 GiB de pesos en GPU en modo solo texto (20,5 GiB con imagenes activadas), una decodificacion de aproximadamente 180 tok/s con decodificacion especulativa MTP y un contexto de 32K por defecto que puede ampliarse hasta 128K con KV en FP8. Es relevante porque demuestra que un MoE de esta escala puede desplegarse en hardware de consumo con una penalizacion de perplejidad de solo el 1,4% frente a una configuracion de dos GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion DeltaNet, indexador QSA, hyper-connections y capa MTP; incluye torre de vision |
| Parametros totales | 35B segun el nombre del modelo base (6.440.814.743 tensores reportados en safetensors del repo cuantizado) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 32K por defecto; 64K con KV BF16 maximizado; 128K con KV FP8 |
| Tipos de cuantizacion | W4A16 INT4 (grupo 128, simetrico, AutoRound 200 iteraciones); BF16 para routers, gates, normas, expertos compartidos y torre de vision; FP8 para tabla N-gram; KV cache BF16 o FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors; compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. Incorpora mecanismos especificos de la familia Qwen4: proyecciones DeltaNet, un indexador QSA para atencion dispersa, hyper-connections y una capa MTP (multi-token prediction) que habilita decodificacion especulativa. Tambien incluye una torre de vision, lo que permite entrada multimodal de imagenes.

Esta version no reentrena el modelo: aplica cuantizacion AutoRound sobre los pesos BF16 originales. El proceso usa 128 muestras de calibracion de 2048 tokens y 200 iteraciones, con la tabla N-gram de 41 GB servida desde un mmap en CPU durante la calibracion para no agotar la memoria. Los scripts `quantize_qwen4.py` y `splice.py` estan incluidos en el repositorio. La capa MTP se toma de otra cuantizacion (Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE) y se integra con expertos en INT4. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo solo texto, con decodificacion especulativa MTP que alcanza un 82% de aceptacion de borradores.
- Procesamiento de imagenes mediante la torre de vision en BF16 (probado con una PNG sintetica: circulo rojo, cuadrado azul y el numero 43 descritos correctamente). Video no probado.
- Soporte de contexto largo: hasta 128K tokens con KV en FP8, con recuperacion de aguja 5/5 a ~59K y ~117K tokens.
- Capacidad de servir una API compatible con OpenAI a traves de vLLM (`vllm/vllm-openai:qwen4`).
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el modelo base Qwen4 lo soporta por su naturaleza.
- Capacidades de agente y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue en estacion de trabajo con una sola RTX 3090: el modelo cabe en 19,7 GiB en modo texto, lo que permite ejecutar un MoE de 35B en hardware de consumo sin cluster ni multiples GPU.
- Asistente de codigo con contexto largo: con 128K tokens de contexto y KV en FP8, se puede cargar un repositorio mediano completo y mantener conversaciones multi-turno sobre el codigo sin perder referencias.
- Analisis de documentos extensos: la recuperacion de aguja a ~117K tokens validada en la model card lo hace adecuado para resumir o extraer informacion de contratos, informes o papers largos.
- Procesamiento multimodal ligero: con la torre de vision activada (a costa de reducir el contexto a 16K y el pool KV a ~17K tokens), puede describir imagenes y responder preguntas sobre capturas o diagramas.
- Servicio de inferencia local con API OpenAI: `launch.sh` levanta un endpoint en el puerto 8017, lo que permite integrarlo en herramientas que ya hablan el protocolo de OpenAI sin cambios de codigo.
- Prototipado e investigacion de cuantizacion: los scripts de AutoRound y el parche MTP incluidos sirven como referencia reproducible para cuantizar otros MoE de la familia Qwen4.
- Atencion al cliente automatizada en local: 180 tok/s de decodificacion y contexto de 32K permiten conversaciones multi-turno con historial largo en una sola GPU, sin costes de API externa.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Decodificacion (MTP=1, RTX 3090) | ~180 tok/s, 82% de aceptacion de borrador |
| Decodificacion sin MTP | ~129 tok/s |
| Prefill | 4,4K-7,2K tok/s (prompts de 2K-28K) |
| Perplejidad (32K tokens de docs + codigo) | 3,5142 (este modelo, 1 GPU) |
| Perplejidad referencia Tech2wild W4A16 | 3,4645 (2 GPU, +1,4% este modelo) |
| Perplejidad round-to-nearest mismo layout | 3,6172 (+4,4% este modelo) |
| Perplejidad con KV FP8 | 3,508 (vs 3,514 con BF16) |
| Recuperacion de aguja | 5/5 a ~59K y ~117K tokens |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 19,7 GiB de pesos en GPU en modo solo texto; 20,5 GiB con imagenes activadas. El pool KV por defecto es de 1,3 GB (34,8K tokens) y puede subirse a 2,67 GB (88K tokens en BF16 o 172K en FP8).
- GPU probada: RTX 3090 (24 GB). Requiere Ampere o superior. Turing (2080 Ti) no funciona porque Marlin MoE necesita FP16 y QSA de Qwen4 necesita BF16.
- En consumer GPU: si, en RTX 3090 y presumiblemente en RTX 4090 (24 GB). Las configuraciones maximizadas dejan ~120 MiB libres en una 3090 sin pantalla conectada.
- Despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (soporte upstream en vllm-project/vllm#71659, no fusionado aun). Requiere Docker con runtime NVIDIA. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~180 tok/s de decodificacion con MTP, ~129 tok/s sin MTP, prefill de 4,4K-7,2K tok/s.
- Opcion de offload de prefijos a RAM: `KV=fp8 OFFLOAD_GIB=8 ./launch.sh` mantiene prefijos evictos en 8 GiB de RAM host (un prefijo de 59K tokens se recupera en 0,34 s en lugar de 7,9 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | GPUs necesarias | Licencia |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B W4A16 AutoRound) | 35B totales / 3B activos | 32K-128K | INT4 W4A16 + FP8 N-gram | 1x 24 GB | Apache 2.0 |
| Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE | 35B totales / 3B activos | no disponible | W4A16 con atencion BF16, g32 | 2x 24 GB | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | BF16 | no disponible (probablemente varias GPU) | Apache 2.0 |

La ventaja principal frente a la variante de Tech2wild es que reduce el requisito de dos GPU a una sola con una penalizacion de perplejidad del 1,4%. Frente al modelo BF16 original, la ganancia es de viabilidad en hardware de consumo a costa de la cuantizacion. No se dispone de datos de benchmarks estandar para comparar calidad de razonamiento o codigo entre las tres variantes.

## Limitaciones y advertencias

- La cuantizacion INT4 introduce una perdida de calidad medible: +1,4% de perplejidad frente a la referencia W4A16 de dos GPU y +4,4% frente a round-to-nearest en el mismo layout. En tareas sensibles a precision puede degradarse mas.
- El soporte de vLLM para Qwen4 no esta fusionado upstream (PR #71659); depende de una imagen day-0 y de un parche local (`vllm-patch/mtp.py`) que evita un OOM en la inicializacion del borrador MTP.
- Requiere GPU Ampere o superior; Turing queda excluido por incompatibilidad de precision entre Marlin MoE y QSA.
- La configuracion maximizada de KV deja solo ~120 MiB libres en una 3090; si la tarjeta alimenta una pantalla hay que reducir `--kv-cache-memory`.
- El modo con imagenes reduce drasticamente el contexto disponible (16K de longitud y ~17K tokens de pool KV) porque la torre de vision ocupa 0,8 GiB.
- El offload de prefijos a RAM no es compatible con `expandable_segments`, lo que obliga a bajar el presupuesto KV a 2,3 GB (147K tokens).
- Video no ha sido probado.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de esta cuantizacion; se heredan los del modelo base, no documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero al ser una cuantizacion de un modelo de terceros conviene verificar los terminos del modelo base Qwen4-35B-A3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Cuantizacion de referencia MTP: https://huggingface.co/Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE
- PR de soporte upstream en vLLM: https://github.com/vllm-project/vllm/pull/71659
