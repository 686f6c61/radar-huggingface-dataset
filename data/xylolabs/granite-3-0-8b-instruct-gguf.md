# Xylolabs/granite-3.0-8b-instruct-GGUF

## Resumen

Xylolabs/granite-3.0-8b-instruct-GGUF es una coleccion de cuantizaciones GGUF calibradas con matriz de importancia (imatrix) del modelo ibm-granite/granite-3.0-8b-instruct, un modelo de lenguaje de 8.170.848.256 parametros (8,17 mil millones) entrenado por IBM. La distribucion la mantiene Xylolabs y esta pensada para su ejecucion en llama.cpp, desde el nivel de compresion `IQ1_S` (1,836 GB) hasta `Q8_0` (8,684 GB), con 18 ficheros distintos.

El problema que resuelve es doble: por un lado, permitir ejecutar un modelo instructivo de 8B en hardware de consumo (desde 8 GB de memoria), y por otro, ofrecer una tabla de calibracion medida frente a la referencia BF16/F16 (divergencia KL y acuerdo top-1 sobre WikiText-2 y un conjunto held-out) que permite elegir el compromiso entre tamano y fidelidad de forma objetiva. Es relevante ahora porque el repositorio combina cuantizaciones de alta precision (`Q8_0`, `Q6_K`, `Q5_K_M`) con variantes agresivas de 1 a 3 GB, algo poco frecuente y util para despliegues con restricciones severas de memoria.

No se dispone de informacion sobre el contexto maximo del modelo subyacente ni de los idiomas soportados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base ibm-granite/granite-3.0-8b-instruct; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 8.170.848.256 (8,17 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el autor documenta configuraciones de 4K en su tabla de hardware) |
| Tipos de cuantizacion | GGUF con calibracion imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Las cuantizaciones se generan a partir de ibm-granite/granite-3.0-8b-instruct, un modelo de 8,17 B de parametros de IBM fine-tuneado para instrucciones (la model card del repositorio no describe la arquitectura interna ni el proceso de entrenamiento del modelo base). El aporte tecnico de esta publicacion es el metodo de cuantizacion: los ficheros GGUF estan calibrados con una matriz de importancia (`granite-3.0-8b-instruct-imat.imatrix`) derivada del propio modelo, lo que permite bajar a tipos `IQ*` de 1 a 3 bits sin degradar tanto como las cuantizaciones sin calibrar.

El autor publica una tabla completa de fidelidad respecto a BF16/F16 obtenida con `-ngl 99 -c 512` sobre 80 fragmentos de WikiText-2 y 40 fragmentos held-out, midiendo divergencia KL y acuerdo top-1:

| Cuantizacion | Tamano | Wiki KL | Wiki top-1 | Held KL | Held top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 8,684 GB | 0,0016 | 98,11% | 0,0019 | 97,84% |
| Q6_K | 6,705 GB | 0,0044 | 97,21% | 0,0048 | 96,68% |
| Q5_K_M | 5,797 GB | 0,0096 | 96,02% | 0,0092 | 95,25% |
| Q4_K_M | 4,943 GB | 0,0295 | 93,32% | 0,0285 | 91,69% |
| Q4_K_S | 4,686 GB | 0,0344 | 92,62% | 0,0328 | 91,14% |
| IQ4_NL | 4,672 GB | 0,0433 | 92,10% | 0,0394 | 90,51% |
| IQ4_XS | 4,428 GB | 0,0442 | 92,00% | 0,0404 | 90,50% |
| Q3_K_M | 3,997 GB | 0,1076 | 87,69% | 0,1109 | 84,91% |
| IQ3_M | 3,739 GB | 0,1138 | 87,30% | 0,1195 | 84,30% |
| IQ3_S | 3,615 GB | 0,1412 | 86,34% | 0,1281 | 83,85% |
| IQ3_XXS | 3,201 GB | 0,2229 | 82,75% | 0,2132 | 79,50% |
| Q2_K | 3,104 GB | 0,3079 | 79,88% | 0,3644 | 73,52% |
| IQ2_M | 2,837 GB | 0,3881 | 76,36% | 0,4034 | 72,00% |
| IQ2_S | 2,622 GB | 0,4689 | 73,93% | 0,5757 | 66,91% |
| IQ2_XS | 2,501 GB | 0,6051 | 70,60% | 0,7220 | 63,00% |
| IQ2_XXS | 2,266 GB | 0,8424 | 65,69% | 1,0303 | 55,47% |
| IQ1_M | 1,997 GB | 1,3333 | 56,23% | 2,0360 | 38,60% |
| IQ1_S | 1,836 GB | 1,8146 | 49,57% | 3,1417 | 28,18% |

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Seguimiento de instrucciones, por herencia del modelo base `granite-3.0-8b-instruct`.
- Razonamiento y generacion de codigo y matematicas: capacidades esperables del modelo base, pero no documentadas explicitamente en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que el repositorio es compatible con los endpoints gestionados del Hub.

## Casos de uso

- Inferencia local en portatiles con 8 GB de memoria: cargando `Q5_K_M` (5,8 GB) con contexto de 4K segun la tabla del autor, se obtiene una fidelidad top-1 del 95,25% en held-out, adecuada para asistentes personales y generacion de texto de escritorio sin GPU dedicada.
- Servicio de chat en GPU de 12 GB o mas: con `Q8_0` (8,7 GB) y contexto de 4K se alcanza un 97,84% de acuerdo top-1 con la referencia BF16, lo que permite desplegar un asistente conversacional con calidad casi identica al modelo original en una RTX 4080 o similar.
- Despliegue en entornos con 4 GB de VRAM: las variantes `IQ3_M` (3,7 GB, 84,30% top-1 held-out) e `IQ3_XXS` (3,2 GB, 79,50%) permiten ejecutar el modelo en GPUs de gama media y en dispositivos de borde, aceptando una perdida acotada de fidelidad.
- Experimentacion en entornos aislados sin red: al ser ficheros GGUF unicos, se copian y ejecutan con `llama-cli -hf Xylolabs/granite-3.0-8b-instruct-GGUF:Q4_K_M` en maquinas sin acceso a Internet tras la descarga, escenario comun en laboratorios con datos sensibles.
- Evaluacion comparativa de metodos de cuantizacion: la tabla de KL y top-1 por tamano sirve de referencia reproducible para investigadores que comparan cuantizaciones calibradas con imatrix frente a cuantizaciones estandar.
- Integracion en pipelines con llama.cpp: al estar orientado a llama.cpp, se puede embeber en aplicaciones C/C++ o servidores compatibles OpenAI que usen `llama-server`, por ejemplo para tareas de resumen y extraccion de informacion por lotes.
- Prototipado rapido de aplicaciones conversacionales: el repositorio incluye una instruccion de arranque para agentes de programacion, lo que reduce el tiempo de puesta en marcha cuando se automatiza la descarga y ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de calidad son las metricas de fidelidad de cuantizacion frente a BF16/F16 mostradas en la seccion de arquitectura (divergencia KL y acuerdo top-1 sobre WikiText-2 y un conjunto held-out de 40 fragmentos).

## Requisitos de hardware

- VRAM/RAM estimada: desde 1,836 GB (`IQ1_S`) hasta 8,684 GB (`Q8_0`) solo para los pesos; hay que sumar la cache KV y aproximadamente 1 GB de buffers.
- Configuraciones recomendadas por el autor: con 8 GB de memoria, `Q5_K_M` (5,8 GB) y 4K de contexto; con 12 GB o mas, `Q8_0` (8,7 GB) y 4K de contexto. En cada caso se elige el fichero con menor KL medio que encaje junto a la cache KV y 1 GB de buffers.
- GPU: no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- GPU de consumo: los ficheros de 1,8 a 4,9 GB caben en GPUs de 6 a 8 GB (`IQ1_S` a `Q4_K_M`); `Q5_K_M` entra en 8 GB y `Q8_0` requiere 12 GB o mas, segun la tabla del autor.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y cualquier runtime compatible con GGUF. La model card solo documenta llama.cpp.
- Latencia y throughput: no disponible. Las mediciones del autor se hicieron con `-ngl 99 -c 512`, es decir, volcando todas las capas a GPU con contexto de 512, pero no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Cuantizaciones | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/granite-3.0-8b-instruct-GGUF | 8,17 B | GGUF | 18 variantes (IQ1_S a Q8_0) | Apache 2.0 | Calibrado con imatrix, tabla de KL y top-1 publicada |
| ibm-granite/granite-3.0-8b-instruct | 8,17 B | safetensors (modelo base) | No aplica | Apache 2.0 | Modelo de referencia del que derivan estas cuantizaciones |
| Llama 3.1 8B Instruct | 8,03 B | safetensors, GGUF | Segun terceros | Licencia propia de Meta | Alternativa de tamano equivalente; contexto y rendimiento no disponibles en esta comparativa |
| Mistral 7B Instruct | 7,24 B | safetensors, GGUF | Segun terceros | Apache 2.0 | Alternativa de tamano similar con licencia permisiva |

Los datos de parametros de Llama 3.1 8B y Mistral 7B no proceden de la informacion proporcionada y se incluyen solo como referencia general de categoria; no hay comparativas de rendimiento disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada. Al derivar de un modelo de IBM, conviene evaluar sesgos antes de usos sensibles.
- Riesgo de alucinacion: inherente a los modelos de 8B; no se documentan evaluaciones de veracidad ni de tasa de alucinacion.
- Contexto e idioma: el autor documenta 4K de contexto en sus configuraciones recomendadas; la longitud maxima nativa y los idiomas soportados no estan disponibles.
- Perdida de calidad en cuantizaciones bajas: por debajo de `IQ3_M` la fidelidad cae de forma notable (por ejemplo, `IQ2_S` baja a 66,91% de acuerdo top-1 held-out e `IQ1_S` a 28,18%), por lo que las variantes de 1 a 2 bits no son recomendables para tareas que requieran coherencia sostenida.
- Licencia: Apache 2.0 en el repositorio, con copyright de Jiyong Youn (hletrd) y Xylolabs Inc.; el uso comercial esta permitido siempre que se respeten las condiciones de la licencia.
- Production caveat: los datos de fidelidad se midieron con contexto de 512 tokens; el comportamiento con contextos largos y la estabilidad de la cache KV no estan medidos.
- No se publican evaluaciones de tool calling, agentes ni multilingueismo, por lo que no debe asumirse soporte en produccion sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/granite-3.0-8b-instruct-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs en GitHub: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): no disponible como enlace directo en la informacion proporcionada
- accuracy-by-size.csv (referenciado en la model card): no disponible como enlace directo en la informacion proporcionada
