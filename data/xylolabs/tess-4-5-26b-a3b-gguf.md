# Xylolabs/Tess-4.5-26B-A3B-GGUF

## Resumen

Tess-4.5-26B-A3B-GGUF es la versión cuantizada en formato GGUF del modelo multimodal Tess-4.5-26B-A3B, desarrollado por Continuity Research (migtissera) y empaquetada por Xylolabs para su uso con llama.cpp. Se trata de un modelo de mezcla de expertos (MoE) con bucle de capas intermedias, diseñado específicamente para tareas de codificación agéntica y contexto largo, con un total de 26.400 millones de parámetros de los cuales solo 3.400 millones están activos por token. El modelo destaca por ofrecer capacidades de nivel frontier en un checkpoint de aproximadamente 20 GB que cabe en una única GPU de consumo.

La relevancia de esta versión GGUF radica en que hace accesible el modelo original en hardware modesto: desde una RTX 4090 de 24 GB hasta un Mac Studio con memoria unificada, pasando por H100 o Blackwell. Xylolabs proporciona cuatro niveles de cuantización (NVFP4, NVFP4-XL, IQ4_XS y Q2_K) con métricas de divergencia KL y acuerdo top-1 frente a los pesos F32, lo que permite evaluar el compromiso entre tamaño y fidelidad. El modelo soporta entrada de imagen y texto, aunque el tower de visión se distribuye en un archivo mmproj separado.

El modelo base emplea una receta de entrenamiento orientada a agentes de código, con resultados declarados de 82,4% en SWE-Bench Pro v2 Hard y 67,2% en LongBench v2 con contexto de 1M de tokens. La licencia Apache-2.0 facilita su uso comercial, y la integración con llama.cpp (release b12611 o superior) permite desplegarlo mediante llama-server o llama-mtmd-cli con soporte de plantillas Jinja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas (looped MoE); 24 capas, las 12 centrales se ejecutan 3 veces por token (48 visitas de capa), routing a 8 de 128 expertos |
| Parametros totales | 26.070.390.272 (26,4B) |
| Parametros activos | 3,4B únicos por token (5,4B efectivos a través de 3 pasadas de bucle) |
| Longitud de contexto | Hasta 1M tokens (según hardware); 32K en RTX 4090/3090 con NVFP4-XL, 64K en RTX 5090, 512K con 48 GB, 1M con 80 GB o más |
| Tipos de cuantizacion | NVFP4 (22,92 GB), NVFP4-XL (17,61 GB), IQ4_XS (15,73 GB), Q2_K (9,14 GB); mmproj Q8_0 (0,35 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en NVFP4/MXFP8; vision tower en mmproj separado |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con una innovación estructural denominada "inkling2-loop": de las 24 capas totales, las 12 centrales se ejecutan tres veces por token, lo que resulta en 48 visitas de capa efectivas. El routing dirige cada token a 8 de 128 expertos, lo que explica que solo 3,4B parámetros estén activos por token pese a los 26,4B totales. Esta arquitectura busca maximizar la capacidad del modelo sin incrementar proporcionalmente el coste de inferencia, y es la razón por la que el checkpoint completo cabe en aproximadamente 20 GB.

El modelo base fue entrenado por Continuity Research con una receta orientada a codificación agéntica, e incluye una torre de visión para entrada image-text-to-text. La información disponible no detalla el número exacto de tokens de entrenamiento ni la composición del dataset, ni confirma explícitamente el uso de RLHF o DPO. El modelo base referencia a thinkingmachines/Inkling-2-Mini como componente de su construcción. La versión GGUF de Xylolabs parte de los pesos NVFP4 del modelo original y aplica una matriz de importancia (imatrix) para las cuantizaciones IQ4_XS y Q2_K; el draft de predicción multi-token no está incluido en el paquete GGUF.

## Capacidades

- Generación de texto conversacional multi-turno con soporte de plantillas Jinja.
- Codificación agéntica: resolución de tareas de ingeniería de software complejas (SWE-Bench Pro v2 Hard).
- Razonamiento de contexto largo: evaluación en LongBench v2 con ventanas de hasta 1M tokens.
- Procesamiento de imagen y texto (image-text-to-text) mediante el archivo mmproj Q8_0 separado.
- Capacidades de agente multi-paso implícitas en su orientación a tareas de codificación.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos del modelo.
- Modo thinking: no confirmado en la información disponible.

## Casos de uso

- Resolución automática de issues de software: el modelo puede recibir un repositorio y un problema descrito en lenguaje natural y generar un parche, aprovechando su rendimiento declarado de 82,4% en SWE-Bench Pro v2 Hard. Adecuado para pipelines de integración continua que requieran corrección automática de bugs.
- Asistente de codificación en IDE local: con la cuantización NVFP4-XL (17,6 GB) puede ejecutarse en una RTX 4090 o un Mac de 32 GB, ofreciendo autocompletado y refactorización sin depender de la nube.
- Análisis de documentos extensos con imágenes: gracias a su contexto de hasta 1M tokens y a la torre de visión, puede procesar manuales técnicos, informes con diagramas o capturas de pantalla y responder preguntas sobre ellos.
- Agente autónomo de mantenimiento de código: su orientación a tareas multi-paso y su capacidad de contexto largo permiten encadenar lecturas de repositorio, diagnóstico y generación de parches en un solo flujo.
- Revisión de código asistida por imagen: puede analizar capturas de pantalla de errores o diagramas de arquitectura junto con el código fuente para generar explicaciones o correcciones.
- Despliegue en entornos con requisitos de privacidad: al caber en una sola GPU y tener licencia Apache-2.0, puede ejecutarse on-premise en hardware como DGX Spark o H100 sin enviar datos a servicios externos.
- Procesamiento de conversaciones largas de soporte técnico: con 512K o 1M tokens de contexto en hardware de 48 GB o más, puede mantener el hilo de incidencias extensas con historial completo.

## Benchmarks y rendimiento

El autor del modelo base publica resultados de rendimiento del modelo original:

| Benchmark | Tess-4.5-26B-A3B | Modelo base de referencia |
|---|---:|---:|
| SWE-Bench Pro v2 Hard | 82,4% (42/51) | 77,9% |
| LongBench v2 a 1M contexto | 67,2% (338/503) | 66,9% |

Xylolabs publica métricas de fidelidad de cuantización frente a los pesos F32 (llama.cpp, chunks de 512 tokens de WikiText-2, chat y texto held-out):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 | 22,92 GB | 0,0024 | 98,00% | 0,0085 | 97,83% | 0,0022 | 98,12% |
| NVFP4-XL | 17,61 GB | 0,0027 | 97,78% | 0,0105 | 97,72% | 0,0025 | 98,01% |
| IQ4_XS | 15,73 GB | 0,0040 | 97,36% | 0,0107 | 97,28% | 0,0035 | 97,68% |
| Q2_K | 9,14 GB | 0,0842 | 87,87% | 0,1081 | 89,47% | 0,0706 | 88,95% |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,14 GB (Q2_K), 15,73 GB (IQ4_XS), 17,61 GB (NVFP4-XL), 22,92 GB (NVFP4), más 0,35 GB para el mmproj de visión.
- GPU de consumo compatibles: RTX 4090 y RTX 3090 (24 GB) con NVFP4-XL y contexto de 32K; RTX 5090 (32 GB) con NVFP4 y contexto de 64K.
- GPU profesionales: RTX 6000 Ada o 2 x 24 GB (48 GB) con NVFP4 y 512K de contexto; H100 (80 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB) con NVFP4 y 1M de contexto.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), M5 Ultra (256 GB y 512 GB) con NVFP4 y 1M de contexto.
- Opciones de despliegue: llama.cpp release b12611 o superior (llama-server, llama-mtmd-cli); el modelo base sin cuantizar admite vLLM y SGLang en una sola GPU de 24-32 GB o más.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B (este) | 26,4B | 3,4B | Hasta 1M | Apache-2.0 | GGUF, NVFP4/MXFP8 |
| Tess-4.5-27B | No disponible | No disponible | No disponible | No disponible | No disponible |
| Tess-4.5-594B-A17B | 594B | 17B | No disponible | No disponible | No disponible |

La información disponible solo permite comparar con las otras variantes de la familia Tess-4.5 citadas en la model card (Tess-4.5-27B y Tess-4.5-594B-A17B), de las que no se detallan especificaciones completas. No se dispone de datos de benchmarks ni de contexto para establecer una comparación cuantitativa con modelos de otras familias.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en otros idiomas no está garantizado.
- La cuantización Q2_K muestra una degradación notable (KL de 0,0842 en WikiText-2 y top-1 del 87,87%), por lo que no es recomendable para tareas que requieran alta fidelidad.
- El draft de predicción multi-token del modelo original no está incluido en el paquete GGUF, lo que puede afectar al rendimiento en decodificación especulativa.
- La torre de visión requiere el archivo mmproj Q8_0 adicional; sin él, el modelo funciona solo con texto.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- Aunque la licencia es Apache-2.0, el modelo base referencia a thinkingmachines/Inkling-2-Mini, cuyas condiciones de licencia no se detallan; conviene verificar la compatibilidad para uso comercial.
- Requiere llama.cpp release b12611 o superior; versiones anteriores pueden no ser compatibles.
- El contexto máximo de 1M tokens solo es alcanzable con hardware de 80 GB o más; en configuraciones menores el contexto efectivo se reduce (32K en RTX 4090/3090).

## Enlaces

- Hugging Face (esta versión GGUF): https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-GGUF
- Modelo base: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- GGUF del autor original: https://huggingface.co/migtissera/Tess-4.5-26B-A3B-GGUF
- Tess-4.5-594B-A17B: https://huggingface.co/migtissera/Tess-4.5-594B-A17B
- Tess-4.5-27B: https://huggingface.co/migtissera/Tess-4.5-27B
- Componente Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Página del modelo en Continuity Research: https://continuityresearch.ai/tess-4-5/
- Perfil del autor en X: https://x.com/migtissera
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks completo: https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-GGUF/blob/main/BENCHMARKS.md
