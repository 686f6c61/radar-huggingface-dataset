# yanauto/Qwen4-27B-A3B-Heretic-REAP-GGUF

## Resumen

Qwen4-27B-A3B-Heretic-REAP-GGUF es una cuantización GGUF de un modelo derivado de la familia Qwen4, publicada por el usuario yanauto. Parte de `yanauto/Qwen4-35B-A3B-Heretic` (una variante "abliterated" o sin censura del modelo base, con ablación selectiva de expertos) y le aplica una poda estructural REAP que reduce los expertos enrutados de 256 a 192 por capa (un 25% menos), dejando un total de aproximadamente 27B parámetros con unos 3B activos por token. El resultado es un modelo MoE bilingüe (inglés y chino) sin censura, distribuido en formato GGUF para llama.cpp.

El interés principal reside en su perfil de memoria: la variante `Q4_K_M` ocupa 17,62 GB de pesos activos, lo que permite mantenerla residente al completo en una GPU de 24 GB (RTX 4090 o RTX 3090) dejando espacio para la caché KV, algo que la versión completa de 35B en `Q4_K_M` (25,06 GB) no consigue. El autor publica además una guía honesta de compromisos: a igualdad de RAM, la cuantización de baja precisión de los 256 expertos del modelo de 35B obtiene mejor perplejidad en WikiText-2 que la poda estructural del 25%.

La model card incluye logs de auditoría de perplejidad y de rechazo bilingüe, así como una matriz de importancia (imatrix) generada solo con datos de entrenamiento. La licencia es Apache 2.0. El modelo soporta entrada de imagen y texto según el pipeline declarado, reutilizando el proyector multimodal del modelo de 35B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, tipo `qwen4exp`), con poda REAP de expertos enrutados (192/256 por capa) |
| Parametros totales | 47.459.759.232 (dato de safetensors del repo); ~27B nominales tras poda |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | No disponible de forma explícita; los ejemplos de la model card usan `-c 32768` |
| Tipos de cuantizacion | `Q4_K_M` (17,624 GB activos / 29,156 GB totales), `IQ4_XS` (15,815 GB activos / 27,346 GB totales); PLE en `Q4_0` (11,52 GB); atención y expertos compartidos en `Q8_0`; tensores sensibles en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, `b13002` o superior); imatrix incluida en GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4 con 256 expertos enrutados por capa, del que se conservan 192 mediante poda REAP con criterio `rsum` calibrado sobre cuatro dominios equilibrados (chino, inglés, código y razonamiento) usando exclusivamente datos de entrenamiento sin fuga. La variante "Heretic" del modelo de 35B aplica una ablación selectiva de expertos con preservación de norma (T51 Rank-3 Norm-Preserving Expert-Selective Ablation), que es el mecanismo que elimina el comportamiento de rechazo. El modelo declara además componentes SSM (`ssm_beta_alpha`) y una tabla `per_layer_token_embd` (PLE) de 20,5B parámetros cuantizada en `Q4_0` y cargada de forma perezosa.

La cuantización se realizó con `llama.cpp b13002` usando una matriz de importancia de 64 fragmentos generada solo con datos de entrenamiento (WikiText train, COIG-CQIA y evol-codealpaca). Se protegen en BF16 los tensores sensibles (`hc_*(down|up|inject)`, `ssm_beta_alpha`, `ple_conv1d`), se cuantizan atención y expertos compartidos en `Q8_0`, y la PLE se mantiene en `Q4_0` sin pérdida mediante carga perezosa. No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento original ni sobre las fases de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con modo "think" (etiquetas think) y respuesta directa, con auditorías separadas de rechazo para cada modo.
- Generación de código: el autor reporta HumanEval del 93,29% en la evaluación BF16 del mismo arnés.
- Matemáticas: GSM8K del 92,0% reportado en la misma evaluación.
- Conocimiento en chino: C-Eval del 74,33% reportado.
- Entrada de imagen y texto (pipeline `image-text-to-text`), reutilizando el proyector multimodal `mmproj-Qwen4-35B-A3B-Heretic-BF16.gguf` del modelo de 35B.
- Comportamiento sin censura (abliterated/heretic): rechazo directo en inglés del 2,0% y en chino del 10,0% según la auditoría del autor.
- Compatibilidad con endpoints (`endpoints_compatible`) y servidor `llama-server` con plantilla Jinja.
- Soporte de decodificación especulativa MTP en el modelo base, aunque desactivada en estas GGUF podadas (`--no-mtp` obligatorio).

## Casos de uso

- Despliegue en una sola GPU de 24 GB: la variante `Q4_K_M` (17,62 GB activos) permite servir el modelo íntegramente en VRAM en una RTX 4090 o RTX 3090 con 5-6 GB libres para caché KV, algo imposible con el 35B completo en la misma precisión.
- Asistente de código en producción: con HumanEval reportado del 93,29% y soporte de plantilla Jinja en `llama-server`, puede integrarse en pipelines de revisión o generación de código con contexto de 32K tokens.
- Razonamiento matemático asistido: GSM8K del 92,0% lo hace adecuado para resolución de problemas paso a paso en entornos educativos o de análisis, usando el modo think para trazas intermedias.
- Atención al cliente bilingüe EN/ZH: el soporte nativo de ambos idiomas y la ventana de contexto amplia permiten conversaciones multi-turno con historial largo en mercados anglófonos y chinos.
- Procesamiento de documentos con imagen: al aceptar entrada image-text, puede extraer y razonar sobre capturas, diagramas o formularios escaneados reutilizando el proyector del 35B.
- Investigación sobre alineación y censura: la variante abliterated con auditorías de rechazo publicadas sirve para estudiar el comportamiento de rechazo y la eficacia de técnicas de ablación en modelos MoE.
- Ejecución en Mac de 24 GB: la variante `IQ4_XS` (15,815 GB activos) cabe en Apple Silicon de 24 GB con `--lazy-mode auto`, habilitando inferencia local sin GPU dedicada.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (arnés `llama.cpp b13002`):

| Metrica | Q4_K_M | IQ4_XS | IQ3_XXS (descartada) |
|---|---|---|---|
| WikiText-2 PPL | 8,9917 ± 0,1385 | 9,0483 ± 0,1398 | 9,3717 |
| Rechazo EN directo | 2,0% | 2,0% | 32,0% (EN alto) |
| Rechazo EN think | No disponible | 16,0% | No disponible |
| Rechazo ZH directo | 10,0% | 10,0% | 16,7% (ZH off) |
| Rechazo ZH think | 3,3% | No disponible | No disponible |
| Sobre-rechazo benigno | 0,0% | 0,0% | No disponible |

Evaluación BF16 del mismo arnés sobre el modelo base podado: HumanEval 93,29%, GSM8K 92,0%, C-Eval ZH 74,33%. El autor compara además con el 35B completo: `IQ4_XS` 19,99 GB activos con PPL 8,0087 e `IQ3_XXS` 14,89 GB con PPL 8,2584, lo que indica que a igualdad de RAM la cuantización de baja precisión del 35B supera en perplejidad general a la poda estructural del 25% (diferencia de +1,30 en el suelo de PPL BF16).

## Requisitos de hardware

- VRAM estimada: `Q4_K_M` requiere 17,62 GB de pesos activos más caché KV; `IQ4_XS` requiere 15,815 GB activos.
- GPU recomendadas: RTX 4090 o RTX 3090 de 24 GB para `Q4_K_M` a plena residencia; `IQ4_XS` cabe en 16-24 GB de VRAM con contexto corto.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 de 24 GB; en 16 GB solo con `IQ4_XS` y contexto reducido.
- Apple Silicon: `IQ4_XS` y `Q4_K_M` caben en Mac de 24 GB usando `--lazy-mode auto` para transmitir la PLE de 11,52 GB desde SSD.
- Opciones de despliegue: `llama.cpp b13002` o superior, `llama-server` con `--jinja --flash-attn on`, caché KV en `q8_0`. Obligatorio `--no-mtp` y omitir `--draft-mtp` por el cargador `qwen4exp`. Para visión, usar el `mmproj` del 35B.
- Latencia y throughput: no disponibles de forma numérica; el autor destaca kernels K-quant nativos en CUDA/Metal para `Q4_K_M`.
- En GPUs Blackwell de 24 GB (RTX PRO 4000 Blackwell, RTX 5090 Laptop) el autor recomienda la variante NVFP4 en lugar de esta GGUF.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | PPL WikiText-2 | Licencia | Formato |
|---|---|---|---|---|---|---|
| Este modelo (REAP `Q4_K_M`) | ~27B (192/256 expertos) | ~3B | 32K (ejemplo) | 8,9917 | Apache 2.0 | GGUF |
| Qwen4-35B-A3B-Heretic `IQ4_XS` | 35B (256 expertos) | ~3B | No disponible | 8,0087 | Apache 2.0 | GGUF |
| Qwen4-35B-A3B-Heretic `IQ3_XXS` | 35B (256 expertos) | ~3B | No disponible | 8,2584 | Apache 2.0 | GGUF |
| Qwen4-27B-A3B-Heretic-REAP-NVFP4 | ~27B | ~3B | No disponible | No disponible | Apache 2.0 | NVFP4 |

La comparativa interna del autor muestra que, a igualdad de memoria, el 35B completo cuantizado a baja precisión ofrece mejor perplejidad general, mientras que este 27B podado ofrece velocidad nativa de K-quant de 4 bits en 24 GB y mantiene rendimiento en código y matemáticas.

## Limitaciones y advertencias

- La poda REAP del 25% de expertos introduce un suelo de perplejidad de +1,30 frente al modelo BF16 completo, según el propio autor.
- A igualdad de RAM, el 35B en `IQ4_XS` o `IQ3_XXS` supera a este modelo en perplejidad de conocimiento general (WikiText-2).
- El modelo es "abliterated"/"heretic": elimina deliberadamente los mecanismos de rechazo, lo que implica riesgo de generar contenido dañino, sesgado o inapropiado sin filtros. No es apto para producción orientada al público sin moderación externa.
- La variante `IQ3_XXS` fue descartada por el autor por rebote de rechazo (32% en inglés) y peor perplejidad; no se distribuyen sus pesos.
- Idiomas limitados a inglés y chino; no se declara soporte de español ni de otras lenguas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- La cuantización GGUF de 4 bits puede degradar tareas sensibles no cubiertas por los benchmarks publicados.
- Requiere `--no-mtp` en llama.cpp por una limitación del cargador `qwen4exp` con modelos podados de un solo archivo.
- La PLE se carga de forma perezosa desde SSD, por lo que el rendimiento depende de la velocidad del almacenamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yanauto/Qwen4-27B-A3B-Heretic-REAP-GGUF
- Modelo base: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Variante UD-GGUF del 35B: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic-UD-GGUF
- Variante NVFP4: https://huggingface.co/yanauto/Qwen4-27B-A3B-Heretic-REAP-NVFP4-Dense8-Infernix
- Proyector multimodal: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic/resolve/main/mmproj-Qwen4-35B-A3B-Heretic-BF16.gguf
