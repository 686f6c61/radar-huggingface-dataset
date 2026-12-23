# Xylolabs/Hy4-GGUF

## Resumen

Hy4-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal tencent/Hy4, publicada por Xylolabs. El modelo base es un transformer de arquitectura Mixture of Experts (MoE) con capacidad de entrada imagen-texto y salida de texto, orientado a tareas conversacionales y de razonamiento multimodal. Los pesos completos declarados en los metadatos del Hub suman 769.907.408.797 parametros, lo que lo situa en la categoria de modelos frontera de gran escala.

La relevancia de esta ficha radica en que ofrece variantes cuantizadas (desde Q8_0 hasta IQ2_XXS) compatibles con llama.cpp, acompanadas de un proyector de vision independiente en Q8_0 y BF16. Esto permite ejecutar un modelo de casi 770.000 millones de parametros en configuraciones de hardware muy diversas, desde un H100 unico con cuantizacion agresiva hasta Mac Studio con memoria unificada de 256 GB o 512 GB.

El repositorio ocupa 2.474,9 GB y esta dividido en 13 shards de pesos de texto, mas los proyectores de vision. La licencia es la Tencent Hy License, Version 1.0, de tipo "other", lo que exige revisar sus terminos antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal (texto y vision) |
| Parametros totales | 769.907.408.797 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa -c 8192) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ3_S, IQ2_XXS; proyector de vision en Q8_0 y BF16 |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license (Tencent Hy License, Version 1.0) |
| Formato de pesos | GGUF (13 shards de texto) mas proyectores de vision separados |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4 emplea una arquitectura Mixture of Experts con codificacion multimodal de tipo image-text-to-text: acepta imagenes y texto como entrada y genera texto. La cuantizacion GGUF se ha realizado con tecnicas de imatrix, segun las etiquetas del repositorio, y el repositorio incluye un proyector de vision separado en Q8_0 (1,6 GB) y BF16. Los detalles sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO y mecanismos de atencion no estan disponibles en la informacion proporcionada.

La model card documenta el impacto de la cuantizacion mediante divergencia KL media y acuerdo top-1 frente al modelo BF16 en WikiText-2, chat y texto reservado. Estos datos permiten estimar la perdida de calidad de cada variante y son la referencia tecnica principal para elegir cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Razonamiento multimodal a partir de entradas visuales y textuales.
- Compatible con llama.cpp mediante el build de vision de Hy4 (PR 32517).
- Soporte de plantillas de chat mediante la opcion --jinja de llama.cpp.
- Ejecucion en endpoints compatibles (etiqueta endpoints_compatible).
- Capacidad de tool calling, agentes y modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos con imagenes: el modelo puede recibir capturas, diagramas o paginas escaneadas junto con texto y generar descripciones o respuestas. Es adecuado porque el pipeline image-text-to-text permite combinar ambas modalidades en una misma conversacion.
- Asistencia conversacional bilingue ingles-chino: util para soporte tecnico o atencion al cliente en entornos que requieren alternar entre ambos idiomas, ya que son los dos idiomas declarados.
- Generacion de codigo y explicaciones tecnicas: el modelo puede integrarse en flujos de desarrollo para responder dudas sobre fragmentos de codigo o documentacion, aunque no hay datos publicados de benchmarks de codigo.
- Procesamiento de imagenes en pipelines locales: con llama-mtmd-cli y el proyector Q8_0, se puede desplegar inferencia multimodal en hardware propio sin depender de APIs externas.
- Investigacion sobre cuantizacion de modelos MoE: las metricas de divergencia KL y acuerdo top-1 por cuantizacion permiten estudiar el compromiso entre tamano y calidad en modelos de gran escala.
- Despliegue en infraestructura de alto rendimiento: con IQ2_XXS en un B300 (288 GB) o dos H200 (141 GB cada una), se puede servir el modelo en produccion con llama.cpp o endpoints compatibles.
- Evaluacion comparativa de cuantizaciones: los ficheros CSV y manifiestos del repositorio facilitan reproducir experimentos de calidad frente al BF16.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion frente al modelo BF16 (divergencia KL media y acuerdo top-1):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 818,5 GB | 0,0373 | 94,6% | 0,1187 | 93,3% | 0,0173 | 96,0% |
| Q6_K | 638,3 GB | 0,0431 | 93,8% | 0,1235 | 92,8% | 0,0188 | 95,5% |
| Q4_K_M | 464,1 GB | 0,0920 | 90,8% | 0,1590 | 91,3% | 0,0408 | 93,8% |
| IQ3_S | 328,0 GB | 0,3237 | 82,8% | 0,2851 | 87,3% | 0,1535 | 88,1% |
| IQ2_XXS | 219,4 GB | 0,8881 | 70,1% | 0,5610 | 80,7% | 0,4522 | 80,3% |

Nota de la model card: en las filas de chat marcadas con daga, la calibracion solapa con el texto de prueba de chat, por lo que conviene comparar WikiText-2 y held-out. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. IQ2_XXS ocupa 219,36 GB en pesos de texto; IQ3_S, 328,03 GB; Q4_K_M, 464,1 GB; Q6_K, 638,3 GB; Q8_0, 818,5 GB. Hay que sumar el proyector de vision Q8_0 de 1,6 GB, la cache KV y los buffers del runtime.
- GPU recomendadas segun la model card:
  - H100 (80 GB): IQ2_XXS en 3 GPU.
  - H200 (141 GB): IQ2_XXS en 2 GPU.
  - B200 (180 GB): IQ3_S en 2 GPU.
  - B300 (288 GB): IQ2_XXS en 1 GPU.
  - GPU de 24 GB: IQ2_XXS con offload parcial y 256 GB de RAM host.
- Memoria unificada: Mac Studio de 256 GB para IQ2_XXS; Mac Studio de 512 GB para IQ3_S. Con 128 GB o 192 GB no cabe IQ2_XXS.
- Cabe en consumer GPU: no de forma completa; solo con offload parcial y mucha RAM del sistema.
- Opciones de despliegue: llama.cpp (build de vision del PR 32517, con llama-cli y llama-mtmd-cli), con soporte CUDA mediante -DGGML_CUDA=ON. La model card recomienda mantener --ubatch-size en 8192 o menos en ese build.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, la comparativa entre cuantizaciones del propio Hy4-GGUF muestra el compromiso entre tamano y fidelidad:

| Variante | Tamano | WikiText-2 top-1 | Held-out top-1 |
|---|---:|---:|---:|
| Q8_0 | 818,5 GB | 94,6% | 96,0% |
| Q6_K | 638,3 GB | 93,8% | 95,5% |
| Q4_K_M | 464,1 GB | 90,8% | 93,8% |
| IQ3_S | 328,0 GB | 82,8% | 88,1% |
| IQ2_XXS | 219,4 GB | 70,1% | 80,3% |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la model card; como todo modelo generativo de gran escala, requiere validacion en produccion.
- Idiomas: solo ingles y chino; no hay soporte declarado de castellano.
- Contexto: la longitud maxima no esta documentada; el ejemplo de ejecucion usa 8192 tokens.
- Licencia: Tencent Hy License, Version 1.0, de tipo "other"; es obligatorio revisar LICENSE y NOTICE antes de uso comercial.
- Calidad en cuantizaciones bajas: IQ2_XXS pierde mas de 20 puntos de acuerdo top-1 en WikiText-2 frente a Q8_0 (70,1% frente a 94,6%), por lo que no es adecuada para tareas sensibles a la precision.
- Despliegue: requiere un build especifico de llama.cpp (PR 32517) para la parte de vision; los 13 shards deben mantenerse juntos y pasar el primero al cargador.
- Memoria: incluso la variante mas pequena supera los 128 GB y los 192 GB de memoria unificada, lo que excluye equipos de consumo convencionales.
- Parametros activos del MoE no disponibles, lo que impide estimar con precision el coste computacional por token.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy4-GGUF
- Modelo base: https://huggingface.co/tencent/Hy4
- Build de vision de llama.cpp (PR 32517): https://github.com/ggml-org/llama.cpp/pull/32517
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/hy4-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Benchmarks: BENCHMARKS.md (en el repositorio)
- CSV de precision por tamano: accuracy-by-size.csv (en el repositorio)
- Manifiesto de ficheros y hashes: MANIFEST (en el repositorio)
- Licencia: LICENSE (Tencent Hy License, Version 1.0)
- Avisos: NOTICE
