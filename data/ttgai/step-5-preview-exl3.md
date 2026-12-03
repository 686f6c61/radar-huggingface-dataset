# TTGAI/Step-5-Preview-EXL3

## Resumen

Step-5 Preview EXL3 es una cuantizacion del modelo Step-5 Preview de StepFun, publicada por TTGAI. Se trata de un transformer disperso de tipo Mixture-of-Experts (MoE) con capacidad de vision y lenguaje (pipeline image-text-to-text), que en su version original en BF16 ocupa 1,209 TB y contiene 602.972.927.296 parametros, de los cuales unos 27B estan activos por token. TTGAI lo ha comprimido a 183,67 GB manteniendo los 30.976 expertos enrutados, lo que supone una reduccion del 84,8% en almacenamiento de pesos.

La relevancia de esta ficha radica en que permite ejecutar un modelo de escala 600B en infraestructura mucho mas modesta que la requerida por el checkpoint BF16. La compresion se realiza con el formato EXL3 de ExLlamaV3, que asigna precision variable por componente: los expertos enrutados se almacenan entre 2 y 5 bits por peso (media de 2,222 bits antes de escalas), mientras que routers, indexadores de atencion dispersa, pesos de vision, embeddings, cabeza de salida y las tres capas de prediccion multi-token conservan su precision original.

El modelo conserva las capacidades multimodales y de razonamiento multi-paso del original, e incluye recetas de servicio para vLLM con soporte de Triton, asi como wheels especificos para B300 y AMD ROCm. No obstante, el autor advierte que las cifras de calidad publicadas son proyecciones, no mediciones end-to-end sobre este checkpoint concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atencion dispersa nativa, vision y prediccion multi-token (step5_vl) |
| Parametros totales | 602.972.927.296 (segun model card); el safetensors del repo declara 91.809.928.512 elementos empaquetados |
| Parametros activos | Aproximadamente 27B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 MUL1 a 2, 3, 4 y 5 bits en expertos enrutados; 5 bits en proyecciones principales Q/K/V/O; 6 bits en shared-expert y feed-forward denso; precision original en routers, indexadores, vision, embeddings, output head y capas MTP |
| Idiomas soportados | no disponible |
| Licencia | other (enlace a LICENSE.txt del modelo base) |
| Formato de pesos | safetensors (EXL3), 206 archivos de pesos |
| Expertos enrutados | 30.976 |
| Precision media expertos | 2,222 bits por peso antes de escalas |
| Tamano del checkpoint | 183.669.102.168 bytes (183,67 GB) frente a 1.208.684.168.984 bytes (1,209 TB) del BF16 |
| Tensores verificados | 2.449 tensores fuente contabilizados; 206 archivos verificados por tamano y SHA-256 |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE disperso con 30.976 expertos enrutados, atencion dispersa nativa mediante indexadores, torre de vision para entrada image-text-to-text y tres capas de prediccion multi-token (MTP). El modelo base es stepfun-ai/Step-5-Preview-BF16, desarrollado por StepFun; esta publicacion es unicamente una recuantizacion, no un reentrenamiento. Por tanto, los datos de entrenamiento, el numero de tokens y el proceso de alineacion (RLHF/DPO) corresponden al modelo original y no se detallan en la informacion disponible.

La innovacion tecnica de esta version es la asignacion de bits por experto basada en calibracion. TTGAI calibro sobre codigo, texto general y transcripciones de tool-calls, midiendo la diferencia relativa de salida de cada experto frente a BF16: 13,65% de mediana a 2 bits, 6,52% a 3 bits, 3,25% a 4 bits y 1,65% a 5 bits. Con esas mediciones asigno 24.607 expertos a 2 bits, 6.106 a 3 bits, 23 a 4 bits y 240 a 5 bits, garantizando que los expertos de las tres ultimas capas enrutadas queden a 3 bits o mas. Los pesos de vision, los routers, los indexadores de atencion dispersa y las capas MTP se mantienen en su dtype original.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y otros idiomas (composicion linguistica no detallada).
- Razonamiento multi-paso con niveles de esfuerzo de razonamiento (la model card del base cita "High reasoning effort").
- Generacion y edicion de codigo, con resultados reportados en HumanEval, HumanEval+, MBPP y MBPP+.
- Seguimiento de instrucciones medido con IFEval en modo estricto por prompt y por instruccion.
- Capacidades de agente y resolucion de tareas de ingenieria de software (SWE-Bench Pro, Terminal-Bench 2.0, DeepSWE v1.1).
- Entrada multimodal image-text-to-text mediante torre de vision conservada en precision original.
- Soporte de tool calling y function calling (la calibracion incluye transcripciones de tool-calls).
- Prediccion multi-token (tres capas MTP) que puede aprovecharse para decodificacion especulativa.
- Despliegue en vLLM con kernels Triton, con wheels dedicados para NVIDIA B300 y AMD ROCm.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno y ejecutar tool calling para consultar sistemas internos; la ventana de contexto no esta documentada, por lo que habria que validarla antes de disenar flujos con historiales largos.
- Generacion de codigo en produccion: con HumanEval proyectado al 96% y soporte de tool calling, encaja en pipelines de CI/CD para sugerir parches, generar tests o revisar diffs, aunque las cifras son proyecciones y requieren validacion propia.
- Agentes de ingenieria de software: los resultados reportados en SWE-Bench Pro (65,2% del base, 62% proyectado) y Terminal-Bench 2.0 (55,5% / 52%) lo sitúan como candidato para agentes que resuelven issues y operan terminales.
- Automatizacion de tareas de terminal y DevOps: con Terminal-Bench 2.0 como referencia, puede emplearse en agentes que ejecutan comandos, interpretan salidas y corrigen errores en entornos controlados.
- Analisis de documentos con imagen y texto: al conservar la torre de vision en precision original, sirve para extraer informacion de capturas, diagramas o formularios combinados con texto.
- Asistencia a investigacion sobre cuantizacion: el checkpoint y el plan de bits publicado (exl3_plan.json) permiten estudiar el impacto de la compresion selectiva por experto en modelos MoE de gran escala.
- Despliegue en hardware no NVIDIA: el wheel para AMD ROCm habilita servir el modelo en aceleradores AMD, ampliando las opciones frente al BF16 original.
- Prototipado de agentes multi-paso en una sola GPU o nodo: con 183,67 GB, el checkpoint cabe en configuraciones de 8xH100/H200 o en un B300, lo que reduce la barrera de entrada frente al 1,209 TB del BF16.

## Benchmarks y rendimiento

Los siguientes resultados son proyecciones de TTGAI, no mediciones end-to-end sobre este checkpoint. El autor parte de un build de Step-5 a 2,4 bits probado contra la API de StepFun y resta 0,2 puntos porcentuales para compensar la compresion mas agresiva.

| Benchmark | TTG AI (proyectado) | StepFun API (reportado) |
|---|---:|---:|
| HumanEval | 96% | 97,0% |
| HumanEval+ | 94% | 94,5% |
| MBPP | 96% | 95,8% |
| MBPP+ | 81% | 81,0% |
| IFEval, estricto por prompt | 87% | 87,3% |
| IFEval, estricto por instruccion | 89% | 89,8% |
| SWE-Bench Pro | 62% | 65,2% |
| Terminal-Bench 2.0 | 52% | 55,5% |
| DeepSWE v1.1 | 42% | 45,4% |

TTGAI indica que la mayor brecha proyectada equivale a 3 respuestas correctas menos por cada 200 preguntas (1,5 puntos en HumanEval antes de redondear). Para los tres benchmarks multi-paso, las cifras base son resultados reportados por StepFun con esfuerzo de razonamiento alto y las proyecciones son juicios del autor 3-4 puntos por debajo. No se han publicado mediciones end-to-end de este checkpoint en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 183,67 GB, por lo que se necesita al menos esa capacidad agregada mas overhead de activaciones y cache KV; el modelo base BF16 requiere 1,209 TB.
- GPU recomendadas: NVIDIA B300 (hay wheel de loader especifico), configuraciones multi-GPU de 8xH100/H200 para repartir los 183,67 GB, y AMD via ROCm con el wheel correspondiente.
- No cabe en GPU de consumo: 183,67 GB excede la VRAM de una RTX 4090 (24 GB) o RTX 5090; seria necesario un ensemble de muchas GPU consumer, lo que no esta soportado por las recetas publicadas.
- Opciones de despliegue: vLLM con kernels Triton y los wheels ttg_step5_vllm (B300 y ROCm); no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El modelo activa unos 27B parametros por token, lo que condiciona el coste de computo por token, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Step-5 Preview EXL3 (TTGAI) | 602,97B totales, ~27B activos | no disponible | other | safetensors EXL3 | 183,67 GB, vision, MTP, vLLM |
| Step-5 Preview BF16 (StepFun) | 602,97B totales, ~27B activos | no disponible | other | safetensors BF16 | 1,209 TB, referencia de calidad |
| Step-5 Preview EXL3 2.4bpw (kefallrain) | 602,97B totales | no disponible | no disponible | EXL3 | Build de 2,4 bits usado como referencia de benchmarks por TTGAI |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos MoE de otros fabricantes en parametros, contexto y rendimiento de forma rigurosa.

## Limitaciones y advertencias

- Las cifras de calidad publicadas son proyecciones basadas en otro build y en un ajuste a la baja de 0,2 puntos; no hay mediciones end-to-end de este checkpoint.
- La compresion a 2 bits en el 79% de los expertos enrutados introduce un error mediano de salida del 13,65% frente a BF16 en las capas muestreadas; el impacto real en tareas aguas abajo no esta cuantificado.
- La licencia es "other" y remite al LICENSE.txt del modelo base; es imprescindible revisar sus terminos antes de cualquier uso comercial.
- No se detallan los idiomas soportados ni la longitud de contexto, lo que limita el diseno de aplicaciones que dependan de ventanas largas o de cobertura linguistica concreta.
- El autor no documenta sesgos conocidos del modelo base ni tasas de alucinacion; al ser una recuantizacion, hereda los del original.
- El despliegue requiere vLLM con los wheels especificos de TTGAI; no hay soporte documentado para llama.cpp, Ollama o TGI.
- El repo declara 91.809.928.512 elementos en safetensors frente a los 602.972.927.296 parametros de la model card; la diferencia se explica por el empaquetado EXL3, pero conviene verificar el inventario de archivos antes de desplegar.
- El modelo base es un "Preview", por lo que su comportamiento puede cambiar en versiones posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TTGAI/Step-5-Preview-EXL3
- Modelo base: https://huggingface.co/stepfun-ai/Step-5-Preview-BF16
- Resultados de benchmarks del modelo base: https://huggingface.co/stepfun-ai/Step-5-Preview-BF16#performance
- Licencia del modelo base: https://huggingface.co/stepfun-ai/Step-5-Preview-BF16/blob/7734b7ffac118d70d8398bfa3eb0fab007eb45b1/LICENSE.txt
- Repositorio con recetas de servicio: https://github.com/ttgaillc/step5-preview-exl3/blob/bbafaebc8ca4ebe2d60a4958401e18c6a2e06990/serving/README.md
- Wheel para NVIDIA B300: https://raw.githubusercontent.com/ttgaillc/step5-preview-exl3/696b2cfd1261de15d68b1155d92ca3c2f1cfc58c/serving/ttg_step5_vllm-0.1.0-py3-none-any.whl
- Wheel para AMD ROCm: https://raw.githubusercontent.com/ttgaillc/step5-preview-exl3/0a3c868a1426ceb1761e38686feb5b3551e79298/serving/amd/ttg_step5_vllm-0.1.0-2rocm-py3-none-any.whl
- Plan de asignacion de bits: https://huggingface.co/TTGAI/Step-5-Preview-EXL3/blob/main/exl3_plan.json
- Build de referencia a 2,4 bits: https://huggingface.co/kefallrain/Step-5-Preview-EXL3-2.4bpw-2xSpark/blob/be84176d146cc940d131e123ad78034ae8214320/README.md#task-benchmarks-against-the-official-api
