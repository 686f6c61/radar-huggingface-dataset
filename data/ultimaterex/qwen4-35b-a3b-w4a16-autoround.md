# ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound

## Resumen

Qwen4-35B-A3B-W4A16-AutoRound es una cuantizacion INT4 del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario independiente ultimaterex. El objetivo es claro: hacer que un modelo MoE con 35.000 millones de parametros nominales pueda ejecutarse en inferencia en una unica GPU de 24 GB (probado en una RTX 3090), algo imposible con los pesos en BF16. La receta combina AutoRound en formato W4A16 con grupo 128, simetrico, 200 iteraciones y calibracion de 128 x 2048 muestras, manteniendo en BF16 los componentes sensibles (routers, gates, proyecciones DeltaNet a/b, indexador QSA, hiperconexiones, expertos compartidos y normas).

La publicacion es relevante porque demuestra que un MoE grande puede entrar en hardware de consumo con perdida de perplejidad muy contenida: 3,5142 frente a 3,4645 de una cuantizacion W4A16 de referencia que necesita dos GPUs, es decir, un +1,4 % de PPL a cambio de reducir el requisito de memoria a la mitad. Ademas incorpora decodificacion especulativa MTP (multi-token prediction) con una tasa de aceptacion de borradores del 82 %, alcanzando unos 180 tok/s de decodificacion.

El modelo hereda la arquitectura del base: transformer MoE con atencion hibrida (DeltaNet y QSA), capa MTP, torre de vision y una tabla de n-gramas (PLE/Engram) de 41 GB en BF16 que aqui se sirve en FP8 desde NVMe mediante offload de disco en vLLM. La licencia es Apache 2.0, igual que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (DeltaNet + QSA), capa MTP y torre de vision |
| Parametros totales | 35B nominales (6.440.814.743 tensores en safetensors del checkpoint cuantizado) |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun nomenclatura del modelo base) |
| Longitud de contexto | 32K por defecto; hasta 128K con KV en FP8 y ajustes de memoria |
| Tipos de cuantizacion | INT4 W4A16 (grupo 128, simetrico, AutoRound 200 iteraciones); BF16 en routers, gates, DeltaNet a/b, indexador QSA, hiperconexiones, expertos compartidos y normas; FP8 en tabla n-gram; BF16 en torre de vision |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con atencion hibrida: combina capas DeltaNet (atencion lineal) con un indexador QSA para recuperacion dispersa, e incluye una capa MTP para decodificacion especulativa. La cuantizacion de ultimaterex aplica AutoRound solo a los expertos enrutados, la atencion y las proyecciones DeltaNet, dejando en BF16 los elementos donde el error de cuantizacion degrada mas la calidad. La tabla n-gramas (PLE/Engram), de 41 GB en BF16, se conserva en los bytes FP8 originales de Qwen y se sirve desde NVMe con `--engram-config.disk_offload`, por lo que no consume VRAM. La capa MTP toma sus expertos INT4 del checkpoint Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La innovacion tecnica principal de esta ficha es el empaquetado para 24 GB: parche de inicializacion en meta device para el borrador MTP (evita 1,9 GiB de embedding y lm_head duplicados), limite de 128 MB para el buffer de prefill del indexador QSA y presupuesto de KV cache explicito en lugar de `--gpu-memory-utilization`. Los scripts de cuantizacion (`quantize_qwen4.py` y `splice.py`) se incluyen en el repositorio.

## Capacidades

- Generacion de texto y razonamiento en modo texto, con soporte de contexto largo (hasta 128K con KV FP8).
- Capacidades de vision: la torre de vision BF16 se mantiene intacta; probada con una imagen sintetica (circulo rojo, cuadrado azul y el numero 43) descrita correctamente. El video no se ha probado.
- Decodificacion especulativa MTP con aceptacion de borradores del 82 %, que acelera la generacion.
- Razonamiento multi-paso y agentes: el modelo base esta disenado para tareas de agente, aunque la model card no detalla soporte explicito de tool calling.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Recuperacion de informacion en contexto largo: needle retrieval 5/5 a ~59K y ~117K tokens con KV en FP8.
- Ahorro de memoria mediante offload de prefijos a RAM host (opcion `OFFLOAD_GIB`) y offload de la tabla n-gramas a disco.

## Casos de uso

- Asistente de codigo en estacion de trabajo: con 32K de contexto y ~180 tok/s en una RTX 3090, el modelo puede mantener conversaciones largas sobre un repositorio y generar parches sin salir del equipo local.
- Analisis de documentos extensos: con KV en FP8 y 128K de contexto, admite contratos, informes o transcripciones de decenas de miles de tokens y responde preguntas concretas con recuperacion fiable (needle retrieval 5/5).
- Agente autonomo en bucle cerrado: la capa MTP y la velocidad de decodificacion permiten iteraciones de razonamiento multi-paso con latencia baja en hardware de consumo.
- Procesamiento de imagenes en pipelines de documentacion: la torre de vision permite describir capturas, diagramas o figuras y generar texto asociado, siempre que se reserve memoria para la torre (0,8 GiB) y se reduzca el contexto a ~16K.
- Servidor de inferencia local para equipos pequenos: el despliegue con vLLM expone una API compatible con OpenAI en el puerto 8017, util para prototipos y entornos de desarrollo sin acceso a la nube.
- Investigacion sobre cuantizacion: el repositorio incluye scripts de AutoRound y un parche de vLLM, lo que lo convierte en una base reproducible para estudiar el impacto de W4A16 en MoE con atencion hibrida.
- Cache de prefijos en RAM: con `OFFLOAD_GIB=8`, un prefijo de 59K tokens se recupera en 0,34 s en lugar de 7,9 s, adecuado para sesiones de chat con system prompts largos y recurrentes.

## Benchmarks y rendimiento

Los unicos datos publicados son de perplejidad y velocidad en una RTX 3090, no de benchmarks estandar (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks en la informacion disponible.

| Metrica | Resultado |
|---|---|
| Perplejidad (32K tokens de docs y codigo) | 3,5142 (checkpoint de referencia: 3,4645; round-to-nearest: 3,6172) |
| Decodificacion con MTP=1 | ~180 tok/s (82 % de aceptacion de borradores) |
| Decodificacion sin MTP | ~129 tok/s |
| Prefill | 4,4K-7,2K tok/s (prompts de 2K-28K) |
| Contexto por defecto | 32K (pool KV de 34,8K tokens) |
| Contexto maximo con KV FP8 | 128K (pool KV de 172K tokens) |
| Perplejidad con KV FP8 | 3,508 (frente a 3,514 con BF16) |
| Needle retrieval | 5/5 a ~59K y ~117K tokens |

## Requisitos de hardware

- VRAM: 19,7 GiB de pesos en GPU en modo solo texto; 20,5 GiB con vision activada.
- GPU probada: una RTX 3090 de 24 GB. Requiere Ampere o superior; Turing (2080 Ti) no funciona porque Marlin MoE necesita FP16 y el indexador QSA de Qwen4 necesita BF16.
- Configuracion de memoria: `--kv-cache-memory 1300000000` para 32K de contexto; 2,67 GB para 64K (BF16) o 128K (FP8), dejando ~120 MiB libres en una 3090 sin pantalla conectada.
- Despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (soporte upstream en vllm-project/vllm#71659, aun no fusionado), Docker con runtime de NVIDIA y el parche `vllm-patch/mtp.py`.
- Latencia y throughput: ~180 tok/s de decodificacion con MTP y 4,4K-7,2K tok/s de prefill en una 3090.
- Opciones adicionales: offload de la tabla n-gramas a NVMe, offload de prefijos a RAM host (`OFFLOAD_GIB`) y KV en FP8 sin parche en Ampere.
- No cabe en GPUs de consumo con menos de 24 GB. En A100 o H100 se puede ejecutar con mayor contexto y sin las restricciones de memoria descritas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B W4A16 AutoRound) | 35B MoE (A3B) | 32K-128K | INT4 W4A16 + BF16 selectivo | Apache 2.0 | 1x 24 GB |
| Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE | 35B MoE (A3B) | No disponible | W4A16 con atencion BF16 | Apache 2.0 | 2x 24 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE (A3B) | No disponible | BF16 | Apache 2.0 | Multi-GPU |
| Round-to-nearest W4A16 (misma disposicion) | 35B MoE (A3B) | No disponible | INT4 W4A16 sin AutoRound | Apache 2.0 | 1x 24 GB |

La ventaja frente al checkpoint de Tech2wild es la mitad de GPUs con solo un 1,4 % mas de perplejidad; frente a round-to-nearest, AutoRound reduce la PPL de 3,6172 a 3,5142.

## Limitaciones y advertencias

- La cuantizacion INT4 introduce una perdida medible de calidad (+1,4 % de PPL frente a la referencia W4A16 en dos GPUs); no es equivalente al modelo en BF16.
- Requiere una imagen Docker day-0 de vLLM y un parche no fusionado upstream; la compatibilidad con futuras versiones de vLLM no esta garantizada.
- Turing no es compatible; solo Ampere o superior.
- El contexto por defecto es de 32K; ampliarlo a 128K exige KV en FP8 y ajustes manuales de memoria que dejan muy poco margen en una 3090.
- La vision consume 0,8 GiB adicionales y obliga a reducir contexto o KV cache; el video no se ha probado.
- No se documentan sesgos, comportamiento multilingue ni tasas de alucinacion; no disponible.
- El offload de prefijos a RAM no puede convivir con `expandable_segments`, lo que reduce el pool de KV a 147K tokens.
- Es una publicacion de un autor independiente con 978 descargas y 6 likes; no hay validacion externa de los resultados.
- Licencia Apache 2.0, que permite uso comercial, pero las condiciones del modelo base deben verificarse en su propio repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Checkpoint de referencia W4A16: https://huggingface.co/Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE
- PR de soporte en vLLM: https://github.com/vllm-project/vllm/pull/71659
- Repositorio de vLLM: https://github.com/vllm-project/vllm
