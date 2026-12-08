# Synchopate/Qwen4-35B-A3B-Monza-RS-v3-NoEngram-GGUF

## Resumen

Synchopate Qwen4-35B-A3B Monza RS v3 NoEngram es un ajuste fino (post-entrenamiento) del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario Synchopate en formato GGUF. Se trata de una variante "trunk-only": elimina el tensor `per_layer_token_embd.weight` (la tabla PLE de n-gramas) para que el usuario pueda emparejarlo libremente con cualquier tabla PLE externa mediante el flag `--ple`. El modelo conserva los 911 tensores del trunk, incluyendo el módulo MTP NextN en `blk.40` procedente del checkpoint oficial del 7 de diciembre.

El modelo tiene 35.896.231.808 parámetros totales (aproximadamente 35,9 mil millones) y sigue la nomenclatura A3B, que indica una arquitectura de mezcla de expertos con unos 3 mil millones de parámetros activos por token. El ajuste está orientado a mejorar el razonamiento, el cumplimiento de instrucciones (IFEval) y el rendimiento en italiano, con evaluación ciega pre-registrada sobre 2.245 casos. La licencia es Apache 2.0.

La relevancia de esta ficha radica en su enfoque poco habitual: separa el trunk del modelo de la tabla de embeddings por capa, lo que permite despliegues con huella de disco reducida (desde 11,67 GB) y ejecución en CPU pura con velocidades declaradas de hasta 32,17 tok/s en la variante MaxQ-16GB. Está pensado para entornos con RAM limitada y para usuarios que quieran controlar por separado la calidad del trunk y de la tabla PLE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (nomenclatura A3B: ~3B parámetros activos), con módulo MTP NextN en `blk.40` |
| Parametros totales | 35.896.231.808 (~35,9B) |
| Parametros activos | ~3B (según nomenclatura A3B del modelo base; no se detalla el reparto exacto) |
| Longitud de contexto | 32.768 tokens en los comandos de ejemplo (`-c 32768`); no se confirma un máximo oficial distinto |
| Tipos de cuantizacion | Q8_0 (Q8-Smart), Q6_K (MaxQ-32GB), tipos ggml estándar hasta tipo 22 (MaxQ-16GB); tablas PLE externas en BF16, Q8_0, MXFP4 y SignedQ2_0 |
| Idiomas soportados | Inglés (en), italiano (it), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (trunk-only, 911 tensores; requiere `--ple` externo) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen4-35B-A3B, un transformer de mezcla de expertos con aproximadamente 35,9 mil millones de parámetros totales y unos 3 mil millones activos por token. La variante NoEngram elimina el tensor `per_layer_token_embd.weight` de forma `[128, 160003584]`, de modo que el trunk queda desacoplado y debe combinarse en tiempo de inferencia con una tabla PLE externa. El trunk conserva los 911 tensores originales y es bit-idéntico al de los builds autocontenidos del mismo autor, según declara la model card.

El post-entrenamiento se orienta a razonamiento, cumplimiento de instrucciones y dominio del italiano, con evaluación ciega pre-registrada (`LOCKED_BLIND`, n = 2.245) que compara el modelo ajustado contra el base en configuraciones Q8-Smart y BF16. Incluye el módulo MTP (multi-token prediction) NextN del checkpoint oficial `Qwen/Qwen4-35B-A3B@e45bb9529f2e`, que permite decodificación especulativa. La model card menciona además innovaciones de despliegue como RouteCrack 2.0 y SealKV (cuantización de caché KV `k4v2`), implementadas en el runtime llama-modchip v3.4.0. No se detalla la composición del dataset de ajuste ni el número de tokens de entrenamiento.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con modo de esfuerzo configurable (`effort=high` en las evaluaciones).
- Cumplimiento estricto de instrucciones verificables: evaluado con IFEval (501 prompts, 777 instrucciones).
- Generación de código: evaluado con HumanEval+ (140 casos), con 92,14% declarado.
- Razonamiento en italiano: evaluado con `italian_enterprise_blind` e `italian_primary_blind`.
- Soporte multilingüe limitado a inglés, italiano y categoría multilingüe genérica.
- Decodificación especulativa mediante MTP NextN (`--spec-type draft-mtp` o `routecrack2`).
- Emparejamiento con tablas PLE externas de distinta precisión (BF16, Q8_0, MXFP4, SignedQ2_0).
- Soporte opcional de visión mediante `--mmproj` con los ficheros `mmproj-Qwen4-35B-A3B-BF16.gguf` o `mmproj-Qwen4-35B-A3B-F16.gguf`.
- Inferencia en CPU pura con el runtime llama-modchip, además de llama.cpp estándar.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Despliegue en servidores con 16 GB de RAM: el fichero MaxQ-16GB (11,67 GB) más una tabla PLE SignedQ2_0 (5,76 GB) permite ejecutar el modelo completo en un equipo modesto, con 32,17 tok/s declarados en decodificación CPU.
- Estaciones de trabajo con 32 GB de RAM y 24 GB de VRAM: el fichero MaxQ-32GB (21,13 GB) con tabla PLE MXFP4 (10,88 GB) ofrece un equilibrio entre calidad y huella, con 25,77 tok/s en CPU.
- Servidores de 64 GB de RAM o alta VRAM: el fichero Q8-Smart (38,23 GB) con tabla PLE BF16 o Q8_0 maximiza la calidad del trunk, con 19,41 tok/s en CPU y +37,2% frente al base.
- Atención al cliente y asistentes en italiano: el ajuste mejora el rendimiento en `italian_enterprise_blind` de 72,56% a 82,93% y reduce truncamientos de 43 a 21, lo que lo hace adecuado para conversaciones multi-turno en ese idioma.
- Generación de código en pipelines internos: con 92,14% en HumanEval+ y sin truncamientos en los 140 casos evaluados, puede integrarse en herramientas de autocompletado o revisión de código.
- Cumplimiento de instrucciones estructuradas: el 79,44% estricto en IFEval lo hace útil para tareas de extracción, formateo y validación de salidas con formato fijo.
- Experimentación con arquitecturas PLE: al estar desacoplado el trunk, permite comparar tablas de n-gramas de distinta precisión sin reentrenar ni redescargar el modelo completo.
- Inferencia en CPU sin GPU: el runtime llama-modchip con RouteCrack 2.0 y SealKV permite servir el modelo en máquinas sin acelerador, útil para entornos air-gapped o de bajo coste.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (evaluación ciega pre-registrada, n = 2.245). No se han verificado de forma independiente.

| Benchmark | Base Q8-Smart | Monza RS v3 | Delta |
|---|---|---|---|
| `italian_enterprise_blind` (164) | 72,56% | 82,93% | +10,37 pp (McNemar p = 0,00049) |
| `ifeval_blind` (501 prompts / 777 instr.) | 73,85% | 79,44% estricto | +5,59 pp (p = 0,00417) |
| `humaneval_plus_blind` (140) | 90,71% | 92,14% | +1,43 pp |
| `italian_primary_blind` (1.350, 1 token) | 79,78% | 80,30% | +0,52 pp |
| Pooled generative (805) | 76,52% | 82,36% | +5,84 pp (p = 0,000027) |

Comparación adicional frente al base BF16 con `effort=low`: IFEval 76,45% (Monza +2,99 pp), HumanEval+ 91,43% (Monza +0,71 pp), pooled generativo 80,75% (Monza +1,61 pp).

Velocidad en CPU pura (llama-modchip v3.4.0, 3×256): 19,41 tok/s en Q8-Smart (+37,2% vs base), 25,77 tok/s en MaxQ-32GB y 32,17 tok/s en MaxQ-16GB. En la verificación en vivo del par MaxQ-16GB + PLE MXFP4 se declaran 25,16 tok/s de decodificación y 103,0 tok/s de prefill.

## Requisitos de hardware

- VRAM/RAM según fichero: MaxQ-16GB requiere 11,67 GB de disco para el trunk y al menos 5,76 GB adicionales para la tabla PLE SignedQ2_0; MaxQ-32GB requiere 21,13 GB más 10,88 GB de PLE MXFP4; Q8-Smart requiere 38,23 GB más 21,76 GB (Q8_0) o 40,96 GB (BF16) de PLE.
- GPU recomendadas: no especificadas por el autor. Por tamaño, un fichero MaxQ-16GB con PLE compacta puede caber en GPUs de 24 GB (RTX 4090, A10G); Q8-Smart con PLE BF16 requiere aproximadamente 79 GB, lo que exige A100 80 GB o H100.
- Consumer GPU: sí, con la variante MaxQ-16GB y PLE MXFP4 o SignedQ2_0 en GPUs de 12-16 GB de VRAM, o en CPU con 16 GB de RAM.
- Opciones de despliegue: llama.cpp estándar (b12981 o superior) con `--ple`, llama-server, y el runtime propietario del autor llama-modchip v3.4.0 (build AVX-512 para Linux x86_64) con RouteCrack 2.0 y SealKV. La model card remite a un repositorio hermano para builds de un solo fichero compatibles con LM Studio y Ollama.
- Latencia y throughput: 19,41-32,17 tok/s en decodificación CPU según cuantización; 103,0 tok/s de prefill declarados en la verificación con MaxQ-16GB + PLE MXFP4. No se publican cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Synchopate Qwen4-35B-A3B Monza RS v3 NoEngram | 35,9B (~3B activos) | 32.768 | Apache 2.0 | GGUF trunk-only | Requiere PLE externa; ajuste en italiano e IFEval |
| Qwen/Qwen4-35B-A3B (base) | 35,9B (~3B activos) | no disponible | Apache 2.0 | safetensors, GGUF | Modelo de referencia sin ajuste; sirve como baseline en los benchmarks del autor |
| Synchopate Qwen4-35B-A3B Monza RS v3 (single-file) | 35,9B (~3B activos) | 32.768 | Apache 2.0 | GGUF autocontenido | Mismo trunk con PLE embebida; compatible con LM Studio y Ollama sin flag `--ple` |
| ISTA-DASLab Qwen4-35B-A3B-GSQ-RCO-GGUF | 35,9B | no disponible | no disponible | GGUF (tablas n-gram) | Fuente de tablas PLE BF16 y Q8_0 compatibles |

No se dispone de comparaciones con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo no es autocontenido: sin una tabla PLE externa válida (`per_layer_token_embd.weight` con forma `[128, 160003584]`) no puede ejecutarse. Es un requisito operativo, no opcional.
- Los benchmarks son declarados por el autor y no se han verificado de forma independiente; la evaluación es ciega pero interna.
- El autor reconoce 3 casos de 164 con salida CJK visible en `italian_enterprise_blind`, lo que indica contaminación lingüística residual.
- El ajuste está centrado en inglés e italiano; el rendimiento en castellano u otros idiomas no está evaluado.
- Riesgo de alucinación inherente a modelos de 35B sin verificación factual documentada; no se publican tasas de alucinación.
- El runtime llama-modchip v3.4.0 es una implementación del autor, no upstream; su mantenimiento y compatibilidad futura no están garantizados.
- El uso de `--spec-type routecrack2` y `--sealkv` está ligado a ese runtime concreto y no funciona en llama.cpp estándar.
- La licencia Apache 2.0 permite uso comercial, pero la model card no incluye cláusulas adicionales sobre responsabilidad por el ajuste.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopción ni de validación por terceros.
- El tamaño del repositorio (71,0 GB) implica descargas largas y requisitos de almacenamiento considerables si se quieren todas las variantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Synchopate/Qwen4-35B-A3B-Monza-RS-v3-NoEngram-GGUF
- Repositorio hermano con builds de un solo fichero: https://huggingface.co/Synchopate/Qwen4-35B-A3B-Monza-RS-v3-GGUF
- Tablas PLE compactas (MXFP4, SignedQ2_0) y mmproj: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-GGUF
- Tablas PLE BF16 y Q8_0: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/tree/main/ngram
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del checkpoint base citado: `Qwen/Qwen4-35B-A3B@e45bb9529f2e`
