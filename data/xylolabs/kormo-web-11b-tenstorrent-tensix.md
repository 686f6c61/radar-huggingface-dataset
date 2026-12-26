# Xylolabs/KORMo-Web-11B-Tenstorrent-Tensix

## Resumen

KORMo-Web-11B-Tenstorrent-Tensix es una version cuantizada en bloque de punto flotante (block-floating-point) del modelo KORMo-Web-11B, preparada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo original pertenece a la familia KORMo-VL/KORMo-Web-11B y esta etiquetado en el Hub como `text-generation`, con licencia Apache 2.0.

La pieza diferencial es el formato de pesos: las matrices lineales del decodificador se almacenan como `bfloat8_b` (BFP8) dentro de la rejilla nativa de TT-NN, de modo que los pesos cuantizados son bit-exactos respecto al formato que consumen los nucleos Tensix via `tt-metal` y `ttnn`. Las capas de normalizacion y los embeddings se mantienen en `bf16`. El repositorio ocupa 13,3 GB y contiene un unico directorio empaquetado, `bfp8-packed/`, con safetensors BF16.

Es relevante para desarrolladores que quieran servir un modelo de ~11B de parametros en hardware Tenstorrent sin pasar por una conversion manual a BFP8, y como referencia de la perdida de calidad de una cuantizacion BFP8 frente al modelo original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base etiquetado como text-generation y familia VL) |
| Parametros totales | aproximadamente 11B, segun el nombre del modelo y el modelo base |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8: capas lineales del decodificador en `ttnn.bfloat8_b`; normas y embeddings en `bf16`. El autor menciona tambien la rejilla `ttnn.bfloat4_b` como formato soportado por el cargador |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (almacenamiento en BF16 con matrices cuantizadas bit-exactas a la rejilla BFP8 de TT-NN) |
| Modelo base | KORMo-VL/KORMo-Web-11B (commit `ea9be463`) |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) via `tt-metal` y `ttnn` |
| Tamano del repositorio | 13,3 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base: la model card se limita a indicar que se trata de una cuantizacion de KORMo-VL/KORMo-Web-11B en la que las matrices lineales del decodificador se sustituyen por pesos BFP8 mientras normas y embeddings permanecen en BF16. El procedimiento de cuantizacion pertenece al proyecto `tensix-bfp-gptq`, lo que sugiere una cuantizacion post-entrenamiento del tipo GPTQ adaptada a la rejilla block-floating-point de TT-NN, aunque la model card no detalla el algoritmo, el tamano de bloque ni el dataset de calibracion.

No hay informacion sobre tokens de entrenamiento, composicion del dataset, RLHF, DPO ni innovaciones arquitectonicas del modelo original. Lo unico verificable es la fidelidad numerica declarada de la cuantizacion: KL media frente a BF16 de 0,001044 y Top-1 de coincidencia del 98,48%.

## Capacidades

- Generacion de texto autoregresiva (`pipeline_tag: text-generation`).
- Inferencia sobre hardware Tenstorrent Tensix mediante TT-NN (`ttnn.bfloat8_b`) y el runner `XylolabsInc/tensix-runner`.
- Carga directa con `transformers` ademas de la ruta TT-NN, segun la model card.
- Capacidades de vision: no disponibles. Aunque el modelo base lleva "VL" en el nombre, esta ficha no documenta adaptadores de vision ni procesamiento de imagenes, y el pipeline declarado es text-generation.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent en produccion: cargar `bfp8-packed/` con `tensix-runner` para ejecutar el modelo sobre Wormhole o Blackhole sin conversion manual a BFP8, aprovechando que los pesos ya son bit-exactos respecto a la rejilla TT-NN.
- Evaluacion comparativa de cuantizacion BFP8: usar la KL media (0,001044) y el Top-1 (98,48%) frente a BF16 como referencia reproducible al validar el impacto de la cuantizacion en tareas propias.
- Integracion en `transformers` para pruebas funcionales: cargar el safetensors en un entorno GPU/CPU para validar prompts y salidas antes de mover la carga a TT-NN.
- Prototipos de generacion de texto de ~11B en entornos de laboratorio con hardware Tenstorrent, donde el objetivo es medir throughput y latencia del stack `tt-metal`.
- Benchmarking interno de infraestructura: fijar el modelo como carga de trabajo comun para comparar configuraciones de TT-NN y versiones de `tt-metal`.
- Reproducibilidad de investigacion sobre formatos de bloque: al estar alineado a la rejilla BFP, permite estudiar el efecto del formato en la calidad numericamente sin artefactos de redondeo post-carga.
- Como base para pipelines de generacion de texto en castellano o multilenguaje: no recomendable con la informacion disponible, dado que no se documentan idiomas ni longitudes de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las unicas metricas de calidad declaradas son la KL media frente a BF16 (0,001044) y el porcentaje de acuerdo Top-1 (98,48%).

| Metrica | Valor |
|---|---|
| Formato | Xylolabs BFP8 (`bfp8-packed/`) |
| Tamano empaquetado | 13,270 GB |
| KL media frente a BF16 | 0,001044 |
| Acuerdo Top-1 | 98,48% |

## Requisitos de hardware

- VRAM/DRAM: la ejecucion nativa es sobre Tenstorrent Tensix; en un acelerador de 48 GB (Wormhole n150) los 13,3 GB del repositorio dejan margen para pesos y estados intermedios. No hay datos de latencia ni throughput.
- GPU: no disponible. Se menciona la carga con `transformers`, pero sin especificar GPU soportadas.
- Cabe en GPU de consumo: no disponible; no se documenta la VRAM necesaria para cargar el safetensors en CUDA.
- Despliegue recomendado: `XylolabsInc/tensix-runner` y `XylolabsInc/tensix-bfp-gptq` sobre `tt-metal`/`ttnn`; el cargador tambien menciona la rejilla `ttnn.bfloat4_b`.
- vLLM, llama.cpp, Ollama o TGI: no documentados para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Hardware objetivo | Licencia |
|---|---|---|---|---|
| KORMo-Web-11B-Tenstorrent-Tensix | ~11B | BFP8 (`bfloat8_b`) | Tenstorrent Tensix | Apache 2.0 |
| KORMo-VL/KORMo-Web-11B (base) | ~11B | BF16 | GPU generalista | Apache 2.0 |

No se dispone de informacion sobre otros modelos comparables (mismo tamano y mismo backend) en la documentacion consultada. Los datos de arquitectura, contexto y benchmarks del modelo base no estan disponibles en esta ficha, por lo que la comparativa se limita a formato y hardware de ejecucion.

## Limitaciones y advertencias

- La model card no documenta sesgos, idiomas ni comportamiento en dominios sensibles.
- Riesgo de alucinacion: no evaluado; no hay benchmarks de factibilidad.
- La cuantizacion BFP8 introduce una desviacion no nula (KL 0,001044, Top-1 98,48%), por debajo de la fidelidad BF16 en tareas de razonamiento o generacion larga.
- No se documenta longitud de contexto ni soporte de vision, pese al sufijo "VL" del modelo base; no asumir multimodalidad.
- La licencia Apache 2.0 cubre el repositorio, pero la model card declara que es un proyecto comunitario independiente no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Wormhole y Blackhole son marcas de Tenstorrent Inc.
- Uso comercial: permitido por Apache 2.0, pero sujeto a las condiciones de la licencia del modelo base KORMo-VL/KORMo-Web-11B, cuya licencia exacta no se detalla en esta informacion.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion externa ni mantenimiento continuado.
- El despliegue depende de herramientas especificas (`tensix-runner`, versione de `tt-metal`); cambios en TT-NN pueden afectar la compatibilidad bit-exacta.

## Enlaces

- Repositorio: https://huggingface.co/Xylolabs/KORMo-Web-11B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Runner: https://github.com/XylolabsInc/tensix-runner
- Cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de Model Zoo: https://modelzoo.xylolabs.com/m/kormo-web-11b-tenstorrent-tensix/
