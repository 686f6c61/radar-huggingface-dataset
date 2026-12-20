# OpenIntelligenceNet/Muse-Glimmer-1.5-30B-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-Uncensored es una variante "abliterated" del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario OpenIntelligenceNet en Hugging Face. La modificacion consiste en una ablacion de la direccion de rechazo (refusal-direction ablation) aplicada directamente sobre los pesos en BF16: se calcula la diferencia de medias de las activaciones residuales del ultimo token entre prompts daninos e inofensivos, se toma la capa 29 como fuente y se proyecta fuera de las matrices `self_attn.o_proj` y `mlp.down_proj` de las capas 0 a 51 con fuerza 1.0.

El objetivo declarado es reducir la tendencia del modelo a rechazar peticiones, manteniendo intactos el tower de vision, los embeddings y las capas de normalizacion. El modelo tiene 29.776.626.688 parametros (aproximadamente 29,8 mil millones) y un tamano de repositorio de 59,6 GB en safetensors, lo que es coherente con pesos en BF16. La licencia declarada es Apache 2.0.

Es relevante para desarrolladores e investigadores que necesitan evaluar rapidamente variantes sin censura de modelos de ~30B, pero conviene advertir que la model card no aporta resultados de benchmarks ni detalles sobre el entrenamiento del modelo base, por lo que cualquier evaluacion de calidad debe hacerse de forma empirica antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (deducida del uso de `self_attn.o_proj`, `mlp.down_proj` y bloques con post-norm; no se detalla en la model card) |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; no se listan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe unicamente el procedimiento de modificacion, no la arquitectura completa del modelo base. Por los nombres de matrices citados (`self_attn.o_proj`, `mlp.down_proj`) y la mencion a "every block has a post-norm with a per-channel gain", se trata de un transformer con atencion multi-cabeza y bloques MLP con normalizacion posterior por canal. El modelo base declara un tower de vision, por lo que es presumiblemente multimodal, aunque no se detalla su configuracion.

El entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no esta documentado en la informacion disponible. La innovacion tecnica destacable de esta variante es el metodo de ablacion: la direccion de rechazo se calcula como diferencia de medias de activaciones residuales del ultimo token entre prompts daninos e inofensivos, usando la capa 29 como fuente en modo `single`. Como cada bloque tiene una post-norm con ganancia por canal, la direccion se mapea a traves de esa ganancia antes de proyectarla fuera de cada matriz escritora, de modo que la salida del bloque queda ortogonal a la direccion de rechazo. La fuerza aplicada es 1.0 y las capas editadas son 0 a 51 (52 capas). El tower de vision, los embeddings y las normas no se modifican.

## Capacidades

- Generacion de texto en modelos de ~30B con tower de vision, presumiblemente con capacidad multimodal (imagen y texto), aunque no se detalla en la model card.
- Razonamiento y generacion de codigo: capacidades esperables del modelo base, no verificadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo de pensamiento (etiquetas think): no disponible.
- Reduccion de rechazos: la ablacion busca disminuir la tasa de negativas del modelo base, pero no se aportan metricas que lo cuantifiquen.

## Casos de uso

- Investigacion sobre seguridad y alineacion: la variante permite estudiar como la ablacion de una direccion de rechazo afecta al comportamiento del modelo, comparando respuestas del modelo base y de la variante sobre el mismo conjunto de prompts.
- Evaluacion de robustez de filtros de contenido: util para probar si los sistemas de moderacion externos detectan correctamente respuestas generadas por un modelo con la direccion de rechazo suprimida.
- Generacion creativa sin restricciones editoriales: escritura de ficcion, guiones o dialogos donde el modelo base podria negarse por contenido sensible, siempre que el uso cumpla la legislacion aplicable.
- Analisis de sesgos y red-teaming: permite generar respuestas que el modelo base rechazaria para auditar sesgos y riesgos antes de desplegar sistemas propios.
- Experimentos academicos de interpretabilidad: el metodo documentado (capa fuente 29, modo `single`, matrices concretas) sirve como referencia reproducible para replicar ablaciones en otros modelos de la misma familia.
- Prototipado de asistentes especializados: en entornos controlados donde se necesita un modelo de ~30B que no bloquee consultas tecnicas o de dominio sensible, con moderacion externa en la capa de aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica explicitamente que no se reclaman numeros de benchmark y recomienda probar el modelo antes de confiar en el.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos (29,8B x 2 bytes), mas overhead de activaciones y KV cache; se recomienda al menos 80 GB para contexto largo.
- Cuantizacion: no se publican versiones GGUF ni AWQ/GPTQ; para reducir VRAM habria que cuantizar localmente (por ejemplo, a 8 bits ~30 GB o 4 bits ~15-16 GB).
- GPU recomendadas: A100 80GB, H100 80GB o H200 para BF16 sin cuantizar; en consumer, una RTX 4090 (24 GB) solo seria viable con cuantizacion agresiva a 4 bits y contexto reducido.
- Opciones de despliegue: vLLM, TGI o llama.cpp (tras conversion a GGUF) son compatibles con safetensors de arquitectura transformer estandar; no se documenta soporte especifico.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored (este) | ~29,8B | no disponible | Apache 2.0 | Ablacion de direccion de rechazo sobre el base |
| meta-models/Muse-Glimmer-1.5-30B | ~29,8B | no disponible | no disponible | Modelo base sin modificar; incluye tower de vision |
| Otras variantes abliterated de ~30B | no disponible | no disponible | variable | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La ablacion puede degradar capacidades generales del modelo base (razonamiento, coherencia, instrucciones) al alterar matrices de atencion y MLP en 52 capas; no hay evaluaciones publicadas que lo confirmen o descarten.
- Riesgo de alucinacion: no cuantificado; al no haber benchmarks, se desconoce el impacto de la modificacion en la fidelidad factual.
- La supresion de la direccion de rechazo puede facilitar la generacion de contenido danino o ilegal; el usuario es responsable de aplicar moderacion externa y cumplir la legislacion vigente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base declara una licencia no disponible en esta ficha; conviene verificar los terminos del modelo base antes de desplegar en produccion.
- No se declaran idiomas soportados ni longitud de contexto, lo que impide planificar despliegues multilingues o de contexto largo con garantias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo dia (20 de diciembre de 2026), por lo que no existe validacion comunitaria.
- La model card no documenta el procedimiento de evaluacion ni cifras de tasa de rechazo antes y despues de la ablacion.

## Enlaces

- Hugging Face: https://huggingface.co/OpenIntelligenceNet/Muse-Glimmer-1.5-30B-Uncensored
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
