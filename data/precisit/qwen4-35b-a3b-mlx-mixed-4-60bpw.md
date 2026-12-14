# precisit/Qwen4-35B-A3B-MLX-Mixed-4.60bpw

## Resumen

Qwen4-35B-A3B-MLX-Mixed-4.60bpw es una cuantizacion mixta en precision variable del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario precisit y optimizada para Apple Silicon mediante la libreria MLX. El modelo conserva la torre de vision completa en BF16 (446,6 millones de parametros) y aplica una asignacion de bits guiada por sensibilidad (metodo SegKGB, basado en una medicion KL-Fisher de segundo orden sobre las 624 unidades cuantizables del modelo de lenguaje), con un tamano efectivo de 4,600 bits por parametro sobre los 56.823.261.843 parametros del checkpoint.

La motivacion principal es corregir el sesgo de las cuantizaciones uniformes de 4 bits: segun la model card, el 4,1 % de los parametros siempre activos (espina computacional: hyper_connection, self_attn, shared_expert, lm_head, linear_attn) concentra entre el 79 % y el 85 % del error de cuantizacion, mientras que la tabla n-gram de 20,48 mil millones de parametros es aproximadamente 1.000 veces menos sensible por byte. Reasignar bits de esa tabla hacia la espina activa reduce la divergencia KL frente a BF16 en un 80,6 % respecto a una cuantizacion uniforme 4@64.

Es relevante ahora porque permite ejecutar un modelo MoE multimodal de 56,8 mil millones de parametros (35B en el nombre comercial) en Macs de 32 a 64 GB de RAM unificada, con un modo opcional de streaming SSD-PLE que reduce la RAM de carga de 29,98 GiB a 20,71 GiB para contextos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atencion lineal (DeltaNet), atencion dispersa, hyper_connection de 4 flujos y torre de vision; cuantizacion mixta MLX |
| Parametros totales | 56.823.261.843 en el checkpoint (incluye tabla n-gram de 20,48B, torre de vision de 0,45B y cabeza MTP); el modelo base se denomina "35B" |
| Parametros activos | No disponible (el nombre A3B sugiere ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | No disponible (se mencionan pruebas a 1,6k tokens; no se declara la ventana maxima) |
| Tipos de cuantizacion | Mixta afin: 3@128 (1), 3@32 (128), 3@64 (1), 4@128 (34), 4@64 (25), 5@64 (34), 6@64 (151), 8@32 (116), 8@64 (134); tabla n-gram PLE uniforme 3@32; torre de vision y routers en BF16 |
| Idiomas soportados | No disponible (evaluaciones en ingles y sueco; el tokenizer es el de Qwen) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 32.670.658.400 bytes (30,43 GiB) |
| Tamano efectivo | 4,600 bits/parametro sobre todos los parametros del checkpoint |
| Libreria | mlx, mlx-vlm (soporte qwen4_moe) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen4-35B-A3B (revision `c06f0c19d9411aba77f8d5948f69ae825c7161cb`), no un entrenamiento nuevo. La arquitectura subyacente es un transformer MoE multimodal con innovaciones tecnicas identificables por los nombres de tensores citados en la model card: atencion lineal DeltaNet (`linear_attn`, `in_proj_a`/`in_proj_b`), atencion dispersa con indexer, bloques `hyper_connection` de 4 flujos con inyeccion por bloques, expertos compartidos (`shared_expert`), routers MoE, y una torre de vision de 333 tensores y 446,6 millones de parametros publicada por Qwen. El checkpoint incluye ademas pesos de cabeza MTP (multi-token prediction, cuantizados a 4@64) que `mlx-vlm` descarta al cargar.

La cuantizacion se realizo con el metodo SegKGB: asignacion afin de precision mixta guiada por una medicion de sensibilidad KL-Fisher en BF16 completo sobre todas las 624 unidades cuantizables del modelo de lenguaje, con optimizacion minimax RDO multi-eje (ingles, codigo y matematicas), ponderacion por margen de decision (beta = 1,0) y sin suelos manuales. Se mantuvieron sin cuantizar (BF16) la torre de vision completa, los routers MoE y puertas de expertos compartidos, los pesos de inyeccion por bloques de hyper_connection, `in_proj_a`/`in_proj_b` de DeltaNet, el indexer de atencion dispersa, normas y conv1d; los buffers de hash n-gram permanecen en I64. No se proporciona informacion sobre datos de entrenamiento, tokens vistos ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento, con soporte de las etiquetas think y del parametro `reasoning_effort` en la plantilla de chat.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de vision en BF16.
- Generacion de codigo: 90,85 % en HumanEval+ (149/164) segun la model card.
- Matematicas: 99,00 % en GSM8K (198/200).
- Conocimiento general y razonamiento experto: 79,00 % en MMLU-Pro (158/200).
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente; el modo think y `reasoning_effort` sugieren razonamiento extendido.
- Capacidades multilingues: no disponibles (evaluado en ingles y sueco).
- Streaming opcional de la tabla n-gram PLE desde SSD NVMe con resultado bit-exacto (`max_abs_diff = 0.0` en todos los logits de salida).

## Casos de uso

- Asistente multimodal local en Mac: el modelo acepta imagenes y texto mediante `mlx-vlm.generate`; con la torre de vision intacta en BF16 es adecuado para descripcion de imagenes, extraccion de informacion de capturas o documentos y preguntas visuales sin salir del equipo.
- Generacion de codigo en estaciones de trabajo Apple Silicon: con 90,85 % en HumanEval+ y 90,85 % de acuerdo top-1 con BF16, puede usarse como asistente de programacion local en editores o scripts, evitando enviar codigo propietario a la nube.
- Razonamiento matematico y resolucion de problemas: el 99 % en GSM8K y el modo `reasoning_effort` lo hacen apto para tutoria o verificacion de calculos en entornos educativos o de analisis.
- Procesamiento de documentos largos en Macs de 32 GB: activando el modo SSD-PLE (`config.ssd-ple.json`), la RAM de carga baja a 20,71 GiB y a 22,05 GiB con 1,6k de contexto, lo que permite cargar el modelo en equipos de 32 GB que de otro modo no podrian mantenerlo residente.
- Evaluacion comparativa de cuantizaciones: al estar verificada la identidad byte a byte de las 2.415 tensores del modelo de lenguaje frente a la version solo texto, sirve como referencia reproducible para estudiar el impacto de la precision mixta frente a cuantizaciones uniformes.
- Chat conversacional con contexto multilingue: las pruebas de perplejidad en ingles y sueco (7,19 y 9,78 respectivamente) indican un comportamiento estable en al menos dos idiomas europeos, util para prototipos de atencion al cliente o resumen en esos idiomas.
- Investigacion sobre atencion lineal y MoE: al exponer pesos de DeltaNet, indexer disperso y hyper_connection sin cuantizar, es util para experimentos academicos sobre arquitecturas hibridas en hardware Apple.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor, medidos en un Mac mini M5 Pro (64 GB, macOS 27, limite de memoria cableada 56 GB), `mlx 0.32.5`, `mlx-vlm bb224121`, decodificacion greedy (`reasoning_effort=low`, `max_tokens=2048`).

| Metrica | BF16 completo (105 GiB) | 4-bit uniforme (4@64, 29,6 GiB texto) | Este modelo | Delta frente a 4-bit uniforme |
|---|---:|---:|---:|---|
| KL(p_BF16 \|\| q) verdadera (32.768 tokens reservados) | 0,00000 | 0,39077 | 0,07564 | -80,6 % (5,17x menor, p=0,0001) |
| Acuerdo top-1 con BF16 | 100,00 % | 77,96 % | 89,69 % | +11,73 pp |
| Perplejidad de chat reservado (169 docs, 217k tok, EN+SV) | No disponible | 10,6896 (8,25 EN / 12,05 SV) | 8,8743 (7,19 EN / 9,78 SV) | -1,8153 |
| Perplejidad de codigo reservado (8,2k tok) | 2,968 | 3,836 | 2,992 | -0,844 |
| GSM8K (n=200) | No disponible | 197/200 (98,50 %) | 198/200 (99,00 %) | +0,50 pp |
| HumanEval+ (164, pass@1) | No disponible | 140/164 (85,37 %) | 149/164 (90,85 %) | +5,49 pp (p=0,0784) |
| MMLU-Pro (n=200) | No disponible | 153/200 (76,50 %) | 158/200 (79,00 %) | +2,50 pp (p=0,4869) |
| RAM pico residente (carga / 1,6k ctx) | No disponible | 31,47 / 33,79 GiB | 29,98 / 31,59 GiB | -1,49 / -2,20 GiB |

## Requisitos de hardware

- VRAM/RAM para inferencia residente: aproximadamente 29,98 GiB de RAM de carga y 31,59 GiB con 1,6k de contexto; el autor indica que se ejecuta residente en Macs de 48 a 64 GB o mas.
- Modo SSD-PLE: con `config.ssd-ple.json` y `model.safetensors.index.ssd-ple.json`, la RAM de carga baja a unos 20,71 GiB y a unos 22,05 GiB con 1,6k de contexto, pensado para Macs de 32 GB con contextos largos. Requiere `ulimit -n 4096` en macOS porque 128 shards abren 384 descriptores mmap frente al limite por defecto de 256.
- GPU recomendadas: Apple Silicon (el autor verifico en Mac mini M5 Pro de 64 GB). No se proporcionan datos para GPU NVIDIA o AMD; el formato MLX no es directamente compatible con CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de 32 GB o mas (con SSD-PLE para 32 GB), 48 GB y 64 GB.
- Opciones de despliegue: `mlx-vlm` con soporte `qwen4_moe` (probado en el commit `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1` con `mlx 0.32.5`), mediante `python -m mlx_vlm.generate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato safetensors MLX no es compatible con ellos sin conversion.
- Latencia y throughput: no disponibles (solo se reportan metricas de memoria y calidad).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / plataforma | Rendimiento clave |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-Mixed-4.60bpw (este) | 56,8B en checkpoint (tabla n-gram 20,48B, vision 0,45B) | No disponible | Apache 2.0 | MLX safetensors, Apple Silicon | HumanEval+ 90,85 %, MMLU-Pro 79,00 %, GSM8K 99,00 % |
| Qwen/Qwen4-35B-A3B (base) | 56,8B | No disponible | Apache 2.0 | Original de Qwen (formato no disponible) | Referencia BF16; KL 0 frente a si mismo |
| Cuantizacion uniforme 4-bit 4@64 del mismo base | 29,6 GiB de pesos de texto | No disponible | Apache 2.0 | MLX | HumanEval+ 85,37 %, MMLU-Pro 76,50 %, GSM8K 98,50 %, KL 0,39077 |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta analisis de sesgos en la model card.
- Riesgo de alucinacion: no cuantificado; el acuerdo top-1 con BF16 es del 89,69 %, lo que implica que aproximadamente 1 de cada 10 tokens difiere del modelo sin cuantizar, con posible impacto en tareas de alta precision.
- Limitaciones de contexto o idioma: no se declara la ventana de contexto maxima; las evaluaciones multilingues se limitan a ingles y sueco, por lo que el rendimiento en castellano no esta verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base Qwen/Qwen4-35B-A3B, ya que la cuantizacion hereda sus obligaciones.
- Requisitos de plataforma: depende de `mlx-vlm` en un commit concreto y de `mlx 0.32.5`; el soporte `qwen4_moe` puede no estar en versiones estables publicadas.
- El modo SSD-PLE exige ajustar `ulimit -n` en macOS y depende de almacenamiento NVMe; el rendimiento con almacenamiento lento no esta documentado.
- La cabeza MTP incluida en el checkpoint se descarta al cargar con `mlx-vlm`, por lo que no aporta aceleracion en ese flujo.
- El nombre "35B" no refleja el tamano real del checkpoint (56,8B parametros), lo que puede llevar a errores al estimar requisitos de memoria.
- El recuento de parametros de la ficha de Hugging Face no esta verificado y no debe usarse para inferir VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-4.60bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Libreria mlx-vlm (commit probado): https://github.com/Blaizzy/mlx-vlm/tree/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
- Licencia Apache 2.0: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-4.60bpw/blob/main/LICENSE
