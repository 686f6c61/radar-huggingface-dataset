# Xylolabs/Tess-4.5-26B-A3B-GGUF

## Resumen

Tess-4.5-26B-A3B es un modelo de lenguaje y vision de tipo Mixture-of-Experts (MoE) con bucle de capas, desarrollado por Continuity Research (migtissera). La ficha que nos ocupa es la cuantizacion GGUF publicada por Xylolabs, que parte de los pesos NVFP4 originales del modelo y los convierte a formatos compatibles con llama.cpp. El modelo resuelve el problema de desplegar un agente de codificacion con contexto ultralargo en hardware de consumo: con 26.070.390.272 parametros totales y unos 3,4B activos por token, cabe en una unica GPU de 24 GB.

La relevancia actual es doble. Por un lado, el modelo base declara un 82,4 % en SWE-Bench Pro v2 Hard (42 de 51 tareas) y un 67,2 % en LongBench v2 con contexto de 1M de tokens. Por otro, esta version GGUF permite ejecutarlo en llama.cpp desde una RTX 4090 de 24 GB hasta una B200 de 192 GB, con niveles de cuantizacion que van de 9,14 GB a 22,92 GB. La licencia Apache-2.0 elimina friccion para uso comercial.

La arquitectura combina un transformer MoE con un esquema de repeticion de capas ("inkling2-loop"): las 12 capas centrales de las 24 se ejecutan tres veces por token, dando 48 visitas de capa y 5,4B de parametros efectivos. El modelo es multimodal (image-text-to-text) e incluye un tower de vision separado en el fichero mmproj.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con bucle de capas (inkling2-loop); 24 capas, las 12 centrales se ejecutan 3 veces por token (48 visitas de capa) |
| Parametros totales | 26.070.390.272 (26,4B) |
| Parametros activos | 3,4B unicos por token; 5,4B efectivos a lo largo de las 3 pasadas de bucle; 8 de 128 expertos por token |
| Longitud de contexto | Hasta 1M de tokens (segun hardware); 512K con 48 GB de VRAM; 64K en RTX 5090; 32K en RTX 4090/3090 con NVFP4-XL |
| Tipos de cuantizacion | NVFP4 (22,92 GB), NVFP4-XL (17,61 GB), IQ4_XS (15,73 GB), Q2_K (9,14 GB); mmproj Q8_0 (0,35 GB) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en NVFP4/MXFP8 |

## Arquitectura y entrenamiento

El modelo es un MoE con 26,4B de parametros totales y 3,4B activos por token, organizado en 24 capas. La innovacion estructural es el bucle de capas: las 12 capas centrales se ejecutan tres veces por token, lo que produce 48 visitas de capa y eleva los parametros efectivos a 5,4B. El enrutamiento selecciona 8 de 128 expertos por token. Esta construccion busca aumentar la profundidad efectiva sin incrementar el coste de memoria, manteniendo el checkpoint en torno a 20 GB en NVFP4.

El modelo base deriva de thinkingmachines/Inkling-2-Mini y ha sido afinado por Continuity Research con una receta orientada a agentes de codificacion ("agentic-coding recipe"). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO, por lo que esos datos deben considerarse no disponibles. El pipeline es image-text-to-text: el tower de vision se distribuye por separado en el fichero mmproj (Q8_0, 0,35 GB) y el borrador de prediccion multi-token (multi-token prediction draft) no se incluye en esta publicacion GGUF.

La cuantizacion de Xylolabs parte de los pesos NVFP4 del modelo original, no de los pesos F32, y emplea una importance matrix (imatrix) propia de 90,77 MB para generar los niveles IQ4_XS y Q2_K. La model card reporta divergencia KL media y acuerdo top-1 frente a los pesos F32 en llama.cpp, con fragmentos de 512 tokens de WikiText-2, chat y texto reservado.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M de tokens.
- Razonamiento agéntico y resolucion de tareas de ingenieria de software de varios pasos (SWE-Bench Pro v2 Hard).
- Generacion y edicion de codigo en repositorios reales, incluyendo tareas de tipo issue-to-patch.
- Comprension de imagenes: pipeline image-text-to-text con tower de vision en mmproj; admite prompts con imagen mediante llama-mtmd-cli.
- Capacidad de contexto largo verificada en LongBench v2 a 1M de tokens.
- Soporte de plantilla de chat con Jinja (flag `--jinja` en llama.cpp), lo que habilita tool calling y formato conversacional estructurado.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta modo thinking explicito ni soporte de audio en la informacion disponible.

## Casos de uso

- Agente de resolucion de issues en produccion: el modelo puede recibir un issue y el arbol del repositorio, razonar en varios pasos y proponer un parche. Su 82,4 % en SWE-Bench Pro v2 Hard lo situa como candidato para pipelines de CI que generan pull requests automaticas.
- Asistente de codificacion en el IDE con contexto de repositorio completo: gracias a la ventana de hasta 1M de tokens en H100/H200, puede indexar varios ficheros y mantener coherencia entre modulos sin trocear el contexto.
- Revision de codigo y analisis de diffs largos: con 512K de contexto en configuraciones de 48 GB, permite revisar cambios que abarcan cientos de ficheros en una sola pasada.
- Procesamiento de documentacion tecnica con imagenes: al ser image-text-to-text, puede extraer informacion de diagramas de arquitectura, capturas de pantalla de errores o esquemas junto al texto asociado.
- Despliegue en estacion de trabajo con RTX 4090: el fichero NVFP4-XL de 17,6 GB permite ejecutar el modelo con 32K de contexto en 24 GB de VRAM, adecuado para prototipado y uso individual sin infraestructura cloud.
- Automatizacion de tareas de refactorizacion a gran escala: la combinacion de contexto largo y capacidad de codigo permite reescribir modulos completos manteniendo las interfaces y los tests existentes.
- Servicio de atencion a desarrolladores internos: con tool calling habilitado via `--jinja`, el modelo puede consultar APIs internas, tickets y bases de conocimiento antes de responder.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo base (Continuity Research):

| Benchmark | Tess-4.5-26B-A3B | Modelo base (referencia) |
|---|---|---|
| SWE-Bench Pro v2 Hard | 82,4 % (42/51) | 77,9 % |
| LongBench v2 a 1M de contexto | 67,2 % (338/503) | 66,9 % |

Calidad de cuantizacion GGUF de Xylolabs (divergencia KL media y acuerdo top-1 frente a F32, llama.cpp, fragmentos de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Texto reservado KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 | 22,92 GB | 0,0024 | 98,00 % | 0,0085 | 97,83 % | 0,0022 | 98,12 % |
| NVFP4-XL | 17,61 GB | 0,0027 | 97,78 % | 0,0105 | 97,72 % | 0,0025 | 98,01 % |
| IQ4_XS | 15,73 GB | 0,0040 | 97,36 % | 0,0107 | 97,28 % | 0,0035 | 97,68 % |
| Q2_K | 9,14 GB | 0,0842 | 87,87 % | 0,1081 | 89,47 % | 0,0706 | 88,95 % |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada: 17,6 GB para NVFP4-XL y 22,9 GB para NVFP4 (pesos); el contexto adicional consume cache KV aparte.
- RTX 4090 / RTX 3090 (24 GB): NVFP4-XL con 32K de contexto.
- RTX 5090 (32 GB): NVFP4 con 64K de contexto.
- RTX 6000 Ada o 2 x 24 GB (48 GB): NVFP4 con 512K de contexto.
- H100 (80 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB): NVFP4 con 1M de contexto.
- RTX PRO 6000 Blackwell (96 GB GDDR7), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB), M5 Ultra (256/512 GB): NVFP4 con 1M de contexto.
- Si cabe en GPU de consumo: si, en RTX 4090/3090 con NVFP4-XL y en RTX 5090 con NVFP4.
- Opciones de despliegue: llama.cpp (release b12611 o superior) mediante `llama-server` y `llama-mtmd-cli`; el modelo base admite vLLM y SGLang con el checkpoint NVFP4/MXFP8.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B (esta ficha, GGUF) | 26,4B / 3,4B | Hasta 1M | Apache-2.0 | GGUF, NVFP4 | 82,4 % SWE-Bench Pro v2 Hard; multimodal |
| Tess-4.5-27B | No disponible | No disponible | No disponible | No disponible | Variante densa de la misma familia, citada en la model card |
| Tess-4.5-594B-A17B | 594B / 17B | No disponible | No disponible | No disponible | Variante grande de la misma familia, citada en la model card |
| Inkling-2-Mini | No disponible | No disponible | No disponible | No disponible | Modelo base sobre el que se construye Tess-4.5 |

No se dispone de datos de benchmarks de los modelos de la familia mas alla de los citados, ni de comparaciones con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la informacion disponible.
- Alucinacion: no se han publicado tasas de alucinacion; en tareas de codigo y contexto largo conviene validar las salidas con tests.
- Idioma: la model card declara unicamente ingles, por lo que el rendimiento en castellano no esta garantizado.
- Contexto: las cifras de 512K y 1M dependen de la VRAM disponible; en configuraciones de 24 GB el contexto practico baja a 32K.
- Cuantizacion Q2_K: la caida de calidad es notable (KL 0,0842 en WikiText-2, top-1 87,87 %), por lo que no se recomienda para produccion.
- El borrador de prediccion multi-token no se incluye en el GGUF, de modo que no se aprovecha la decodificacion especulativa nativa del modelo base.
- La cuantizacion parte de pesos NVFP4, no de F32, lo que anade una perdida adicional respecto al modelo original.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de Inkling-2-Mini por si imponen requisitos adicionales.
- Requiere llama.cpp b12611 o superior; versiones anteriores pueden no cargar correctamente el modelo.
- El fichero mmproj es imprescindible para las capacidades de vision y se distribuye por separado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-GGUF
- Modelo base: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- GGUF del autor original: https://huggingface.co/migtissera/Tess-4.5-26B-A3B-GGUF
- Variante 594B: https://huggingface.co/migtissera/Tess-4.5-594B-A17B
- Variante 27B: https://huggingface.co/migtissera/Tess-4.5-27B
- Modelo de origen del que deriva el base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pagina del modelo en Continuity Research: https://continuityresearch.ai/tess-4-5/
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil del autor en X: https://x.com/migtissera
