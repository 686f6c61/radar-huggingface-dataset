# precisit/Qwen3.8-Flash-Next-MLX-Mixed-4.55bpw

## Resumen

Qwen3.8-Flash-Next-MLX-Mixed-4.55bpw es una cuantizacion MLX de precision mixta del modelo multimodal Qwen/Qwen3.8-Flash-Next, publicada por el usuario precisit para ejecucion en Apple Silicon. El modelo base es un Mixture-of-Experts (MoE) de 180.000 millones de parametros totales (335,28 GiB en BF16) con torre de vision, 48 capas, 512 expertos enrutados por capa sin poda y cabeza MTP, disenado para tareas de razonamiento, tool calling, contexto largo y comprension imagen-texto.

La relevancia de esta ficha radica en la tecnica de cuantizacion: en lugar de aplicar un 4-bit uniforme, se asignan bits por tensor segun su sensibilidad medida con divergencia KL-Fisher de segundo orden sobre el checkpoint BF16 completo (proceso SegKGB, con 18,05 GiB de RAM pico mediante streaming capa a capa). El resultado son 4,551 bits por parametro efectivos que reducen la divergencia KL frente al BF16 un 63,79% respecto a un 4-bit uniforme, con un payload de 95,37 GiB en 20 shards. Incluye la torre de vision intacta en BF16 y una tabla PLE de n-gramas de 51.200 millones de parametros que puede transmitirse bit-exacta desde SSD NVMe para reducir el uso de RAM de 95,07 GiB a 71,09 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con atencion dispersa, DeltaNet/linear attention, hyper-connection de 4 flujos, torre de vision y cabeza MTP) |
| Parametros totales | 179.999.981.459 (180B) |
| Parametros activos | no disponible (la model card menciona un "spine" siempre activo de ~5,0B, no confirmado como cifra oficial de parametros activos) |
| Longitud de contexto | no disponible (etiqueta long-context; mediciones realizadas a 1,6k tokens y evaluacion KL sobre 32.768 tokens) |
| Tipos de cuantizacion | MLX affine de precision mixta: 3@128, 3@32, 4@128, 4@32, 4@64, 5@64, 6@64, 8@32, 8@64 (4,551 bpw efectivos); tabla PLE uniforme 3@32 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (MLX), 20 shards, 102.403.065.024 bytes (95,37 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next combina un MoE de 48 capas con 512 expertos enrutados por capa, atencion dispersa con indexador, atencion lineal tipo DeltaNet y bloques hyper-connection de 4 flujos. La cuantizacion conserva sin cuantizar (BF16) la torre de vision completa (333 tensores, 446,6 millones de parametros, 0,836 GiB), los routers MoE y gates de expertos compartidos, los pesos de inyeccion de bloque hyper-connection, `in_proj_a`/`in_proj_b` de DeltaNet, el indexador de atencion dispersa, normas y conv1d, ademas de los buffers hash de n-gramas en I64. Se incluyen los pesos de la cabeza MTP (4@64, descartados por `mlx-vlm` al cargar) y una tabla PLE de n-gramas de 128 shards y anchura 160.

El proceso de cuantizacion (SegKGB) mide la sensibilidad KL-Fisher de segundo orden directamente sobre el checkpoint BF16 de 335,28 GiB con solo 18,05 GiB de RAM pico, aplicando optimizacion minimax RDO multi-eje (EN + Code + Math) con ponderacion por margen de decision beta = 1,0 y sin suelos manuales. Los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo configurable (`reasoning_effort=low` en las mediciones).
- Comprension de imagenes y video (pipeline image-text-to-text, torre de vision BF16 intacta y procesadores de imagen/video incluidos).
- Tool calling / function calling (etiqueta explicita en la model card).
- Uso en agentes y razonamiento multi-paso (etiquetas reasoning y tool-calling).
- Contexto largo (etiqueta long-context; evaluacion KL sobre ventanas de 32.768 tokens).
- Decodificacion especulativa mediante cabeza MTP incluida en los pesos.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente multimodal local en Mac: el modelo procesa imagenes y texto en el mismo pipeline (`mlx_vlm.generate`), adecuado para describir fotos, extraer informacion de capturas o responder preguntas sobre documentos escaneados sin salir del equipo.
- Agente de codigo con tool calling: las etiquetas tool-calling y reasoning permiten integrarlo en flujos de edicion de codigo donde el modelo invoca herramientas (ejecucion de tests, busqueda en repositorio) y planifica en varios pasos.
- Razonamiento sobre documentos largos: la ventana de contexto larga y las mediciones a 32.768 tokens lo hacen apto para resumen y QA sobre contratos, informes o bases de codigo extensas.
- Despliegue en estaciones de trabajo Apple Silicon de 96 GB: con el modo SSD-PLE activado (71,09 GiB de carga), cabe en Macs de 96 GB y permite inferencia local de un modelo de 180B sin GPU dedicada.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP incluida permite acelerar la generacion en entornos `mlx-vlm` que la soporten.
- Evaluacion de cuantizacion: el repositorio sirve como referencia reproducible de asignacion de bits por sensibilidad (SegKGB) para investigadores que comparan esquemas de cuantizacion mixta frente a 4-bit uniforme.
- Analisis de imagen en lote: el procesador de imagen/video incluido y la torre de vision sin cuantizar permiten pipelines de etiquetado o moderacion visual con fidelidad BF16 en la parte visual.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de divergencia KL, perplejidad y benchmarks frente al BF16 completo (335,3 GiB) y a `mlx-community/Qwen3.8-Flash-Next-4bit-mtp`, pero el contenido de la tabla esta truncado en la informacion proporcionada. Los unicos datos verificables son:

| Metrica | Valor |
|---|---|
| Reduccion de KL frente a 4-bit uniforme | -63,79% (2,76x menor, 64/64 victorias de secuencia) |
| Ahorro de disco frente a 4-bit uniforme | 10,1 GiB menos (95,37 GiB totales) |
| Ahorro de RAM pico con SSD-PLE | hasta 43,3 GiB (carga: 95,07 GiB -> 71,09 GiB) |
| Verificacion bit-exacta SSD-PLE | max_abs_diff = 0.0 en logits de vocabulario de 248.320 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- RAM unificada en modo residente: 95,07 GiB de carga y 95,99 GiB a 1,6k de contexto con vision; disenado para Macs de 128 GB.
- RAM unificada en modo SSD-PLE: 71,09 GiB de carga y 72,15 GiB a 1,6k de contexto con vision; cabe en Macs de 96 GB. La model card menciona que la reasignacion de bits permite incluso ajustar el modelo a un Mac de 64 GB.
- Almacenamiento: 102.403.065.024 bytes (95,37 GiB) en 20 shards; la tabla PLE en SSD ocupa 23,84 GiB adicionales transmitidos por NVMe.
- GPU: exclusivamente Apple Silicon (etiqueta apple-silicon, libreria mlx); no hay soporte documentado para A100, H100 ni RTX.
- Despliegue: `mlx-vlm` en el commit `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1` con `mlx 0.32.5`; requiere `ulimit -n 4096` en macOS para abrir los 384 descriptores mmap de los 128 shards.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (BF16) | 180B | no disponible | BF16 (335,3 GiB) | qwen-community-1.0 | Hugging Face |
| mlx-community/Qwen3.8-Flash-Next-4bit-mtp | 180B | no disponible | 4@32 uniforme (105,5 GiB) | qwen-community-1.0 | Hugging Face |
| Este modelo (precisit) | 180B | no disponible | Mixta 4,551 bpw (95,37 GiB) | qwen-community-1.0 | Hugging Face |

Frente al 4-bit uniforme, este modelo reduce la divergencia KL un 63,79% y ocupa 10,1 GiB menos en disco. No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia qwen-community-1.0: es necesario revisar `LICENSE` antes de uso comercial; la model card no detalla restricciones.
- El recuento de parametros de Hugging Face figura como "sin verificar"; los datos de la model card (180B, 335,28 GiB BF16) provienen del autor de la cuantizacion.
- Dependencia de una version concreta de `mlx-vlm` (commit `bb224121`) y `mlx 0.32.5`; versiones distintas pueden no soportar `qwen4_exp` ni `ple_storage`.
- La cabeza MTP se descarta al cargar en `mlx-vlm`, por lo que la decodificacion especulativa no esta activa por defecto.
- El modo SSD-PLE exige abrir 128 shards (384 handles mmap) y ajustar `ulimit -n`; sin ello la carga falla en macOS.
- Riesgo de alucinacion y sesgos: no hay informacion especifica del modelo base en la informacion proporcionada.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue.
- La tabla de benchmarks esta truncada en la fuente, por lo que no se pueden citar cifras de MMLU, HumanEval o GSM8K.

## Enlaces

- Hugging Face: https://huggingface.co/precisit/Qwen3.8-Flash-Next-MLX-Mixed-4.55bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio mlx-vlm (commit de referencia): https://github.com/Blaizzy/mlx-vlm
- Visualizacion de asignacion de bits: https://tensorlens.dev/precisit/Qwen3.8-Flash-Next-MLX-Mixed-4.55bpw
