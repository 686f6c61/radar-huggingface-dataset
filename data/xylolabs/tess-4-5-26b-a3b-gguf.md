# Xylolabs/Tess-4.5-26B-A3B-GGUF

## Resumen

Tess-4.5-26B-A3B-GGUF es una cuantización en formato GGUF del modelo Tess-4.5-26B-A3B, publicada por Xylolabs a partir de los pesos NVFP4 del modelo original de migtissera (Continuity Research). Está pensada para ejecutarse en llama.cpp, con soporte de entrada de imagen y texto (la torre de visión se distribuye en un archivo mmproj separado) y sin incluir el borrador de predicción multi-token.

El modelo base es un Mixture-of-Experts con bucles: 26.400 millones de parámetros totales, 3.400 millones activos por token (5.400 millones efectivos a lo largo de tres pasadas de bucle), 24 capas de las cuales las 12 centrales se ejecutan tres veces por token (48 visitas de capa) y enrutamiento a 8 de 128 expertos. Su ventana de contexto es de 1.048.576 tokens, y está orientado a tareas agénticas de programación y razonamiento de largo alcance.

La relevancia de esta publicación concreta es práctica: ofrece cuantizaciones NVFP4, NVFP4-XL, IQ4_XS y Q2_K con métricas de fidelidad frente a los pesos F32, de modo que el modelo puede desplegarse en una única GPU de 24 GB o en un Mac con 32 GB de memoria unificada sin renunciar a la ventana de contexto completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con bucle (24 capas, las 12 centrales repetidas 3 veces; 8 de 128 expertos activos) |
| Parametros totales | 26.070.390.272 (26,4B segun la model card) |
| Parametros activos | 3,4B por token (5,4B efectivos en las 3 pasadas de bucle) |
| Longitud de contexto | 1.048.576 tokens en el modelo base; 32K con NVFP4-XL en 24 GB y 64K con NVFP4 en 32 GB segun la tabla de hardware de la model card |
| Tipos de cuantizacion | NVFP4, NVFP4-XL, IQ4_XS, Q2_K (todas en GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); torre de vision en archivo mmproj separado; sin borrador de prediccion multi-token |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts con mecanismo de bucle: de las 24 capas, las 12 centrales se ejecutan tres veces por token, lo que produce 48 visitas de capa y un total efectivo de 5,4B parametros activos frente a los 3,4B unicos por token. El enrutamiento selecciona 8 expertos de 128. El checkpoint original se distribuye en NVFP4/MXFP8 y el modelo esta disenado como sustituto directo de Thinking Machines Inkling 2 Mini, con el mismo diseno de checkpoint, recetas de servicio y requisitos de hardware.

Segun la model card del modelo base, el post-entrenamiento aplica la receta de Tess-4.5-594B-A17B sobre sesiones reales de ingenieria, con evaluacion en `reasoning_effort: "xhigh"`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. La cuantizacion de Xylolabs parte de los pesos NVFP4 del propio modelo y utiliza un archivo imatrix (`Tess-4.5-26B-A3B.imatrix`, 90,77 MB) para calibrar las cuantizaciones de menor precision.

## Capacidades

- Generacion de texto conversacional y razonamiento previo a la accion, con persistencia del razonamiento a lo largo de los turnos de un bucle agente.
- Programacion y resolucion de tareas de ingenieria de software de largo alcance (82,4% en SWE-Bench Pro v2 Hard).
- Razonamiento sobre contextos muy largos: ventana de 1.048.576 tokens verificada en LongBench v2.
- Entrada de imagen y texto (pipeline `image-text-to-text`), con la torre de vision en el archivo mmproj.
- Lectura del directorio de trabajo y uso de las herramientas que se le proporcionan.
- Comportamiento conversacional cuando no se requieren herramientas.
- Etiquetas think para el modo de razonamiento (mencionadas en la model card del modelo base mediante `reasoning_effort`).
- Soporte multilingue limitado al ingles.

## Casos de uso

- Agentes de programacion autonomos: el modelo lee el directorio de trabajo, razona antes de actuar y mantiene el razonamiento entre turnos, lo que permite ejecutar bucles agente multi-paso sobre repositorios reales con 82,4% de resolucion en SWE-Bench Pro v2 Hard.
- Revision y refactorizacion de codebases grandes: la ventana de 1M tokens permite cargar ficheros y contexto de repositorio completos sin troceado agresivo, con 67,2% en LongBench v2 a 1M de contexto.
- Asistente de desarrollo en estacion de trabajo local: con la cuantizacion NVFP4-XL (17,6 GB) se ejecuta en una RTX 4090 de 24 GB o en un Mac de 32 GB, manteniendo el codigo y los datos dentro de la maquina.
- Analisis de imagenes tecnicas: capturas de pantalla, diagramas o fotografias de documentacion mediante `llama-mtmd-cli` con el archivo mmproj, combinando vision y razonamiento de texto en la misma sesion.
- Automatizacion de tareas de ingenieria en CI/CD: integrado via `llama-server` con `--jinja` para plantillas de chat, puede atender peticiones de revision de cambios o generacion de parches en un servicio interno.
- Atencion tecnica especializada en ingles: conversaciones multi-turno con contexto largo sobre documentacion y codigo, con modo conversacional cuando no se invocan herramientas.
- Sustitucion directa de Inkling 2 Mini: al compartir diseno de checkpoint y recetas de servicio, permite migrar despliegues existentes sin cambiar hardware ni infraestructura.

## Benchmarks y rendimiento

Rendimiento del modelo base frente a Inkling 2 Mini (evaluado a `reasoning_effort: "xhigh"`):

| Benchmark | Tess-4.5-26B-A3B | Inkling 2 Mini (card) |
|---|---:|---:|
| SWE-Bench Pro v2 Hard (51 tareas) | 82,4% (42/51) | 77,9% |
| LongBench v2, 503 preguntas a 1M de contexto | 67,2% (338/503) | 66,9% |

Fidelidad de las cuantizaciones GGUF de Xylolabs frente a los pesos F32 (llama.cpp, bloques de 512 tokens de WikiText-2, chat y texto reservado):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 22,92 GB | 0,0024 | 98,00% | 0,0085 | 97,83% | 0,0022 | 98,12% |
| Xylolabs NVFP4-XL | 17,61 GB | 0,0027 | 97,78% | 0,0105 | 97,72% | 0,0025 | 98,01% |
| Xylolabs IQ4_XS | 15,73 GB | 0,0040 | 97,36% | 0,0107 | 97,28% | 0,0035 | 97,68% |
| Xylolabs Q2_K | 9,14 GB | 0,0842 | 87,87% | 0,1081 | 89,47% | 0,0706 | 88,95% |

## Requisitos de hardware

- VRAM estimada: 17,6 GB para NVFP4-XL, 22,9 GB para NVFP4, 15,7 GB para IQ4_XS y 9,1 GB para Q2_K (tamanos de archivo; hay que sumar el archivo mmproj de vision y la cache KV).
- GPU recomendadas: RTX 4090 (24 GB), RTX 5090, RTX PRO 6000, DGX Spark, H100/H200 y Blackwell para el checkpoint del modelo base con vLLM o SGLang.
- Consumer GPU: si, la cuantizacion NVFP4-XL cabe en una RTX 4090 de 24 GB con contexto de hasta 32K; la NVFP4 cabe en 32 GB con hasta 64K.
- Apple Silicon: la cuantizacion NVFP4-XL de 17,6 GB se ejecuta en llama.cpp con 32 GB o mas de memoria unificada.
- Opciones de despliegue: llama.cpp (release b12611 o posterior, obligatorio), `llama-server` y `llama-mtmd-cli` para vision; vLLM y SGLang para el checkpoint del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B (esta ficha, GGUF) | 26,4B totales / 3,4B activos | 1.048.576 tokens | 82,4% SWE-Bench Pro v2 Hard; 67,2% LongBench v2 a 1M | Apache-2.0 | Hugging Face (migtissera y Xylolabs) |
| Inkling 2 Mini | no disponible | no disponible | 77,9% SWE-Bench Pro v2 Hard; 66,9% LongBench v2 a 1M | no disponible | Hugging Face |
| Tess-4.5-27B | 27B | no disponible | no disponible | no disponible | Hugging Face |
| Tess-4.5-594B-A17B | 594B / 17B activos | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- La cuantizacion Q2_K degrada notablemente la fidelidad (KL de 0,0842 en WikiText-2 y 87,87% de acuerdo top-1), por lo que no es recomendable para produccion.
- El borrador de prediccion multi-token no esta incluido en esta publicacion GGUF, de modo que no se dispone de decodificacion especulativa con ese componente.
- Requiere llama.cpp release b12611 o posterior; versiones anteriores no son compatibles.
- La torre de vision vive en un archivo mmproj separado: sin el, el modelo solo procesa texto.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser un modelo orientado a agentes que actua sobre el directorio de trabajo y herramientas, conviene limitar permisos en produccion.
- Los limites de contexto practicos dependen de la cuantizacion y la memoria: 32K con NVFP4-XL en 24 GB y 64K con NVFP4 en 32 GB, muy por debajo de los 1M tokens del modelo base.
- Licencia Apache-2.0, permisiva para uso comercial, pero el modelo base y el modelo sobre el que se construye (Inkling 2 Mini) deben verificarse por separado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-GGUF
- Modelo base: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- GGUF del modelo base: https://huggingface.co/migtissera/Tess-4.5-26B-A3B-GGUF
- Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Tess-4.5-594B-A17B: https://huggingface.co/migtissera/Tess-4.5-594B-A17B
- Tess-4.5-27B: https://huggingface.co/migtissera/Tess-4.5-27B
- Pagina del modelo en Continuity Research: https://continuityresearch.ai/tess-4-5/
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil del autor en X: https://x.com/migtissera
