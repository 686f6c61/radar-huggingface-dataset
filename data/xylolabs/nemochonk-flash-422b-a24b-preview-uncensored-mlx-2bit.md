# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit es una cuantizacion en 2 bits en formato MLX de los pesos del modelo NemoChonk-Flash-422B-A24B-Preview-Uncensored (publicado por hletrd), a su vez derivado del modelo preentrenado conjuntamente por Mistral AI y NVIDIA, mistralai/NemoChonk-Flash-422B-A24B-Preview. El modelo original emplea una arquitectura MoE con 422.1B parametros totales y 24.1B activos, ventana de contexto de 1M tokens y entrada multimodal (texto e imagen, salida texto). Esta version concreta ha sido cuantizada a 2 bits mediante MLX para Apple Silicon, reduciendo el peso del repositorio a 125.390 GB y haciendolo cargable en equipos Apple con al menos 128 GB de memoria unificada mediante un loader propio, mlx_mistral_large5, ya que mlx-lm todavia no soporta este modelo.

El modelo se publica como una variante "uncensored" (abliterated) que, segun la model card del derivado, reduce el rechazo a 1/24 frente a 24/24 en HarmBench y obtiene 0/12 en XSTest antes de cuantizar, con una divergencia KL de 0.0187 respecto al original en la version de 4 bits. La cuantizacion a 2 bits introduce una perdida medible de fidelidad: KL media de 0.3176 frente a 0.0685 en 3 bits y 0.0187 en 4 bits, y una tasa de coincidencia Top-1 del 81.2% frente a 91.2% y 95.1% respectivamente. Es relevante ahora para desarrolladores que trabajan en Mac Studio con 128 GB o mas y quieren probar un modelo frontera de codigo y agentes sin depender de GPU de centro de datos, aceptando una penalizacion significativa de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), familia Mistral 5 / NemoChonk Flash, serializada con MLX |
| Parametros totales | 422.1B (422B segun el identificador del derivado) |
| Parametros activos | 24.1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 2 bits (esta publicacion); existen variantes MLX 3 y 4 bits del mismo derivado |
| Idiomas soportados | 49 idiomas listados en la model card: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (campo `license: other` con `license_name` de Mistral 5) |
| Formato de pesos | safetensors con libreria MLX (repo de 125.4 GB); tokenizer tekken.json |
| Modalidades | Texto e imagen de entrada, texto de salida (pipeline `image-text-to-text`) |
| Esfuerzos de razonamiento | low, high, max (por defecto high) |
| Tokenizer | n4-v6, vocabulario de aproximadamente 262k |
| Hardware de referencia del modelo original | 8x H100, 4x H200, 2x B200 o 2x B300 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 422.1B parametros totales y 24.1B activos por token, presentado en la model card como parte de la familia NemoChonk Flash de Mistral 5. Segun el autor del modelo original, se preentreno de forma conjunta con NVIDIA a traves de la Nemotron Coalition. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; toda esa informacion figura como no disponible. Lo que si se documenta es que la variante "Flash Preview" admite tres niveles de esfuerzo de razonamiento (low, high, max) seleccionables por peticion, con high como valor por defecto.

La cadena de derivacion tiene tres pasos: partiendo del modelo de Mistral, se genera una variante "uncensored / abliterated" publicada por hletrd, y sobre esa se aplica la cuantizacion 2 bits en MLX publicada por Xylolabs. La model card de la version cuantizada reporta que antes de la cuantizacion el rechazo pasaba de 24/24 a 1/24 en HarmBench, con 0/12 en XSTest y una divergencia KL de 0.0187 respecto al original (correspondiente a la variante de 4 bits). La cuantizacion 2 bits emplea pesos de 2 bits con safetensors y requiere el loader incluido en el repositorio (mlx_mistral_large5) porque mlx-lm aun no soporta el modelo.

## Capacidades

- Generacion de texto en 49 idiomas, incluidos castellano, catalan no verificado, frances, aleman, portugues, italiano, arabe, chino, japones, coreano, hindi y una larga lista de idiomas de bajos recursos.
- Entrada multimodal: acepta texto e imagenes y genera texto (pipeline image-text-to-text). La variante MLX publicada se describe como "text-only", por lo que la ruta de vision puede no estar operativa en esta cuantizacion concreta.
- Razonamiento con esfuerzo configurable (low, high, max) por peticion, orientado a equilibrar latencia y precision.
- Capacidades agenticas y de programacion destacadas por el autor del modelo base: uso de herramientas en multiples pasos y tareas de horizonte largo.
- Ventana de contexto de hasta 1M tokens para documentos extensos y sesiones agenticas prolongadas.
- Variante "uncensored" que reduce el rechazo en peticiones sensibles, si bien se mantiene la politica de uso del autor.
- Sin soporte documentado de audio, tool calling especifico en la model card, ni decodificacion especulativa.

## Casos de uso

- Asistentes de codigo en local sobre Apple Silicon: un Mac Studio con 128 GB de memoria unificada puede cargar el modelo en MLX sin GPU de centro de datos, usando el loader incluido y los niveles de esfuerzo de razonamiento para ajustar latencia en autocompletado y refactorizacion.
- Agentes de programacion de multiples pasos: la ventana de 1M tokens permite mantener contexto de un repositorio extenso y el modelo se ha disenado con especial enfasis en tool use y tareas de horizonte largo; util en pipelines de CI/CD con agentes que iteran sobre errores.
- Analisis de documentos largos en varios idiomas: informes, contratos o codigo con cientos de miles de tokens, aprovechando el contexto de 1M y la cobertura de 49 idiomas, siempre con revision humana en dominios sensibles.
- Trabajo con menor censura en flujos de seguridad ofensiva o analisis de contenido: la variante abliterated reduce rechazos (1/24 en HarmBench, 0/12 en XSTest), adecuada para evaluacion interna de robustez, no para publicacion directa.
- Experimentacion de investigacion en cuantizacion: la serie MLX 2/3/4 bits del mismo derivado, con metricas KL y Top-1 publicadas, sirve para estudiar el compromiso entre tamano y fidelidad en un modelo frontera de 422B.
- Prototipado offline sin trasladar datos a la nube: el despliegue en Apple Silicon con MLX mantiene datos y prompts en el equipo, util para entornos con restricciones de confidencialidad.
- Generacion y analisis de texto multilingue en castellano: el modelo cubre es entre sus idiomas y permite tareas de redaccion, resumen y extraccion sin ajuste adicional, con la advertencia de que la cuantizacion 2 bits degrada la fidelidad.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar. Lo que si publica son metricas de fidelidad de la cuantizacion respecto a la version MXFP4 + BF16 original, medidas sobre WikiText-2, chat Mistral v15 y prosa reservada (held-out):

| Variante | Tamano (GB) | KL media | KL WikiText-2 | KL chat | KL held-out | Top-1 medio |
|---|---:|---:|---:|---:|---:|---:|
| MLX 2-bit (esta) | 125.390 | 0.3176 | 0.4435 | 0.1604 | 0.3488 | 81.2% |
| MLX 3-bit | 198.480 | 0.0685 | 0.0923 | 0.0342 | 0.0790 | 91.2% |
| MLX 4-bit | 236.530 | 0.0187 | 0.0192 | 0.0155 | 0.0213 | 95.1% |

Ademas, la model card del derivado uncensored reporta 1/24 de rechazo en HarmBench (frente a 24/24 antes de la abliteracion), 0/12 en XSTest y KL de 0.0187 respecto al original para la version de 4 bits. No se detallan resultados de la version 2 bits en esas pruebas de rechazo.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria: el autor indica que los pesos 2-bit de MLX caben en 128 GB de memoria unificada en Apple Silicon; el repositorio ocupa 125.390 GB, por lo que en 128 GB el margen para KV cache es muy ajustado y conviene reducir longitud de contexto en la practica.
- GPU recomendadas del modelo base: 8x H100, 4x H200, 2x B200 o 2x B300 para el modelo original sin cuantizar.
- Compatibilidad consumer: no cabe en GPU consumer NVIDIA de 24-48 GB; la ruta prevista es Apple Silicon de gama alta (Mac Studio con 128 GB o mas), con el requisito de instalar `mlx`, `mistral-common` y `huggingface-hub`.
- Despliegue: MLX sobre macOS usando el loader propietario `mlx_mistral_large5` incluido en el repositorio, porque mlx-lm aun no soporta el modelo. No hay pesos GGUF ni soporte oficial documentado de vLLM, TGI, Ollama o llama.cpp para esta variante.
- Latencia y throughput: no se publican mediciones; se esperan bajos por el tamano de pesos (125.4 GB) y la anchura del MoE, aunque los 24.1B de parametros activos reducen el coste frente a un denso de 422B.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato y soporte |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit (esta) | 422.1B / 24.1B | 1M | Mistral 5 Ecosystem Open-Weight | MLX 2-bit, loader propio, 125.4 GB |
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit | 422.1B / 24.1B | 1M | Mistral 5 Ecosystem Open-Weight | MLX 3-bit, 198.5 GB, mejor fidelidad (KL 0.0685) |
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit | 422.1B / 24.1B | 1M | Mistral 5 Ecosystem Open-Weight | MLX 4-bit, 236.5 GB, KL 0.0187, Top-1 95.1% |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422.1B / 24.1B | 1M | Mistral 5 Ecosystem Open-Weight | Pesos originales, requiere 8x H100 o equivalente |

No hay datos publicados que comparen esta cuantizacion con otros modelos MoE frontera de contexto largo; los comparables directos disponibles son el modelo base de Mistral y las variantes MLX 3 y 4 bits del mismo derivado de hletrd.

## Limitaciones y advertencias

- La cuantizacion 2 bits degrada notablemente la fidelidad: KL media de 0.3176 frente a 0.0187 en 4 bits, y solo el 81.2% de coincidencia Top-1 con el original. El deterioro es especialmente acusado en WikiText-2 (KL 0.4435); conviene validar tareas reales antes de llevarlo a produccion.
- La variante "uncensored / abliterated" reduce los rechazos de forma deliberada (1/24 en HarmBench, 0/12 en XSTest), lo que aumenta la exposicion a contenidos daninos o politicamente sensibles y complica el cumplimiento de politicas en entornos corporativos.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad del derivado; el riesgo es propio de modelos MoE de este tamano y se agrava con la cuantizacion.
- La model card del modelo base desaconseja explicitamente su uso para diagnostico medico, asesoramiento legal y otras decisiones de alto impacto sin revision humana.
- Aunque el pipeline declarado es image-text-to-text, la cuantizacion se describe como "text-only", por lo que las capacidades de vision pueden no estar funcionales; no hay confirmacion al respecto.
- La longitud efectiva de contexto con 2 bits sobre 128 GB estara muy por debajo del 1M declarado por limitaciones de memoria para KV cache; no se publican cifras concretas.
- No hay integracion en mlx-lm, vLLM ni otros servidores estandar; el despliegue depende de un loader mantenido por el autor dentro del repositorio.
- La licencia Mistral 5 Ecosystem Open-Weight impone condiciones de uso y redistribucion que deben revisarse en LICENSE.md y NOTICE antes de un uso comercial.
- El recuento de parametros del repositorio no esta verificado por la plataforma; los datos de 422.1B/24.1B proceden de la documentacion del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit
- Modelo base del derivado: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Variante 3 bits: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit
- Variante 4 bits: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit
- Modelo original de Mistral: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio MLX: https://github.com/ml-explore/mlx
- Documentacion de benchmark de la cuantizacion: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit/blob/main/LICENSE.md
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
