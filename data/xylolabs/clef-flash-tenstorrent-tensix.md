# Xylolabs/clef-flash-Tenstorrent-Tensix

## Resumen

Clef-Flash para Tenstorrent Tensix es una versión cuantizada del modelo Cloudflare/clef-flash, adaptada por Xylolabs para ejecutarse en las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo de generación de texto, sino de un modelo de decisión orientado a clasificación: recibe un estado estructurado (por ejemplo, datos de una factura) y un conjunto de preguntas con opciones predefinidas, y devuelve distribuciones de probabilidad sobre las opciones permitidas para cada pregunta en una única pasada forward.

La relevancia de esta ficha reside en su doble naturaleza: por un lado, demuestra un flujo de cuantización a punto flotante en bloque (BFP4) específicamente diseñado para el hardware Tensix, con pesos empaquetados en formato `bfloat4_b` y utilidades de verificación incluidas; por otro lado, ofrece una alternativa de bajo coste computacional para tareas de clasificación y decisión estructurada, con un tamaño de repositorio de 19,1 GB y una carpeta cuantizada `bfp4/` de 9,12 GB empaquetados.

El modelo base, Cloudflare/clef-flash, no publica en la información disponible detalles sobre su arquitectura interna (número de parámetros, longitud de contexto exacta o composición del dataset), por lo que varios campos de esta ficha se marcan como "no disponible". Los idiomas declarados son inglés y coreano, y la licencia es Apache 2.0 tanto para los pesos como para el código auxiliar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atención, DeltaNet y MLP (según nomenclatura de la model card); arquitectura exacta del backbone no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los registros de evaluación cubren de 152 a 16.384 tokens) |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en atención, DeltaNet y MLP; resto en BF16. Opción de empaquetado en BFP8 (`bfloat8_b`) |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con índice `model.safetensors.index.json`), formato empaquetado Tensix (`pack_tensix.py`), código custom (`joint_schema_model`) |

## Arquitectura y entrenamiento

La model card describe el modelo como una combinación de capas de atención, capas DeltaNet y bloques MLP. La cuantización aplicada por Xylolabs convierte las proyecciones del backbone (atención, DeltaNet y MLP) a punto flotante en bloque de 4 bits (`bfloat4_b`), mientras que el resto de componentes permanece en BF16. Esta decisión reduce el tamaño empaquetado a 9,12 GB frente al backbone BF16 original, con una divergencia media de KL de 0,0084616933 respecto a BF16, medida sobre 44 registros, 55 preguntas y 40 preguntas etiquetadas con longitudes entre 152 y 16.384 tokens.

Como referencia, la model card incluye una comparación con un backbone llama.cpp Q4_K_M del mismo modelo base (con cabeza BF16 y tabla léxica original), que obtiene una KL media de 0,0061601562. Es decir, la cuantización BFP4 para Tensix queda ligeramente por encima en divergencia, pero dentro del mismo orden de magnitud. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO. La innovación técnica destacable es el pipeline de cuantización BFP específico para Tensix, con scripts de empaquetado (`pack_tensix.py`) y verificación (`verify_grid.py`) publicados bajo licencia Apache 2.0.

## Capacidades

- Clasificación y decisión estructurada: evalúa cada opción permitida de una pregunta en una sola pasada forward y devuelve logits por opción.
- Soporte de preguntas de tipo elección múltiple (`choice`) y de tipo booleano/no-umbral (`noul`, según el ejemplo de la model card).
- Procesamiento de estados estructurados (por ejemplo, objetos JSON con datos de facturas) junto con preguntas asociadas.
- Manejo de registros de hasta 16.384 tokens en las evaluaciones documentadas.
- Capacidades multilingües limitadas a inglés y coreano.
- Ejecución en NPU Tensix (Wormhole, Blackhole) mediante TT-NN, con layout de matriz [in, out] y memoria DRAM.
- Ejecución alternativa en GPU CUDA mediante Transformers 5.23.0 y PyTorch.
- No se documentan capacidades de generación de texto libre, tool calling, agentes, visión ni audio.

## Casos de uso

- Clasificación de documentos financieros: el modelo recibe un estado con datos de factura (proveedor, importe, moneda, estado) y pregunta por el estado de la factura entre opciones predefinidas; la evaluación en una sola pasada lo hace adecuado para pipelines de validación masiva.
- Decisión sobre umbrales y reglas de negocio: preguntas de tipo `noul` como "¿el total supera los 1000 USD?" permiten sustituir reglas codificadas a mano por un modelo que evalúa el estado estructurado.
- Enrutamiento de tickets de soporte: con preguntas de elección múltiple sobre categoría o prioridad, el modelo puede clasificar incidencias en inglés o coreano dentro de un flujo de atención al cliente.
- Verificación de formularios y extracción validada: combinar el estado estructurado con preguntas de opción permite comprobar coherencia de campos antes de enviarlos a un sistema posterior.
- Despliegue en hardware Tensix: al estar cuantizado para Wormhole y Blackhole, encaja en entornos con NPU de Tenstorrent donde no se dispone de GPU NVIDIA, reduciendo el coste energético por inferencia.
- Evaluación de modelos de decisión en investigación: la carpeta `bfp4/` y los scripts de verificación permiten reproducir la comparación de divergencia KL frente a BF16 y frente a cuantizaciones llama.cpp Q4_K_M.
- Procesamiento de registros largos: con registros de hasta 16.384 tokens documentados, puede clasificar documentos extensos con múltiples preguntas asociadas en una sola inferencia.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). El único dato de rendimiento disponible es la divergencia KL media frente a BF16 sobre el conjunto de evaluación descrito:

| Configuracion | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| `bfp4/` (atención, DeltaNet y MLP en bfloat4_b; resto BF16) | 9,12 | 0,0084616933 |
| Backbone BF16 original | no disponible | 0 |
| Backbone llama.cpp Q4_K_M del mismo base, cabeza BF16 | no disponible | 0,0061601562 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la carpeta `bfp4/` ocupa 9,12 GB empaquetados, por lo que se requiere al menos esa cantidad de memoria más overhead de activaciones y del resto de componentes en BF16.
- GPU recomendadas: la model card indica ejecución con PyTorch y CUDA; no especifica modelos concretos de GPU. Para el tamaño indicado, una GPU con 16 GB o más de VRAM es un punto de partida razonable, aunque no está confirmado por el autor.
- NPU Tensix: soporte nativo para Tenstorrent Wormhole y Blackhole mediante TT-NN, con layout `TILE_LAYOUT` y `DRAM_MEMORY_CONFIG`.
- Cabe en GPU de consumo: no confirmado; el tamaño empaquetado de 9,12 GB sugiere que podría caber en GPUs de consumo con 12-16 GB, pero no hay validación publicada.
- Opciones de despliegue: Transformers 5.23.0 con PyTorch y CUDA; TT-NN para Tensix; scripts `pack_tensix.py` y `verify_grid.py` para empaquetado y verificación en BFP4 o BFP8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (clasificación estructurada con opciones predefinidas) ni de sus especificaciones. La única comparación disponible es interna, frente al backbone BF16 original y frente a una cuantización llama.cpp Q4_K_M del mismo modelo base, ya recogida en la sección de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Clef-Flash Tenstorrent Tensix (BFP4) | no disponible | no disponible (evaluado hasta 16.384 tokens) | Apache 2.0 | Hugging Face, 144 descargas |
| Cloudflare/clef-flash (BF16) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Backbone llama.cpp Q4_K_M del mismo base | no disponible | no disponible | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- El modelo no es generativo: solo produce distribuciones sobre opciones predefinidas; no admite texto libre ni tool calling.
- Idiomas limitados a inglés y coreano; no hay soporte documentado para castellano.
- La cuantización BFP4 introduce una divergencia KL media de 0,0084616933 frente a BF16, superior a la de la alternativa llama.cpp Q4_K_M (0,0061601562); en aplicaciones sensibles a la calibración de probabilidades conviene validar el impacto.
- No se publican detalles sobre sesgos del modelo base ni sobre su proceso de entrenamiento (tokens, dataset, alineamiento), lo que dificulta evaluar riesgos de alucinación o sesgo.
- El repositorio tiene 19,1 GB; la descarga selectiva de `bfp4/*` es necesaria para evitar bajar pesos no deseados.
- La ejecución en Tensix requiere el stack TT-Metal/TT-NN y el layout de matriz [in, out]; no es un despliegue estándar de Transformers.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar `NOTICE` y `CODE_LICENSE` para los cambios introducidos por Xylolabs.
- El modelo fue renombrado el 2026-11-27 (antes `clef-flash-Tenstorrent-Tensix-BFP4`); enlaces antiguos pueden no resolver.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Repositorio de código (tensix-bfp-gptq v0.1.0): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado y verificación: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix/blob/main/LICENSE
