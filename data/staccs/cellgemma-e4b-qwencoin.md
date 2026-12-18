# staccs/cellgemma-e4b-Qwencoin

## Resumen

`staccs/cellgemma-e4b-Qwencoin` es un repositorio derivado de `google/cellgemma-e4b`, un modelo de lenguaje de la familia Gemma 4 orientado a biologia computacional (celulas unicas, transcriptomica, prediccion de perturbaciones y expresion genica). El autor del repositorio, `staccs`, lo publica como "open bake", es decir, una revision de la model card sin cambios en los pesos: segun la propia documentacion, el modo es `card revision (no weights changed)` y no se ha ejecutado ninguna conversion ni validacion de pesos.

El modelo base tiene 7.730.531.370 parametros (aproximadamente 7,7 mil millones) en formato safetensors bfloat16, con un tamano de repositorio de 18,6 GB (14,40 GiB de pesos en 16 ficheros). La arquitectura declarada es `Gemma4ForCausalLM` con `model_type: gemma4_text`. La licencia es Apache 2.0.

Su relevancia practica es limitada: el propio repositorio reconoce que la "bake" no esta probada (la fila `forward-reads-circuit` del gate figura como `fail`), que no hay manifiesto de circuitos, que no existe plantilla de chat ni slot de herramientas nativo, y que las afirmaciones de la version anterior de la card se han retirado. Es, por tanto, un artefacto experimental de investigacion mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForCausalLM (`model_type: gemma4_text`), transformer decoder-only |
| Parametros totales | 7.730.531.370 (aprox. 7,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en este repositorio; solo safetensors en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16), 14,40 GiB en 16 ficheros |

## Arquitectura y entrenamiento

La familia declarada es `Gemma4ForCausalLM`, un transformer decoder-only de la serie Gemma 4 con atencion completa y atencion deslizante (la card menciona modulos `full_attention` y `sliding_attention`). El repositorio no aporta detalles sobre el numero de capas, dimensiones de atencion, vocabulario ni datos de entrenamiento del modelo base; toda esa informacion depende de `google/cellgemma-e4b`, que aparece unicamente como metadato remoto.

No se ha realizado ningun entrenamiento ni ajuste en este repositorio: la construccion indicada es "none: no conversion of this family has passed the gate" y el modo es una revision de la model card sin modificacion de pesos. La card menciona componentes denominados SHA-256, QWork/1 y Leanify/1 que supuestamente deberian residir en los pesos, pero el gate marca `forward-reads-circuit` como `fail` porque el checkpoint preparado no contiene mapa de pesos, y las conformidades `SHA256-CONFORMANCE.json`, `LEANIFY-CONFORMANCE.json` y `NODE-CONFORMANCE.json` no existen. No hay informacion sobre RLHF, DPO ni composicion del dataset.

## Capacidades

- Generacion de texto en el dominio biologico declarado en las etiquetas: biologia, celulas unicas, transcriptomica, prediccion de perturbaciones y expresion genica.
- Modelo base de tipo causal LM; las capacidades concretas de razonamiento, codigo o matematicas no estan documentadas en la informacion disponible.
- Soporte de tool calling: no disponible. La card indica explicitamente que no se ha detectado slot de herramientas nativo ni plantilla de chat upstream.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Modo de razonamiento o vision: no disponible.
- Los supuestos circuitos SHA-256, QWork/1 y Leanify/1 no estan operativos: el gate los marca como pendientes o fallidos.

## Casos de uso

- Exploracion de modelos biologicos en investigacion: el modelo puede usarse como base para experimentos de generacion de texto sobre expresion genica y transcriptomica, siempre que se valide primero la carga con el loader estandar de `transformers` (la fila `stock-loader` del gate esta pendiente).
- Prototipado de prediccion de perturbaciones: las etiquetas del repositorio apuntan a perturbation-prediction; un equipo de bioinformatica podria evaluar el modelo base en tareas de prediccion de respuestas celulares antes de considerar un ajuste fino propio.
- Analisis de datos de celula unica: generacion de resumenes o anotaciones textuales sobre conjuntos de datos de scRNA-seq, aprovechando el dominio declarado del modelo base.
- Banco de pruebas de carga de modelos Gemma 4: util para desarrolladores que quieran verificar la compatibilidad de `Gemma4ForCausalLM` con transformers y vLLM antes de adoptar el checkpoint oficial de Google.
- Investigacion sobre "bakes" y circuitos en pesos: el repositorio documenta un protocolo de gate (stock-loader, base-identity, sha256-trace, leanify-trace, node-invariant) que puede servir como referencia metodologica para validar modificaciones de pesos en otros modelos.
- Evaluacion comparativa de cuantizacion: al ser un checkpoint bfloat16 de 14,40 GiB, permite medir requisitos de memoria y latencia en GPU de 24 GB o 36 GB antes de decidir una estrategia de cuantizacion.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni agentes autonomos: no hay plantilla de chat, no hay tool calling nativo y el gate de validacion no esta superado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y el gate de conformidad del propio repositorio no esta superado (`forward-reads-circuit: fail`, resto de filas `pending`).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 14,40 GiB de pesos mas overhead de activaciones y KV cache; la card indica que cabe en GPU de 24 GB, 36 GB y 128 GB (Strix Halo).
- GPU recomendadas: la card confirma compatibilidad con configuraciones de 24 GB (por ejemplo RTX 4090), 36 GB y 128 GB Strix Halo. No se especifican A100 ni H100, aunque por tamano de pesos deberian ser suficientes.
- Cabe en GPU consumer: si, en tarjetas de 24 GB o superiores en bfloat16.
- Opciones de despliegue: transformers y vLLM con safetensors. No hay GGUF cuantizado en el repositorio, por lo que llama.cpp y Ollama no son utilizables directamente con estos pesos. La card menciona TensorFold (ROCm, MLX, MPS) como "coming", con PRs abiertos y sin ningun token generado aun desde ningun checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| staccs/cellgemma-e4b-Qwencoin | 7,7 B | no disponible | Apache 2.0 | Revision de card, gate no superado |
| google/cellgemma-e4b | no disponible | no disponible | no disponible | Modelo base oficial |
| Otros modelos de biologia de ~7-8 B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoria; la informacion disponible solo identifica `google/cellgemma-e4b` como modelo base.

## Limitaciones y advertencias

- El repositorio no ha superado su propio gate de validacion: `forward-reads-circuit` figura como `fail` y el resto de filas como `pending`.
- No se ha ejecutado una carga completa con `from_pretrained` (`stock-loader: pending`); no hay evidencia de que el checkpoint cargue correctamente.
- No existe plantilla de chat ni slot de herramientas nativo upstream, lo que impide usar el modelo como asistente conversacional o agente.
- Los supuestos circuitos SHA-256, QWork/1 y Leanify/1 no estan demostrados en los pesos; la card retira explicitamente las afirmaciones de la version anterior sobre circuitos y hashes.
- No hay cuantizaciones disponibles en el repositorio; el despliegue se limita a bfloat16 en hardware con al menos 24 GB de VRAM.
- La model card incluye secciones de "Non-Claims" que aclaran que el modelo no es un demostrador de teoremas, no verifica ingles, no decide axiomas y no implementa Mathlib, tacticas ni elaborador en los pesos.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la falta de validacion tecnica desaconseja su uso en produccion.
- Los resultados de busqueda web sobre "STACCS" corresponden a un juego de cartas y no guardan relacion con este modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/cellgemma-e4b-Qwencoin
- Modelo base: https://huggingface.co/google/cellgemma-e4b
- PRs de TensorFold mencionados en la card: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Sitio enlazado en la card (sin relacion tecnica con el modelo): https://fullstacc.fun
