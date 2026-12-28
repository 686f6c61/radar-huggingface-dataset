# Xylolabs/gemma-4-E4B-it-GGUF

## Resumen

Xylolabs/gemma-4-E4B-it-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo base google/gemma-4-E4B-it, preparadas para su uso con llama.cpp. El repositorio lo mantiene Xylolabs, un tercero que aplica su propio pipeline de cuantizacion con imatrix, y esta publicado bajo licencia Apache 2.0 en Hugging Face. El repositorio incluye tanto variantes de texto en precisiones que van desde Q8_0 hasta IQ2_M como proyectores multimodales cuantizados (Q8_0) y en BF16.

La propuesta de valor de esta ficha es la eficiencia: el modelo base ronda los 7.500 millones de parametros segun los metadatos del Hub, y esta coleccion de GGUF permite desplegarlo en GPU de consumo. La variante Q8_0 ocupa 8,031 GB y, segun la propia model card, cabe en una GPU de 12 GB con contexto de 32K. El repositorio declara 84,7 GB de tamano total y 62.847 descargas en la fecha de consulta (2026-12-28), lo que indica una adopcion notable para un modelo publicado a mediados de noviembre de 2026.

El modelo base esta orientado a generacion de texto conversacional en ingles y coreano, con soporte multimodal (proyectores de vision). Es relevante ahora porque combina la compatibilidad con ecosistemas locales (llama.cpp, endpoints compatibles) con una evaluacion de perdida (divergencia KL frente a BF16) publicada por el autor para cada nivel de cuantizacion, algo poco frecuente y muy util para decidir que archivo descargar sin sacrificar calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base google/gemma-4-E4B-it); detalles de atencion no disponibles |
| Parametros totales | 7.518.069.290 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | No declarada en la model card; el ejemplo de uso emplea 8.192 tokens (-c 8192) y se cita capacidad de 32K en GPU de 12 GB con Q8_0 |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_NL, Q3_K_M, IQ3_S, IQ3_M, Q2_K, IQ3_XXS, IQ2_M (e IQ1_M, IQ1_S desaconsejados por el autor) |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (texto) y proyectores multimodales GGUF Q8_0 y BF16 |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: solo indica que es una cuantizacion de google/gemma-4-E4B-it y que se ha generado con llama.cpp aplicando tecnicas de imatrix (etiqueta `imatrix` en el Hub). No hay datos sobre numero de tokens de entrenamiento, composicion del dataset ni si el modelo base se ha afinado con RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es la evaluacion sistematica de la cuantizacion: la model card publica la divergencia KL frente a BF16 en tres conjuntos (chat, WikiText-2 y texto coreano y de codigo reservados) para cada archivo. Los valores van de 0,0013 de KL en Q8_0 hasta 0,0702 en IQ2_M (KL medio en chat). El autor advierte de que los ficheros IQ1_M e IQ1_S no producen respuestas utilizables y recomienda IQ2_M como minimo. Ademas, el changelog de 2026-12-27 indica que IQ3_XXS, IQ3_S e IQ4_NL se sustituyeron por ficheros con menor KL (de 0,327 a 0,084 en IQ3_XXS, por ejemplo), por lo que conviene descargar las versiones actuales.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento con modo de pensamiento opcional: la model card cita un parametro de plantilla que permite desactivar el modo de razonamiento (`enable_thinking`).
- Entrada multimodal: los proyectores `mmproj-*` permiten procesar imagenes con `llama-mtmd-cli`.
- Soporte de plantilla de chat con Jinja (`--jinja`) y endpoints compatibles.
- Multilingue: ingles y coreano.
- Codigo: la evaluacion de cuantizacion incluye texto de codigo reservado, lo que sugiere cierto uso en tareas de programacion, aunque no hay benchmarks publicados.
- Tool calling y agentes: no declarados explicitamente en la informacion disponible; la model card incluye un prompt de arranque para agentes de codigo, pero no documenta capacidades de function calling.

## Casos de uso

- Asistente local en GPU de consumo: con Q4_K_M (4,977 GB) o Q5_K_M (5,482 GB) el modelo cabe en tarjetas de 8-12 GB y puede gestionar conversaciones multi-turno en ingles o coreano sin conexion a la nube.
- Analisis de imagenes en local: combinando el GGUF de texto con `mmproj-gemma-4-E4B-it-Q8_0.gguf` via `llama-mtmd-cli`, se pueden procesar capturas o fotografias para tareas de descripcion y extraccion de informacion sin enviar datos a terceros.
- Asistente de codigo con razonamiento desactivable: el modo directo (`enable_thinking: false`) reduce latencia para autocompletado o preguntas rapidas, mientras que el modo con razonamiento sirve para tareas de mayor exigencia.
- Atencion al cliente multilingue: el soporte de ingles y coreano permite atender consultas en ambos idiomas con un mismo despliegue.
- Prototipado rapido en equipos sin GPU dedicada: las versiones IQ2_M o Q3_K_M (3,5-4 GB) permiten ejecutar el modelo en CPU con llama.cpp para pruebas de concepto, aceptando la caida de calidad que documenta la tabla de KL.
- Integracion en pipelines CI para generacion de texto y documentacion: via binarios de llama.cpp o endpoints compatibles, aprovechando el formato unico GGUF y la licencia Apache 2.0.
- Documentacion y resumen interno en entorno on-premise: el modelo puede desplegarse con `llama-server` sobre GPU de 12 GB (Q8_0) o de 8 GB (Q4_K_M) sin infraestructura de nube.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) del modelo. Si publica metricas de fidelidad de la cuantizacion (divergencia KL frente a BF16):

| Cuantizacion | Tamano | Chat KL | WikiText-2 KL | Texto reservado KL |
|---|---:|---:|---:|---:|
| Q8_0 | 8,031 GB | 0,0013 | 0,0033 | 0,0032 |
| Q6_K | 7,073 GB | 0,0014 | 0,0035 | 0,0039 |
| Q5_K_M | 5,482 GB | 0,0044 | 0,0085 | 0,0095 |
| Q5_K_S | 5,405 GB | 0,0049 | 0,0094 | 0,0099 |
| Q4_K_M | 4,977 GB | 0,0097 | 0,0169 | 0,0173 |
| Q4_K_S | 4,845 GB | 0,0123 | 0,0207 | 0,0208 |
| IQ4_XS | 4,715 GB | 0,0111 | 0,0201 | 0,0236 |
| IQ4_NL | 4,417 GB | 0,0174 | 0,0314 | 0,0364 |
| Q3_K_M | 4,058 GB | 0,0301 | 0,0509 | 0,0544 |
| IQ3_S | 3,897 GB | 0,0355 | 0,0634 | 0,0691 |
| IQ3_M | 3,717 GB | 0,0463 | 0,0816 | 0,0866 |
| Q2_K | 3,643 GB | 0,0538 | 0,0934 | 0,0964 |
| IQ3_XXS | 3,619 GB | 0,0563 | 0,0961 | 0,0994 |
| IQ2_M | 3,545 GB | 0,0702 | 0,1159 | 0,1190 |

No hay datos de benchmarks de capacidades (razonamiento, matematicas, programacion) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q8_0 ocupa 8,031 GB de pesos y, segun la model card, cabe en una GPU de 12 GB con contexto de 32K; Q4_K_M (4,977 GB) y Q5_K_M (5,482 GB) caben en GPUs de 8-12 GB.
- GPU recomendadas: no se citan modelos concretos; por tamano, una RTX 4090 (24 GB) o similar de consumo ejecuta sin problema Q8_0 con contexto amplio, y una RTX 4070/3080 (12 GB) maneja Q8_0 con 32K segun el autor.
- GPUs de consumo: si, las cuantizaciones de Q8_0 hacia abajo caben en tarjetas de 8-12 GB; las versiones Q2-Q3 son aptas para GPU de 6-8 GB o CPU.
- Opciones de despliegue: llama.cpp (b12531 o posterior, segun la model card), `llama-cli`, `llama-mtmd-cli` para multimodal, y servidores compatibles con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para comparar con alternativas concretas (no se especifican modelos competidores, ni cifras de rendimiento de gemma-4-E4B-it ni de otras cuantizaciones). La unica comparacion interna posible es entre las propias variantes del repositorio: Q8_0 ofrece KL 0,0013 y 8,031 GB frente a Q4_K_M con KL 0,0097 y 4,977 GB, o IQ2_M con KL 0,0702 y 3,545 GB.

## Limitaciones y advertencias

- Sesgos: no documentados en la informacion disponible.
- Alucinacion: no hay evaluacion publicada; como cualquier modelo de 7.500 millones de parametros, puede inventar datos en tareas de conocimiento, y no se aportan metricas que lo acoten.
- Idiomas: solo se declaran ingles y coreano; el castellano no aparece en la lista de idiomas soportados.
- Cuantizaciones pequenas: IQ1_M e IQ1_S "no dan respuestas utilizables" segun el autor; conviene usar IQ2_M o mayor. Los ficheros Q2/IQ2 tienen KL de 0,05-0,07 y pueden degradar tareas de razonamiento.
- Contexto: no esta declarada la longitud oficial; el ejemplo usa 8.192 tokens y la referencia a 32K es especifica para Q8_0 en 12 GB, no una garantia general.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base google/gemma-4-E4B-it es de Google y puede tener condiciones propias que predomino sobre las de la cuantizacion; conviene revisar la licencia del modelo base.
- Versionado: el changelog de 2026-12-27 indica que tres ficheros fueron reemplazados por versiones con menos KL; descargas anteriores pueden rendir peor de lo indicado en la tabla.
- Modo de razonamiento: por defecto puede estar activo, lo que incrementa latencia y tokens de salida; debe desactivarse explicitamente si se busca respuesta directa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-gguf/
- Evaluacion detallada (BENCHMARKS.md): https://huggingface.co/Xylolabs/gemma-4-E4B-it-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/gemma-4-E4B-it-GGUF/blob/main/LICENSE
- Repositorio de la herramienta de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
