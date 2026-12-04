# Xylolabs/gemma-4-26B-A4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix

## Resumen

Gemma 4 26B-A4B es un modelo multimodal de Google (familia Gemma 4) con arquitectura Mixture-of-Experts, 26.000 millones de parametros totales y unos 4.000 millones activos por token, segun indica el identificador del modelo. El checkpoint base utilizado aqui es la variante QAT (quantization-aware training) que Google publica en formato Q4_0 sin cuantizar. Esta ficha describe una redistribucion de esos pesos realizada por Xylolabs para su ejecucion en aceleradores Tenstorrent Tensix, no un modelo nuevo.

El repositorio contiene dos formatos empaquetados con block floating point (BFP): `bfp4-mlp`, que cuantiza MLP y expertos enrutados a bfloat4_b y la atencion a bfloat8_b, y `bfp8`, que cuantiza atencion, MLP y expertos a bfloat8_b. Ambos emplean GPTQ con busqueda de exponente por bloque y conservan en bf16 el router, las escalas por experto, el LM head, los embeddings, las normas y los tensores de vision.

Es relevante porque demuestra el portado de un modelo multimodal de gran tamano a hardware no-GPU (Tenstorrent Tensix, via tt-metal/ttnn/tt-forge) con perdida de calidad medible y acotada: KL frente a BF16 de 0,06233 en la variante BFP4-MLP y 0,00567 en BFP8, sobre 8.048 posiciones de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (Gemma 4), multimodal image-text-to-text |
| Parametros totales | 26B (segun identificador del modelo) |
| Parametros activos | ~4B (segun identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4), bfloat8_b (BFP8), Q4_0 (referencia llama.cpp), BF16 (checkpoint original) |
| Idiomas soportados | no disponible (la evaluacion cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para Tensix), carpetas `bfp4-mlp/` y `bfp8/` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de la familia Gemma 4, con atencion, MLP compartida y expertos enrutados (routed experts), ademas de un torre de vision y un LM head atado. El checkpoint de Google emplea quantization-aware training y se distribuye como Q4_0 sin cuantizar. Los detalles de composicion del dataset, numero de tokens de entrenamiento y etapas de RLHF/DPO no se especifican en la informacion disponible; el informe tecnico referenciado es arXiv:2607.02770.

La innovacion de este repositorio es el pipeline de cuantizacion para Tensix: GPTQ con busqueda de exponente por bloque aplicado a matrices seleccionadas, empaquetado en formatos block floating point nativos de ttnn (bfloat4_b, bfloat8_b) y scripts de empaquetado y verificacion (`pack_tensix.py`, `verify_grid.py`) que permiten round-trip de los valores empaquetados. Los tensores sensibles (router, escalas por experto, embeddings, normas, vision) se mantienen en bf16.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat (`apply_chat_template`).
- Procesamiento image-text-to-text: entrada de imagenes junto con texto.
- Razonamiento y matematicas (heredado del modelo base; sin benchmarks publicados en esta ficha).
- Generacion de codigo (heredado del modelo base; sin datos especificos).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: la evaluacion del autor cubre ingles y coreano; el conjunto completo de idiomas no esta declarado.
- Ejecucion en aceleradores Tenstorrent Tensix mediante ttnn, ademas de inferencia estandar con transformers.

## Casos de uso

- Despliegue en hardware Tenstorrent: usar la carpeta `bfp8/` para cargas de produccion en NPUs Tensix donde se prioriza fidelidad (KL 0,00567) sobre footprint, con 27,5 GB empaquetados.
- Despliegue con restricciones de memoria en Tensix: la carpeta `bfp4-mlp/` reduce el peso empaquetado a 15,8 GB con top-1 del 90,87 % frente a BF16, adecuada para entornos con DRAM limitada.
- Evaluacion comparativa de cuantizacion: los scripts `pack_tensix.py` y `verify_grid.py` permiten validar round-trip de matrices y medir el impacto de BFP4/BFP8 frente a Q4_0 y BF16.
- Prototipado multimodal en transformers: cargar `bfp4-mlp/` o `bfp8/` con `Gemma4ForConditionalGeneration` y `device_map="auto"` para experimentar con entradas imagen-texto sin reentrenar.
- Investigacion en eficiencia de inferencia: comparar la perdida KL y top-1 de los formatos BFP frente al checkpoint Q4_0 de referencia en dominios ingles y coreano.
- Integracion en pipelines de evaluacion de modelos: usar el checkpoint como referencia cuantizada de un MoE de 26B para reproducir metricas de WikiText-2 y Wikipedia coreana.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL media vs BF16 | Top-1 (%) |
|---|---:|---:|---:|
| bfp4-mlp | 15,826 | 0,06233 | 90,87 |
| bfp8 | 27,513 | 0,00567 | 97,39 |
| BF16 (Google) | 50,47 | 0 | 100 |
| Q4_0 (llama.cpp) | 14,439 | 0,05293 | 91,55 |

Las metricas cubren 8.048 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia coreana) con la plantilla de chat. El Q4_0 de referencia se genero con llama.cpp v0.9.0 (`cd959bae`) sin importance matrix. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint BF16 ocupa 50,47 GB; `bfp8` 27,5 GB empaquetados; `bfp4-mlp` 15,8 GB empaquetados. La inferencia en transformers requiere cargar tensores en bf16, por lo que la VRAM efectiva puede superar el tamano empaquetado.
- GPU recomendadas: no especificadas por el autor; por tamano, se requiere al menos una GPU con 24-48 GB (A100 40/80 GB, H100, L40S) para BF16, y posiblemente GPUs consumer de 24 GB para variantes empaquetadas con offload.
- Hardware objetivo: NPUs Tenstorrent Tensix mediante ttnn/tt-metal/tt-forge.
- Cabe en consumer GPU: no confirmado; el tamano empaquetado de `bfp4-mlp` (15,8 GB) es compatible con GPUs de 24 GB solo si la carga se realiza en el formato BFP nativo.
- Opciones de despliegue: transformers (`Gemma4ForConditionalGeneration`), ttnn (`ttnn.as_tensor`, `ttnn.open_device`), scripts `pack_tensix.py` y `verify_grid.py`. Compatible con endpoints (`endpoints_compatible` en los tags).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma 4 26B-A4B QAT Q4_0 (Google) | 26B totales / ~4B activos | no disponible | Apache 2.0 | Hugging Face (google) | Checkpoint BF16/Q4_0 de referencia, 50,47 GB |
| Este repositorio (Xylolabs, BFP4-MLP) | 26B totales / ~4B activos | no disponible | Apache 2.0 | Hugging Face (Xylolabs) | 15,8 GB, KL 0,06233, top-1 90,87 % |
| Este repositorio (Xylolabs, BFP8) | 26B totales / ~4B activos | no disponible | Apache 2.0 | Hugging Face (Xylolabs) | 27,5 GB, KL 0,00567, top-1 97,39 % |
| Q4_0 llama.cpp (referencia) | 26B totales / ~4B activos | no disponible | Apache 2.0 | Generado localmente | 14,4 GB, KL 0,05293, top-1 91,55 % |

No se dispone de comparativas con otros modelos MoE multimodales de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad cuantificable: BFP4-MLP degrada top-1 al 90,87 % y BFP8 al 97,39 % frente a BF16; para tareas sensibles a fidelidad, preferir BFP8 o BF16.
- Los formatos estan disenados para Tensix; en GPU el rendimiento y la compatibilidad dependen de la ruta de carga en transformers y pueden no aprovechar el empaquetado BFP.
- El checkpoint base es QAT Q4_0; la cuantizacion adicional a BFP puede acumular error respecto al modelo original de Google.
- Sesgos conocidos: no documentados en la informacion disponible; heredados del modelo base Gemma 4.
- Riesgo de alucinacion: no evaluado en esta ficha; aplicable el comportamiento general del modelo base.
- Cobertura de idiomas no declarada; la evaluacion solo cubre ingles y coreano.
- Licencia Apache 2.0 declarada por el modelo base; verificar los ficheros `LICENSE` y `NOTICE` en la raiz y en cada carpeta antes de uso comercial.
- Los scripts auxiliares cubren atencion y MLP compartida, y omiten los expertos enrutados; no se garantiza round-trip completo de todos los tensores.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-qat-q4_0-unquantized-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Checkpoint BF16 de Google (commit): https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized/tree/f1e06dc520982d9b9edd76859fdb7ab209449949
- Codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/5c52065fffec88021a0703a1bfe5266e4c674711
- Herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/5c52065fffec88021a0703a1bfe5266e4c674711/tools
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770
