# staccs/granite-docling-v2-2b-Qwencoin

## Resumen

`staccs/granite-docling-v2-2b-Qwencoin` es un repositorio derivado (un "open bake") del modelo `ibm-granite/granite-docling-v2-2b` de IBM, orientado a la conversion de documentos a texto estructurado (OCR, analisis de layout, reconocimiento de tablas y formulas). El autor del repositorio es el usuario `staccs`, y el modelo base pertenece a la familia Granite de IBM.

Se trata de un modelo de vision-lenguaje de 2.683.522.544 parametros (aproximadamente 2,68 mil millones) con pipeline `image-text-to-text`, pensado para tareas de parsing documental y conversion a DocLang. El repositorio se distribuye en precision completa (`safetensors` en `bfloat16`, 5,00 GiB en un unico archivo) y no incluye cuantizaciones GGUF ni versiones abliteradas.

La relevancia de este repositorio es limitada: la propia model card indica que el estado del "bake" es abierto y que la mayoria de las comprobaciones de la puerta de validacion estan pendientes o han fallado, por lo que no debe considerarse un modelo listo para produccion. Para uso real conviene acudir al modelo base oficial de IBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `granite_docling` (`GraniteDoclingForConditionalGeneration`), vision-lenguaje |
| Parametros totales | 2.683.522.544 (aproximadamente 2,68 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en este repositorio; solo `safetensors` en `bfloat16` |
| Idiomas soportados | en, zh, ja, ko, ar, de, es, fr, it, nl, pl, pt |
| Licencia | apache-2.0 |
| Formato de pesos | `safetensors` (`bfloat16`, 5,00 GiB en 1 archivo) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia `GraniteDoclingForConditionalGeneration` (`model_type: granite_docling`), una arquitectura de vision-lenguaje disenada para recibir imagenes de documentos y emitir representaciones estructuradas en DocLang. El repositorio no aporta detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

Este repositorio concreto es un "open bake" sobre el checkpoint de IBM: segun la model card, no se han modificado los pesos respecto al modelo base (`card revision (no weights changed)`), no hay plantilla de chat upstream y no existe ningun manifiesto `qwencoin-circuits.json`. La model card reconoce que la comprobacion `forward-reads-circuit` ha fallado y que el resto de filas de la puerta de validacion estan pendientes, por lo que no hay evidencia de que se haya incorporado ningun circuito funcional a los pesos.

## Capacidades

- Conversion de documentos a texto estructurado en formato DocLang.
- OCR sobre imagenes de documentos.
- Analisis de layout (deteccion de regiones, orden de lectura).
- Reconocimiento de tablas.
- Reconocimiento de formulas.
- Procesamiento de entradas imagen-texto (pipeline `image-text-to-text`).
- Soporte multilingue declarado para doce idiomas: ingles, chino, japones, coreano, arabe, aleman, espanol, frances, italiano, neerlandes, polaco y portugues.
- Compatibilidad declarada con `transformers`, `vLLM` y `mlx`.
- No se declara soporte de tool calling, modo thinking, audio ni capacidades de agente multi-paso.

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo recibe la imagen del documento y emite una representacion estructurada en DocLang que puede convertirse a JSON o CSV para su ingesta en sistemas de contabilidad.
- Extraccion de tablas de informes financieros: el reconocimiento de tablas permite recuperar filas y columnas de PDFs escaneados y llevarlas a hojas de calculo o bases de datos.
- Conversion de articulos cientificos a Markdown: el reconocimiento de formulas y de layout facilita transformar PDFs de papers en texto legible con ecuaciones preservadas.
- Construccion de pipelines RAG sobre documentacion corporativa: el modelo actua como etapa de parsing previa a la indexacion vectorial, mejorando la calidad del texto extraido frente a OCR generico.
- Procesamiento de formularios multilingues: el soporte de doce idiomas permite tratar documentacion administrativa en espanol, frances, aleman o arabe con un unico modelo.
- Analisis de layout para accesibilidad: la deteccion de regiones y orden de lectura sirve para generar versiones reflowables de documentos escaneados.
- Prototipado en entornos de investigacion: al estar disponible en `safetensors` `bfloat16` y ser compatible con `transformers` y `vLLM`, permite experimentar con parsing documental en GPU de 24 GB o superiores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 5,37 GiB totales segun la propia model card (5,00 GiB de pesos).
- Cabe en GPU consumer de 24 GB (por ejemplo, RTX 3090, RTX 4090) y en GPU de 36 GB o superiores.
- La model card indica compatibilidad con un equipo de 128 GB tipo Strix Halo.
- Opciones de despliegue declaradas: `transformers` y `vLLM` con `safetensors`; no hay GGUF en el repositorio, por lo que `llama.cpp` u `Ollama` no son utilizables sin convertir previamente los pesos.
- Compatibilidad con `mlx` declarada en las etiquetas, aunque la model card senala que los loaders de TensorFold (ROCm, MLX, MPS) estan en PRs abiertos y que todavia no se ha generado ningun token desde ningun checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `staccs/granite-docling-v2-2b-Qwencoin` | 2,68 B | no disponible | apache-2.0 | bake abierto, puerta de validacion pendiente |
| `ibm-granite/granite-docling-v2-2b` | 2,68 B (mismo base) | no disponible | apache-2.0 | modelo base oficial de IBM |
| Otros modelos de parsing documental | no disponible | no disponible | no disponible | no disponible |

La unica comparativa fiable que puede establecerse es frente al modelo base oficial de IBM, del que este repositorio es una revision de model card sin cambios en los pesos. Para alternativas de la misma categoria (por ejemplo, otros modelos de OCR y parsing documental) no se dispone de datos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no ha superado su puerta de validacion: la fila `forward-reads-circuit` figura como fallida y el resto estan pendientes. No hay evidencia de que los pesos incorporen ninguna funcionalidad adicional respecto al modelo base.
- La model card reconoce explicitamente que las afirmaciones previas sobre circuitos SHA-256, QWork/1 o Leanify/1 se retiran para este commit.
- No se ha ejecutado una carga completa con `from_pretrained` (no existe `STOCK-LOAD.json`).
- No hay plantilla de chat upstream, lo que complica el uso conversacional directo.
- No se incluyen cuantizaciones GGUF, por lo que el despliegue en entornos con `llama.cpp` u `Ollama` requiere conversion manual.
- Riesgo de alucinacion en OCR y parsing documental: no disponible en la informacion proporcionada, aunque es un riesgo inherente a los modelos de vision-lenguaje.
- Sesgos conocidos: no disponibles.
- La licencia `apache-2.0` permite uso comercial, pero el estado inestable del repositorio desaconseja su uso en produccion.
- Para uso real se recomienda emplear el modelo base oficial `ibm-granite/granite-docling-v2-2b`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/granite-docling-v2-2b-Qwencoin
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- PRs de TensorFold (ROCm, MLX, MPS): https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Enlaces promocionales incluidos en la model card (no relacionados con el modelo): https://fullstacc.fun, https://fullstacc.fun/embed, https://fullstacc.fun/stream
