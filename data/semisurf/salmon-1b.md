# semisurf/salmon-1b

## Resumen

Salmon-1B es un modelo de lenguaje de tipo base, con aproximadamente 1.040 millones de parametros, desarrollado por el usuario semisurf y publicado en Hugging Face bajo licencia Apache-2.0. Se trata de un modelo solo de texto y exclusivamente en ingles, entrenado únicamente con pretraining y sin instrucción ni alineamiento posterior, por lo que su comportamiento natural es la continuacion de texto y no el seguimiento de instrucciones conversacionales.

Arquitectura decoder estilo Llama con RMSNorm, RoPE, SwiGLU y GQA, con 16 capas, dimensión oculta de 2048, 32 cabezas de atencion y 8 cabezas KV. Su longitud de contexto es de 4096 tokens y el vocabulario de 32.000 tokens con BPE a nivel de byte. Se distribuye en precision bfloat16 con pesos compatibles con Transformers.

Su relevancia es limitada desde el punto de vista del rendimiento publicado: no incluye datos de entrenamiento ni resultados de evaluacion (ambas secciones de la model card estan marcadas como TODO), y en el momento de la consulta registra 0 descargas y 0 likes. Resulta util principalmente como punto de partida para ajuste fino experimental o como modelo base pequeno para pruebas de infraestructura de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (RMSNorm, RoPE, SwiGLU, GQA) |
| Parametros totales | ~1,04 mil millones (embeddings atados) |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | No disponible en la model card; al ser un modelo bfloat16 estandar de 1B, cabria esperar cuantizaciones en 8 y 4 bits, pero no se publican |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos para Transformers (safetensors presumible en el repositorio; no se detalla en la model card) |
| Precision declarada | bfloat16 |
| Capas / dimension oculta / cabezas | 16 / 2048 / 32 (8 cabezas KV) |
| Vocabulario | 32.000 (BPE a nivel de byte) |
| Libreria | Transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder estilo Llama con normalizacion RMSNorm, embeddings posicionales rotatorios (RoPE), activación SwiGLU y atencion con query grouping (GQA) de 32 cabezas de query y 8 cabezas KV. Cuenta con 16 capas, dimension oculta de 2048 y embeddings atados, lo que situa el total en torno a 1,04 mil millones de parametros. El vocabulario es de 32.000 tokens mediante BPE a nivel de byte.

No se ha publicado informacion sobre el entrenamiento: la model card contiene secciones "Training data" y "Evaluation" marcadas como TODOs pendientes de rellenar. Se desconoce el numero de tokens de entrenamiento, la composicion del corpus, los filtros aplicados y si hubo tecnicas de alineamiento o de optimizacion del entrenamiento. Tampoco se documentan innovaciones tecnicas adicionales. El modelo es exclusivamente de pretraining, sin instrucción ni RLHF/DPO.

## Capacidades

- Generacion y continuacion de texto en ingles.
- Modelo base: no sigue instrucciones ni mantiene formatos conversacionales de forma fiable.
- Contexto de 4096 tokens, adecuado para documentos cortos o continuaciones de texto moderadas.
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte para uso agentico ni razonamiento multi-paso explicito.
- Capacidad multilingue no soportada: solo ingles.
- No se documentan capacidades de vision, audio ni modo de razonamiento especial.

## Casos de uso

- Generacion de texto de continuacion en pipelines experimentales: el modelo puede usarse para completar frases o parrafos en ingles mediante `model.generate`, dado que es su comportamiento nativo.
- Base para ajuste fino supervisado (SFT): al ser un modelo Apache-2.0 y de tamano pequeno, es util como punto de partida para experimentos academicos de fine-tuning en tareas especificas en ingles.
- Prototipado de infraestructura de despliegue: ~1,04B parametros en bfloat16 permiten validar configuraciones de vLLM, TGI o llama.cpp en entornos de desarrollo con recursos moderados.
- Pruebas de investigacion sobre modelos base: sirve para estudiar el comportamiento de modelos no alineados y comparar efectos de ajuste fino frente a modelos con instrucciones.
- Generacion de datos sinteticos controlada: mediante prompts que fuerzan continuacion de patron, puede generar texto de dominio concreto si el corpus de entrenamiento lo cubre, aunque su calidad no esta evaluada.
- Benchmark interno de pipelines de tokenizacion y cuantizacion: los detalles de arquitectura (16 capas, 8 cabezas KV, GQA) permiten testear mediciones de throughput y latencia sin un modelo de gran tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluacion marcada como TODO y no se proporcionan datos de MMLU, HumanEval, GSM8K ni de ningun otro conjunto de evaluacion.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 2,1 GB para pesos; con cache KV y overhead de ejecucion, del orden de 3 a 4 GB para el contexto maximo de 4096 tokens (estimacion calculada a partir de la arquitectura, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 a 6 GB de VRAM. Funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 y GPUs similares.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas de VRAM en bfloat16/float16; en CPU tambien es viable con cuantizacion.
- Opciones de despliegue: Transformers (documentado), con compatibilidad previsible con llama.cpp, Ollama, vLLM y TGI por ser arquitectura Llama, aunque no se documentan configuraciones probadas.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Evaluacion publicada | Disponibilidad |
|---|---|---|---|---|---|
| Salmon-1B (semisurf) | ~1,04B | 4096 | Apache-2.0 | No | Hugging Face, 0 descargas al consultarse |
| Llama 3.2 1B | 1,24B | 8192 (hasta 128k en versiones posteriores) | Llama Community License | Si | Muy extendida |
| Qwen2.5 0.5B / 1.5B | 0,5B / 1,5B | 32768 | Apache-2.0 / otras variantes | Si | Muy extendida |
| TinyLlama 1.1B | 1,1B | 2048 | Apache-2.0 | Si | Muy extendida |

Comparativa basada en datos publicos de los modelos alternativos; no disponible informacion de rendimiento comparativo para Salmon-1B porque no publica evaluaciones.

## Limitaciones y advertencias

- Modelo base sin alineamiento: no sigue instrucciones, puede generar texto incorrecto, sesgado o inseguro y no debe usarse en produccion sin ajuste fino y evaluacion.
- Solo ingles: el autor advierte que otros idiomas no estan soportados y la calidad sera pobre.
- Sin datos de entrenamiento: se desconoce la procedencia del corpus y, por tanto, el posible sesgo, la contaminacion de benchmarks o los riesgos de contenido problematico.
- Sin evaluaciones publicadas: no hay evidencia cuantitativa de calidad; advertencia explicita de la model card de evaluar antes de cualquier uso posterior.
- Contexto limitado a 4096 tokens: insuficiente para documentos extensos o conversaciones largas.
- Sin soporte documentado de tool calling ni de modo conversacional.
- Licencia Apache-2.0: permisiva para uso comercial, pero la ausencia de documentacion de datos impide verificar riesgos de propiedad intelectual del corpus de entrenamiento.
- Popularidad nula en el momento de la consulta (0 descargas, 0 likes), lo que implica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/semisurf/salmon-1b
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
