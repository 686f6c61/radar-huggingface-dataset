# staccs/qwencoin-super

## Resumen

Qwencoin Super es un paquete ("bundle") de artefactos experimentales publicados bajo el identificador `staccs/qwencoin-super`, que agrupa repositorios derivados de la familia Qwen: checkpoints cuantizados en ternario (GGUF), variantes abliteradas, una LoRA convertida mediante SVD y una red de enrutado de expertos ("Expert Pools"). No es un modelo entrenado desde cero, sino un índice que apunta a otros repositorios del mismo autor con recetas de cuantización, inyección de circuitos y parches de cargador.

El autor lo describe explícitamente como un "open bake" de investigación sin auditar: la propia model card advierte que las tarjetas indican "Not Qwencoin. Not Leanify." hasta que un forward estándar lea el circuito y pasen los JSON de conformidad, y señala que la comprobación `forward-reads-circuit` sigue fallando porque los tensores de circuito son sidecars ignorados por el cargador en el GGUF inyectado. La licencia declarada es Apache 2.0.

Por su naturaleza de índice y por el estado experimental declarado, la ficha debe leerse como documentación de un conjunto de artefactos de investigación, no como la de un modelo listo para producción. Los datos concretos de arquitectura, entrenamiento y benchmarks no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (los artefactos referenciados derivan de modelos de la familia Qwen; se menciona una LoRA sobre tensores `linear_attn.in_proj_a/b`, lo que sugiere atención lineal en el modelo base de 0.8B) |
| Parametros totales | No disponible (se citan checkpoints de 27B y 0.8B en los repositorios enlazados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (se menciona 262K de contexto para el artefacto `Loyal-6GB-Qwencoin-GGUF`) |
| Tipos de cuantizacion | Ternaria (GGUF ternario cuantizado); PTQ1_0 en la variante abliterada de 27B |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefactos cuantizados), LoRA (rank-16, 1.2 MB), JSON de manifiesto (`super-manifest.json`) |

## Arquitectura y entrenamiento

La información disponible no describe una arquitectura propia: Qwencoin Super es un manifiesto que referencia artefactos derivados de modelos Qwen. Entre los artefactos citados figuran un GGUF ternario de 27B ("Loyal 6GB", 262K de contexto) con una pila compañera de 252 tensores de circuito y 242 tensores Leanify, una variante abliterada de Qwen3.8-27B (capas 22–52, PTQ1_0 de huihui-ai) con receta determinista de inyección en GGUF, un checkpoint Qwen3.8-27B canónico como fuente de los shards de circuito y Leanify, un checkpoint fusionado Qwen3.5-0.8B, y una LoRA de rango 16 obtenida por SVD exacto de 18 tensores `linear_attn.in_proj_a/b` modificados (1.2 MB).

No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento. La model card menciona "abliterated" (eliminación de direcciones de rechazo) como técnica aplicada en uno de los artefactos, y "ternary" como esquema de cuantización, pero no detalla el procedimiento. Tampoco se documenta ninguna innovación de decodificación o atención más allá de la referencia a tensores de atención lineal en la LoRA.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo Qwen base subyacente, no verificadas en esta ficha.
- Código y matemáticas: no disponible.
- Visión: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas no está informado).
- Capacidades especiales: la model card menciona "abliterated" (eliminación de rechazos), cuantización ternaria y una red de enrutado de expertos ("Expert Pools") con demo en Space; no se documenta un modo de pensamiento ni etiquetas think.

## Casos de uso

- Investigación sobre cuantización ternaria: el artefacto `Loyal-6GB-Qwencoin-GGUF` permite estudiar el comportamiento de un modelo de 27B comprimido a cuantización ternaria con 262K de contexto, útil para experimentos de reducción de huella de memoria en inferencia.
- Estudio de técnicas de abliteración: la variante `Qwen3.8-27B-Ablit-Qwencoin-GGUF` sirve para analizar el efecto de eliminar direcciones de rechazo en capas 22–52 sobre el comportamiento del modelo, siempre en entorno de investigación.
- Evaluación de LoRA por SVD: la LoRA de rango 16 sobre tensores de atención lineal (1.2 MB) es un caso de estudio para medir cuánto cambio de comportamiento se captura con una actualización de bajo rango en un checkpoint de 0.8B.
- Experimentación con enrutado de expertos: el Space `expert-pools-router` y el dataset `expert-pools-registry` permiten probar un esquema de registro de expertos con Merkle root y reparto x402, orientado a investigación sobre composición de modelos.
- Análisis de inyección de circuitos en GGUF: la receta de inyección determinista y los parches de cargador (164 SHA-256 y 72 QWork) son material para estudiar cómo se comportan tensores sidecar cuando el cargador los ignora.
- Reproducción de pipelines de cuantización: el manifiesto `super-manifest.json` y los repositorios `expert-pools`, `qwencoin` y `TensorFold` permiten reproducir el flujo de bake y comparar resultados entre artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona pruebas de aceptación internas ("UAT PASS AMD 7/7 + mac1 9/9" y "UAT PASS 9/9"), sin métricas de calidad, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto ternario de 27B se etiqueta como "Loyal 6GB", lo que sugiere un objetivo de huella de 6 GB, pero no se detalla el esquema exacto ni el contexto asociado.
- GPU recomendadas: no disponible. La model card cita pruebas UAT en AMD y en "mac1", sin especificar modelos de GPU.
- Cabe en GPU de consumo: no confirmado; el etiquetado "6GB" apunta a que el artefacto ternario podría caber en GPUs de consumo con 8 GB o más, pero no hay verificación publicada.
- Opciones de despliegue: se menciona un fork de llama.cpp de PrismML-Eng para la variante abliterada; no se documenta soporte para vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwencoin Super (`staccs/qwencoin-super`) | No disponible (bundle de 27B y 0.8B) | No disponible (262K en un artefacto) | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen3.8-27B (base referenciado) | 27B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Referenciado como fuente de shards |
| Qwen3.5-0.8B (base referenciado) | 0.8B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Referenciado como base de la LoRA |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría; los modelos base de la familia Qwen se citan solo como origen de los artefactos.

## Limitaciones y advertencias

- Estado experimental declarado: la model card indica que todos los repositorios son "open bake" y que las tarjetas dicen "Not Qwencoin. Not Leanify." hasta que un forward estándar lea el circuito y pasen los JSON de conformidad.
- Comprobación fallida: `forward-reads-circuit` sigue fallando; los tensores de circuito son sidecars ignorados por el cargador en el GGUF inyectado, por lo que el comportamiento esperado del circuito no está verificado.
- Leanify/1 se describe como un "warrant shard", no como una prueba de que el modelo no pudiera ya proponer lo mismo.
- La LoRA convertida es solo de atención: las diferencias en MLP son cero en esta build.
- Sin benchmarks ni métricas de calidad publicadas; no hay evidencia de rendimiento en tareas estándar.
- Sin datos de sesgos, idiomas soportados ni evaluación de alucinación.
- Licencia Apache 2.0 declarada, pero el autor advierte que es software de investigación sin auditar y que no constituye asesoramiento financiero.
- Cero descargas y cero likes en el momento de la consulta; no hay señal de adopción ni mantenimiento comunitario.
- El campo de pipeline y de idiomas no está informado en la ficha de Hugging Face.

## Enlaces

- Repositorio principal: https://huggingface.co/staccs/qwencoin-super
- `staccs/Loyal-6GB-Qwencoin-GGUF`: https://huggingface.co/staccs/Loyal-6GB-Qwencoin-GGUF
- `staccs/Qwen3.8-27B-Ablit-Qwencoin-GGUF`: https://huggingface.co/staccs/Qwen3.8-27B-Ablit-Qwencoin-GGUF
- `staccs/Qwen3.8-27B-Qwencoin`: https://huggingface.co/staccs/Qwen3.8-27B-Qwencoin
- `staccs/Qwen3.5-0.8B-qwencoin`: https://huggingface.co/staccs/Qwen3.5-0.8B-qwencoin
- `staccs/Qwen3.5-0.8B-lecore-assimilated-linear-attn-lora`: https://huggingface.co/staccs/Qwen3.5-0.8B-lecore-assimilated-linear-attn-lora
- `staccs/Leanify-1-Kernel`: https://huggingface.co/staccs/Leanify-1-Kernel
- Demo Expert Pools router: https://huggingface.co/spaces/staccs/expert-pools-router
- Dataset Expert Pools registry: https://huggingface.co/datasets/staccs/expert-pools-registry
- Repositorio expert-pools: https://github.com/staccDOTsol/expert-pools
- Repositorio qwencoin: https://github.com/staccDOTsol/qwencoin
- Repositorio TensorFold: https://github.com/staccDOTsol/TensorFold
