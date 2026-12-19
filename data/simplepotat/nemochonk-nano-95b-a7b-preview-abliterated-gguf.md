# Simplepotat/NemoChonk-Nano-95B-A7B-Preview-abliterated-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-abliterated-GGUF es una cuantizacion en formato GGUF de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con capacidad vision-language, publicado por el usuario Simplepotat. Deriva del checkpoint abliterated de mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated, que a su vez parte de la familia Mistral 5 (etiqueta `mistral-5`). El modelo cuenta con 95.192.439.439 parametros totales y 7B parametros activos por token, lo que lo situa en la categoria de modelos MoE de gran escala pero con coste de inferencia reducido.

La relevancia de esta publicacion radica en que ofrece cuantizaciones GGUF listas para usar con llama.cpp, preservando losslessly los expertos enrutados nativos en formato MXFP4 de Mistral. Se incluyen dos variantes: UD-Q4_K_XL (expertos MXFP4 nativos + pesos no-experto en Q8_0, ~53,4 GB) y UD-Q8_K_XL (expertos MXFP4 nativos + pesos no-experto en BF16, ~58 GB). El modelo soporta mas de 40 idiomas, function calling, razonamiento y entrada de imagenes mediante un proyector multimodal externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), etiqueta `mistral-5`, vision-language |
| Parametros totales | 95.192.439.439 (~95B) |
| Parametros activos | ~7B (segun sufijo A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (MXFP4 expertos + Q8_0 no-experto), UD-Q8_K_XL (MXFP4 expertos + BF16 no-experto) |
| Idiomas soportados | 40+ idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (dividido en shards, 2 archivos por variante) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con 95B parametros totales y aproximadamente 7B activos, etiquetada como `mistral-5` y `nemochonk`. Los expertos enrutados se almacenan en formato MXFP4 nativo, una cuantizacion de 4 bits de punto flotante con exponente compartido que Mistral utiliza en sus checkpoints originales. Las cuantizaciones GGUF de este repositorio preservan esos expertos MXFP4 sin perdida, cuantizando unicamente los pesos no-experto restantes (Q8_0 en UD-Q4_K_XL, BF16 en UD-Q8_K_XL).

El proceso de cuantizacion utiliza la importance matrix de Unsloth y la misma receta de tensores y plantilla de chat que unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF. El modelo base ha sido sometido a un proceso de abliteration (abliterated), que elimina direcciones de rechazo del espacio de activaciones, alterando el comportamiento de negativa del modelo respecto al original de Mistral. El checkpoint incluye soporte para MTP (Multi-Token Prediction) para decodificacion especulativa, aunque los GGUFs de este repo se exportaron con `--no-mtp` y el head MTP debe obtenerse por separado. No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo de razonamiento configurable mediante `reasoning_effort` (por ejemplo, `high`).
- Capacidad vision-language: acepta entrada de imagen y texto (pipeline `image-text-to-text`) mediante un proyector multimodal (`mmproj`) externo.
- Function calling y tool calling, segun las etiquetas del repositorio.
- Razonamiento multi-paso y uso en agentes.
- Multilingue: mas de 40 idiomas, incluyendo espanol, ingles, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, hindi y muchos otros.
- Decodificacion especulativa mediante MTP (requiere el head MTP separado de Unsloth).
- Comportamiento "uncensored" derivado del proceso de abliteration: el modelo no presenta los mismos mecanismos de rechazo que la version original.
- Plantilla de chat alineada con `mistral_common` (proporcionada por Unsloth).

## Casos de uso

- Atencion al cliente multilingue automatizada: el modelo cubre mas de 40 idiomas y soporta conversaciones multi-turno con function calling, lo que permite integrarlo en sistemas de soporte que consultan bases de datos o APIs mediante herramientas.
- Generacion de codigo asistida en pipelines de CI/CD: gracias al soporte de tool calling y razonamiento multi-paso, puede integrarse en flujos de revision de codigo o generacion de parches donde el modelo invoque herramientas externas.
- Analisis de documentos con imagenes: al aceptar entrada image-text-to-text (con el mmproj correspondiente), es adecuado para extraer informacion de capturas, diagramas o documentos escaneados combinados con texto.
- Agentes autonomos de investigacion: el modo de razonamiento configurable (`reasoning_effort`) y la capacidad de multi-step reasoning lo hacen util para tareas que requieren planificacion y ejecucion de herramientas.
- Despliegue en hardware con VRAM limitada: al ser un MoE con ~7B parametros activos, la inferencia es mas ligera que un modelo denso de 95B, permitiendo servir el modelo en configuraciones de GPU unica con cuantizacion Q4.
- Aplicaciones que requieren menor tasa de rechazo: al estar abliterated, puede usarse en escenarios creativos o de investigacion donde los filtros de rechazo del modelo original resultan restrictivos (con las salvaguardas adecuadas).
- Traduccion y generacion multilingue: la amplia cobertura de idiomas permite tareas de traduccion, resumen y generacion en lenguas minoritarias incluidas en la lista (por ejemplo, nepalí, serbio, maltes, gaélico).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: UD-Q4_K_XL ocupa ~53,4 GB en disco (48,56 GB + 4,82 GB); UD-Q8_K_XL ocupa ~58 GB (49,00 GB + 9,03 GB). La VRAM necesaria para cargar el modelo completo es del orden de esos tamanos mas overhead de contexto KV.
- GPU recomendadas: para UD-Q4_K_XL, configuraciones con 64 GB o mas de VRAM (A100 80GB, H100 80GB, o multiples GPUs). Para UD-Q8_K_XL, se requiere mas de 64 GB, por lo que se recomienda A100/H100 80GB o configuraciones multi-GPU.
- No cabe en GPUs de consumo individuales (RTX 4090 con 24 GB, RTX 3090 con 24 GB) para la carga completa; requeriria offloading a CPU/RAM o configuraciones multi-GPU de consumo.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de `-hf` para descarga directa. Compatible con endpoints (etiqueta `endpoints_compatible`). No se indica soporte explicito de vLLM, Ollama o TGI en la informacion disponible, aunque el formato GGUF es compatible con llama.cpp y derivados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-abliterated-GGUF (este) | 95B totales / ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | GGUF en HF (Simplepotat) |
| unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95B totales / ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | GGUF en HF (Unsloth) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / ~7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Checkpoint original en HF |
| mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated | 95B totales / ~7B activos | no disponible | no disponible | Checkpoint abliterated en HF |

La diferencia principal de este repositorio respecto a Unsloth es el checkpoint base (abliterated en lugar del original) y la inclusion unicamente de los GGUFs de texto (sin mmproj ni MTP embebidos). Respecto al checkpoint original de Mistral, el comportamiento de rechazo es distinto por la abliteration.

## Limitaciones y advertencias

- El modelo esta abliterated: su comportamiento de rechazo difiere del modelo original de Mistral. La model card advierte explicitamente de usar salvaguardas apropiadas en aplicaciones de produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad; como modelo generativo de gran escala, presenta riesgo de alucinacion, especialmente en tareas factuales.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: la longitud de contexto no esta especificada en la informacion proporcionada; aunque se listan mas de 40 idiomas, no se garantiza calidad uniforme en todos ellos.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` (license: other) puede imponer condiciones para uso comercial; debe revisarse el archivo LICENSE.md del repositorio antes de su uso en produccion.
- Los GGUFs de este repositorio no incluyen el proyector multimodal (`mmproj`) ni el head MTP: para entrada de imagen o decodificacion especulativa es necesario obtener los archivos correspondientes de unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente sin validacion comunitaria.
- El tamano del repositorio (111,4 GB) incluye ambas variantes cuantizadas; el usuario debe descargar solo la variante deseada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Simplepotat/NemoChonk-Nano-95B-A7B-Preview-abliterated-GGUF
- Modelo base (abliterated): https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUFs de Unsloth (receta, imatrix, mmproj y MTP): https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Importance matrix de Unsloth: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF/blob/main/imatrix_unsloth.gguf_file
- llama.cpp: https://github.com/ggml-org/llama.cpp
