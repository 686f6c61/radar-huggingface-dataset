# Xylolabs/clef-flash-Tensix-BFP4

## Resumen

Clef-flash-Tensix-BFP4 es una cuantización del modelo Cloudflare/clef-flash realizada por Xylolabs para su ejecución en las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo base es un sistema de decisión y clasificación de texto que, en lugar de generar texto libre, evalúa un conjunto de opciones permitidas y devuelve una distribución de probabilidad sobre ellas en una única pasada forward. Esta variante cuantiza las proyecciones de atención, DeltaNet y MLP a formato block-floating-point bfloat4_b, manteniendo el resto de la red y la cabeza en bf16.

El interés de esta release es doble: por un lado, demuestra una ruta de despliegue de modelos de ~9.400 millones de parámetros en hardware Tensix con un coste de compresión de solo 0,0085 de divergencia KL media frente al backbone BF16 original; por otro, introduce una comparación explícita con una cuantización Q4_K_M de llama.cpp sobre el mismo modelo base (KL media de 0,00616), lo que permite situar la pérdida de calidad en un contexto conocido.

El modelo hereda la licencia Apache 2.0 del original y está pensado para cargas de trabajo de clasificación y decisión estructurada sobre registros de hasta 16.384 tokens, con soporte declarado de inglés y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atención y DeltaNet (modelo de decisión sobre opciones) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 16.384 tokens (rango evaluado en la comparación KL: 152 a 16.384) |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atención, DeltaNet y MLP; bf16 en backbone y cabeza; opción de empaquetado BFP8 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (indexado, con `quant4.json` y `pack_tensix.py` para empaquetado Tensix) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-flash combina capas de atención con capas DeltaNet, un mecanismo de atención lineal recurrente que reduce el coste de contexto largo frente a la atención cuadrática estándar. La cabeza del modelo no genera tokens: recibe un registro estructurado (estado más preguntas con opciones permitidas) y produce, para cada pregunta, una distribución softmax sobre las opciones válidas. Esta formulación convierte el problema en clasificación restringida y elimina la necesidad de decodificación autoregresiva.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. Lo que sí se documenta es el proceso de cuantización: Xylolabs aplica un esquema block-floating-point con GPTQ sobre las proyecciones de atención, DeltaNet y MLP, almacenando cada bloque con exponente compartido en formato bfloat4_b. El repositorio incluye scripts de empaquetado (`pack_tensix.py`) y verificación de rejilla (`verify_grid.py`) que permiten comprobar el round-trip de los pesos empaquetados contra los tensores originales.

## Capacidades

- Clasificación y decisión estructurada: evalúa todas las opciones permitidas de cada pregunta en una sola pasada forward y devuelve probabilidades por opción.
- Soporte de preguntas de tipo elección múltiple (`choice`) y de tipo booleano/sí-no (`noul`).
- Procesamiento de registros con estado estructurado (por ejemplo, facturas con campos de proveedor, importe, moneda y estado).
- Manejo de contextos largos de hasta 16.384 tokens, adecuado para registros con muchos campos o historiales extensos.
- Capacidades multilingües limitadas a inglés y coreano.
- No se documentan capacidades de generación de texto libre, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Validación de facturas y documentos financieros: el modelo recibe el estado estructurado de una factura y responde preguntas como si está pagada, vencida o en borrador, devolviendo probabilidades calibradas que permiten fijar umbrales de revisión manual.
- Enrutamiento de tickets de soporte: dado un registro con metadatos del ticket y un conjunto de categorías permitidas, el modelo asigna la categoría más probable sin generar texto, lo que simplifica la integración en pipelines existentes.
- Extracción de decisiones en formularios: para cada campo con opciones predefinidas, el modelo evalúa la opción correcta en una sola pasada, útil en procesos de digitalización con validación automática.
- Moderación y clasificación de contenido: con preguntas booleanas sobre políticas (por ejemplo, "¿el texto contiene lenguaje ofensivo?"), el modelo devuelve probabilidades que se pueden umbralizar según la política de la organización.
- Despliegue en hardware Tensix: al estar cuantizado a BFP4 para NPU Wormhole y Blackhole, es adecuado para inferencia en entornos con requisitos de eficiencia energética y sin GPU dedicada.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de calidad de BFP4 frente a Q4_K_M de llama.cpp sobre el mismo backbone, útil en equipos que calibran esquemas de compresión.
- Clasificación de documentos en coreano e inglés: el soporte bilingüe permite aplicar el mismo modelo a registros en ambos idiomas sin duplicar infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye una comparación de divergencia KL media frente al backbone BF16, calculada sobre 44 registros, 55 preguntas y 40 preguntas etiquetadas, con longitudes de 152 a 16.384 tokens:

| Variante | Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| Backbone BF16 y cabeza originales | BF16 | no disponible | 0 |
| Q4_K_M de llama.cpp (mismo base) | Q4_K_M | no disponible | 0,0061601562 |
| Esta release | BFP4 (atención, DeltaNet, MLP) | 9,12 | 0,0084616933 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio empaquetado ocupa 19,1 GB; el subdirectorio `bfp4/` empaquetado son 9,12 GB. La carga en GPU requiere Transformers 5.23.0 y PyTorch con CUDA.
- GPU recomendadas: no se especifican modelos concretos; por el tamaño del backbone en bf16 (~18,8 GB en pesos) se necesita al menos una GPU con 24 GB de VRAM para la variante completa, o una GPU de 16 GB si se usa el empaquetado BFP4.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (por ejemplo, RTX 3090/4090) para el formato BFP4 empaquetado; el backbone bf16 completo requiere más memoria.
- Despliegue en Tensix: soportado mediante TT-NN con `ttnn.bfloat4_b` o `ttnn.bfloat8_b`, layout TILE y memoria DRAM; se incluyen scripts de empaquetado y verificación.
- Opciones de despliegue adicionales: Transformers con código custom (`joint_schema_model`), y conversión documentada a Q4_K_M mediante llama.cpp sobre el mismo backbone.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clef-flash-Tensix-BFP4 | 9,41 B | 16.384 | BFP4 + bf16 | Apache 2.0 | Hugging Face |
| Cloudflare/clef-flash (base) | 9,41 B (no confirmado en la informacion) | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Misma base en Q4_K_M (llama.cpp) | 9,41 B | no disponible | Q4_K_M | Apache 2.0 (heredada) | Conversión propia |

No se dispone de información sobre otros modelos de decisión comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto libre: solo evalúa opciones predefinidas, por lo que no sirve para tareas generativas.
- La cuantización BFP4 introduce una divergencia KL media de 0,00846 frente al backbone BF16, superior a la de Q4_K_M (0,00616); en dominios sensibles conviene validar el impacto antes de producción.
- Idiomas soportados limitados a inglés y coreano; no se documenta rendimiento en castellano.
- No se documentan sesgos conocidos ni tasas de alucinación; al tratarse de clasificación restringida, el riesgo de alucinación es bajo, pero la calibración de probabilidades debe verificarse en el dominio de uso.
- El código de carga requiere `sys.path` manual y depende de Transformers 5.23.0, lo que puede complicar la integración en entornos con versiones fijadas.
- El despliegue en Tensix exige el stack TT-Metal/TT-NN y hardware Wormhole o Blackhole; no es portable a otras NPU sin conversión.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar `NOTICE` y `CODE_LICENSE` para los helpers de Xylolabs.
- La fecha de creación del repositorio (2026-11-13) y la actualización (2026-12-04) deben verificarse contra el estado real del proyecto antes de fijar una versión.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-flash-Tensix-BFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Repositorio de código (tensix-bfp-gptq v0.1.0): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix/blob/main/LICENSE
