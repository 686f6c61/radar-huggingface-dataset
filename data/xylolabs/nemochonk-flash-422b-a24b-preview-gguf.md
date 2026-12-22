# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-GGUF es la version cuantizada en GGUF del modelo Mistral 5 Flash Preview (familia NemoChonk), desarrollado por Mistral AI en preentrenamiento conjunto con NVIDIA a traves de la Nemotron Coalition. Se trata de un modelo de mezcla de expertos (MoE) con 422,1 mil millones de parametros totales y 24,1 mil millones activos por token, disenado para cargas de trabajo agenticas y de programacion en produccion, con una ventana de contexto de 1 millon de tokens y entrada multimodal de texto e imagen.

Esta publicacion concreta, mantenida por Xylolabs, ofrece cuantizaciones calibradas con imatrix para llama.cpp, cubriendo desde el formato nativo MXFP4 de los expertos enrutados (233,34 GB) hasta IQ1_S (91,70 GB), pensadas para equipos con memoria limitada. La relevancia actual radica en que permite ejecutar un modelo de clase frontier de 422B en hardware mucho mas modesto que los 8xH100 requeridos por la version completa, manteniendo los proyectores de atencion, SSM, proyecciones latentes y embeddings en Q8_0 a Q5_K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida GDN (Gated DeltaNet) + DSA, con expertos enrutados nativos en MXFP4 |
| Parametros totales | 422,1B (422.234.747.987 en metadatos del Hub) |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens (ejemplo de despliegue con -c 32768) |
| Tipos de cuantizacion | MXFP4_MOE (4,42 bpw), Q3_K_XL (3,73 bpw), IQ3_XXS (3,32 bpw), IQ2_XS (2,62 bpw), IQ2_XXS (2,28 bpw), IQ1_M (1,98 bpw), IQ1_S (1,74 bpw) |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (licencia "other") |
| Formato de pesos | GGUF (llama.cpp), con calibracion imatrix; repo de 1061,4 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina capas GDN (Gated DeltaNet, un mecanismo de espacio de estados lineal) con atencion DSA (Deep Sparse Attention), sobre una mezcla de expertos con 422,1B parametros totales y 24,1B activos. Los expertos enrutados del modelo original estan cuantizados de forma nativa a MXFP4 (4,25 bits), lo que reduce el peso del checkpoint sin perdida adicional. El tokenizador es n4-v6, con un vocabulario de aproximadamente 262.000 tokens (tekken en Mistral v15).

El preentrenamiento se realizo de forma conjunta con NVIDIA dentro de la Nemotron Coalition. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La cuantizacion GGUF de Xylolabs usa calibracion imatrix sobre WikiText-2, Mistral v15 chat y texto reservado, evaluada con llama-perplexity sobre 160x512 tokens frente a la referencia nativa MXFP4 + BF16.

## Capacidades

- Generacion de texto y razonamiento con multiples niveles de esfuerzo: low, high (por defecto) y max, ajustables por peticion.
- Programacion y tareas de codigo, con fortaleza declarada en cargas agenticas y de desarrollo.
- Uso de herramientas y function calling de multiples pasos, orientado a tareas de horizonte largo.
- Razonamiento agentico multi-paso y sesiones extendidas gracias a la ventana de 1M tokens.
- Entrada multimodal: texto e imagen de entrada, texto de salida.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento configurable (equivalente a esfuerzo de pensamiento) mediante los niveles low/high/max.

## Casos de uso

- Copilotos de programacion en IDE: el modelo puede completar y refactorizar codigo con 24,1B parametros activos por token, lo que reduce coste y latencia frente a modelos densos de tamano comparable; el nivel de esfuerzo high o max se reserva para tareas complejas.
- Agentes autonomos de multiples pasos: la ventana de 1M tokens permite mantener el estado de tareas largas (investigacion, edicion de repositorios, automatizacion de flujos) sin truncar el historial, y el soporte de tool calling encaja con bucles de planificacion-ejecucion.
- Analisis de documentos extensos: informes, contratos o bases de codigo completas caben en el contexto de 1M tokens, con entrada de imagenes para diagramas o capturas integradas en el documento.
- Automatizacion de pipelines CI/CD: integrado via llama-server o vLLM, el modelo puede revisar pull requests, generar pruebas y ejecutar llamadas a herramientas del pipeline.
- Atencion al cliente tecnica de nivel avanzado: conversaciones multi-turno con contexto largo y acceso a herramientas (consulta de estado, gestion de tickets) mediante function calling.
- Extraccion estructurada de informacion multimodal: procesamiento de formularios, facturas o capturas de pantalla con salida de texto estructurado, aprovechando la entrada de imagen y texto.
- Despliegue en entornos con memoria limitada: las cuantizaciones IQ1_S a IQ3_XXS (91,70 a 175,21 GB) permiten servir el modelo en hosts con menos de 256 GB de memoria, manteniendo el 62-88% de acuerdo top-1 con la referencia.

## Benchmarks y rendimiento

La model card de la cuantizacion publica metricas de fidelidad frente a la referencia nativa MXFP4 + BF16 (llama-perplexity, 160x512 tokens sobre WikiText-2, Mistral v15 chat y texto reservado):

| Cuantizacion | Tamano | bpw | Mean KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|
| MXFP4_MOE | 233,34 GB | 4,42 | 0,00255 | 98,20% | 7/7 |
| Q3_K_XL | 196,70 GB | 3,73 | 0,07063 | 91,50% | 7/7 |
| IQ3_XXS | 175,21 GB | 3,32 | 0,12602 | 88,16% | 7/7 |
| IQ2_XS | 138,22 GB | 2,62 | 0,47461 | 75,97% | 7/7 |
| IQ2_XXS | 120,30 GB | 2,28 | 0,69238 | 70,43% | 7/7 |
| IQ1_M | 104,62 GB | 1,98 | 0,84132 | 67,83% | 7/7 |
| IQ1_S | 91,70 GB | 1,74 | 1,13488 | 62,11% | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para esta cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 91,70 GB (IQ1_S) y 233,34 GB (MXFP4_MOE) solo para pesos; anadir memoria para el contexto KV y buffers segun la ventana configurada (el ejemplo usa -c 32768).
- Hardware de referencia del modelo base: 8xH100, 4xH200, 2xB200 o 2xB300 para la version sin cuantizar.
- Con cuantizaciones IQ1/IQ2 (91,70-138,22 GB) es posible desplegar en hosts de 128-192 GB de memoria combinada, no en GPU de consumo individual.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de 80 GB, ni siquiera con IQ1_S.
- Opciones de despliegue: llama.cpp (requiere build con soporte hibrido nemochonk GDN + DSA), llama-server con -fit off y --special para tokenizacion tekken de Mistral v15; vLLM y TGI no estan confirmados en la informacion disponible para esta cuantizacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview (GGUF, esta ficha) | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face, llama.cpp |
| Modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (pesos completos) |
| Otras alternativas open-weight frontier MoE | No disponible | No disponible | No disponible | No disponible |

La model card afirma que el modelo iguala el rendimiento frontier de otros modelos open source de su categoria, pero no proporciona nombres ni cifras de los modelos comparados en la informacion disponible.

## Limitaciones y advertencias

- La model card declara explicitamente que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion: no se han publicado tasas especificas; como modelo generativo de gran escala, requiere verificacion en tareas factuales.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia Mistral 5 Ecosystem Open-Weight License: es una licencia "other" con terminos propios (LICENSE.md y NOTICE); deben revisarse las restricciones de uso comercial antes de desplegar en produccion.
- Las cuantizaciones por debajo de 4,5 bpw (todas salvo MXFP4_MOE) estan destinadas a hosts con memoria limitada y degradan la fidelidad: IQ1_S baja al 62,11% de acuerdo top-1 y Mean KL de 1,13488 frente a 0,00255 de MXFP4_MOE.
- Requiere una build de llama.cpp con soporte hibrido nemochonk GDN + DSA; versiones estandar pueden no cargar el modelo.
- Para llama-server con tokenizacion tekken de Mistral v15 es necesario pasar -fit off y --special.
- Todos los ficheros divididos de un mismo nivel de cuantizacion deben mantenerse en el mismo directorio; los checksums estan en MANIFEST.
- El repositorio ocupa 1061,4 GB en total, lo que exige planificar el almacenamiento antes de descargar.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF/blob/main/BENCHMARKS.md
- Precision por tamano (CSV): https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF/blob/main/LICENSE.md
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
