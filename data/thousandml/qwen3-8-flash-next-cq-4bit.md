# thousandml/Qwen3.8-Flash-Next-CQ-4bit

## Resumen

Qwen3.8-Flash-Next-CQ-4bit es una version cuantizada a 4 bits del modelo Qwen3.8-Flash-Next de Alibaba Qwen, publicada por thousandml mediante su esquema propietario CQ (una variante de cuantizacion post-entrenamiento que no requiere datos de calibracion). El modelo base es una arquitectura de mezcla de expertos (MoE) con una tabla de embeddings de n-gramas de gran tamano y una ventana de contexto de 262.144 tokens, segun la model card del autor de la cuantizacion.

La relevancia de esta publicacion es practica: reduce el coste de memoria de un MoE de contexto muy largo para poder servirlo con vLLM en infraestructura mas modesta, manteniendo en 16 bits las capas criticas (embeddings, norms, routers y capa de salida). El autor aplica un control de error por matriz: toda matriz cuya metrica de error normalizado supere -22 dB se mantiene automaticamente en 16 bits.

Conviene advertir de una discrepancia importante: el Hub reporta 1.531.830.163 parametros, pero el propio autor explica que ese recuento corresponde a los tensores empaquetados en 4 bits, no al modelo real. El repositorio ocupa 202,7 GB, un tamano coherente con un MoE de gran escala, no con un modelo de 1.500 millones de parametros. Los datos de arquitectura interna, entrenamiento y benchmarks del modelo base no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con tabla de embeddings de n-gramas; detalles de capas no disponibles |
| Parametros totales | 1.531.830.163 segun el Hub, pero el autor indica que ese recuento refleja los tensores empaquetados en 4 bits y es inferior al tamano real; tamano real no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | CQ 4-bit (sin calibracion) en capas lineales, expertos enrutados y tabla de embeddings de n-gramas; embeddings, norms, routers y capa de salida en 16 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); componentes compilados CQ y GCMP bajo licencia de Training Factory |
| Formato de pesos | safetensors (tags del repositorio) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es, segun la model card, una mezcla de expertos con una tabla de embeddings de n-gramas de gran tamano y 262.144 tokens de contexto. Esta ficha no dispone de informacion sobre el numero de capas, la dimension oculta, el numero de expertos, los expertos activos por token ni la composicion del dataset de entrenamiento. Tampoco hay datos sobre si el modelo base uso RLHF, DPO u otras fases de alineamiento.

La innovacion tecnica documentada corresponde a la cuantizacion, no al modelo base. CQ es un esquema de cuantizacion a 4 bits que no necesita datos de calibracion, lo que simplifica el proceso de compresion. El autor aplica una verificacion por matriz tras la cuantizacion: si el error cuadratico medio normalizado de una matriz supera el umbral de -22 dB, esa matriz se conserva en 16 bits y se carga automaticamente. Ademas, la tabla de embeddings de n-gramas se cuantiza, mientras que los routers y las norms permanecen en precision alta, una decision coherente con la sensibilidad de estos componentes en arquitecturas MoE. El modelo se sirve mediante un plugin de cuantizacion para vLLM.

## Capacidades

- Generacion de texto y conversacion multi-turno con ventanas de hasta 262.144 tokens.
- Razonamiento con modo de pensamiento: el despliegue recomendado incluye `--reasoning-parser qwen3`, lo que implica soporte de etiquetas think en la salida.
- Tool calling y function calling: el comando de servicio habilita `--enable-auto-tool-choice` con el parser `qwen3_xml`.
- Integracion con API compatible con OpenAI para chat completions.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles en la informacion proporcionada.
- Ajuste fino: no soportado todavia con adaptadores GCMP sobre esta cuantizacion, porque el entrenador no puede cargar la tabla de embeddings de n-gramas en CQ. El autor lo indica como trabajo planificado.

## Casos de uso

- Analisis de repositorios y documentacion extensa: con 262.144 tokens de contexto, el modelo puede ingerir arboles de codigo completos o manuales tecnicos largos en una sola peticion, evitando estrategias de troceado y recuperacion.
- Asistentes de codigo con acceso a herramientas: el soporte de tool calling con parser `qwen3_xml` permite conectar el modelo a ejecutores de tests, linters o APIs internas dentro de un bucle de agente.
- Automatizacion de atencion al cliente multi-turno: el contexto largo permite mantener el historial completo de una incidencia junto con la base de conocimiento asociada, sin resumir ni perder trazabilidad.
- Procesamiento de contratos y expedientes largos: la ventana de 262.144 tokens admite documentos legales o expedientes completos para tareas de extraccion, resumen y contraste entre clausulas.
- Razonamiento multi-paso en pipelines de agentes: el modo de razonamiento y el parser dedicado permiten separar trazas de pensamiento de la respuesta final, util para auditoria de decisiones automatizadas.
- Servicio de inferencia economico en produccion: al estar cuantizado a 4 bits y disponible para vLLM mediante plugin, se puede desplegar con menor huella de memoria que el modelo base y con una API compatible con OpenAI, lo que reduce el trabajo de integracion.
- Analisis de registros y trazas de sistemas: la combinacion de contexto largo y tool calling permite consultar sistemas de observabilidad y correlacionar eventos distribuidos en una misma sesion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de degradacion por cuantizacion (perplejidad o similitud respecto al modelo base), mas alla del umbral de error por matriz de -22 dB.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. El repositorio ocupa 202,7 GB, por lo que el peso en disco de los safetensors cuantizados es de ese orden; la VRAM necesaria para servir el modelo completo en una sola GPU seria proxima a esa cifra mas el overhead de KV cache para 262.144 tokens, que no es despreciable.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el volumen de pesos, un despliegue en una sola GPU exigiria aceleradores de 80 GB o mas (A100 80 GB, H100 80 GB) o bien configuraciones multi-GPU con tensor parallelism.
- GPU de consumo: no hay datos que permitan confirmar que quepa en RTX 4090 (24 GB) o similares; el tamano del repositorio sugiere que no es viable en una unica GPU de consumo.
- Opciones de despliegue: vLLM con el plugin de cuantizacion CQ, mediante la imagen Docker `docker.io/thousandml/cq:4bit-qwen38-flash-next-v1` o con Training Factory instalado. En Windows con WSL2 se recomienda anadir `VLLM_WSL2_ENABLE_PIN_MEMORY=1`.
- Latencia y throughput: no disponibles. El autor no publica mediciones de tokens por segundo ni de latencia por peticion.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento del modelo base Qwen3.8-Flash-Next ni de alternativas comparables, por lo que no es posible establecer una comparacion rigurosa de parametros, contexto, rendimiento y licencia.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-CQ-4bit | no disponible (Hub reporta 1.531.830.163 empaquetados) | 262.144 | Apache 2.0 | Cuantizacion CQ 4-bit sin calibracion, plugin vLLM |
| Qwen3.8-Flash-Next (base) | no disponible | 262.144 | Apache 2.0 | Modelo original sin cuantizar |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | Sin datos en la informacion disponible |

## Limitaciones y advertencias

- Discrepancia en el recuento de parametros: el valor del Hub (1.531.830.163) no corresponde al modelo real, segun el propio autor. Cualquier estimacion de recursos basada en ese numero sera erronea.
- Perdida de calidad por cuantizacion: aunque se aplica un umbral de error de -22 dB por matriz, no se publican metricas de degradacion en tareas downstream. Es necesario evaluar el modelo en el caso de uso concreto antes de llevarlo a produccion.
- Ajuste fino no disponible: GCMP no puede cargar la tabla de embeddings de n-gramas en CQ, por lo que no se puede adaptar este checkpoint hoy. El autor remite a Qwen3.8-27B CQ 4-bit para casos que requieran fine-tuning.
- Dependencia de componentes propietarios: los kernels nativos CQ requieren una comprobacion de licencia de ThousandML, gratuita durante el acceso anticipado pero no necesariamente en el futuro. Esto introduce un riesgo de disponibilidad y de coste a medio plazo.
- Licencia mixta: los pesos son Apache 2.0, pero Training Factory y los componentes CQ y GCMP se rigen por su propia licencia, mas restrictiva. Hay que revisar ambas antes de un uso comercial.
- Idiomas soportados no documentados: no se puede asumir un comportamiento multilingue homogeneo sin evaluacion previa.
- Riesgo de alucinacion: no hay datos especificos del modelo base ni evaluaciones de fidelidad en la informacion disponible; aplican las precauciones habituales en tareas de extraccion y resumen sobre documentos largos.
- Contexto muy largo: 262.144 tokens implican un consumo elevado de KV cache; conviene dimensionar memoria y limitar `--max-model-len` al caso de uso real para evitar caidas de throughput.
- Sesgos conocidos: no documentados en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thousandml/Qwen3.8-Flash-Next-CQ-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio Training Factory: https://github.com/thousandml/training-factory
- Licencia de Training Factory: https://github.com/thousandml/training-factory/blob/main/LICENSE.md
- Incidencias y feedback: https://github.com/thousandml/training-factory/issues
- Modelo alternativo para fine-tuning (Qwen3.8-27B CQ 4-bit): https://huggingface.co/thousandml/Qwen3.8-27B-CQ-4bit
- Imagen Docker de servicio: docker.io/thousandml/cq:4bit-qwen38-flash-next-v1
- Contacto del autor: contact@thousandml.com
