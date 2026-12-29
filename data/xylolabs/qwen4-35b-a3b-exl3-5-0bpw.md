# Xylolabs/Qwen4-35B-A3B-EXL3-5.0bpw

## Resumen

Xylolabs/Qwen4-35B-A3B-EXL3-5.0bpw es una cuantizacion en formato EXL3 (libreria exllamav3) a 5.0 bits por peso del modelo Qwen/Qwen4-35B-A3B, un modelo MoE de la familia Qwen4 con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token (segun la nomenclatura A3B). La cuantizacion la publica Xylolabs y esta pensada para servirse en TabbyAPI sobre tarjetas NVIDIA de 32 GB de memoria, incluyendo la torre de vision y la cabeza MTP (Multi-Token Prediction) del modelo original.

El modelo base emplea una arquitectura hibrida de atencion lineal y atencion dispersa que permite una ventana de contexto nativa de 1.000.000 de tokens, combinada con embeddings de n-gramas para mejorar la calidad sin coste adicional de computo ni de memoria aceleradora. Es relevante porque permite desplegar en local un modelo multimodal de categoria frontera con decodificacion especulativa integrada y una huella de VRAM de 24,2 GiB a 32.768 tokens de contexto, con un rendimiento medido de 150 tokens por segundo en una NVIDIA H200.

La ficha describe tanto el modelo cuantizado publicado por Xylolabs como las caracteristicas declaradas por el modelo base Qwen4-35B-A3B, indicando explicitamente que datos no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (atencion lineal + atencion dispersa) segun Qwen4; formato de pesos EXL3 sobre exllamav3 |
| Parametros totales | 12.367.027.840 (parametros de pesos completos segun metadatos del Hub); no disponible el recuento total de parametros logicos tras la cuantizacion |
| Parametros activos | no disponible de forma explicita; la nomenclatura A3B del modelo base indica del orden de 3.000 millones activos |
| Longitud de contexto | 1.000.000 de tokens en el modelo base; en la configuracion recomendada de TabbyAPI se sirve con 32.768 tokens |
| Tipos de cuantizacion | EXL3 5.0 bpw (esta variante); la misma autora publica EXL3 3.0, 4.0, 5.0 bpw, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ3_S e IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3), libreria exllamav3 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B, desarrollado por Qwen (Alibaba), se apoya en la arquitectura Qwen4, descrita por el autor como un hibrido de atencion lineal y atencion dispersa. Segun la model card, este diseno reduce el coste de inferencia en secuencias largas, disminuye de forma marcada la huella de cache y habilita una ventana de contexto nativa de 1.000.000 de tokens. Adicionalmente, la arquitectura incorpora embeddings de n-gramas que mejoran la calidad del modelo sin incrementar el computo ni la memoria del acelerador; en esta cuantizacion esa tabla n-grama pesa 20,8 GB y se lee de disco, por lo que no ocupa VRAM (se recomienda SSD).

El repositorio incluye la torre de vision y la cabeza MTP del modelo original, lo que permite decodificacion especulativa con Multi-Token Prediction. La version del 7 de diciembre de 2026 actualizo el modulo MTP para mejorar la velocidad de generacion sin modificar los pesos principales del modelo. Los detalles concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineamiento) no estan disponibles en la informacion proporcionada. La cuantizacion de Xylolabs aplica EXL3 a 5.0 bits por peso sobre los pesos en BF16 y mantiene la cabeza MTP y la torre de vision.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, con pipeline declarado image-text-to-text.
- Procesamiento de imagenes mediante la torre de vision incluida en el repositorio.
- Razonamiento de largo horizonte y tareas de agente, con enfasis declarado por el autor en flujos de trabajo de conocimiento sostenidos en el tiempo.
- Modo de pensamiento controlable: la model card indica que puede desactivarse mediante `chat_template_kwargs` con `enable_thinking: false`.
- Decodificacion especulativa mediante la cabeza MTP incluida.
- Contexto muy largo en el modelo base (1.000.000 de tokens nativos) gracias a la atencion hibrida lineal y dispersa.
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada, aunque el modelo base se comercializa en Qwen Cloud con herramientas integradas.
- Cobertura multilingue: no disponible; la model card no detalla los idiomas soportados.
- Capacidades de audio: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un contexto servido de 32.768 tokens (ampliable en el base hasta 1.000.000), lo que permite mantener el historial completo de una incidencia sin resumirlo.
- Analisis de documentos largos con imagenes: al combinar torre de vision y contexto extenso, sirve para extraer informacion de informes escaneados, capturas o graficos junto al texto que los acompana en un mismo prompt.
- Agentes locales de automatizacion: la cabeza MTP y la arquitectura MoE reducen el coste por token generado, lo que resulta adecuado para bucles de razonamiento de varios pasos en un solo servidor de 32 GB.
- Asistencia a la programacion en entornos sin nube: desplegado en TabbyAPI sobre una GPU de 32 GB, sirve completado y explotacion de codigo sin salida de datos a servicios externos, con el modo thinking desactivable para latencia baja.
- Generacion asistida con imagenes en flujos de diseno: el pipeline image-text-to-text permite describir, anotar o transformar capturas y bocetos dentro de una conversacion tecnica.
- Prototipado de agentes de investigacion en I+D: el contexto de 32.768 tokens y la velocidad de 150 tokens por segundo en H200 permiten iterar sobre tareas de extraccion y sintesis con documentos tecnicos extensos.
- Evaluacion comparativa de cuantizaciones: la propia tabla de fidelidad publicada (KL medio frente a BF16 y Top-1) sirve para elegir entre EXL3 3.0/4.0/5.0 bpw y las variantes K-quants segun memoria disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). La model card si publica una tabla de fidelidad frente al modelo en BF16, medida como divergencia KL media en WikiText-2, chat y texto retenido (a 4.096 tokens de contexto, memoria de GPU incluida):

| Cuantizacion | Memoria GPU | Tamano | KL medio | Top-1 |
|---|---:|---:|---:|---:|
| Xylolabs Q8_0 | 35,6 GiB | 60,82 GB | 0,0242 | 94,05% |
| Xylolabs Q6_K | 28,4 GiB | 52,68 GB | 0,0259 | 93,73% |
| Xylolabs Q5_K_M | 25,7 GiB | 42,96 GB | 0,0302 | 93,39% |
| Xylolabs EXL3 5.0 bpw | 23,2 GiB | 45,55 GB | 0,0247 | 93,93% |
| Xylolabs Q4_K_M | 22,7 GiB | 35,76 GB | 0,0423 | 91,85% |
| ProCreations 4.5bpw | 21,6 GiB | 38,95 GB | 0,0371 | 92,41% |
| Xylolabs IQ4_NL | 20,7 GiB | 33,55 GB | 0,0484 | 91,07% |
| Xylolabs EXL3 4.0 bpw | 19,3 GiB | 41,35 GB | 0,0401 | 92,12% |
| Xylolabs Q3_K_M | 18,8 GiB | 31,44 GB | 0,0605 | 90,22% |
| Xylolabs IQ3_S | 17,7 GiB | 30,36 GB | 0,0711 | 89,48% |
| spiritbuun KFC-3.25bpw | 16,3 GiB | 37,87 GB | 0,0628 | 89,39% |
| Xylolabs EXL3 3.0 bpw | 15,3 GiB | 37,14 GB | 0,0842 | 88,83% |

A destacar: EXL3 5.0 bpw (23,2 GiB, KL 0,0247) queda por delante de Q5_K_M e incluso de Q6_K en KL medio pese a ocupar menos memoria que esta ultima. Rendimiento medido por el autor: 24,2 GiB de GPU y 150 tokens por segundo en una NVIDIA H200 con 32.768 tokens de contexto.

## Requisitos de hardware

- VRAM estimada: 23,2 GiB a 4.096 tokens de contexto; 24,2 GiB a 32.768 tokens de contexto en la configuracion recomendada de TabbyAPI. La tabla n-grama de 20,8 GB se lee de disco y no consume VRAM.
- GPU objetivo: tarjetas NVIDIA con 32 GB de memoria, segun el autor.
- Cabe en GPU de consumo: si, en modelos de 32 GB como la RTX 5090 o en configuraciones de doble GPU de 16 GB si el soporte de exllamav3 lo permite (no confirmado en la informacion disponible). En tarjetas de 24 GB quedaria muy justo a 32.768 tokens.
- Tamano del repositorio: 45,6 GB.
- Opciones de despliegue: TabbyAPI (recomendado, con commit fijado 263a74089a418e02405573278d215287511dbe5d), exllamav3 y llama.cpp segun la propia comparativa del autor, que menciona que llama.cpp tambien deja la tabla n-grama en disco. El modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: 150 tokens por segundo a 32.768 tokens de contexto en una NVIDIA H200; no disponible para otras GPU.
- Comando de arranque recomendado: `./start.sh --model-name Qwen4-35B-A3B-EXL3-5.0bpw --max-seq-len 32768 --cache-size 32768 --vision true`.

## Comparativa con modelos similares

| Modelo | Memoria GPU | Tamano | KL medio | Top-1 | Licencia |
|---|---:|---:|---:|---:|---|
| Xylolabs EXL3 5.0 bpw (este) | 23,2 GiB | 45,55 GB | 0,0247 | 93,93% | apache-2.0 |
| Xylolabs Q5_K_M | 25,7 GiB | 42,96 GB | 0,0302 | 93,39% | apache-2.0 |
| Xylolabs EXL3 4.0 bpw | 19,3 GiB | 41,35 GB | 0,0401 | 92,12% | apache-2.0 |
| ProCreations 4.5bpw | 21,6 GiB | 38,95 GB | 0,0371 | 92,41% | no disponible |
| Qwen/Qwen4-35B-A3B (BF16) | no disponible | no disponible | referencia | referencia | apache-2.0 |

Alternativas de otros fabricantes con tamano o tarea comparable: no disponible en la informacion proporcionada. En la misma familia, las distintas cuantizaciones de Xylolabs permiten bajar a 15,3 GiB (EXL3 3.0 bpw) a costa de un KL de 0,0842 y un Top-1 de 88,83%.

## Limitaciones y advertencias

- La mayor parte de los datos tecnicos del modelo base (tokens de entrenamiento, composicion del dataset, alineamiento, idiomas) no estan disponibles, lo que limita una evaluacion completa desde esta ficha.
- La fidelidad frente a BF16 no es perfecta: incluso la variante Q8_0 tiene un KL medio de 0,0242 y un Top-1 del 94,05%, con lo que persiste una cierta deriva de calidad respecto al modelo original.
- El contexto servido en la configuracion recomendada (32.768 tokens) es muy inferior al contexto nativo de 1.000.000 del modelo base; ampliarlo exige mas VRAM y no hay datos de rendimiento a escalas mayores.
- La tabla n-grama de 20,8 GB debe leerse de disco, por lo que sin SSD la latencia empeorara notablemente.
- La interfaz `enable_thinking` no esta activada por defecto segun la model card; en produccion conviene fijar explicitamente su valor para evitar latencias o cadenas de razonamiento no deseadas.
- El modelo base esta orientado a agentes de largo horizonte, escenario donde el riesgo de alucinacion acumulada y de ejecucion erronea de acciones es mayor; se recomienda validacion intermedia en flujos multi-paso.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el aviso y el fichero NOTICE del repositorio.
- El repositorio registra 0 descargas y 0 likes en el momento de la ficha, y fue creado el 28 de diciembre de 2026: es una publicacion muy reciente y sin validacion comunitaria observable.
- La cuantizacion depende de la libreria exllamav3 y de un commit concreto de TabbyAPI; el desajuste de versiones puede impedir la carga, especialmente con la torre de vision y la cabeza MTP.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-EXL3-5.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio de la autora (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen4-Max (blog citado por el modelo base): https://qwen.ai/blog?id=qwen4-max
- Servicio gestionado Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Cuantizacion comparable ProCreations 4.5bpw: https://modelscope.cn/models/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Cuantizacion comparable spiritbuun KFC-3.25bpw: https://modelscope.cn/models/hf/spiritbuun-Qwen4-35B-A3B-EXL3-KFC-3.25bpw
- Ficheros de benchmarks del repositorio: BENCHMARKS.md y accuracy-by-size.csv (en la raiz del repositorio)
