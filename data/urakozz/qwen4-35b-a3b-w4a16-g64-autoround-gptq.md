# urakozz/Qwen4-35B-A3B-W4A16-g64-AutoRound-GPTQ

## Resumen

Qwen4-35B-A3B-W4A16-g64-AutoRound-GPTQ es una cuantizacion de 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario urakozz. El modelo base es un transformer MoE (mezcla de expertos) orientado a generacion de texto y codigo, con un head MTP (multi-token prediction) y atencion dispersa combinada con capas gated delta-net. La cuantizacion aplica el esquema W4A16 (pesos de 4 bits, activaciones de 16 bits) en formato GPTQ generado con Auto-Round de Intel, con group size 64 y calibracion sobre el dataset de codigo nvidia/OpenCodeInstruct.

El interes de esta ficha no esta en el modelo base, sino en la cuantizacion: esta pensada especificamente para ejecutarse en una tarjeta Intel Arc Pro B70 (Battlemage) mediante el motor intel-arc-inference-server del mismo autor. El autor reporta una calidad frente al original bf16 con una concordancia top-1 del 93,65 % y una divergencia KL media de 0,083 sobre un conjunto propio de 46 contextos, ademas de un contexto de 262.144 tokens en una tarjeta de 32 GB.

Es relevante ahora porque demuestra que es viable servir un MoE de 35B en hardware Intel consumer/prosumer con cuantizacion agresiva y un motor dedicado, algo poco habitual en el ecosistema, dominado por CUDA y llama.cpp/vLLM. La ficha debe leerse con cautela: la informacion disponible proviene casi exclusivamente de la model card del autor y no incluye benchmarks estandarizados ni datos de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa (QSA), capas gated delta-net, hyper-connections y head MTP; cuantizacion GPTQ |
| Parametros totales | 6.828.067.475 (segun safetensors del repo cuantizado); el modelo base se denomina 35B-A3B, con ~3B activos segun nomenclatura, aunque el dato exacto de parametros activos no esta confirmado en la informacion disponible |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmacion) |
| Longitud de contexto | 262.144 tokens en una tarjeta de 32 GB; 524.288 con `--kv-cache int8` |
| Tipos de cuantizacion | W4A16 (4 bits pesos, 16 bits activaciones), simetrica, group size 64, formato auto_round:auto_gptq; tabla PLE en int8; head MTP routed experts en RTN int4 g64 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (GPTQ); tabla n-gram PLE en `ple-int8/` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con varios componentes poco convencionales: atencion dispersa (sparse-attention, referida como QSA) con proyecciones q/k/v/o, capas gated delta-net (GDN) con proyecciones qkv/z/out e in_proj_a/in_proj_b, hyper-connections, un gate de experto compartido y una capa de embedding por capa (PLE, per-layer embedding) que actua como tabla n-gram. Incluye ademas un head MTP (multi-token prediction) para decodificacion especulativa y un vision tower, lo que sugiere capacidades multimodales en el modelo base, aunque la model card no detalla su uso.

La cuantizacion se realizo con Auto-Round (fork del autor sobre intel/auto-round, version 0.18.0) en modo tuned: 200 iteraciones, batch 8, calibracion con 128 muestras de 2.048 tokens de nvidia/OpenCodeInstruct aplicando la plantilla de chat. Se cuantizaron los expertos enrutados y compartidos, las proyecciones de atencion dispersa y las de gated delta-net. Se mantuvieron en bf16 los routers, hyper-connections, shared_expert_gate, in_proj_a/in_proj_b, el indexer de atencion dispersa, la capa PLE, las normas, el embedding, lm_head, el vision tower y la atencion y experto compartido del head MTP. Los expertos enrutados del head MTP se cuantizaron con RTN int4 g64. No se detalla el numero de tokens de entrenamiento del modelo base ni si hubo RLHF/DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto largo (hasta 262.144 tokens en una tarjeta de 32 GB).
- Generacion y razonamiento de codigo, con calibracion especifica sobre OpenCodeInstruct para preservar el razonamiento de codigo y las llamadas a herramientas.
- Tool calling / function calling, segun la model card ("keep code reasoning and tool calls accurate").
- Modo de razonamiento configurable por peticion mediante `reasoning_effort`: xhigh, high (por defecto), low u off.
- Decodificacion especulativa mediante head MTP, activada por defecto en el motor intel-arc-inference-server.
- Capacidades multimodales potenciales por la presencia de un vision tower en el modelo base, aunque no se documenta su uso en esta cuantizacion.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de generacion de codigo en produccion sobre hardware Intel Arc: el modelo puede desplegarse en una Arc Pro B70 con el motor intel-arc-inference-server y servir hasta 4 peticiones concurrentes en una tarjeta, adecuado para asistentes de codigo internos.
- Asistente de programacion con contexto de repositorio: con 262.144 tokens de contexto, puede ingerir varios ficheros y mantener coherencia en tareas de refactorizacion o revision de codigo.
- Agentes con tool calling: la calibracion sobre OpenCodeInstruct y el soporte de function calling permiten integrarlo en pipelines de agentes que invocan APIs, ejecutan tests o consultan documentacion.
- Razonamiento multi-paso con esfuerzo configurable: el parametro `reasoning_effort` permite ajustar el coste computacional por peticion, util para tareas de analisis donde se necesita mas profundidad y para chat donde prima la latencia.
- Atencion al cliente automatizada multi-turno: el contexto largo y el modo conversacional permiten gestionar historiales extensos sin truncar, aunque la calidad multilingue no esta documentada.
- Despliegue en entornos con restricciones de hardware no NVIDIA: al estar optimizado para Intel XPU/Arc, encaja en infraestructuras que no disponen de GPUs CUDA, con 7.881 t/s de prefill en prompt de 4k y 164 t/s de generacion de codigo en una tarjeta.
- Prototipado e investigacion de cuantizacion: el repo documenta el recipe completo (qwen4exp_recipe.json, scripts de cuantizacion y verificacion), util para reproducir o adaptar el proceso a otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor unicamente reporta metricas de calidad de cuantizacion y de rendimiento del motor:

| Metrica | Valor |
|---|---|
| Concordancia top-1 vs bf16 (46 contextos) | 93,65 % |
| Divergencia KL media vs bf16 | 0,083 |
| Prefill 4k prompt, una tarjeta | 7.881 t/s |
| Prefill 4k, `--prefill-backend l0-int8` | 8.050 t/s |
| Prefill 32k, una tarjeta | 7.912 t/s |
| Generacion codigo, una tarjeta | 164 t/s |
| Generacion prosa, una tarjeta | 142 t/s |
| Tool calls, una tarjeta | 191 t/s |
| Prefill 4k, dos tarjetas `--parallel replica` (2 peticiones) | 12.723 t/s |
| Generacion codigo, dos tarjetas | 382 t/s |
| Generacion prosa, dos tarjetas | 322 t/s |
| Tool calls, dos tarjetas | 375 t/s |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 43,8 GB, pero la descarga es de unos 41 GB y el autor indica que cabe en una tarjeta de 32 GB (Intel Arc Pro B70) gracias a la gestion del motor y la tabla PLE en int8.
- GPU recomendadas: Intel Arc Pro B70 (Battlemage) de 32 GB; el motor soporta configuraciones de dos tarjetas con `--parallel tp`, `pp` o `replica`.
- Cabe en GPU consumer: si, en Intel Arc Pro B70; no se documenta compatibilidad con GPUs consumer NVIDIA ni AMD en esta cuantizacion (el motor es especifico para Intel XPU).
- Opciones de despliegue: intel-arc-inference-server (imagen Docker `urakozz/intel-arc-inference-server:1.4.0`); el formato es GPTQ, por lo que en teoria podria cargarse con otras herramientas GPTQ, aunque no esta verificado ni documentado.
- Latencia y throughput: hasta 4 peticiones concurrentes en una tarjeta (`--max-num-seqs 4`) y 8 en dos tarjetas; MTP y prefix cache activados por defecto; la tabla n-gram se lee desde SSD (`--n-gram-location ssd`, requiere NVMe rapido).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La comparacion natural seria con el modelo base Qwen4-35B-A3B en bf16 (mayor calidad, mayor requisito de VRAM y sin optimizacion para Intel Arc) y con otras cuantizaciones W4A16 del mismo modelo, pero no se han encontrado datos publicados de estas alternativas en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16-g64-AutoRound-GPTQ | 6.828.067.475 (repo cuantizado) | 262.144 (524.288 con kv int8) | no disponible | Intel Arc Pro B70 |
| Qwen4-35B-A3B (bf16, base) | no disponible | no disponible | no disponible | GPU generica |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La informacion disponible proviene unicamente de la model card del autor; no hay benchmarks independientes ni evaluacion externa.
- La licencia no esta declarada en la informacion proporcionada, lo que impide confirmar si el uso comercial esta permitido. Verificar la licencia del modelo base Qwen/Qwen4-35B-A3B antes de cualquier despliegue en produccion.
- La cuantizacion W4A16 introduce perdida de calidad: 93,65 % de concordancia top-1 y KL 0,083 frente al bf16 implican divergencias no triviales, especialmente en tareas de razonamiento largo o codigo complejo.
- El motor de inferencia es especifico para Intel Arc/XPU; no se documenta su funcionamiento en CUDA, ROCm ni CPU, lo que limita la portabilidad.
- La tabla PLE en int8 (20,8 GB) requiere lectura desde un NVMe rapido; un almacenamiento lento degradara el rendimiento.
- No hay datos sobre sesgos, idiomas soportados ni comportamiento multilingue; no se puede asumir calidad fuera del ingles/codigo sin evaluacion propia.
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado en la informacion disponible.
- El contexto maximo de 524.288 tokens depende de `--kv-cache int8`, lo que puede afectar a la precision en tareas de recuperacion sobre contextos muy largos.
- El uso de MTP y prefix cache por defecto puede alterar la reproducibilidad de las salidas si no se controla.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/urakozz/Qwen4-35B-A3B-W4A16-g64-AutoRound-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia intel-arc-inference-server: https://github.com/urakozz/intel-arc-inference-server
- Auto-Round (Intel): https://github.com/intel/auto-round
- Dataset de calibracion: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
