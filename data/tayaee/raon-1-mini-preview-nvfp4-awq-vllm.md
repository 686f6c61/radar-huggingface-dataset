# tayaee/Raon-1-mini-preview-nvfp4-awq-vllm

## Resumen

Raon-1-mini-preview-nvfp4-awq-vllm es un checkpoint cuantizado a NVFP4 del modelo base KRAFTON/Raon-1-mini-preview, publicado por el usuario tayaee. Se trata de una arquitectura MoE (mixture of experts) de aproximadamente 15.950 millones de parametros totales, con licencia Apache 2.0 y soporte para coreano e ingles. Su proposito es ofrecer una version de 4 bits (W4A4) del modelo base optimizada especificamente para hardware NVIDIA GB10 (DGX Spark, sm_121), reduciendo el tamano del checkpoint de 53,61 GB en BF16 a 19,25 GB.

La relevancia de esta publicacion es doble. Por un lado, demuestra el flujo de cuantizacion NVFP4 con AWQ Lite y ModelOpt sobre una arquitectura MoE concreta. Por otro, y de forma mas importante para quien evalue el modelo, el propio autor advierte de que el checkpoint no supera el umbral de calidad: la precision en GSM8K cae de 0,945 a 0,170 y en KMMLU de 0,565 a 0,300. El autor lo publica explicitamente para experimentacion, no para produccion.

El checkpoint solo puede servirse con un fork personalizado de vLLM orientado a GB10; no es cargable con transformers ni con vLLM estandar, y en hardware distinto de GB10 (B300, H100, RTX 4090) no funciona. Para uso real se recomienda el modelo base en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con capa densa inicial; detalles completos de la arquitectura base no disponibles |
| Parametros totales | 15.948.648.162 (aprox. 15,95 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1) W4A4, AWQ Lite con ModelOpt; block_size=16; activaciones escaladas dinamicamente a FP8; capas no cuantizadas en BF16: lm_head, embed_tokens, capa densa 0, self_attn, moe.gate (router), shared_experts |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | modelopt_fp4 (safetensors empaquetados); tamano del checkpoint 19,25 GB; repo de 40,0 GB |

## Arquitectura y entrenamiento

El modelo base KRAFTON/Raon-1-mini-preview emplea una arquitectura MoE con una capa densa inicial y modulos de atencion y router de expertos. Esta version cuantizada mantiene en BF16 los componentes sensibles a la precision (normalizacion, atencion, router MoE, expertos compartidos y LM head) y cuantiza el resto de pesos a NVFP4 con escalas por bloque de 16 elementos. Las activaciones se escalan dinamicamente a FP8 en tiempo de inferencia.

La calibracion AWQ se realizo con 256 muestras de longitud de secuencia 2048, usando un corpus en dominio que mezcla datos de instrucciones en coreano con datos de chat en ingles. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni si se aplicaron tecnicas de RLHF o DPO. El proceso de cuantizacion no incluye reentrenamiento ni destilacion, solo calibracion de escalas.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, conversational).
- Razonamiento y matematicas: el modelo base alcanza 0,945 en GSM8K, aunque esta version cuantizada degrada severamente esa capacidad.
- Conocimiento en coreano: el modelo base obtiene 0,565 en KMMLU.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a coreano e ingles.
- Capacidad especial: ninguna documentada (sin vision, audio ni modo thinking explicito).
- Cumplimiento de formato de instrucciones: 0,900 (9/10) en el conjunto de evaluacion del autor, igual que el modelo base.

## Casos de uso

- Experimentacion con cuantizacion NVFP4 en hardware GB10: el checkpoint sirve para validar el pipeline ModelOpt/AWQ Lite y el fork de vLLM sobre DGX Spark, midiendo throughput y latencia reales (11,5 tok/s, p50 de 0,087 s con concurrencia 1).
- Investigacion sobre perdida de precision en MoE cuantizados: la caida documentada en GSM8K y KMMLU lo convierte en un caso de estudio util para analizar que capas (router, expertos compartidos, atencion) deben permanecer en BF16.
- Pruebas de integracion de motores de inferencia personalizados: util para desarrolladores que necesiten verificar el cargador modelopt_fp4 del fork de vLLM antes de desplegar otros checkpoints.
- Validacion de pipelines de evaluacion: el conjunto de pruebas del autor (GSM8K, KMMLU, cumplimiento de formato) puede reutilizarse como plantilla de control de calidad para futuras cuantizaciones.
- Desarrollo de herramientas de conversion: el script nvfp4_to_bf16.py incluido permite generar una copia en BF16 (unos 56 GB) para inspeccionar pesos o depurar diferencias numericas.
- Docencia y demostraciones sobre cuantizacion de 4 bits: ilustra de forma concreta el compromiso entre reduccion de tamano (64 % menos) y degradacion de calidad.

No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni ningun escenario que requiera fiabilidad, dado que el propio autor lo desaconseja para produccion.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando el modelo base (BF16, medido in-process con transformers) con esta version cuantizada (medida a traves del fork de vLLM en GB10):

| Metrica | Modelo base | Este modelo | Cambio |
|---|---:|---:|---|
| Tamano del checkpoint | 53,61 GB | 19,25 GB | -64 % |
| GSM8K (200 preguntas puntuadas) | 0,945 (189/200) | 0,170 (34/200) | -0,775 |
| KMMLU (200 preguntas puntuadas) | 0,565 (113/200) | 0,300 (60/200) | -0,265 |
| Cumplimiento de formato (10 casos) | 0,900 (9/10) | 0,900 (9/10) | sin cambio |
| Throughput vLLM fork (C=1) | no disponible | 11,5 tok/s | — |
| Latencia p50 vLLM fork (C=1) | no disponible | 0,087 s | — |

El autor advierte de que la comparacion mezcla perdida por cuantizacion con diferencias de pila y kernels (base medida con transformers, cuantizado con vLLM), por lo que la caida debe leerse como cota superior de la perdida por cuantizacion. Los umbrales de aceptacion definidos (caida maxima de 0,02 en GSM8K, 0,03 en KMMLU y cumplimiento de formato >= 0,9) no se cumplen en las dos primeras metricas.

## Requisitos de hardware

- Hardware objetivo: NVIDIA GB10 (DGX Spark, sm_121). Es el unico hardware soportado segun el autor.
- VRAM estimada: el checkpoint ocupa 19,25 GB en disco; con overhead de ejecucion y cache KV se requiere previsiblemente algo mas, aunque no se publica una cifra exacta de VRAM.
- GPU compatibles: GB10. El autor indica explicitamente que B300, H100 y RTX 4090 no pueden cargar este checkpoint con transformers ni con vLLM estandar.
- GPU de consumo: no compatible con RTX 4090 ni otras GPU consumer segun la informacion disponible.
- Despliegue: exclusivamente mediante el fork tayaee/raon-vllm-spark (rama gb10-support), que debe compilarse desde fuente con nvcc de CUDA 13.0 y unos 50 GB de disco libre. El fork precompilado de KRAFTON falla en la inicializacion del motor en GB10.
- Latencia y throughput: 11,5 tok/s y p50 de 0,087 s con concurrencia 1, medidos en un unico GB10 con una carga fija de 8 prompts.
- Conversion opcional: script nvfp4_to_bf16.py para generar pesos BF16 (unos 56 GB), pensado como comodidad, no como via principal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tayaee/Raon-1-mini-preview-nvfp4-awq-vllm | 15,95 mil millones (MoE) | no disponible | Apache 2.0 | Hugging Face, solo GB10 | Cuantizado NVFP4; calidad muy degradada (GSM8K 0,170) |
| KRAFTON/Raon-1-mini-preview | 15,95 mil millones (MoE) | no disponible | Apache 2.0 | Hugging Face | Modelo base BF16, 53,61 GB; GSM8K 0,945, KMMLU 0,565 |
| Alternativas de tamano similar (p. ej. Qwen, Mixtral) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparacion relevante es contra el propio modelo base: mismo rendimiento de formato, pero perdida severa de razonamiento y conocimiento. No se han proporcionado datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- Calidad insuficiente para produccion: GSM8K cae de 0,945 a 0,170 y KMMLU de 0,565 a 0,300, muy por debajo de los umbrales de aceptacion del autor.
- La caida medida puede sobreestimar la perdida real de cuantizacion porque mezcla diferencias de pila (transformers frente a vLLM), pero en cualquier caso es muy elevada.
- Compatibilidad restringida: solo funciona en GB10 con el fork de vLLM indicado; no carga en transformers ni en vLLM estandar, ni en H100, B300 o RTX 4090.
- Dependencia de un fork no oficial de vLLM, con compilacion desde fuente y requisitos de CUDA 13.0.
- Idiomas limitados a coreano e ingles; sin soporte documentado de castellano.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero previsiblemente alto dado el deterioro en tareas de razonamiento.
- Sesgos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial del artefacto, pero el autor desaconseja explicitamente su uso en produccion.
- Longitud de contexto y parametros activos del MoE no disponibles, lo que dificulta planificar el despliegue.
- El repositorio incluye un script de conversion a BF16 que genera un artefacto de unos 56 GB, mayor que el modelo base original.

## Enlaces

- Hugging Face: https://huggingface.co/tayaee/Raon-1-mini-preview-nvfp4-awq-vllm
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini-preview
- Fork de vLLM para GB10: https://github.com/tayaee/raon-vllm-spark/tree/gb10-support
