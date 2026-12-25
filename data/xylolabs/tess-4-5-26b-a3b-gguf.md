# Xylolabs/Tess-4.5-26B-A3B-GGUF

## Resumen

Tess-4.5-26B-A3B-GGUF es la conversion a formato GGUF del modelo Tess-4.5-26B-A3B, desarrollado por Continuity Research (bajo el identificador migtissera) y cuantizado por Xylolabs para su uso en llama.cpp. Se trata de un modelo de tipo Mixture-of-Experts (MoE) con 26,4 mil millones de parametros totales y 3,4 mil millones activos por token, disenado principalmente para tareas de codigo agentico, razonamiento multi-paso y comprension de imagenes y texto.

El modelo se construye sobre la receta de post-entrenamiento del Tess-4.5-594B-A17B aplicada a la arquitectura Inkling 2 Mini de Thinking Machines. Segun la model card del modelo base, alcanza un 82,4 % en SWE-Bench Pro v2 Hard (42 de 51 tareas) y un 67,2 % en LongBench v2 con contexto de 1M tokens, con una ventana de contexto de 1.048.576 tokens heredada del base. Su relevancia actual radica en que lleva capacidades de codigo agentico de nivel frontier a un checkpoint de unos 17,6 GB cuantizado en NVFP4-XL, ejecutable en una GPU de 24 GB o en un Mac con 32 GB de memoria unificada.

La version GGUF que aqui se documenta ofrece cuatro niveles de cuantizacion (NVFP4, NVFP4-XL, IQ4_XS y Q2_K) con metricas de fidelidad medidas frente a pesos F32, e incluye el torre de vision en un archivo mmproj separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con capas en bucle (looped MoE); 24 capas, las 12 centrales se ejecutan 3 veces por token (48 visitas), enrutando a 8 de 128 expertos |
| Parametros totales | 26.070.390.272 (26,4B segun la model card; 5,4B efectivos en 3 pasadas de bucle) |
| Parametros activos | 3,4B por token unicos (3,4B segun la card; 5,4B efectivos con el bucle) |
| Longitud de contexto | 1.048.576 tokens (1M); recomendado 32K con NVFP4-XL en 24 GB y 64K con NVFP4 en 32 GB |
| Tipos de cuantizacion | NVFP4, NVFP4-XL, IQ4_XS, Q2_K (GGUF); el checkpoint original usa NVFP4/MXFP8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con archivo mmproj para la torre de vision e imatrix sidecar (`Tess-4.5-26B-A3B.imatrix`, 90,77 MB) |

## Arquitectura y entrenamiento

Tess-4.5-26B-A3B emplea un Mixture-of-Experts con mecanismo de bucle de capas: el modelo tiene 24 capas, pero las 12 intermedias se ejecutan tres veces por token, lo que supone 48 visitas de capa y unas 5,4B de parametros efectivos por token sobre los 3,4B activos unicos. El enrutamiento selecciona 8 expertos de un total de 128. Esta combinacion de bucle y MoE permite mantener una huella de 26,4B totales y 3,4B activos mientras se aumenta la profundidad efectiva del calculo por token.

No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en la informacion proporcionada. Si se sabe que la receta de post-entrenamiento se realizo sobre sesiones reales de ingenieria, tomada del modelo hermano Tess-4.5-594B-A17B, y que el modelo es un reemplazo directo de Inkling 2 Mini de Thinking Machines (mismo layout de checkpoint, mismas recetas de servido y hardware), lo que indica continuidad arquitectonica y de entrenamiento con dicho modelo.

La conversion a GGUF parte directamente de los pesos NVFP4 del modelo original, con la torre de vision separada en un archivo mmproj. La cuantizacion emplea imatrix y se midieron divergencias KL y acuerdos top-1 frente a pesos F32 en llama.cpp con chunks de 512 tokens de WikiText-2, chat y texto retenido.

## Capacidades

- Generacion de texto conversacional en ingles, manteniendo comportamiento de chat cuando no se usan herramientas.
- Codigo agentico: el modelo lee el directorio de trabajo y las herramientas disponibles, razona antes de actuar y mantiene su razonamiento a lo largo de los turnos de un bucle de agente.
- Razonamiento multi-paso extendido, evaluado con `reasoning_effort: "xhigh"` segun la card.
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante la torre de vision en el archivo mmproj.
- Ventana de contexto de 1M tokens verificada en LongBench v2, util para repositorios completos y documentos largos.
- Compatibilidad con llama.cpp (release b12611 o posterior) y flags `--jinja` para plantillas de chat.
- Etiquetas think mencionadas en la model card, que describen el mantenimiento del razonamiento entre turnos.

## Casos de uso

- Atencion al cliente automatizada: con hasta 1M tokens de contexto, el modelo puede gestionar conversaciones multi-turno cargando historial extenso y documentacion de producto sin truncar, manteniendo el modo conversacional al no necesitar herramientas.
- Generacion de codigo en produccion con agentes: soporta la lectura del repositorio y el razonamiento sostenido entre turnos, por lo que encaja en pipelines de CI/CD donde un agente resuelve tareas de mantenimiento o parcheo sobre el codigo.
- Asistentes de programacion locales: al caber en una RTX 4090 de 24 GB (NVFP4-XL, 17,6 GB, 32K de contexto) o en un Mac de 32 GB, permite desplegar un asistente de codigo que no sale del entorno del desarrollador.
- Analisis de imagenes en flujos de trabajo de documentacion: mediante el archivo mmproj y `llama-mtmd-cli`, se pueden describir capturas de pantalla, diagramas o imagenes adjuntas en tareas de soporte tecnico.
- Revision de repositorios y documentacion larga: el contexto de 1M tokens permite analizar bases de codigo completas o contratos extensos en una sola pasada, con utilidad en auditoria y extraccion de informacion.
- Demos y prototipado de agentes en hardware de consumo: al ser drop-in replacement de Inkling 2 Mini, permite reproducir recetas de agente en un portatil o estacion de trabajo con GPU unica, sin infraestructura de cluster.
- Evaluacion y benchmarking de cuantizaciones: las metricas KL y top-1 publicadas para cada cuantizacion permiten elegir el equilibrio entre tamano (9,14 GB a 22,92 GB) y fidelidad para entornos de produccion concretos.

## Benchmarks y rendimiento

La model card del modelo base (Continuity Research) publica resultados frente a Inkling 2 Mini evaluados con `reasoning_effort: "xhigh"`:

| Benchmark | Tess-4.5-26B-A3B | Referencia (base / Inkling 2 Mini) |
|---|---:|---|
| SWE-Bench Pro v2 Hard | 82,4 % (42/51) | 77,9 % (modelo base) |
| LongBench v2 a 1M de contexto | 67,2 % (338/503) | 66,9 % (modelo base) |

La model card de Xylolabs publica, ademas, la fidelidad de las cuantizaciones GGUF frente a pesos F32 (LLama.cpp, 512 tokens, WikiText-2, chat y texto retenido):

| Cuantizacion | Tamano | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---:|---:|
| Xylolabs NVFP4 | 22,92 GB | 0,0024 / 98,00 % | 0,0085 / 97,83 % | 0,0022 / 98,12 % |
| Xylolabs NVFP4-XL | 17,61 GB | 0,0027 / 97,78 % | 0,0105 / 97,72 % | 0,0025 / 98,01 % |
| Xylolabs IQ4_XS | 15,73 GB | 0,0040 / 97,36 % | 0,0107 / 97,28 % | 0,0035 / 97,68 % |
| Xylolabs Q2_K | 9,14 GB | 0,0842 / 87,87 % | 0,1081 / 89,47 % | 0,0706 / 88,95 % |

Para el resto de benchmarks (MMLU, HumanEval, GSM8K y otros) no se han publicado resultados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 17,6 GB (NVFP4-XL) a 24 GB de memoria para 32K de contexto; 22,9 GB (NVFP4) a 32 GB para 64K de contexto; Q2_K en 9,14 GB.
- GPU recomendadas: RTX 5090, RTX PRO 6000, DGX Spark, H100/H200 y Blackwell segun la model card del base con el checkpoint original NVFP4/MXFP8; la card del GGUF menciona una RTX 4090 de 24 GB con NVFP4-XL y 32 GB de memoria (Apple Silicon) como objetivo.
- Compatible con consumer GPU: si, RTX 4090 de 24 GB con NVFP4-XL hasta 32K de contexto; Apple Silicon con 32 GB o mas de memoria unificada.
- Opciones de despliegue: llama.cpp (b12611 o posterior), `llama-server -hf Xylolabs/Tess-4.5-26B-A3B-GGUF:NVFP4-XL --jinja`, `llama-mtmd-cli` para imagenes; el checkpoint original sirve con vLLM o SGLang en una sola GPU de 24–32 GB.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Benchmarks clave | Licencia |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-GGUF (este) | 26,4B | 3,4B | 1M | SWE-Bench Pro v2 Hard 82,4 %; LongBench v2 67,2 % | Apache-2.0 |
| migtissera/Tess-4.5-26B-A3B (base, NVFP4/MXFP8) | 26,4B | 3,4B | 1M | SWE-Bench Pro v2 Hard 77,9 % (base publicado); LongBench v2 66,9 % | Apache-2.0 |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Referencia de comparacion de Tess | no disponible |
| migtissera/Tess-4.5-594B-A17B | 594B | 17B | no disponible | Receta de referencia | no disponible |

La comparacion directa mas relevante es con Inkling 2 Mini (mismo layout y punto de partida del post-entrenamiento) y con el checkpoint original de Tess-4.5-26B-A3B en NVFP4/MXFP8, que sirve con vLLM y SGLang. Los datos de parametros, contexto y benchmarks de Inkling 2 Mini no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo ingles; no hay soporte declarado de castellano ni otros idiomas.
- Riesgo de alucinacion: inherente a los modelos generativos; la ventana de 1M no elimina el riesgo en tareas de recuperacion sobre contexto muy extenso.
- Cuantizaciones agresivas: Q2_K degrada notablemente la fidelidad (KL 0,0842 en WikiText-2 frente a 0,0024 de NVFP4, y top-1 del 87,87 %), por lo que no es recomendable para produccion sensible.
- Requisito de version: llama.cpp b12611 o posterior; versiones anteriores no garantizan soporte del formato NVFP4 ni del bucle de capas.
- Vision restringida al archivo mmproj: sin el cargado de ese sidecar el modelo no procesa imagenes aunque el pipeline sea image-text-to-text.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los componentes de terceros (Thinking Machines' Inkling-2-Mini) heredados en la receta.
- No hay datos publicados de latencia, throughput ni de otros benchmarks (MMLU, HumanEval, GSM8K) para este GGUF; las cifras de SWE-Bench y LongBench proceden del modelo base con el checkpoint original y `reasoning_effort: "xhigh"`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-GGUF
- Modelo base: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- GGUF del modelo base (migtissera): https://huggingface.co/migtissera/Tess-4.5-26B-A3B-GGUF
- Modelo hermano grande: https://huggingface.co/migtissera/Tess-4.5-594B-A17B
- Modelo hermano denso: https://huggingface.co/migtissera/Tess-4.5-27B
- Punto de partida arquitectonico (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pagina del anuncio de Tess 4.5: https://continuityresearch.ai/tess-4-5/
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil en X: https://x.com/migtissera
- Video de lanzamiento: https://huggingface.co/migtissera/Tess-4.5-26B-A3B/resolve/main/assets/tess-4.5-26b-a3b-launch-web.mp4
- Benchmarks detallados (relativo al repo GGUF): ./BENCHMARKS.md
