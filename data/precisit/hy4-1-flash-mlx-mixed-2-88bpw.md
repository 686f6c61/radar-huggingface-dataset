# precisit/Hy4.1-flash-MLX-Mixed-2.88bpw

## Resumen

Hy4.1-flash MLX Mixed 2.88bpw es una cuantizacion en precision mixta de tipo sub-3 bits del modelo tencent/Hy4.1-flash, un MoE multimodal de 219,4B parametros, realizada por el usuario precisit y publicada en formato MLX y safetensors. Su objetivo es hacer viable la ejecucion del checkpoint completo en Macs Apple Silicon de 64 GB de memoria unificada, algo que un trazado uniforme de 4 bits (84,34 GiB activos) no permite.

La cuantizacion combina capas afines de 2 a 8 bits con proyecciones MXFP4, asignadas mediante calibracion KL-Fisher de segundo orden (SegKGB v2.5) sobre todos los modulos cuantizables del modelo base, y mantiene en BF16 los tensores criticos (embeddings, lm_head, routers, matrices de hyper-connection y la torre de vision completa). Ademas, descarga en NVMe las tablas de memoria Engram (22,13 GiB, con 0 GiB en RAM de GPU) y las transmita automaticamente durante la inferencia.

El resultado ocupa 73,59 GiB en disco (unos 51,46 GiB de tensores residentes y 22,13 GiB en SSD), con 52,28 GiB de RAM Metal activa y 2,881 bits por parametro efectivos. En pruebas en un M5 Pro de 64 GB alcanza 447 tok/s de procesamiento de prompt y 24,5 tok/s de generacion a 1K de contexto, con recuperacion tipo needle PASS a 16K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE-MLA con atencion dispersa, hyper-connections de 4 flujos y memoria Engram; torre de vision ViT separada |
| Parametros totales | 219.405.515.525 (219,4B) segun el checkpoint de destino |
| Parametros activos | no disponible |
| Longitud de contexto | 1M de tokens (soporte nativo); 16K verificado en pruebas a 64 GB |
| Tipos de cuantizacion | Mezcla por sensibilidad: 6@64, 5@64, 8@64, 2@128, 3@128, 4@128, 8@32, 4@64, 3@64, 2@64, mxfp4@32, 4@32, 3@32, 2@32; Engram en 2@32 descargado a SSD; BF16 en modulos sensibles |
| Idiomas soportados | ingles, chino y multilingue (segun etiquetas de la model card) |
| Licencia | tencent-hy-license (licencia personalizada de Tencent; no es estandar open source) |
| Formato de pesos | safetensors (MLX), 18 shards, unos 73,59 GiB en disco |
| Tamano del repo | 79,0 GB |
| MLX / libreria | mlx, mlx-vlm |
| Precision efectiva | 2,881 bits/parametro incluyendo escalas, sesgos y tensores BF16 |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un MoE multimodal con atencion multiquery con compresion latente (MLA) y atencion dispersa, 36 proyecciones de indexado comprimido, 41 routers MoE, matrices de hyper-connection de cuatro flujos, y una arquitectura de memoria Engram disenada para descargar en SSD. La torre de vision (prefijo `vit.*`) permanece en BF16 sin cuantizar, y se usa junto con `embed_tokens` y `lm_head` tambien en BF16, ademas de las proyecciones `compressed_indexer`, los routers, las matrices `hc_pre`/`hc_post`, las capas de normalizacion y los buffers de Engram.

El proceso de cuantizacion se guia por sensibilidad: una calibracion KL-Fisher de segundo orden ejecutada sobre el modelo en BF16 completo identifica que solo 3,22 GiB (el 2,8 % de los pesos, distribuidos entre `mla_attn` 69,3 %, `moe_latent_proj` 12,9 %, `shared_experts` 5,3 %, `engram_proj` y `dense_mlp_L0` 0,7 %) concentran el 88,2 % de la sensibilidad, por lo que esas porciones reciben 5-8 bits mientras que los expertos y tablas de menor impacto reciben 2-4 bits o MXFP4. Segun la model card, el resultado mantiene un KLD medio de 0,5803 frente a 0,4479 de un control uniforme de 4 bits, con colas P99/P99.9 ligeramente mejores (6,82 / 15,59 frente a 7,30 / 17,71). No hay informacion sobre datos de entrenamiento, numero de tokens, RLHF o DPO en el material disponible.

## Capacidades

- Generacion de texto, razonamiento de multiples pasos y modo thinking (la model card menciona capacidad de razonamiento; las etiquetas think no aparecen explicitamente).
- Generacion de codigo, matematicas y problemas de nivel universitario (benchmarks GPQA-Diamond, MATH-500, HumanEval+ reportados por el autor).
- Tool calling / function calling con esquemas, verificado 12/12 en pruebas de esquema.
- Capacidades de agente y razonamiento encadenado mediante tool calling.
- Multimodal de entrada imagen-texto y soporte de video (segun la model card: Text + Image + Video via mlx-vlm).
- Multilingue: ingles y chino, con soporte multilingue general.
- Contexto largo de hasta 1M de tokens, con recuperacion needle verificada a 16K en una Mac de 64 GB.
- Capacidad de vision intacta al mantener la torre `vit.*` en BF16.
- Memoria Engram con descarga a SSD: 4 tablas (capas 1, 11, 21 y 31) en 2@32, con 0 GiB de RAM de GPU y verificacion bit-exacta (`max_abs_diff = 0.0`).

## Casos de uso

- Ejecucion local de un MoE multimodal de 219B en Mac de 64 GB: el checkpoint completo (73,59 GiB en disco, 52,28 GiB activos) cabe en memoria unificada al subir el limite de memoria de GPU por encima del valor por defecto de macOS, lo que permite trabajo local sin infraestructura de servidor.
- Analisis de documentos largos con imagenes: el contexto de hasta 1M tokens y la torre de vision BF16 permiten procesar informes, papers o capturas de pantalla en un unico contexto, con recuperacion needle PASS a 16K.
- Asistentes de programacion con tool calling: HumanEval+ del 88,4 % y validacion 12/12 de esquemas de llamada a funciones lo hacen adecuado para integrarse en IDEs o pipelines que requieran generacion de codigo verificada y llamadas a herramientas.
- Investigacion en compresion de modelos: la asignacion de bits por capa y el mapa interactivo en TensorLens sirven de referencia para estudiar cuantizacion guiada por sensibilidad en arquitecturas MoE-MLA.
- Despliegue de prototipos en entornos sin GPU dedicada: al usar MLX y SSD-Engram, permite validar flujos multimodales en hardware Apple antes de pasar a produccion en servidores.
- Agentes con razonamiento largo: los 1M de contexto y el soporte de tool calling permiten mantener planes de varios pasos con estado extenso, adecuado para tareas de analisis multi-documento.

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantizacion (verificados en un Apple M5 Pro de 64 GB, limite de memoria de GPU subido a 56 GiB):

| Benchmark | Resultado (2.88bpw) | Referencia 4.20bpw | Referencia 4.71bpw |
|---|---|---|---|
| GPQA-Diamond | 74,2 % | no disponible | 83,8 % |
| MATH-500 L4-5 | 85,8 % | no disponible | 88,3 % |
| HumanEval+ | 88,4 % | no disponible | 92,7 % |
| Tool-Call Schema | 12/12 | no disponible | no disponible |
| Vision probes | 4/4 | no disponible | no disponible |
| KLD medio | 0,5803 | no disponible (1,88x menor que uniforme 4b) | no disponible (3,04x menor que uniforme 4b) |
| KLD P99 / P99.9 | 6,82 / 15,59 | no disponible | no disponible |
| Prefill / decode a 1K | 447 / 24,5 tok/s | no disponible | no disponible |
| Needle a 16K | PASS | no disponible (64K PASS en 4.20bpw) | no disponible |
| RAM pico a 1K | 53,52 GiB | no disponible | no disponible |
| RAM pico a 16K | 54,23 GiB | no disponible | no disponible |

No se han publicado resultados comparativos frente a modelos similares en la informacion disponible.

## Requisitos de hardware

- Mac Apple Silicon de 64 GB minimo; probado en un M5 Pro con el limite de memoria de GPU elevado a 56 GiB (por defecto macOS reserva mas memoria al sistema y no cargaria el modelo).
- RAM Metal activa al cargar: 52,28 GiB con vision (51,41 GiB solo texto); pico de 53,52 GiB a 1K sin swap y 54,23 GiB a 16K con algo de swap.
- Almacenamiento NVMe: 73,59 GiB de pesos, de los cuales 22,13 GiB son tablas Engram transmitidas desde SSD durante la inferencia; se recomienda SSD rapido por la latencia del streaming.
- No cabe en GPUs de consumo con menos de 64 GB de VRAM; no hay estimaciones para RTX 4090, A100 u H100 en la informacion disponible.
- Opciones de despliegue: MLX via mlx-vlm (PRs Neywa-Labs/mlx-vlm#3061 para multimodal y #3052 para solo texto); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 447 tok/s de prefill y 24,5 tok/s de generacion a 1K; no se han publicado cifras de throughput a otros contextos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash MLX Mixed 2.88bpw | 219,4B MoE | 1M | 74,2 % GPQA, 85,8 % MATH-500, 88,4 % HumanEval+ | tencent-hy-license | HF, 18 shards, 73,59 GiB |
| Hy4.1-flash MLX Mixed 4.20bpw | 219,4B MoE | 1M | no disponible en detalle (64K needle PASS) | tencent-hy-license | HF, 107,35 GiB disco, 71,28 GiB RAM |
| Hy4.1-flash MLX Mixed 4.71bpw | 219,4B MoE | 1M | 83,8 % GPQA, 88,3 % MATH-500, 92,7 % HumanEval+ | tencent-hy-license | HF, 120,41 GiB disco, 84,34 GiB RAM |
| Control uniforme 4 bits | 219,4B MoE | 1M | KLD medio 0,4479 (peor que 2.88bpw en cola) | tencent-hy-license | no disponible |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia tencent-hy-license no es open source estandar: es necesario revisar los terminos antes de uso comercial, redistribucion o despliegue en productos.
- La perdida de calidad respecto al modelo BF16 es medible: KLD medio de 0,5803, con un 1,30x superior al control uniforme de 4 bits; los benchmarks de razonamiento y codigo bajan entre 3 y 9,6 puntos frente a la variante 4.71bpw.
- El modelo base puede presentar sesgos y alucinaciones de cualquier LLM; la cuantizacion agresiva en expertos y Engram puede acentuar errores en dominios de baja frecuencia.
- La ejecucion requiere subir el limite de memoria de GPU por encima del valor por defecto de macOS; sin ese ajuste, no carga en 64 GB.
- El streaming desde SSD de las tablas Engram anade latencia dependiente del dispositivo NVMe; no se han publicado cifras de latencia con cache fria.
- El contexto maximo de 1M no se ha verificado ingeriormente en 64 GB: solo 16K sin swap significativo; a 16K ya se observa algo de intercambio.
- La torre de vision solo esta verificada con 4 pruebas reales; la integracion multimodal depende de un PR no fusionado (mlx-vlm#3061).
- El numero de parametros activos no esta publicado y no se debe inferir a partir del tamano de los pesos.
- Los resultados de benchmarks proceden del autor de la cuantizacion y no se han replicado de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/precisit/Hy4.1-flash-MLX-Mixed-2.88bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Version 4.20bpw: https://huggingface.co/precisit/Hy4.1-flash-MLX-Mixed-4.20bpw
- Version 4.71bpw: https://huggingface.co/precisit/Hy4.1-flash-MLX-Mixed-4.71bpw
- Coleccion Hy4.1-flash MLX: https://huggingface.co/collections/precisit/hy41-flash-219b-mlx-segkgb
- Mapa de bits interactivo (TensorLens): https://tensorlens.dev/precisit/Hy4.1-flash-MLX-Mixed-2.88bpw
- PR multimodal mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm/pull/3061
- PR solo texto mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm/pull/3052
- Ficha tecnica PDF (relativa a la model card): ./assets/hy41-flash-fact-sheet.pdf
