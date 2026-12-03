# opencsg/Agentic-27B-V2-MLX-8bit

## Resumen

OpenCSG Agentic-27B-V2-MLX-8bit es una cuantización en 8 bits para Apple Silicon (MLX) del modelo base opencsg/Agentic-27B-V2, desarrollado por OpenCSG (开放传神), una iniciativa china de código abierto fundada en 2023 que mantiene la plataforma CSGHub como alternativa privada a Hugging Face. El modelo está especializado en tareas agénticas: uso de herramientas, function calling y razonamiento multi-paso, y se distribuye con pipeline image-text-to-text, lo que indica capacidades multimodales de entrada.

El modelo cuenta con 27.356.728.560 parámetros (unos 27,36 mil millones) y se distribuye en formato MLX de 8 bits con un tamaño de repositorio de 29,5 GB. Esta variante concreta está pensada para ejecutarse en Macs con chip M1 a M5 mediante mlx-lm, mlx-vlm o LM Studio, y forma parte de una familia de 14 repositorios y 21 builds que cubren NVIDIA (Ampere, Hopper, Blackwell y RTX 30/40/50), Huawei Ascend (910B/910C), Apple Silicon y el ecosistema llama.cpp.

La relevancia de esta ficha radica en que el autor justifica la cuantización agresiva desde la naturaleza del uso agéntico: el modelo consume salidas de herramientas (archivos, correos, consultas a bases de datos, código) que son datos privados y a menudo deben permanecer en local. La model card reporta que el 8-bit mantiene una fidelidad top-1 del 99,3 % respecto al modelo original y que los builds de 4 bits igualan al BF16 en tareas de extremo a extremo como AutomationBench y SWE-bench Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5/3.8 segun tags; detalles no disponibles) |
| Parametros totales | 27.356.728.560 (~27,36 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K recomendado en 8-bit; hasta 128K / 262K segun configuracion (model card) |
| Tipos de cuantizacion | MLX 8-bit (esta variante); la familia incluye FP8, INT8, NVFP4, W4A16, W4AFP8, EXL3 3.0/2.5 bpw y GGUF Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M |
| Idiomas soportados | zh, en (la model card declara chino e ingles) |
| Licencia | opencsg-model-and-dataset-license (licencia propia, "other"; requiere autorizacion comercial) |
| Formato de pesos | safetensors en formato MLX (8-bit) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de las etiquetas del repositorio, que apuntan a la familia Qwen 3.5/3.8 y a un transformer multimodal (pipeline image-text-to-text). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documenta si emplea mezcla de expertos; el recuento de parametros totales coincide con el de un modelo denso de ~27B.

La model card si describe innovaciones orientadas al despliegue: soporte de decodificacion especulativa mediante MTP (multi-token prediction) con `num_speculative_tokens: 3` en vLLM, parsers dedicados de razonamiento (`qwen3`) y de tool calling (`qwen3_xml`), y una estrategia de calibracion y validacion centrada en preservar las decisiones del modelo original en cada paso de una tarea agéntica, en lugar de optimizar solo la perplejidad. El autor argumenta que un agente realiza entre 40 y 100 llamadas por tarea (unos 40.000 tokens leidos y ~35.000 generados por problema en SWE-bench Pro), por lo que errores de milésimas por paso se acumulan y degradan la tasa de exito final.

## Capacidades

- Generacion de texto y razonamiento multi-paso orientado a agentes.
- Uso de herramientas y function calling, con parser dedicado (`qwen3_xml`) y soporte de `--enable-auto-tool-choice` en vLLM.
- Ejecucion de tareas agénticas largas con decenas de llamadas encadenadas (AutomationBench, SWE-bench Pro).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text), con soporte de `--mmproj` en llama.cpp.
- Generacion y edicion de codigo en flujos de ingenieria de software.
- Capacidades multilingues limitadas a chino e ingles segun la model card.
- Modo de razonamiento con etiquetas think, gestionado por el parser `qwen3` de vLLM.
- Despliegue en multiples backends: MLX, vLLM, vLLM-Ascend, llama.cpp, Ollama, LM Studio, ExLlamaV3/TabbyAPI.

## Casos de uso

- Agentes de automatizacion de oficina: el modelo puede encadenar decenas de llamadas a herramientas (lectura de correo, consultas a bases de datos, actualizacion de registros) manteniendo coherencia en tareas largas, gracias a su tolerancia a errores acumulados validada en AutomationBench.
- Asistente de programacion en local: con 32K de contexto y soporte de tool calling, puede integrarse en un IDE o pipeline de CI/CD para leer repositorios, proponer parches y ejecutar comandos, sin enviar codigo propietario a la nube.
- Atencion al cliente con datos privados: al ejecutarse en un Mac o servidor interno, procesa conversaciones multi-turno y respuestas de APIs internas sin que la informacion salga de la organizacion.
- Analisis de documentos e imagenes: su pipeline image-text-to-text permite extraer informacion de capturas, formularios o diagramas y encadenarla con herramientas de extraccion estructurada.
- Automatizacion de flujos DevOps: con el parser de tool calling de vLLM y decodificacion especulativa MTP, puede gestionar incidencias, consultar metricas y ejecutar runbooks con baja latencia.
- Prototipado en Apple Silicon: desarrolladores con un Mac de 32-64 GB pueden desplegar un servicio compatible con OpenAI en el puerto 8000 mediante mlx-vlm o LM Studio, usando el script `select_quant.py` para elegir el build adecuado.
- Investigacion sobre cuantizacion agéntica: sirve como referencia para estudiar como afecta la cuantizacion a la fidelidad de decisiones en tareas de multiples pasos, con builds comparables de 2 a 8 bits.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de cuantizacion y datos de tareas, aunque no ofrece una tabla completa de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Metrica | Resultado |
|---|---|
| Fidelidad top-1 FP8 respecto a BF16 | 97,5 % |
| Fidelidad top-1 Q8_0 respecto a BF16 | 99,3 % |
| W4A16 en AutomationBench y SWE-bench Pro | aproximadamente igual a BF16 |
| Llamadas a herramientas por tarea en AutomationBench | ~40 |
| Tokens leidos por tarea en AutomationBench | ~400.000 |
| Tokens generados por problema en SWE-bench Pro | ~35.000 |
| Tamano de pesos BF16 original | 62 GB |
| Tamano minimo de la familia (IQ2_M) | 10,8 GB |
| VRAM estimada 8-bit MLX (32K / 128K) | 31 GB / 37 GB |

No se han publicado resultados de benchmarks academicos estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada para esta variante MLX 8-bit: 31 GB con contexto de 32K y 37 GB con 128K.
- Hardware objetivo: Apple Silicon M1 a M5; se recomienda un Mac con al menos 36 GB de memoria unificada para 32K y 48 GB o mas para 128K.
- Cabe en GPU de consumo: si, en el ecosistema llama.cpp con builds GGUF de 10,8 a 19,8 GB (RTX 4090 de 24 GB ejecuta Q5_K_M con 21,5 GB estimados a 32K).
- GPUs de数据中心 recomendadas para el modelo base: A100/A800, H100, H20, L40S, Blackwell y Ascend 910B/910C.
- Opciones de despliegue: mlx-lm, mlx-vlm, LM Studio (Apple); vLLM con FP8/INT8/NVFP4/W4A16 y decodificacion especulativa MTP; vLLM-Ascend; llama.cpp, Ollama y LM Studio con GGUF; ExLlamaV3/TabbyAPI con EXL3.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor menciona que el 8-bit permite 32K de contexto en una sola GPU de 48 GB.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. A continuacion se comparan caracteristicas estructurales con alternativas de tamano similar cuando los datos estan disponibles.

| Modelo | Parametros | Contexto | Licencia | Formatos |
|---|---|---|---|---|
| OpenCSG Agentic-27B-V2 (MLX-8bit) | 27,36B | 32K-262K | opencsg-model-and-dataset-license | MLX safetensors, GGUF, FP8, EXL3 |
| Qwen 3.5/3.8 (familia referenciada en tags) | no disponible | no disponible | no disponible | no disponible |
| Alternativas de ~27B densos | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la busqueda modelos comparables con datos verificables de parametros, contexto y rendimiento; se indica "no disponible".

## Limitaciones y advertencias

- Idiomas declarados limitados a chino e ingles; el rendimiento en castellano no esta documentado y puede degradarse.
- Riesgo de alucinacion en tareas agénticas: un error en una llamada a herramienta puede invalidar toda la cadena, como advierte el propio autor con la tabla de acumulacion de errores.
- La licencia opencsg-model-and-dataset-license es propia y requiere solicitud de autorizacion comercial (contacto indicado en la model card); no es una licencia OSI.
- El uso comercial, la redistribucion y el entrenamiento derivado pueden estar restringidos; es necesario revisar el acuerdo completo antes de produccion.
- La cuantizacion 8-bit introduce una perdida de fidelidad top-1 del 0,7 % respecto al original; en tareas de muchas llamadas el efecto puede acumularse.
- El contexto practico en 8-bit MLX se limita a 32K con 31 GB; ampliar a 128K exige 37 GB de memoria unificada.
- No se documentan sesgos especificos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.
- El pipeline image-text-to-text implica procesamiento de imagenes; no se detallan limitaciones de resolucion ni de tipos de imagen.
- Modelo con muy pocas descargas (95) y sin likes en el momento de la consulta; ecosistema de validacion externa limitado.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/opencsg/Agentic-27B-V2-MLX-8bit
- Modelo base: https://huggingface.co/opencsg/Agentic-27B-V2
- Repositorio de modelos OpenCSG en Hugging Face: https://huggingface.co/opencsg
- Acuerdo de licencia: https://huggingface.co/opencsg/Agentic-27B-V2-MLX-8bit/blob/main/OpenCSG%E6%A8%A1%E5%9E%8B%E4%B8%8E%E6%95%B0%E6%8D%AE%E9%9B%86%E8%AE%B8%E5%8F%AF%E5%8D%8F%E8%AE%AE.md
- Contacto para licencia comercial: lorraineg@opencsg.com
- Coleccion en Hugging Face: https://huggingface.co/collections/opencsg/agentic-27b-v2-6b0c4321c9f8ad3219df7b87
- Coleccion en ModelScope: https://www.modelscope.cn/collections/opencsg/Agentic-27B-V2
- Coleccion en OpenCSG: https://opencsg.com/collections/599
- Plataforma OpenCSG: https://opencsg.com/
- GitHub de OpenCSG: https://github.com/OpenCSGs
- Paper referenciado en tags: arxiv:2609.04098 (no verificado en la busqueda)
