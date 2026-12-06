# Xylolabs/GLM-4.7-Flash-GGUF

## Resumen

GLM-4.7-Flash-GGUF es una distribucion cuantizada en formato GGUF del modelo zai-org/GLM-4.7-Flash, publicada por Xylolabs para su uso con llama.cpp sobre CUDA, Metal o CPU. El paquete incluye dos variantes de cuantizacion IQ4_XS (una generada con matriz de importancia) y la propia importance matrix, lo que permite ejecutar un modelo de aproximadamente 31.200 millones de parametros en GPUs de consumo con 24 GB de VRAM.

El modelo base pertenece a la familia GLM-4 de Zhipu AI (zai-org) y esta orientado a generacion de texto conversacional. Esta distribucion no modifica los pesos mas alla de la conversion a GGUF y la cuantizacion; la autoria intelectual del modelo corresponde al desarrollador original, mientras que Xylolabs aporta el trabajo de conversion, la matriz de importancia y las mediciones de divergencia KL frente a BF16.

La relevancia practica de esta ficha radica en que ofrece una via concreta para desplegar un modelo de 31B en hardware asequible con perdida de calidad medida y documentada: el cuantizado IQ4_XS sin matriz de importancia alcanza un 87,23 % de acuerdo top-1 en WikiText-2 y un 88,07 % en el conjunto held-out, con un tamano de fichero de 16,876 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GLM-4.7-Flash; familia GLM-4, detalles no publicados en la informacion disponible) |
| Parametros totales | 31.221.488.576 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 128K segun la tabla de hardware de la model card (32K en GPUs de 24 GB) |
| Tipos de cuantizacion | IQ4_XS e IQ4_XS con matriz de importancia (imat) |
| Idiomas soportados | ingles (en), coreano (ko) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); importance matrix en formato .imatrix |
| Tamano de ficheros | 16,876 GB (IQ4_XS) y 16,713 GB (IQ4_XS-imat); imatrix de 144,88 MB |
| Tamano del repositorio | 33,7 GB |
| Libreria | gguf / llama.cpp |
| Version minima de llama.cpp | commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. La model card de esta distribucion se limita al proceso de conversion y cuantizacion; para detalles de arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset y tecnicas de alineacion (RLHF, DPO u otras) es necesario consultar la model card original de zai-org/GLM-4.7-Flash y el informe tecnico de GLM al que esta remite.

La innovacion tecnica documentada en este repositorio es el proceso de cuantizacion: se genero una importance matrix (GLM-4.7-Flash.imatrix, 144,88 MB) que se empleo para producir la variante IQ4_XS-imat, y se midio la divergencia KL y el acuerdo top-1 de ambas variantes frente a los pesos BF16 originales, tanto en WikiText-2 como en un conjunto held-out. La model card indica que la version sin imatrix obtiene mejores metricas que la version con imatrix en estas pruebas, lo que constituye un dato relevante para elegir fichero.

## Capacidades

- Generacion de texto conversacional en ingles y coreano, segun los idiomas declarados en la model card.
- Ejecucion local mediante llama.cpp en CUDA, Metal o CPU, con soporte de plantillas de chat a traves del flag `--jinja`.
- Compatibilidad con `llama-server`, lo que permite exponer el modelo como API HTTP para integraciones.
- Soporte de contextos largos de hasta 128K tokens en hardware con memoria suficiente (32K en GPUs de 24 GB).
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponibles en la informacion proporcionada; deben verificarse en la model card del modelo base.
- Capacidades multimodales (vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en estacion de trabajo con RTX 4090 o RTX 3090: con 24 GB de VRAM se puede cargar el fichero IQ4_XS de 16,9 GB y operar con 32K de contexto, suficiente para asistentes de codigo o analisis de documentos de longitud media sin dependencia de la nube.
- Servicio de inferencia interno con `llama-server`: el modelo se expone como endpoint HTTP compatible con clientes que hablan la API de llama.cpp, adecuado para prototipos y herramientas internas de un equipo.
- Procesamiento por lotes en CPU: al ser un GGUF ejecutable en CPU, permite trabajos de generacion de texto no interactivos en servidores sin GPU, con throughput menor pero sin coste de acelerador.
- Experimentacion e investigacion en cuantizacion: la inclusion de la importance matrix y de las metricas KL y top-1 facilita reproducir y comparar el efecto de la cuantizacion IQ4_XS frente a BF16 en un modelo de 31B.
- Asistentes conversacionales en ingles y coreano: los dos idiomas declarados permiten construir chatbots o herramientas de atencion al cliente para esos mercados, siempre que se validen las capacidades del modelo base.
- Evaluacion comparativa de modelos abiertos: sirve como punto de referencia para medir calidad frente a otros modelos de ~30B en tareas de texto, con la ventaja de que el coste de hardware es bajo gracias a la cuantizacion a 4 bits.
- Despliegue en hardware unificado (Mac Studio, DGX Spark): la model card indica que con 128 GB de memoria unificada se puede ejecutar el fichero con 128K de contexto, lo que habilita flujos de trabajo sobre documentos extensos en equipos de sobremesa.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion frente a BF16, publicadas en la model card:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs IQ4_XS | 16,876 GB | 0,104733 | 87,230 % | 0,112765 | 88,069 % |
| Xylolabs IQ4_XS-imat | 16,713 GB | 0,116921 | 87,593 % | 0,161118 | 87,490 % |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card remite a BENCHMARKS.md para la comparacion completa con otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,9 GB para el fichero IQ4_XS; la model card asigna 32K de contexto con 24 GB de VRAM y 128K con 32 GB o mas.
- GPU recomendadas segun la model card: RTX 4090 o RTX 3090 (24 GB, contexto 32K); RTX 5090 (32 GB, 128K); RTX 6000 Ada o dos GPUs de 24 GB (48 GB, 128K); H100 (80 GB, 128K); RTX PRO 6000 Blackwell (96 GB, 128K); H200 (141 GB, 128K); B200 (192 GB, 128K); B300 (288 GB, 128K).
- Hardware con memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB y 512 GB), todos con 128K de contexto segun la model card.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y RTX 5090; en modelos con 24 GB el contexto queda limitado a 32K.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`) en el commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior; compilacion con `-DGGML_CUDA=ON` para NVIDIA y soporte Metal para Apple. Otros motores (vLLM, TGI, Ollama) no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada. La model card menciona la existencia de "rivals" en BENCHMARKS.md, pero no incluye sus cifras. Como referencia interna, la comparativa entre las dos cuantizaciones del propio repositorio es la siguiente:

| Variante | Tamano | WikiText-2 KL | Held-out KL | Licencia |
|---|---:|---:|---:|---|
| IQ4_XS | 16,876 GB | 0,104733 | 0,112765 | MIT |
| IQ4_XS-imat | 16,713 GB | 0,116921 | 0,161118 | MIT |

Para comparaciones con otros modelos de tamano y categoria similares: no disponible.

## Limitaciones y advertencias

- La model card solo declara soporte de ingles y coreano; el rendimiento en castellano no esta documentado y debe evaluarse antes de usarlo en produccion en ese idioma.
- La cuantizacion a 4 bits introduce perdida de calidad medible: el acuerdo top-1 frente a BF16 es del 87-88 %, por lo que no es equivalente al modelo original en tareas sensibles a la precision.
- La variante con matriz de importancia obtiene peores metricas que la variante sin ella en las pruebas publicadas (KL held-out de 0,161 frente a 0,113), lo que contradice la intuicion habitual sobre el beneficio de las imatrix; conviene validar ambas en el caso de uso concreto.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es un riesgo inherente a los modelos generativos de texto y debe mitigarse con verificacion externa.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero al tratarse de una distribucion de un modelo de terceros conviene revisar tambien la licencia y los terminos del modelo base zai-org/GLM-4.7-Flash.
- Requiere una version concreta de llama.cpp (commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior); versiones anteriores pueden no cargar el modelo correctamente.
- El contexto de 128K solo es alcanzable con 32 GB o mas de memoria; en GPUs de 24 GB queda limitado a 32K.
- No hay informacion sobre soporte de tool calling, agentes o modos de razonamiento en esta distribucion; deben verificarse en el modelo base antes de disenar flujos que dependan de ellos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Licencia en el repositorio: https://huggingface.co/Xylolabs/GLM-4.7-Flash-GGUF/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/Xylolabs/GLM-4.7-Flash-GGUF/blob/main/BENCHMARKS.md
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
