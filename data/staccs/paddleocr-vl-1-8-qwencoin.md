# staccs/PaddleOCR-VL-1.8-Qwencoin

## Resumen

`staccs/PaddleOCR-VL-1.8-Qwencoin` es un repositorio derivado (finetune) del modelo `PaddlePaddle/PaddleOCR-VL-1.8`, una familia de modelos de vision-lenguaje orientada a OCR y analisis de documentos (`paddleocr_vl`, clase `PaddleOCRVLForConditionalGeneration`). El autor del repositorio es el usuario `staccs`, y el modelo base pertenece a PaddlePaddle. La model card describe el repositorio como un "open bake" en estado abierto, sin pesos cuantizados y con una lista de tareas pendientes de validacion.

El modelo resuelve tareas de extraccion de texto e informacion estructurada a partir de imagenes de documentos: OCR general, analisis de maquetacion (layout), tablas, formulas, graficos, sellos y "spotting" (localizacion de texto). Es relevante porque emplea la arquitectura de la familia PaddleOCR-VL con etiquetas que mencionan ERNIE4.5 como componente, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

El repositorio incluye un unico archivo de pesos en `safetensors` en precision `bfloat16` (1,79 GiB de pesos, 1,93 GiB totales), sin versiones GGUF ni cuantizaciones. La model card advierte explicitamente de que el "bake" no esta probado en los pesos de este commit, por lo que debe tratarse como un artefacto experimental y no como una version validada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `paddleocr_vl` (clase `PaddleOCRVLForConditionalGeneration`); familia de vision-lenguaje para OCR; tags mencionan ERNIE4.5 |
| Parametros totales | no disponible (el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en este repositorio (solo `safetensors` en `bfloat16`) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16), 1 archivo, 1,79 GiB de pesos (1,93 GiB totales) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia `paddleocr_vl`, implementada en la clase `PaddleOCRVLForConditionalGeneration` con `model_type: paddleocr_vl`. El pipeline declarado es `image-text-to-text`, es decir, un modelo de vision-lenguaje que recibe imagenes y texto y genera texto. Los tags del repositorio mencionan ERNIE4.5, PaddleOCR y PaddlePaddle, lo que sugiere que el componente de lenguaje o el backbone se apoya en la familia ERNIE o en el ecosistema PaddlePaddle. No se dispone de detalles sobre numero de capas, dimensiones ocultas, mecanismo de atencion ni si emplea atencion lineal o multimodal con proyector.

Respecto al entrenamiento, no hay informacion sobre el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o SFT. La model card indica que este repositorio es un finetune del modelo base `PaddlePaddle/PaddleOCR-VL-1.8` (commit upstream `104b2c073daf3dd0fa96d2f1eca46c5002f0e6f5`), pero no describe el proceso de ajuste. Tampoco hay plantilla de chat ("Chat template: none upstream"), lo que limita el uso conversacional directo sin adaptacion. La model card menciona un mecanismo propietario de "circuits" y "bake" con tablas de estado (gate) en el que varias filas figuran como `pending` o `fail`, y en la que se declara que no se ha ejecutado una carga completa con `from_pretrained` ni existe un mapa de pesos validado. En consecuencia, no hay innovaciones tecnicas verificadas que destacar mas alla de las capacidades OCR declaradas por los tags.

## Capacidades

- OCR general de imagenes de documentos en ingles, chino y multilingue.
- Analisis de maquetacion (layout) para localizar regiones de documento.
- Extraccion de tablas, formulas, graficos y sellos.
- "Spotting": localizacion de texto en la imagen, no solo transcripcion.
- Generacion de texto a partir de imagen (`image-to-text`) y pipeline `image-text-to-text`.
- Capacidad conversacional declarada en los tags, aunque sin plantilla de chat upstream.
- Soporte de tool calling: no disponible de forma verificada en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo "thinking": no disponible.

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo puede extraer campos estructurados (fechas, importes, lineas de detalle) a partir de imagenes, aprovechando sus capacidades de OCR y analisis de tablas. Es adecuado porque la familia PaddleOCR-VL esta disenada especificamente para parsing de documentos.
- Procesamiento de formularios administrativos: extraccion de texto y localizacion de campos en documentos escaneados en ingles y chino, util para back-offices que gestionan documentacion multilingue.
- Extraccion de tablas de informes financieros: conversion de tablas impresas o escaneadas a formato estructurado, gracias al tag especifico de `table`.
- Reconocimiento de formulas y graficos en articulos cientificos: transcripcion de expresiones matematicas y extraccion de datos de figuras, apoyandose en los tags `formula` y `chart`.
- Deteccion de sellos y firmas en documentos legales: el tag `seal` indica capacidad para localizar sellos, util en verificacion documental.
- Pipelines de busqueda documental (RAG sobre PDFs escaneados): el modelo puede convertir paginas de imagen en texto indexable antes de pasarlo a un motor de recuperacion.
- Localizacion de texto en imagenes (spotting) para interfaces o carteles: util en tareas de comprension de escena con texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,93 GiB en `bfloat16` segun la propia model card, lo que corresponde a los pesos; el pico real de inferencia sera mayor por activaciones y KV cache, pero no se proporciona una cifra concreta.
- GPU recomendadas: la model card indica compatibilidad con 24 GB, 36 GB y 128 GB (Strix Halo) para el checkpoint en `bfloat16`; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, segun la tabla de la model card el checkpoint de 1,93 GiB cabe en 24 GB; no se detalla el comportamiento en GPUs de 8-16 GB.
- Opciones de despliegue: `transformers` y `vLLM` con `safetensors`; no hay GGUF en el repositorio, por lo que `llama.cpp` u `Ollama` no son aplicables sin conversion previa. La model card menciona soporte futuro para ROCm, MLX y MPS mediante TensorFold, pero aclara que aun no se ha generado ningun token desde esos checkpoints.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/PaddleOCR-VL-1.8-Qwencoin | no disponible | no disponible | OCR y parsing de documentos | apache-2.0 | Hugging Face (repo derivado, bake abierto) |
| PaddlePaddle/PaddleOCR-VL-1.8 | no disponible | no disponible | OCR y parsing de documentos | no disponible en la informacion | Hugging Face (modelo base) |
| Otros modelos OCR-VL (p. ej. familias Qwen-VL, InternVL) | no disponible en la informacion | no disponible | vision-lenguaje general | no disponible en la informacion | no disponible en la informacion |

La informacion proporcionada no incluye datos de benchmarks ni especificaciones de modelos comparables, por lo que la comparativa se limita a la relacion con el modelo base.

## Limitaciones y advertencias

- La model card declara explicitamente que el "bake" no esta probado en los pesos de este commit: varias filas del gate figuran como `pending` o `fail`, incluida `forward-reads-circuit` como `fail`.
- No se ha ejecutado una carga completa con `from_pretrained` (`STOCK-LOAD.json` ausente) ni existe mapa de pesos validado, por lo que el comportamiento real del checkpoint no esta verificado.
- La model card retira afirmaciones previas sobre circuitos SHA-256, QWork/1 y Leanify/1 en los pesos; no deben asumirse esas capacidades.
- No hay plantilla de chat upstream, lo que complica el uso conversacional sin adaptacion.
- No se dispone de datos sobre sesgos, tasa de alucinacion, limites de contexto ni rendimiento por idioma.
- El repositorio no incluye cuantizaciones (GGUF u otras), lo que restringe el despliegue en entornos de bajos recursos.
- Riesgo de que el contenido de la model card incluya material promocional ajeno al modelo (enlaces a una radio online), lo que reduce la fiabilidad de la documentacion.
- Licencia Apache 2.0 permite uso comercial, pero al tratarse de un derivado experimental conviene validar el checkpoint antes de llevarlo a produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/PaddleOCR-VL-1.8-Qwencoin
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- PRs de TensorFold mencionados en la model card: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Enlace promocional incluido en la model card (no relacionado con el modelo): https://fullstacc.fun
