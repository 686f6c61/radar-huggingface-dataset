# staccs/DeepSeek-V4.1-Flash-1017-abliterated-dealignai-lecore-vq11cal-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-abliterated-dealignai-lecore-vq11cal-GGUF es una cuantizacion GGUF del modelo base dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8, publicada por el usuario staccs. El modelo original es una variante "abliterated" (sin censura) de DeepSeek-V4.1-Flash, una arquitectura MoE de DeepSeek, y esta version aplica una cuantizacion propietaria denominada "lecore-vq11cal" basada en cuantizacion vectorial (vector quantization). El resultado es un unico fichero de pesos de 103,43 GB (96,3 GiB) que conserva 106.804.403.562 parametros totales.

La relevancia de esta publicacion es doble: por un lado, ofrece una version cuantizada de un modelo de gran tamano (106,8 mil millones de parametros totales) en un formato que cabe en hardware con 128 GB de memoria unificada, como un Strix Halo con GPU Radeon 8060S. Por otro, documenta de forma inusualmente detallada las metricas de fidelidad de la cuantizacion frente al modelo fuente (perplejidad, divergencia KL, acuerdo top-1), lo que permite evaluar la perdida de calidad introducida por el proceso.

El repositorio esta marcado como "open bake" y el autor advierte que el modelo solo funciona con un servidor propietario (ds4-server de staccs/ds4-winhip) y no con llama.cpp estandar. La licencia declarada es MIT, aunque se trata de una modificacion de un modelo derivado de DeepSeek, lo que introduce incertidumbres sobre las condiciones de uso comercial del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; detalles completos no disponibles |
| Parametros totales | 106.804.403.562 (106,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se documentan evaluaciones a 2k y 16k) |
| Tipos de cuantizacion | lecore-vq11cal (vector quantization, 96,32 GiB de pesos) |
| Idiomas soportados | en (segun model card); resto no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (fichero unico de 103,43 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE (Mixture of Experts) de DeepSeek, segun indican las etiquetas del repositorio. El modelo original DeepSeek-V4.1-Flash-1017 fue modificado por dealignai mediante "abliteration", una tecnica de edicion de pesos que elimina o atenua los mecanismos de rechazo y censura aprendidos durante el alineamiento (RLHF/DPO), produciendo una variante "uncensored". Sobre esa variante, el autor staccs aplico una cuantizacion vectorial calibrada denominada lecore-vq11cal.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni los detalles del proceso de alineamiento del modelo original. La model card documenta el proceso de cuantizacion con metricas de fidelidad frente al modelo fuente (el FP8 sin cuantizar), evaluadas sobre WikiText-2: perplejidad de 2,817 a 2k de contexto y 2,936 a 16k; divergencia KL media de 0,587 y mediana de 0,047 a 2k; acuerdo top-1 del 80,2% a 2k y 78,6% a 16k. Se reporta tambien una masa de probabilidad residual sobre los 1.233 token ids reservados del tokenizer (place_holder/control) del orden de 2,10e-07 de media, lo que indica que la cuantizacion no filtra tokens basura de forma significativa.

## Capacidades

- Generacion de texto y razonamiento: el modelo base es un LLM de proposito general; la variante abliterated elimina los rechazos, por lo que responde a practicamente cualquier peticion sin filtros de seguridad.
- Codigo y matematicas: capacidades heredadas del modelo base DeepSeek-V4.1-Flash; no se detallan resultados especificos en la informacion disponible.
- Modo de razonamiento (thinking): la model card menciona que se puede desactivar el razonamiento para uso con agentes (`reasoning_effort: "none"` o `thinking: {"type":"disabled"}`), lo que implica que el modelo soporta un modo de razonamiento explicito con etiquetas think.
- Tool calling y function calling: la model card documenta su uso con Hermes Agent mediante una API compatible con OpenAI en `http://127.0.0.1:8008/v1`, lo que implica soporte de herramientas en ese entorno.
- Uso como agente multi-paso: el autor recomienda desactivar el razonamiento para uso con agentes y advierte de bucles de repeticion en turnos largos de herramientas con decodificacion greedy.
- Capacidades multilingues: la model card solo declara ingles (`en`); no hay datos sobre otros idiomas.
- Capacidad especial: el proceso de abliteration elimina los mecanismos de rechazo, lo que constituye su rasgo diferencial frente al modelo original.

## Casos de uso

- Generacion de texto sin filtros de contenido: el modelo responde a peticiones que los modelos alineados rechazarian; util para investigacion sobre seguridad, red teaming y estudio de mecanismos de rechazo en LLMs.
- Investigacion sobre cuantizacion: las metricas de fidelidad publicadas (perplejidad, KL, acuerdo top-1) permiten estudiar el impacto de la cuantizacion vectorial en modelos MoE de gran tamano, comparando con la build anterior lecore-vq10sh12 (PPL 3,615 frente a 2,817 de esta version).
- Despliegue local en hardware de 128 GB: el fichero de 96,95 GiB totales cabe en un Strix Halo con 128 GB de memoria unificada, lo que permite ejecutar un modelo de 106,8 mil millones de parametros en una maquina de escritorio sin GPUs de datacenter.
- Agentes automatizados en local: mediante la API compatible con OpenAI del servidor ds4-server y con el razonamiento desactivado, se puede integrar en frameworks de agentes como Hermes Agent para tareas de automatizacion con contexto largo.
- Experimentacion con sampling y estabilidad: la model card documenta el comportamiento del modelo bajo distintas configuraciones (temperatura 0,6 con top_p 0,95 y min_p 0,05; greedy), util para estudiar la estabilidad de la decodificacion en modelos cuantizados.
- Analisis de sesgos y comportamiento de modelos abliterated: permite comparar el comportamiento del modelo con y sin el proceso de abliteration para estudiar que capacidades y sesgos se ven afectados por la edicion de pesos.

## Benchmarks y rendimiento

La model card incluye metricas de fidelidad de la cuantizacion frente al modelo fuente (no benchmarks de tareas estandar como MMLU o HumanEval):

| Metrica | 2k contexto | 16k contexto |
|---|---:|---:|
| Perplejidad (WikiText-2) | 2,817 | 2,936 |
| KL media vs fuente | 0,587 | 0,584 |
| KL mediana vs fuente | 0,047 | 0,093 |
| Acuerdo top-1 con fuente | 80,2% | 78,6% |
| Masa basura en ids reservados (media) | 2,10e-07 | 2,44e-07 |
| Masa basura en ids reservados (max) | 7,66e-05 | 8,23e-05 |
| Masa de escape fuera del top-50 fuente | 0,0359 | 0,0316 |
| Jaccard del conjunto top-p 0,95 vs fuente | 0,681 | 0,627 |

Como referencia, la build anterior sin calibrar (lecore-vq10sh12) del modelo original obtuvo PPL 3,615, KL 0,797 media / 0,195 mediana y acuerdo top-1 del 74,5% a 2k de contexto.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 96,95 GiB totales para la cuantizacion lecore-vq11cal (96,32 GiB de pesos). No cabe en GPUs de 24 GB ni de 36 GB; requiere 128 GB de memoria unificada o mas.
- GPU recomendadas: el autor documenta su funcionamiento en una Radeon 8060S (gfx1151, HIP SDK 7.2, 128 GB de memoria unificada) con el servidor ds4-server de staccs/ds4-winhip. No se documenta soporte para A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en consumer GPU: no en GPUs de consumo convencionales; si en sistemas con 128 GB de memoria unificada como Strix Halo.
- Opciones de despliegue: exclusivamente ds4-server (staccs/ds4-winhip); el autor advierte explicitamente que no funciona con llama.cpp estandar. Los loaders para TensorFold (ROCm, MLX, MPS) estan en PRs abiertos y, segun la model card, ningun checkpoint ha generado tokens aun en esas plataformas.
- Latencia y throughput: medidos en la build vq10sh12 sobre Radeon 8060S: prefill de 135-190 tok/s (prompts reales de agente frente a sinteticos) y decode de 14-17 tok/s. La carga tarda unos 6 minutos hasta la primera respuesta, con unos 110 s adicionales de calentamiento de kernels y grafos en la primera peticion. Se sirve una peticion a la vez; la segunda se encola.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (lecore-vq11cal) | 106,8 mil millones | no disponible | lecore-vq11cal, 96,32 GiB | MIT | GGUF, solo ds4-server |
| staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF | 106,8 mil millones (mismo base) | no disponible | lecore-vq10sh12 (sin calibrar) | MIT | GGUF, solo ds4-server |
| dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8 | 106,8 mil millones (mismo base) | no disponible | FP8 | no disponible | pesos FP8 |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada. La diferencia principal entre esta version y la vq10sh12 es la calibracion: PPL 2,817 frente a 3,615 a 2k de contexto, y acuerdo top-1 del 80,2% frente al 74,5%.

## Limitaciones y advertencias

- Modelo abliterated: el proceso de abliteration elimina los mecanismos de rechazo, por lo que el modelo puede generar contenido danino, ilegal o eticamente problematico sin filtros. No es adecuado para aplicaciones de cara al publico sin moderacion externa.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; como todo LLM, puede generar informacion falsa con aparente seguridad.
- Limitaciones de idioma: la model card solo declara ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Restricciones de licencia: la licencia declarada es MIT, pero el modelo deriva de DeepSeek-V4.1-Flash, cuyas condiciones de uso comercial no se detallan en la informacion disponible. Conviene verificar la licencia del modelo original antes de un uso comercial.
- Dependencia de software propietario: el modelo solo funciona con ds4-server (staccs/ds4-winhip), no con llama.cpp estandar. Esto limita la portabilidad y la integracion en infraestructuras existentes.
- Estabilidad de la decodificacion: la build anterior producia "word salad" con tokens reservados a temperatura 1,0 sin truncacion en prompts de 14k o mas; la decodificacion greedy es coherente pero entra en bucles deterministas en turnos largos de herramientas. Se recomienda temperatura 0,6-0,7 con top_p 0,95 y min_p 0,05.
- Estado "open bake": el autor advierte que el circuito no esta probado en los pesos de este commit y que el repositorio no incluye el manifiesto qwencoin-circuits.json; el fichero model-qwencoin-circuits.safetensors no esta cubierto por ningun manifiesto.
- Una sola peticion simultanea: el servidor sirve una peticion a la vez; la segunda se encola, lo que limita el throughput en produccion.
- Sin soporte verificado en ROCm, MLX ni MPS: los loaders estan en PRs abiertos y ningun checkpoint ha generado tokens en esas plataformas segun la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-abliterated-dealignai-lecore-vq11cal-GGUF
- Modelo base: https://huggingface.co/dealignai/DeepSeek-V4.1-Flash-1017-UNCENSORED-FP8
- Build anterior sin calibrar: https://huggingface.co/staccs/DeepSeek-V4.1-Flash-1017-lecore-vq10sh12-GGUF
- Servidor ds4-server: https://huggingface.co/staccs/ds4-winhip
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
