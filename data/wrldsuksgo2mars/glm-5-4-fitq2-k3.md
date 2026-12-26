# wrldsuksgo2mars/GLM-5.4-FITQ2-K3

## Resumen

GLM-5.4-FITQ2-K3 es una cuantizacion del modelo GLM-5.4-BF16 de zai-org, publicada por el usuario wrldsuksgo2mars. Se trata de un modelo de mezcla de expertos (MoE) con 75.530.632.390 parametros totales en metadatos del Hub, en el que los expertos enrutados se han recodificado con el esquema FITQ 2.0 a 3,000000 bits por peso (codigo unico `fq3`) y el nucleo denso se mantiene en un unico codigo `fq6`. El objetivo es reducir el peso del repositorio hasta 295,25 GB en 80 archivos safetensors frente al modelo base en BF16.

La relevancia de esta ficha es metodologica mas que de rendimiento: el autor declara explicitamente que la fidelidad del motor no se ha medido y que la model card no emite ninguna afirmacion de calidad. Ademas, el repositorio no es cargable con Transformers, vLLM ni otros runtimes habituales, sino solo con el cargador FITQ 2.0 de CuteAFD. Por tanto, debe evaluarse como un artefacto experimental de investigacion en cuantizacion, no como sustituto listo para produccion del modelo base.

La arquitectura declarada es MoE con 75 capas de expertos enrutados mas una capa MTP, 256 expertos por capa y matrices gate/up/down (58.368 matrices en total). No se dispone de datos sobre longitud de contexto, idiomas, licencia concreta ni resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), con capa MTP y torre de vision |
| Parametros totales | 75.530.632.390 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0: `fq3` (3,000000 bits por peso) en expertos enrutados y `fq6` en nucleo denso y `lm_head` |
| Idiomas soportados | no disponible |
| Licencia | other (enlace a la licencia del modelo base zai-org/GLM-5.4-BF16) |
| Formato de pesos | safetensors (80 archivos, 295,25 GB) mas `fitq_manifest.json` y `cuteafd.json` |
| Libreria | cuteafd |
| Modelo base | zai-org/GLM-5.4-BF16 |
| Dataset asociado | wrldsuksgo2mars/agentic-quant-panel-v5 |
| Descargas | 23 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo base es un MoE de 75,53 mil millones de parametros con 75 capas de expertos enrutados y una capa MTP adicional, cada una con 256 expertos y matrices gate, up y down, lo que suma 58.368 matrices de experto. En esta variante cuantizada, esas 58.368 matrices se codifican con FITQ 2.0 en el codigo unico `fq3`, lo que da una tasa de 3,000000 bits por peso. El nucleo denso (474 matrices lineales) y el `lm_head` se codifican en un unico bloque `fq6`. Los tensores restantes (1.093), entre ellos la torre de vision, embeddings, routers y normas, se conservan tal como estaban en el modelo fuente.

Cada matriz cuantizada lleva signos de entrada (±1) y escalas de fila en FP32, con una rotacion de anchura 128. Los archivos se organizan por capas completas y nunca mezclan expertos con el nucleo denso: los archivos 1 a 4 contienen el nucleo `fq6` y tensores conservados, y del 5 en adelante cada archivo contiene los expertos de una capa con sus signos de entrada. No hay informacion sobre el proceso de entrenamiento original, el numero de tokens, la composicion del dataset, ni sobre si se aplico RLHF o DPO. No se han publicado innovaciones de decodificacion especulativa ni atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion: la etiqueta de pipeline es text-generation y el modelo se declara conversational.
- Razonamiento y resolucion de problemas: heredados del modelo base, si bien no hay mediciones que lo verifiquen en la version cuantizada.
- Soporte multimodal: la presencia de torre de vision conservada en el archivo 4 indica capacidad de entrada de imagen en el modelo base, aunque no se detallan las tareas habilitadas.
- Mezcla de expertos: 256 expertos por capa permiten especializacion por dominio, aunque no hay datos sobre tasas de activacion.
- Capacidades de agente: el dataset asociado se denomina `agentic-quant-panel-v5`, lo que sugiere trabajo previo con cargas agenticas, sin implicaciones verificadas de funcionamiento.
- Tool calling, function calling y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Idiomas soportados: no en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio, vision en produccion): no en la informacion proporcionada.

## Casos de uso

- Investigacion en cuantizacion sub-3 bits: el modelo sirve como sujeto de estudio para medir la degradacion de un MoE de 75,5 mil millones de parametros al bajar los expertos a 3 bits por peso, comparando contra el modelo base BF16 y la variante K4 del mismo autor.
- Desarrollo y validacion del cargador CuteAFD: el repositorio pone a prueba el cargador FITQ 2.0 con 80 archivos y 58.368 matrices cuantizadas, por lo que resulta util como caso de prueba de correctitud de carga y de manejo de manifiestos.
- Pruebas de infraestructura de almacenamiento y distribucion: con 295,25 GB repartidos en 80 safetensors de capa completa, sirve para medir tiempo de descarga, verificacion de checksums y paralelismo de carga en sistemas de archivos distribuidos.
- Experimentos de particionado de pesos por capa: como los expertos y el nucleo nunca comparten archivo, se pueden experimentar esquemas de streaming por capas o de precarga parcial sin reescribir el repositorio.
- Comparacion de fidelidad de codigos `fq3` frente a `fq6`: la estructura unica de codigo por tipo de tensor facilita estudios de sensibilidad por bloque entre expertos y capas densas.
- Evaluacion academica de rotaciones de anchura 128 y escalas FP32: el modelo documenta un esquema concreto (signos de entrada, escalas por fila y rotacion) que puede reproducirse en otros MoE para comparar calidades.
- Banco de pruebas de agentes y prompts: si se consolida el cargo en CuteAFD, el modelo puede emplearse en evaluaciones de conversacion multi-turno, siempre con validacion previa de la calidad emitida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica ademas que la fidelidad del motor no se ha medido y que no se emite ninguna afirmacion de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 295,25 GB en disco repartidos en 80 archivos; la memoria necesaria depende del cargador CuteAFD y del esquema de carga por capa, que no se documenta.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible. Los 295,25 GB de pesos en disco superan la memoria de cualquier GPU de consumo individual, por lo que en su forma actual no cabe sin descarga progresiva o reparto entre dispositivos.
- Opciones de despliegue: exclusivamente el cargador FITQ 2.0 de CuteAFD. Transformers, vLLM, llama.cpp, Ollama y TGI no pueden cargar este repositorio segun la propia model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| wrldsuksgo2mars/GLM-5.4-FITQ2-K3 | 75,53 mil millones | no disponible | FITQ 2.0, `fq3` en expertos y `fq6` en nucleo | other | 295,25 GB, 80 safetensors, solo CuteAFD |
| wrldsuksgo2mars/GLM-5.4-FITQ2-K4 | no disponible | no disponible | FITQ 2.0 (hermano de la misma codificacion) | other | Enlazado en la model card |
| zai-org/GLM-5.4-BF16 | no disponible | no disponible | BF16 sin cuantizar | other | Modelo base |

No se dispone de datos de otros modelos comparables fuera de esta familia en la informacion proporcionada. El autor no publica mediciones de calidad comparativas entre K3, K4 y el modelo BF16.

## Limitaciones y advertencias

- La model card declara explicitamente que la fidelidad del motor no se ha medido y que no emite ninguna afirmacion de calidad; cualquier uso en produccion debe partir de una evaluacion propia.
- Solo es cargable con el cargador FITQ 2.0 de CuteAFD; no funciona con Transformers, vLLM ni otros runtimes habituales.
- Licencia `other` con enlace a la licencia del modelo base zai-org/GLM-5.4-BF16: las condiciones de uso comercial deben verificarse en ese documento antes de cualquier despliegue.
- El repositorio se basa en un modelo enorme de 75,53 mil millones de parametros: infraestructura de almacenamiento y memoria muy superior a la de modelos de consumo.
- No hay datos de sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto en la informacion disponible.
- La ausencia de mediciones de benchmarks y la falta de soporte en runtimes convencionales desaconsejan su uso en pipelines de produccion hasta que el ecosistema lo valide.
- El modelo base declarado es `zai-org/GLM-5.4-BF16`, y el dataset asociado `wrldsuksgo2mars/agentic-quant-panel-v5`; no se documenta su contenido ni su uso en el proceso de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/wrldsuksgo2mars/GLM-5.4-FITQ2-K3
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Licencia del modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16/blob/a546af7b525aac32187222e5fcff6a67ed960a08/LICENSE
- Repositorio del cargador CuteAFD: https://github.com/tpurtell/cuteafd
- Variante hermano (K4): https://huggingface.co/wrldsuksgo2mars/GLM-5.4-FITQ2-K4
- Dataset asociado: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v5
