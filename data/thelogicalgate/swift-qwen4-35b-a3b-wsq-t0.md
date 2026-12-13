# thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T0

## Resumen

Swift-Qwen4-35B-A3B-WSQ-T0 es una cuantizacion del modelo ukisai/Swift-Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) derivado de la familia Qwen4, publicada por el usuario thelogicalgate. El modelo original declara 35B de parametros con 3B activos por token, aunque el repositorio safetensors de esta variante registra 6.326.388.763 parametros reales, una discrepancia que conviene tener en cuenta. Esta version emplea el esquema propietario WSQ (Weight-Sparsity Quantization) en su tier T0, que comprime los bancos de expertos enrutados del MoE a 2,15 bits mientras mantiene capas densas, atencion, expertos compartidos y cabezas MTP en 8 bits.

El objetivo del modelo es permitir la ejecucion de un MoE de gran tamano en Macs con Apple Silicon de 16 a 24 GB de memoria unificada, mediante la libreria MLX y el runtime MLX-Serve. Para ello reduce el trunk efectivo a 3,13 bits por peso y anade una tabla n-gram de 4 bits mapeada en CPU que ocupa 12,8 GB en disco pero no consume VRAM de GPU por defecto. El autor declara una retencion de calidad del 98,9% respecto a una cuantizacion MLX de 8 bits, con un throughput de 150 tok/s en decodificacion de un solo slot sobre un M5 Max de 40 nucleos GPU.

La relevancia de esta ficha es doble: por un lado, muestra hasta donde llega la cuantizacion extrema de MoE para hardware de consumo; por otro, introduce una dependencia critica, un plugin nativo `wsq.dylib` distribuido como binario cerrado y precompilado, sin el cual MLX-Serve no puede decodificar los pesos. Esa circunstancia condiciona por completo su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabezas MTP nativas y tabla n-gram PLE |
| Parametros totales | 6.326.388.763 segun safetensors del repo; el nombre comercial indica 35B (no verificable) |
| Parametros activos | 3B segun nomenclatura A3B; no disponible el desglose verificado |
| Longitud de contexto | 64K tokens (se cita cache KV a 64K); no se especifica maximo nativo |
| Tipos de cuantizacion | WSQ-T0: MoE enrutado 2,15 bits, capas densas/atencion/GDN/shared experts/lm_head/MTP en 8 bits g64, embeddings/routers/norms en BF16, tabla n-gram en 4 bits g32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx), requiere plugin `wsq.dylib` para decodificar |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas MoE de 120 bancos de expertos enrutados, complementado con capas densas de atencion, GDN (probablemente gated delta network o similar), expertos compartidos, `lm_head` y una cabeza MTP (multi-token prediction) nativa que el autor incluye en 8 bits g64 para permitir decodificacion especulativa exacta dentro de MLX-Serve. Ademas, el modelo incorpora una tabla n-gram de 4 bits (`ngram_table.bin`) de 12,8 GB que actua como mecanismo de prediccion de tokens mapeado en CPU, presumiblemente para acelerar la decodificacion especulativa basada en n-gramas.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion, ni sobre si el modelo base empleo RLHF, DPO u otras tecnicas de alineamiento. La model card solo describe el proceso de cuantizacion WSQ, no el entrenamiento original. La innovacion tecnica destacable es precisamente el esquema WSQ, que aplica precision diferenciada por tipo de capa: comprime agresivamente los expertos enrutados (los mas numerosos y menos sensibles) y preserva en 8 bits o BF16 las partes criticas para la estabilidad numerica.

## Capacidades

- Generacion de texto autoregresiva en modo text-only (`language_model_only: true` en el modelo base).
- Razonamiento multi-paso y decodificacion especulativa mediante la cabeza MTP nativa incluida en 8 bits.
- Soporte de contexto largo de hasta 64K tokens con cache KV cuantizada.
- Prediccion asistida por tabla n-gram de 4 bits para acelerar la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles; el modelo es text-only.

## Casos de uso

- Inferencia local en Macs de 16 GB: el tier T0 esta disenado explicitamente para Macs de 16 a 24 GB, con 15,4 GiB de RAM activa a 64K de contexto, lo que permite ejecutar un MoE de gran tamano en hardware de consumo sin GPU dedicada.
- Prototipado de aplicaciones de texto en Apple Silicon: con MLX-Serve y el plugin instalado, se puede levantar un endpoint de generacion de texto para probar prompts, flujos multi-turno y evaluaciones cualitativas antes de migrar a un modelo mayor o a hardware CUDA.
- Procesamiento de documentos largos: la ventana de 64K tokens permite resumir o extraer informacion de contratos, informes o transcripciones sin trocear en exceso, a costa de asumir la perdida de calidad del tier T0.
- Generacion de codigo asistida en local: el autor reporta 238-245 tok/s en cargas de codigo con GPU PLE, lo que hace viable un asistente de autocompletado o chat de codigo en un portatil Apple.
- Experimentacion con decodificacion especulativa: la cabeza MTP incluida y la tabla n-gram permiten estudiar tecnicas de aceleracion de inferencia en MLX sin entrenar un draft model propio.
- Evaluacion de tecnicas de cuantizacion extrema: util para investigadores que quieran medir el impacto de 2,15 bits en expertos MoE frente a 8 bits, con la comparativa T0/T1/T2 ya publicada por el autor.
- Despliegue de bajo consumo en entornos de escritorio: al no requerir GPU dedicada y mapear la tabla n-gram en CPU, encaja en estaciones de trabajo macOS con requisitos de energia y espacio reducidos.

## Benchmarks y rendimiento

El autor publica metricas de retencion de calidad y throughput, pero no benchmarks academicos estandar (MMLU, HumanEval, GSM8K). Se reproducen los datos disponibles:

| Metrica | WSQ-T0 | WSQ-T1 | WSQ-T2 | Referencia MLX 8-bit |
|---|---|---|---|---|
| Calidad retenida (376 items) | 98,9% (-1,0 pp) | 98,9% (-1,0 pp) | 100,1% (+0,1 pp) | 100% (base) |
| Decodificacion 1 slot (M5 Max 40-GPU) | 150 tok/s (245 con GPU PLE) | 154 tok/s (243 con GPU PLE) | 157 tok/s (233 con GPU PLE) | no disponible |
| Prefill 16K | 2.649 t/s | 2.861 t/s | 2.872 t/s | no disponible |
| RAM activa a 64K | 15,4 GiB | 17,4-18,7 GiB | 19,1-19,5 GiB | no disponible |
| Tamano en disco | 26,5 GB | 28,6 GB | 30,6 GB | no disponible |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM activa: 15,4 GiB a 64K de contexto en el tier T0 (pesos GPU + cache KV de un slot), segun medicion del autor.
- Hardware objetivo: Macs con Apple Silicon de 16 a 24 GB de memoria unificada; el tier T0 es el unico que cabe con holgura en 16 GB.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas; el formato es MLX y depende del plugin `wsq.dylib` para macOS arm64.
- Cabe en GPU de consumo: si, en Macs de 16 GB o mas; no en GPUs NVIDIA o AMD por incompatibilidad del runtime.
- Despliegue: MLX-Serve v26.12.2 con el plugin `wsq.dylib` instalado; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 150 tok/s de decodificacion (245 con GPU PLE) y 2.649 t/s de prefill a 16K sobre M5 Max de 40 nucleos GPU; en Macs inferiores el rendimiento sera proporcionalmente menor.
- Almacenamiento: 26,5 GB en disco para los pesos mas la tabla n-gram de 12,8 GB (incluida en esa cifra).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-WSQ-T0 | 6,3B reales / 35B nominales, 3B activos | 64K | WSQ 2,15 bits MoE / 8 bits denso | apache-2.0 | Hugging Face, requiere plugin cerrado |
| Swift-Qwen4-35B-A3B-WSQ-T1 | mismos | 64K | WSQ 2,65 bits MoE | apache-2.0 | Hugging Face, requiere plugin cerrado |
| Swift-Qwen4-35B-A3B-WSQ-T2 | mismos | 64K | WSQ 3,15 bits MoE | apache-2.0 | Hugging Face, requiere plugin cerrado |
| ukisai/Swift-Qwen4-35B-A3B (base) | 35B nominales, 3B activos | no disponible | BF16 original | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo con otros modelos de la misma categoria; la unica comparacion publicada es interna entre tiers T0, T1 y T2 frente a una cuantizacion MLX de 8 bits.

## Limitaciones y advertencias

- Dependencia de un binario cerrado: `wsq.dylib` es un plugin nativo precompilado, no construido desde fuente, que se ejecuta en proceso con MLX-Serve y los permisos del usuario. El propio autor advierte "instalar y ejecutar bajo tu propio riesgo".
- Verificacion manual necesaria: el autor recomienda comprobar SHA-256, librerias enlazadas (`otool -L`) y simbolos importados (`nm -u`) antes de habilitar el plugin; no hay auditoria independiente publicada.
- Exclusivo de Apple Silicon: no hay soporte para CUDA, ROCm ni CPU x86; limita el despliegue a macOS arm64.
- Discrepancia de parametros: el nombre comercial indica 35B pero safetensors registra 6,3B; conviene validar la configuracion real antes de dimensionar infraestructura.
- Perdida de calidad: el tier T0 retiene el 98,9% respecto a MLX 8-bit, con una caida de 1,0 punto porcentual que puede acumularse en tareas sensibles (matematicas, codigo complejo, razonamiento profundo).
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de sesgos; al ser una cuantizacion extrema, la degradacion puede ser mayor en dominios especializados.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingue fuera del ingles sin evaluacion propia.
- Licencia Apache-2.0 del modelo, pero el plugin `wsq.dylib` es de codigo cerrado y su licencia de uso no se detalla en la informacion proporcionada; revisar terminos antes de uso comercial.
- Contexto de 64K medido en un solo slot: con concurrencia multiple la RAM activa crece y puede superar los 16 GB.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: sin validacion de la comunidad ni reportes independientes de funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T0
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Variante T1: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T1
- Variante T2: https://huggingface.co/thelogicalgate/Swift-Qwen4-35B-A3B-WSQ-T2
- Repositorio del plugin: https://github.com/thelogicalgate/wsq-mlx-serve
- Release del plugin: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.0-mlx-serve-26.12.2
- Guia de instalacion para agentes: https://github.com/thelogicalgate/wsq-mlx-serve/blob/main/AGENT_INSTALL.md
- MLX-Serve: https://github.com/ddalcu/mlx-serve
- Verificacion VirusTotal del binario: https://www.virustotal.com/gui/file/78f805b8476de41a19bdf8fe527afc3cdcfb3cc464ce355aa42ffb4362ab1c15
