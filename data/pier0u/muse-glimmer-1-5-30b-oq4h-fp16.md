# pier0u/Muse-Glimmer-1.5-30B-oQ4h-fp16

## Resumen

Muse-Glimmer-1.5-30B-oQ4h-fp16 es una cuantización comunitaria de tipo trellis oQh (nivel 4, oQ4h) del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario pier0u en Hugging Face. El paquete reduce el modelo original en BF16 (12 shards, 59,58 GB y 1 436 tensores) a unos 22,7 GiB en disco repartidos en 5 shards, con precisión mixta: los 416 lineales del decodificador van en códigos trellis oQ4h (aproximadamente 4,7 bits por peso), el `lm_head` en affine de 6 bits, los embeddings en affine de 5 bits y la torre de visión, el adaptador y la proyección en float32 sin cuantizar.

La particularidad de esta variante frente a su hermana `Muse-Glimmer-1.5-30B-oQ4h` es que todos los tensores no cuantizados se almacenan en float16 en lugar de bfloat16, lo que elimina estructuralmente el fallo de desbordamiento en fp16 que afecta a la torre de visión cuando se activa el recast de bfloat16 a float16 en oMLX. El paquete está orientado exclusivamente a Apple Silicon: los kernels trellis oQh son Metal y no funcionan en llama.cpp ni en máquinas con CUDA.

El interés de esta ficha radica en que documenta una cuantización de un modelo de 30B con capacidad de visión ejecutable en un Mac de memoria unificada alta, aunque con requisitos estrictos de versión del motor de inferencia y sin resultados de benchmarks publicados por el autor de la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con backbone de atención con compuerta (gated attention) y torre de visión ViT de 50 capas; 52 capas en el decodificador con 8 proyecciones cuantizadas por capa |
| Parametros totales | 30B (según el nombre del modelo base; no se detalla el desglose entre visión y lenguaje) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQh trellis v2, nivel 4 (oQ4h), grupo con escalas, rotaciones Hadamard, calibrado con imatrix (`oqe_code_multilingual`, 128 muestras × 512 tokens); `lm_head` en affine de 6 bits; `embed_tokens` en affine de 5 bits; torre de visión sin cuantizar en float32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del modelo base, verificada frente al repositorio de origen) |
| Formato de pesos | safetensors, 5 shards, 2 688 tensores, 24,4 GB de tamaño de repositorio (22,7 GiB en disco); librería MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer denso con atención con compuerta en el decodificador y una torre de visión integrada; el pipeline declarado es image-text-to-text. La cuantización se aplica a 416 lineales (8 proyecciones × 52 capas) con roles de productor oQh: `self_attn.{q,k,v}_proj` y la compuerta `self_attn.gate_proj` leen la entrada pre-atención con un vector de signo compartido, `self_attn.o_proj` y `mlp.down_proj` usan rol propio y `mlp.{gate,up}_proj` leen el residual posterior a la atención. La torre de visión, el adaptador y la proyección quedan fuera de la cuantización y se guardan en float32, mientras que las normas y otros passthroughs se guardan en float16.

La cuantización se construyó con el cuantizador oQh de oMLX a partir de la revisión `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa` del modelo base, mediante `quantize_oq_streaming(hadamard=True, oq_level=4, dtype="float16", stream_calibration=True)`, en un Apple M2 Max de 96 GiB con macOS. El proceso completo tardó 17,8 horas, dominadas por la codificación trellis. No se describe en la información disponible el entrenamiento del modelo base original (datos, número de tokens, uso de RLHF o DPO). Es una compilación comunitaria independiente, no un lanzamiento oficial de Meta; los códigos trellis no son idénticos a los de la variante en bfloat16 por falta de reproducibilidad bit a bit de la búsqueda trellis en GPU, aunque las escalas por fila y los embeddings sí coinciden.

## Capacidades

- Generación de texto conversacional y respuesta multimodal a partir de imágenes (pipeline image-text-to-text).
- Reconocimiento óptico de texto y comprensión de forma y color en imágenes, verificado en el paquete con OCR exacto ("NORD 42") y preguntas de forma y color.
- Comprensión de texto e imagen de forma conjunta mediante torre de visión ViT de 50 capas en float32 sin cuantizar.
- Soporte de razonamiento multi-turno y formato conversacional, según las etiquetas del repositorio.
- Capacidades multilingües: no disponibles explícitamente; la calibración imatrix usada menciona un conjunto de código multilingüe, pero no se detalla el soporte de idiomas.
- Tool calling y function calling: no disponible.
- Modo de razonamiento extendido (etiquetas think) y rutas especulativas: el paquete no incluye tensores MTP; la decodificación especulativa requiere un drafter DFlash-2 separado (`-assistant`) de Meta.
- Capacidades de audio: no disponible.

## Casos de uso

- OCR y extracción estructurada en macOS: el paquete conserva la torre de visión en float32 y el procesamiento multimodal, lo que permite extraer texto de capturas, facturas o documentos en un flujo local con MLX sin depender de APIs externas; el autor verificó OCR exacto.
- Asistente de escritorio multimodal en Apple Silicon: con 23,9 GiB residentes estimados al cargar, cabe en un Mac con memoria unificada alta (como el M2 Max de 96 GiB empleado en la construcción), permitiendo conversaciones texto-imagen completamente locales sin GPU dedicada.
- Clasificación y descripción de imágenes en pipelines internos: la proyección y el adaptador en float32 evitan el degradado del modo de fallo fp16 en la torre de visión, haciendo fiable la respuesta ante consultas de forma, color y texto en imagen.
- Investigación sobre cuantización trellis en Mac: el paquete sirve como referencia reproducible de un esquema oQh v2 de nivel 4 con precisión mixta, útil para estudiar la degradación de calidad frente al modelo BF16 de 59,58 GB.
- Evaluación de modelos cuantizados antes de desplegar variantes en bfloat16: el autor lo describe como neutral en rendimiento respecto a la variante bf16 dentro de la varianza entre ejecuciones, por lo que es apropiado para validar prompts y calidad percibida antes de elegir formato.
- Prototipado conversacional con contexto de imágenes en equipos sin NVIDIA: al funcionar solo con kernels Metal, cubre el caso de desarrolladores que no tienen acceso a CUDA y quieren probar un VLM de 30B localmente.
- Pruebas de comparación con la variante bf16 para diagnosticar el fallo de visión por recast a fp16 (issue de jundot/omlx#6967): el paquete carece de tensores bfloat16, de modo que permite aislar ese modo de fallo en experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que la calidad se establece mediante una suite de pruebas (probe suite) y la KL publicada del nivel oQh, no mediante igualdad byte a byte con la variante bf16; no se proporcionan cifras de MMLU, HumanEval, GSM8K ni de métricas equivalentes.

## Requisitos de hardware

- VRAM/memoria estimada: 23,9 GiB residentes estimados al cargar por el servidor, aunque el log de carga reporta unos 28,9 GB reales frente a la estimación (patrón de +5 GB, posible reserva parcial de KV sin explicar en la información disponible). En disco ocupa 22,7 GiB en 5 shards.
- Plataforma: solo macOS con Apple Silicon; los kernels trellis oQh son Metal y el paquete no funciona en llama.cpp ni en máquinas con CUDA.
- GPU recomendadas: el paquete se construyó en un Apple M2 Max de 96 GiB; no hay datos de otros equipos.
- Cabe en GPU de consumo: no está pensado para GPU NVIDIA; en Apple Silicon requiere memoria unificada considerable (el autor advierte que construir un nuevo paquete de esta familia en Mac de 96 GiB o menos exige la ruta de calibración en streaming, pero servir el paquete preconstruido no lo requiere).
- Opciones de despliegue: exclusivamente oMLX con registro de `muse_glimmer` para oQh trellis v2. Las versiones estándar de oMLX hasta v0.8.10.dev1 incluida no lo contienen y rechazan cargar el paquete; hace falta el PR #6999 (head `4941309f`) o una compilación con ese registro aplicado. No compatible con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor indica que el paquete es neutral en rendimiento frente a la variante bf16 dentro de la varianza entre ejecuciones, sin cifras concretas.
- Aviso de carga: se recomienda dejar desactivada la opción `activation_fp16_enabled` de oMLX; con ella activada el motor registra "activation dtype: no bfloat16 leaves; nothing to recast", porque no hay tensores bfloat16 que convertir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-oQ4h-fp16 (este) | 30B | No disponible | oQh trellis v2 nivel 4, visión en float32, otros no cuantizados en float16 | Apache-2.0 | Solo Apple Silicon (oMLX + PR #6999) | 22,7 GiB en disco; visión inmune al recast fp16 |
| Muse-Glimmer-1.5-30B-oQ4h | 30B | No disponible | oQh trellis v2 nivel 4, no cuantizados en bfloat16 | Apache-2.0 | Solo Apple Silicon (mismo requisito) | Hermana en bf16; mismos códigos trellis no idénticos; susceptible al fallo de visión con recast fp16 activado |
| Muse-Glimmer-1.5-30B (BF16 original) | 30B | No disponible | BF16, 12 shards, 59,58 GB | Apache-2.0 | No especificada | Fuente de la cuantización; revisión `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa` |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No hay información proporcionada sobre alternativas de la misma categoría |

## Limitaciones y advertencias

- Restricción de plataforma: exclusivo de Apple Silicon por los kernels Metal trellis; inutilizable en CUDA, llama.cpp u Ollama.
- Requisito de versión: las distribuciones estándar de oMLX hasta v0.8.10.dev1 incluida rechazan cargar el paquete; hace falta el PR #6999 o una compilación equivalente.
- Reproducibilidad: los códigos trellis y el `lm_head` difieren a nivel de byte respecto a la variante bf16 hermana; no se puede asumir equivalencia exacta.
- Memoria: la estimación de 23,9 GiB residentes no coincide con los ~28,9 GB observados en el log de carga (diferencia de unos 5 GB de causa no explicada en la información disponible).
- Licencia: Apache-2.0 heredada del modelo base; los términos del modelo subyacente deben revisarse en el repositorio original de Meta, aunque se verificó la herencia frente a la fuente.
- Idiomas: no se detalla el soporte multilingüe; no asumir cobertura de idiomas concretos sin pruebas.
- Tool calling y modo de razonamiento extendido: no documentados para este paquete; el paquete no incluye tensores MTP y la decodificación especulativa requiere un drafter DFlash-2 separado.
- Sesgos y alucinación: no se documentan sesgos conocidos ni tasas de alucinación en la información disponible; como en todo VLM cuantizado, conviene validar con la suite de pruebas antes de producción.
- Contexto: no se especifica la longitud máxima de ventana, lo que impide planificar cargas de contexto largo.
- Es una cuantización comunitaria, no un lanzamiento oficial de Meta; no debe presentarse como tal.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/pier0u/Muse-Glimmer-1.5-30B-oQ4h-fp16
- Variante hermana en bf16: https://huggingface.co/pier0u/Muse-Glimmer-1.5-30B-oQ4h
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- PR de soporte oQh para muse_glimmer en oMLX: https://github.com/jundot/omlx/pull/6999
- Issue del fallo de visión por recast fp16: https://github.com/jundot/omlx/issues/6967
- PR de corrección de visión en bf16: https://github.com/jundot/omlx/pull/7097
