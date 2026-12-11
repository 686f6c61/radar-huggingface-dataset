# stratosphericus/Qwen4-35B-A3B-BadApple-Weights

## Resumen

Qwen4-35B-A3B-BadApple-Weights es una modificación experimental del modelo Qwen4-35B-A3B publicada por el usuario stratosphericus en Hugging Face. No se trata de un fine-tuning convencional orientado a mejorar capacidades, sino de una intervención sobre los pesos que codifica los 6570 fotogramas del vídeo musical *Bad Apple!!* dentro de los tensores bf16 de 40 de los 10.240 expertos enrutados del modelo base. La propuesta es artística y de investigación: demuestra que es posible almacenar datos visuales arbitrarios en los pesos de un MoE sin degradar de forma apreciable su comportamiento conversacional.

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de la familia Qwen4 con 35 mil millones de parámetros nominales y aproximadamente 3 mil millones activos por token. La intervención de stratosphericus selecciona un experto por capa (el de menor peso de enrutamiento según calibración), escribe los fotogramas como bloques de 90×120 píxeles en la proyección `gate_up_proj`, anula la `down_proj` del experto y ajusta la fila del router para que ese experto no sea seleccionado. El resto de los pesos permanece byte a byte idéntico a los oficiales.

La relevancia es doble: por un lado, es una pieza de arte generativo y de esteganografía en pesos de modelos; por otro, constituye una demostración técnica reproducible de que se pueden modificar expertos concretos de un MoE con impacto nulo en la inferencia, algo útil para estudiar robustez, auditoría de pesos y técnicas de edición quirúrgica de modelos. El repositorio incluye scripts de parcheo, visualización y evaluación, además de un parche de ~170 MB que evita descargar los 113,8 GB completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4MoeForConditionalGeneration) |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | no disponible (el nombre comercial indica 3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; no se documentan cuantizaciones GGUF/AWQ/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards), parche adicional en safetensors (~170 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con capas de mezcla de expertos en el bloque MLP, con 10.240 expertos enrutados distribuidos en 40 capas (256 expertos por capa según los índices del layout). Cada experto contiene proyecciones `gate_up_proj` y `down_proj`, y un router (`mlp.gate.weight`) selecciona los expertos activos por token. El modelo base se distribuye en 33 shards safetensors y se carga con `transformers==5.26.0` mediante la clase `Qwen4MoeForConditionalGeneration`; también admite el pipeline `image-text-to-text`.

No hay entrenamiento adicional en este repositorio: la modificación es puramente quirúrgica sobre los pesos del checkpoint oficial (commit `c93e56b`). Se eligieron 40 expertos, uno por capa, tomando en cada capa el de menor peso total de enrutamiento medido con texto de calibración. En cada experto se escribieron los fotogramas como `amp × (2·gray/255 − 1)`, donde `amp` es 4 veces la desviación típica del slab original; cada fotograma ocupa un bloque de 90×120 dentro de una rejilla de 17×11 bloques, con unas 164 imágenes por capa. La `down_proj` del experto se pone a cero y la fila del router se fija a la dirección media de enrutamiento negada, de modo que el experto nunca se selecciona. Los 23 de 33 shards afectados conservan su estructura y el resto de tensores son idénticos byte a byte, con hashes SHA-256 documentados en `ba1/layout.json`.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento image-text-to-text según el pipeline declarado en Hugging Face.
- Almacenamiento y recuperación de los 6570 fotogramas de *Bad Apple!!* directamente desde los tensores bf16 mediante `safe_open(...).get_slice(...)` e `imshow`.
- Carga estándar con `from_pretrained` y uso conversacional normal pese a la modificación.
- Aplicación de parche sobre un checkout oficial mediante `ba1/apply_ba1_patch.py` con verificación SHA-256.
- Reconstrucción bit a bit del parche desde los pesos oficiales y `frames_120x90.npz`.
- Conteo de impactos en los expertos modificados durante chat y evaluación (`chat_demo.py`).
- No se documentan capacidades adicionales específicas (tool calling, agentes, thinking mode) más allá de las del modelo base, que no se detallan en la información disponible.

## Casos de uso

- Arte generativo y esteganografía en pesos: incrustar vídeo o imágenes en tensores de un MoE y recuperarlos con `safetensors` e `imshow`, útil para exposiciones, demos y publicaciones sobre arte computacional.
- Investigación en edición quirúrgica de modelos: estudiar cómo modificar expertos concretos de un MoE sin alterar la salida global, con métricas reproducibles de perplejidad y acuerdo de siguiente token.
- Auditoría y verificación de integridad de pesos: usar los hashes SHA-256 y el parche de 170 MB para comprobar que un checkpoint oficial coincide con el modificado y detectar alteraciones.
- Educación sobre arquitecturas MoE: visualizar la estructura interna de expertos y routers leyendo slices concretos de los tensores, con coordenadas documentadas por capa y experto.
- Benchmarking de robustez frente a perturbaciones: comparar el comportamiento del modelo original y el modificado con WikiText-2 y MMLU para cuantificar el impacto de intervenciones localizadas.
- Distribución eficiente de variantes: aplicar el parche sobre un checkout local en lugar de descargar 113,8 GB, útil en entornos con ancho de banda limitado o para replicar el experimento en clústeres.
- Demostración de técnicas de *weight visualization*: generar hojas de contactos de fotogramas (`--sheet 48`) y explorar la relación entre parámetros y píxeles en un modelo de gran tamaño.

## Benchmarks y rendimiento

| Metrica | Original | Este modelo |
|---|---|---|
| Perplejidad WikiText-2 (12.288 tokens) | 8,639 | 8,622 |
| MMLU (400 preguntas aleatorias) | 80,75 % | 80,75 % |
| Respuestas idénticas en MMLU | — | 97,5 % |
| Acuerdo de siguiente token (greedy) | — | 96,2 % |
| Veces que se enrutó a los 40 expertos modificados (evaluación + chat) | — | 0 |
| Error de lectura de fotogramas (redondeo bf16) | — | ≤ 0,24 % |

No se han publicado resultados adicionales de benchmarks (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 70 GB según la model card (coherente con 56,8 mil millones de parámetros en bf16 más overhead).
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con `device_map="auto"`.
- No cabe en GPU de consumo individual (RTX 4090 24 GB, RTX 3090 24 GB) en BF16; requeriría cuantización, no documentada en el repositorio.
- Opciones de despliegue: `transformers==5.26.0` con `Qwen4MoeForConditionalGeneration`; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Endpoints. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Para solo visualizar fotogramas basta con `safetensors`, `torch`, `matplotlib` y `huggingface_hub`, descargando únicamente el shard necesario o el parche de ~170 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | no disponible | Apache-2.0 | Hugging Face | Modelo original sin modificar; referencia de comportamiento |
| Qwen4-35B-A3B-BadApple-Weights | 56,8B en safetensors | no disponible | Apache-2.0 | Hugging Face | Modificación artística con 40 expertos alterados |
| Otros modelos de la familia Qwen4 | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información |

No se dispone de información suficiente para comparar con alternativas de otros fabricantes en la misma categoría (MoE de ~35B con ~3B activos).

## Limitaciones y advertencias

- Los 40 expertos modificados tienen `down_proj` a cero y router anulado; si un cambio en el tokenizador, en la versión de `transformers` o en el enrutamiento provocase su activación, la salida podría degradarse de forma imprevisible.
- El error de lectura de fotogramas por redondeo bf16 es de hasta 0,24 %, por lo que la recuperación no es exacta bit a bit.
- Los fotogramas de *Bad Apple!!* se incluyen para uso fan y de investigación no comercial; la licencia Apache-2.0 del repositorio no cubre necesariamente el material audiovisual de terceros (Alstroemeria Records, PV de あにら).
- Requiere `transformers==5.26.0`; versiones distintas pueden no cargar el modelo o cambiar el comportamiento del router.
- El consumo de memoria en BF16 (~70 GB) limita el despliegue a hardware de gama alta o a configuraciones multi-GPU.
- No se documentan idiomas soportados ni evaluación multilingüe específica.
- No hay datos publicados sobre sesgos, alucinación o robustez en producción más allá de los benchmarks incluidos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- La modificación se realizó sobre el commit `c93e56b`; checkpoints oficiales posteriores pueden no ser compatibles con el parche sin verificación SHA-256.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stratosphericus/Qwen4-35B-A3B-BadApple-Weights
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Vídeo en Bilibili: https://www.bilibili.com/video/BV1Q3CnzqEoi/
- Datos de reproducción en Kaggle: https://www.kaggle.com/datasets/yaoli202420700/ba1-render-inputs
