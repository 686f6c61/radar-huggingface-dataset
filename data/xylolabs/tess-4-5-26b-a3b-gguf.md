# Xylolabs/Tess-4.5-26B-A3B-GGUF

## Resumen

Tess-4.5-26B-A3B-GGUF es la distribucion en formato GGUF del modelo Tess-4.5-26B-A3B, desarrollado por Continuity Research (migtissera) y cuantizado por Xylolabs para su uso con llama.cpp. Se trata de un modelo de lenguaje de tipo Mixture-of-Experts con 26.070.390.272 parametros totales (26,4B) y 3,4B parametros activos por token, disenado especificamente para tareas de codigo agentico y razonamiento de largo contexto. El checkpoint original esta pensado para ejecutarse en una sola GPU de 24-32 GB, y esta version GGUF reduce el peso a 17,61 GB en su variante NVFP4-XL.

El modelo hereda la receta de post-entrenamiento de Tess-4.5-594B-A17B aplicada sobre la arquitectura Inkling 2 Mini de Thinking Machines. Su relevancia actual radica en que combina una ventana de contexto de 1.048.576 tokens con un rendimiento destacado en SWE-Bench Pro v2 Hard (82,4%, 42 de 51 tareas) y LongBench v2 a 1M de contexto (67,2%, 338 de 503), todo bajo licencia Apache-2.0 y ejecutable en hardware de consumo.

La version GGUF mantiene la torre de vision en un archivo mmproj separado, por lo que el pipeline declarado es image-text-to-text. El autor de la cuantizacion es Xylolabs y el modelo base es migtissera/Tess-4.5-26B-A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con bucle (looped MoE); 24 capas, las 12 centrales se ejecutan 3 veces por token (48 visitas de capa), enrutando a 8 de 128 expertos |
| Parametros totales | 26.070.390.272 (26,4B) |
| Parametros activos | 3,4B unicos por token (5,4B efectivos en 3 pasadas de bucle) |
| Longitud de contexto | 1.048.576 tokens (1M) en el modelo base; 32K en NVFP4-XL con 24 GB y 64K en NVFP4 con 32 GB segun la tabla de hardware del autor |
| Tipos de cuantizacion | NVFP4, NVFP4-XL, IQ4_XS, Q2_K (archivos GGUF); el checkpoint original usa NVFP4/MXFP8 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); torre de vision en archivo mmproj separado; sidecar imatrix de 90,77 MB |

## Arquitectura y entrenamiento

Tess-4.5-26B-A3B emplea una arquitectura Mixture-of-Experts con bucle: de sus 24 capas, las 12 centrales se ejecutan tres veces por token, lo que resulta en 48 visitas de capa por token. El enrutamiento selecciona 8 de 128 expertos en cada paso, dando lugar a 3,4B parametros activos unicos por token y 5,4B efectivos considerando las tres pasadas del bucle. El checkpoint completo ocupa 20,2 GB en NVFP4/MXFP8 y esta disenado para servirse con vLLM o SGLang en una sola GPU.

El entrenamiento parte de Inkling 2 Mini de Thinking Machines y aplica la receta completa de post-entrenamiento de Tess-4.5-594B-A17B, basada en sesiones reales de ingenieria. El modelo esta optimizado para razonar antes de actuar, mantener el razonamiento a lo largo de los turnos de un bucle de agente y permanecer conversacional cuando no se necesitan herramientas. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO.

La cuantizacion GGUF de Xylolabs parte de los propios pesos NVFP4 del modelo, con la torre de vision aislada en el archivo mmproj. Requiere llama.cpp release b12611 o superior.

## Capacidades

- Generacion de texto y razonamiento en modo agente, con esfuerzo de razonamiento configurable (el autor evalua con `reasoning_effort: "xhigh"`).
- Generacion y resolucion de codigo en tareas de ingenieria de software reales (SWE-Bench Pro v2 Hard).
- Soporte de tool calling y function calling, con lectura del directorio de trabajo y de las herramientas proporcionadas.
- Razonamiento multi-paso y mantenimiento del razonamiento entre turnos de un bucle de agente.
- Contexto largo de hasta 1.048.576 tokens, verificado en LongBench v2 a 1M.
- Capacidades de vision (pipeline image-text-to-text, torre de vision en mmproj).
- Modo conversacional cuando no se requieren herramientas.
- Soporte unicamente en ingles.

## Casos de uso

- Resolucion automatica de incidencias de software: el modelo puede recibir un repositorio y una descripcion de bug, razonar sobre el codigo y proponer un parche, aprovechando su 82,4% en SWE-Bench Pro v2 Hard y su capacidad de leer el directorio de trabajo.
- Agentes de codigo en pipelines de CI/CD: con tool calling y razonamiento multi-paso, puede integrarse en flujos que ejecutan pruebas, interpretan fallos y aplican correcciones de forma iterativa.
- Analisis de repositorios completos: la ventana de 1M tokens permite cargar bases de codigo extensas y responder preguntas sobre arquitectura, dependencias o historial sin trocear el contexto.
- Asistentes de desarrollo en local: al caber en una RTX 4090 de 24 GB (17,6 GB en NVFP4-XL) o en un Mac de 32 GB, permite ejecutar un agente de codigo sin enviar codigo propietario a la nube.
- Revision de codigo asistida con imagenes: gracias a la torre de vision, puede analizar capturas de interfaces, diagramas de arquitectura o errores en pantalla junto con el codigo fuente.
- Extraccion y sintesis sobre documentos largos: con 1M de contexto y 67,2% en LongBench v2, es adecuado para resumir o responder preguntas sobre manuales, expedientes o documentacion tecnica extensa.
- Sustitucion directa de Inkling 2 Mini: mismo layout de checkpoint, mismas recetas de serving y mismo hardware, lo que facilita migrar despliegues existentes sin cambios de infraestructura.

## Benchmarks y rendimiento

Rendimiento del modelo base frente a Inkling 2 Mini (cifras publicadas en la model card):

| Benchmark | Tess-4.5-26B-A3B | Inkling 2 Mini (card) |
|---|---:|---:|
| SWE-Bench Pro v2 Hard (51 tareas) | 82,4% (42/51) | 77,9% |
| LongBench v2, 503 preguntas a 1M de contexto | 67,2% (338/503) | 66,9% |

Fidelidad de las cuantizaciones GGUF frente a los pesos F32 (llama.cpp, fragmentos de 512 tokens de WikiText-2, chat y texto reservado):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | 22,92 GB | 0,0024 | 98,00% | 0,0085 | 97,83% | 0,0022 | 98,12% |
| Xylolabs NVFP4-XL | 17,61 GB | 0,0027 | 97,78% | 0,0105 | 97,72% | 0,0025 | 98,01% |
| Xylolabs IQ4_XS | 15,73 GB | 0,0040 | 97,36% | 0,0107 | 97,28% | 0,0035 | 97,68% |
| Xylolabs Q2_K | 9,14 GB | 0,0842 | 87,87% | 0,1081 | 89,47% | 0,0706 | 88,95% |

## Requisitos de hardware

- VRAM estimada: 17,61 GB para NVFP4-XL y 22,92 GB para NVFP4; IQ4_XS ocupa 15,73 GB y Q2_K 9,14 GB.
- GPU recomendadas segun el autor: RTX 5090, RTX PRO 6000, DGX Spark, H100/H200 y Blackwell para el checkpoint original con vLLM o SGLang.
- En GPU de consumo: NVFP4-XL cabe en una RTX 4090 de 24 GB con contexto de hasta 32K; NVFP4 requiere 32 GB para 64K. En Apple Silicon, 32 GB o mas de memoria unificada.
- Opciones de despliegue: llama.cpp (release b12611 o superior) con `llama-server` o `llama-mtmd-cli`; el checkpoint original soporta vLLM y SGLang.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-Bench Pro v2 Hard | LongBench v2 (1M) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Tess-4.5-26B-A3B (este modelo) | 26,4B totales / 3,4B activos | 1.048.576 | 82,4% | 67,2% | Apache-2.0 | GGUF en HF; checkpoint NVFP4/MXFP8 |
| Inkling 2 Mini | no disponible | no disponible | 77,9% | 66,9% | no disponible | HF (thinkingmachines/Inkling-2-Mini) |
| Tess-4.5-594B-A17B | 594B (17B activos) | 1M | no disponible | no disponible | no disponible | HF (migtissera/Tess-4.5-594B-A17B) |
| Tess-4.5-27B | 27B (no MoE, segun nombre) | no disponible | no disponible | no disponible | no disponible | HF (migtissera/Tess-4.5-27B) |

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de codigo donde puede generar APIs o rutas inexistentes; conviene validar con pruebas automatizadas.
- La cuantizacion Q2_K degrada notablemente la fidelidad (KL de 0,0842 en WikiText-2 y top-1 del 87,87% frente a mas del 97% en NVFP4), por lo que no se recomienda para produccion.
- La ventana de contexto efectiva en GGUF depende de la memoria disponible: la tabla del autor limita a 32K con 24 GB y 64K con 32 GB, muy por debajo del 1M del modelo base.
- Requiere llama.cpp b12611 o superior; versiones anteriores pueden no cargar correctamente los pesos NVFP4.
- La torre de vision esta en un archivo mmproj separado, por lo que el despliegue multimodal exige cargar ambos archivos.
- Licencia Apache-2.0: permite uso comercial, pero el modelo se apoya en Inkling 2 Mini, cuyas condiciones propias no se detallan en la informacion disponible y conviene revisar.
- No se dispone de informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-GGUF
- Modelo base: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- GGUF del autor original: https://huggingface.co/migtissera/Tess-4.5-26B-A3B-GGUF
- Modelo Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Tess-4.5-594B-A17B: https://huggingface.co/migtissera/Tess-4.5-594B-A17B
- Tess-4.5-27B: https://huggingface.co/migtissera/Tess-4.5-27B
- Pagina del modelo en Continuity Research: https://continuityresearch.ai/tess-4-5/
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil del autor en X: https://x.com/migtissera
