# Xylolabs/clef-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Clef para Tenstorrent Tensix es una versión cuantizada del modelo Cloudflare/clef, publicada por Xylolabs. No es un modelo generativo de texto al uso, sino un modelo de decisión orientado a clasificación: recibe un estado estructurado (por ejemplo, los datos de una factura en JSON) y un conjunto de preguntas tipadas con opciones cerradas, y devuelve distribuciones de probabilidad sobre las opciones permitidas para cada pregunta. El pipeline declarado en Hugging Face es text-classification.

La aportación principal de esta release es el formato de pesos: las proyecciones del bloque MLP se almacenan en bfloat4_b (block floating point de 4 bits), mientras que la atención y las capas DeltaNet se mantienen en bfloat8_b y el resto de parámetros en bf16. Esto está pensado para ejecutarse en las NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante tt-metal y TT-NN, con un empaquetado en 23,59 GB frente a los 55 GB del repositorio completo.

El modelo base Cloudflare/clef tiene 27.356.728.560 parámetros según los safetensors publicados, lo que lo sitúa en la categoría de modelos densos de decenas de miles de millones de parámetros, aunque su función sea la clasificación estructurada y no la generación libre. La licencia es Apache 2.0 tanto para los pesos como para el código auxiliar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atención y DeltaNet; el modelo base Cloudflare/clef incluye un backbone de lenguaje y una cabeza de decisión sobre esquema conjunto (joint schema) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible de forma explícita; los registros de evaluación cubren de 152 a 16.384 tokens |
| Tipos de cuantizacion | MLP en bfloat4_b (BFP4); atención y DeltaNet en bfloat8_b (BFP8); resto en bf16; opción de empaquetado completo en BFP8 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (indexados con model.safetensors.index.json y metadatos de cuantización en quant4.json); empaquetado específico para TT-NN |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef combina un backbone de lenguaje con capas de atención clásica y capas DeltaNet, y añade una cabeza que opera sobre un esquema conjunto de estado y preguntas. La entrada se codifica con un procesador específico (`encode_record`) que separa el estado estructurado de las preguntas tipadas (choice, noul, etc.), y la salida son logits por pregunta y opción, normalizados con softmax para obtener probabilidades. La release de Xylolabs no reentrena el modelo: aplica cuantización de punto flotante por bloques (block floating point, BFP) sobre las proyecciones del backbone, con GPTQ para las capas MLP en BFP4.

La innovación técnica destacable es el formato de cuantización nativo de Tensix. Las matrices se almacenan en layout [in, out] de TT-NN y se cargan directamente como tensores bfloat4_b o bfloat8_b en DRAM del dispositivo. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar el round-trip de los valores, y una métrica de calidad: la divergencia KL media frente a BF16 es de 0,0093908380 sobre 44 registros, 55 preguntas y 40 preguntas etiquetadas, con longitudes de 152 a 16.384 tokens. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación estructurada: dado un estado (por ejemplo, un JSON de factura) y preguntas con opciones cerradas, devuelve probabilidades por opción.
- Preguntas de tipo choice (selección entre criterios definidos) y noul (preguntas de sí/no o de opción única).
- Manejo de contextos largos: los registros evaluados llegan hasta 16.384 tokens.
- Multilingüe limitado a inglés y coreano según la model card.
- Ejecución en NPU Tensix (Wormhole, Blackhole) mediante TT-NN, además de inferencia en CUDA con Transformers 5.23.0 y PyTorch.
- No se declaran capacidades de generación libre de texto, tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Validación de facturas y documentos financieros: el modelo recibe el estado extraído de una factura (proveedor, importe, moneda, estado) y responde preguntas tipadas como "¿está vencida?" o "¿supera los 1000 USD?", devolviendo probabilidades calibradas que permiten fijar umbrales de automatización.
- Triaje documental en pipelines de back office: clasificar registros estructurados en categorías cerradas (pagado, vencido, borrador) con una sola pasada y sin generación de texto, lo que reduce latencia y coste frente a un LLM generativo.
- Enrutamiento de decisiones con opciones restringidas: cuando el conjunto de respuestas posibles es finito y conocido, el modelo evita respuestas fuera de catálogo, algo útil en sistemas de compliance y revisión normativa.
- Despliegue en hardware Tenstorrent: en entornos con NPU Wormhole o Blackhole, el formato BFP4/BFP8 permite servir el modelo en DRAM del dispositivo con 23,59 GB empaquetados, reduciendo el coste energético frente a GPU.
- Extracción de señales en coreano e inglés: clasificación de estados y preguntas en ambos idiomas para mercados de Corea del Sur y anglófonos.
- Evaluación de calidad de datos estructurados: usar las distribuciones de probabilidad como señal de confianza para detectar registros ambiguos o inconsistentes antes de procesos downstream.
- Investigación en cuantización BFP: el repositorio sirve como referencia reproducible para medir el impacto de BFP4 en MLP frente a BF16 mediante la KL media publicada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL media frente a BF16 (BFP4) | 0,0093908380 |
| Registros evaluados | 44 |
| Preguntas evaluadas | 55 |
| Preguntas etiquetadas | 40 |
| Rango de longitud | 152 a 16.384 tokens |
| Tamano empaquetado (BFP4) | 23,59 GB |
| Tamano del repositorio completo | 55,0 GB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La comparación completa con variantes rivales se remite a BENCHMARKS.md del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en CUDA: el repositorio completo ocupa 55,0 GB; la variante BFP4 empaquetada son 23,59 GB, por lo que se necesita al menos una GPU con 24 GB para la variante cuantizada y alrededor de 56 GB o más para los pesos sin empaquetar.
- GPU recomendadas: A100 40/80 GB, H100, o RTX 4090 (24 GB) para la variante BFP4; no se garantiza que quepa en GPUs consumer de 16 GB.
- NPU Tenstorrent: Wormhole y Blackhole con tt-metal y TT-NN; el formato de pesos está pensado para cargarse directamente en DRAM del dispositivo.
- Opciones de despliegue: Transformers 5.23.0 con PyTorch y CUDA (código custom `joint_schema_model`), o TT-NN para Tensix. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clef-Tenstorrent-Tensix-BFP4-MLP | 27,36 B | hasta 16.384 tokens en evaluacion | Clasificacion estructurada cuantizada para Tensix | Apache 2.0 | Hugging Face |
| Cloudflare/clef (base) | 27,36 B | no disponible | Clasificacion estructurada en BF16 | Apache 2.0 | Hugging Face |
| LLM generativos de ~27 B (familia no especificada) | ~27 B | variable | Generacion libre | variable | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada; la comparación cuantitativa publicada se limita a la KL frente a BF16 dentro de la propia familia de cuantizaciones.

## Limitaciones y advertencias

- El modelo no es generativo: solo responde a preguntas tipadas con opciones predefinidas; no sirve para chat abierto ni para tareas fuera de su esquema.
- Idiomas limitados a inglés y coreano; el rendimiento en otros idiomas no está documentado.
- La cuantización BFP4 introduce una divergencia medible frente a BF16 (KL media 0,0094); en dominios con márgenes de decisión muy ajustados puede ser necesario validar umbrales.
- Riesgo de alucinación estructural: al devolver probabilidades sobre opciones cerradas, el fallo se manifiesta como una opción incorrecta con alta confianza, no como texto inventado; conviene calibrar y monitorizar.
- No se documentan sesgos demográficos, lingüísticos ni de dominio en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios (NOTICE) y la atribución al modelo base Cloudflare/clef.
- Requiere código custom (`joint_schema_model`, `encode_record`, `collate_records`) y Transformers 5.23.0; no es un pipeline estándar de `transformers`.
- El soporte en Tensix depende de tt-metal y TT-NN; la verificación de round-trip es responsabilidad del usuario mediante `verify_grid.py`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Cloudflare/clef
- Repositorio de código tensix-bfp-gptq v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks del repositorio: BENCHMARKS.md (incluido en el repo de Hugging Face)
- Licencia: https://huggingface.co/Xylolabs/clef-Tenstorrent-Tensix/blob/main/LICENSE
