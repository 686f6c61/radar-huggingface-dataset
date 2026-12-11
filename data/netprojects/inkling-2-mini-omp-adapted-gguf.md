# netprojects/Inkling-2-Mini-omp-adapted-GGUF

## Resumen

Inkling-2-Mini-omp-adapted-GGUF es una cuantizacion GGUF del modelo multimodal Inkling-2-Mini, publicado por el usuario netprojects en Hugging Face. El modelo parte del checkpoint base thinkingmachines/Inkling-2-Mini, al que se le ha fusionado una LoRA de adaptacion (identificador `84907e82344e0fbb2f362f7fc6a4b54620ac81ea`) procedente de harness-hub/Inkling-2-Mini-omp-adapted, sobre los pesos sin cuantizar de ggml-org (commit `0bdc580634ceac4c4d921f452777bf44228de9af`). El resultado se ofrece en seis niveles de cuantizacion listos para su uso en llama.cpp, sin necesidad de aplicar el adaptador por separado.

El modelo resuelve el problema de desplegar un sistema image-text-to-text de aproximadamente 26.000 millones de parametros en hardware de consumo y estaciones de trabajo, manteniendo el proyector BF16 original (necesario para el procesamiento de imagenes). La relevancia actual reside en que permite ejecutar un modelo multimodal de gran tamano en local mediante llama.cpp, con variantes que van desde 10,86 GB (Q2_K) hasta 23,49 GB (Q6_K), lo que amplia el rango de GPUs y equipos capaces de servirlo.

La licencia es Apache 2.0, lo que facilita su uso comercial. No obstante, la informacion publicada sobre el modelo es escasa: no se detallan idiomas soportados, composicion del dataset de entrenamiento ni resultados de benchmarks estandar, y las pruebas realizadas por el autor se limitan a un smoke test de imagen por cuantizacion y a comparaciones de perplejidad en texto para las variantes compactas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; pesos en formato GGUF) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_XXS, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con proyector multimodal BF16 separado, `mmproj-Inkling-2-Mini-BF16.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Inkling-2-Mini (tipo de transformer, atencion, capas, etc.) en la documentacion proporcionada. Lo que si se conoce es el proceso de construccion de esta publicacion: se fusiono la LoRA fijada de Harness Hub con los pesos sin cuantizar de ggml-org antes de la cuantizacion, de modo que el adaptador queda integrado en los pesos finales y no es necesario cargarlo aparte. El proyector multimodal se mantiene en BF16 sin modificar, requisito imprescindible para el procesamiento de imagenes.

Las cuantizaciones se generaron con imatrix y las variantes compactas (Q3_K_M, IQ3_XXS y Q2_K) fueron evaluadas con una comparacion de texto en held-out frente a Q3_K_M. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional (tag `conversational`).
- Procesamiento de imagenes y texto combinados (pipeline `image-text-to-text`), con entrada de imagen a traves del proyector BF16.
- Compatibilidad con endpoints (`endpoints_compatible`).
- Integracion con llama.cpp mediante `llama-mtmd-cli` con soporte `--jinja` para plantillas de chat.
- Soporte de tool calling: no certificado por el autor; el smoke test realizado no valida el cliente Oh My Pi ni el uso de herramientas.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).

## Casos de uso

- Descripcion y analisis de imagenes en local: mediante `llama-mtmd-cli` con el proyector BF16 y una imagen de entrada, el modelo puede generar descripciones o responder preguntas sobre el contenido visual sin depender de servicios en la nube.
- Asistentes conversacionales autoalojados: la variante Q4_K_M (17,48 GB) permite desplegar un chatbot multimodal en una estacion de trabajo con GPU de 24 GB, manteniendo la conversacion en el equipo del usuario.
- Prototipado de pipelines image-text-to-text: los seis niveles de cuantizacion permiten ajustar el equilibrio entre calidad y memoria para experimentar rapidamente con llama.cpp antes de decidir una configuracion de produccion.
- Evaluacion de modelos multimodales en entornos con recursos limitados: la variante Q2_K (10,86 GB) hace posible probar el modelo en GPUs de gama consumer con 12 GB de VRAM, aunque con perdida de calidad respecto a Q4_K_M o Q6_K.
- Integracion en aplicaciones compatibles con endpoints: el tag `endpoints_compatible` sugiere su uso detras de servidores de inferencia compatibles con la API de endpoints, util para exponer el modelo como servicio interno.
- Comparacion de calidad por cuantizacion: las perplejidades en held-out publicadas (9,13 para Q3_K_M, 9,24 para IQ3_XXS, 9,44 para Q2_K) permiten seleccionar la variante mas adecuada segun la tolerancia a la degradacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta pruebas de humo y perplejidad en held-out para las variantes compactas:

| Cuantizacion | Tamano | Perplejidad held-out (texto) |
|---|---|---|
| Q3_K_M | 13,72 GB | 9,13 |
| IQ3_XXS | 11,75 GB | 9,24 |
| Q2_K | 10,86 GB | 9,44 |
| Q4_K_M | 17,48 GB | no disponible |
| Q5_K_M | 19,91 GB | no disponible |
| Q6_K | 23,49 GB | no disponible |

Cada cuantizacion listada supero un smoke test de imagen en llama.cpp, lo que no certifica el cliente Oh My Pi ni el tool calling.

## Requisitos de hardware

- VRAM estimada para inferencia (los pesos deben caber en memoria, mas overhead de contexto y proyector):
  - Q2_K: aproximadamente 11 GB.
  - IQ3_XXS: aproximadamente 12 GB.
  - Q3_K_M: aproximadamente 14 GB.
  - Q4_K_M: aproximadamente 18 GB.
  - Q5_K_M: aproximadamente 20 GB.
  - Q6_K: aproximadamente 24 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M, Q5_K_M y Q6_K; RTX 3090 o RTX 4080 (16 GB) para Q3_K_M e IQ3_XXS; GPUs de 12 GB para Q2_K. Para A100 (40/80 GB) o H100 hay margen amplio y permiten contextos largos.
- Cabe en GPU consumer: si, desde Q2_K en 12 GB hasta Q6_K en 24 GB, con el proyector BF16 adicional.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` con `--jinja`, `-m MODEL.gguf`, `--mmproj mmproj-Inkling-2-Mini-BF16.gguf`); el tag `endpoints_compatible` sugiere compatibilidad con servidores de endpoints, aunque no se detalla el software concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada (mismo tamano, misma tarea o mismo formato). No disponible.

## Limitaciones y advertencias

- La validacion publicada es minima: un smoke test de imagen por cuantizacion y una comparacion de perplejidad en texto para las variantes compactas; no se certifica el cliente Oh My Pi ni el tool calling.
- El proyector multimodal debe usarse en BF16 sin modificar; sustituirlo o cuantizarlo puede romper la entrada de imagenes.
- No se declaran idiomas soportados, por lo que el rendimiento multilingue es incierto.
- No hay datos sobre sesgos, riesgo de alucinacion ni comportamiento en dominios especializados.
- Las cuantizaciones bajas (Q2_K, IQ3_XXS) degradan la calidad; la perplejidad sube de 9,13 (Q3_K_M) a 9,44 (Q2_K).
- Aunque la licencia es Apache 2.0, conviene revisar el fichero `LICENSE` del repositorio y las condiciones del modelo base thinkingmachines/Inkling-2-Mini antes de un uso comercial.
- El repositorio ocupa 97,9 GB e incluye todas las cuantizaciones; descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-omp-adapted-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo adaptado de referencia: https://huggingface.co/harness-hub/Inkling-2-Mini-omp-adapted
- GGUF Q8_0 fusionado upstream: https://huggingface.co/harness-hub/Inkling-2-Mini-omp-adapted-GGUF
