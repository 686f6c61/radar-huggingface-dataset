# Xylolabs/granite-3.0-8b-base-GGUF

## Resumen

Granite-3.0-8b-base-GGUF es la distribucion cuantizada en formato GGUF del modelo base ibm-granite/granite-3.0-8b-base de IBM, publicada por Xylolabs para su uso con llama.cpp. El modelo subyacente es un transformer decoder-only de 8.170.835.968 parametros (aproximadamente 8,17 mil millones) entrenado por IBM Research como modelo base, es decir, sin ajuste de instrucciones ni alineamiento conversacional, orientado a generacion de texto y como punto de partida para fine-tuning.

La aportacion de esta publicacion no es el modelo en si, sino la escalera de cuantizaciones calibrada con imatrix que cubre desde Q2_K (3,10 GB) hasta Q8_0 (8,68 GB), con evaluacion de divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada. Esto permite elegir el compromiso entre tamano y fidelidad de forma informada, algo poco habitual en publicaciones de terceros.

Es relevante ahora porque permite ejecutar un modelo base de 8B con licencia Apache 2.0 en hardware de consumo, con contextos de hasta 32K segun la tabla de hardware del autor, y porque la calibracion imatrix reduce la perdida de calidad en las cuantizaciones agresivas (Q2_K, Q3_K_M) que son las unicas viables en GPUs con poca VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base, sin instrucciones) |
| Parametros totales | 8.170.835.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de aproximadamente 8,17 mil millones de parametros desarrollado por IBM como modelo base de la familia Granite 3.0. Al tratarse de un modelo base, no ha pasado por RLHF ni DPO, y no incorpora plantilla de chat ni comportamiento conversacional: su funcion es la prediccion de siguiente token sobre texto plano. La model card de esta publicacion no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni innovaciones arquitectonicas especificas del modelo original; esos datos corresponden a la model card de ibm-granite/granite-3.0-8b-base, no incluida aqui.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: se generan ocho variantes GGUF calibradas con imatrix (importance matrix), lo que ajusta los pesos cuantizados segun la importancia de cada canal medida sobre un corpus de calibracion. El autor reporta metricas de fidelidad frente a la referencia BF16 en dos conjuntos: WikiText-2 y prosa reservada. El salto de calidad entre Q2_K y Q3_K_M es notable (KL de 0,199882 a 0,068131 en WikiText-2), lo que confirma que las cuantizaciones de 2 bits son poco recomendables salvo por restricciones severas de memoria.

## Capacidades

- Generacion de texto autoregresiva sobre texto plano; al ser un modelo base, no responde a instrucciones ni mantiene formato conversacional de forma nativa.
- Razonamiento y conocimiento general heredados del modelo base Granite 3.0, utilizable como punto de partida para fine-tuning supervisado.
- Generacion de codigo y texto tecnico como capacidad emergente del modelo base, sin garantia de formato ni de tool calling.
- Soporte de tool calling / function calling: no disponible de forma nativa en el modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible sin ajuste posterior.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidad especial: ninguna declarada (sin modo thinking, sin vision, sin audio).
- Compatibilidad con endpoints: la etiqueta endpoints_compatible sugiere integracion con infraestructura de inferencia compatible, aunque no se detalla.

## Casos de uso

- Fine-tuning supervisado sobre dominio propio: el modelo base en Q8_0 o Q6_K sirve como punto de partida para SFT con LoRA o QLoRA; la version Q8_0 mantiene un KL de 0,000816 frente a BF16, suficiente para que el ajuste posterior no herede degradacion apreciable.
- Generacion de texto en local con llama.cpp: el archivo Q4_K_M (4,94 GB) cabe en GPUs de 8 GB y permite completar texto, redactar borradores o generar documentacion tecnica sin conexion, con un acuerdo top-1 del 93,75% en WikiText-2.
- Despliegue en entornos con VRAM limitada: Q2_K (3,10 GB) o Q3_K_M (4,00 GB) permiten ejecutar el modelo en GPUs de gama baja o en CPU, aceptando la perdida de fidelidad documentada (top-1 del 81,28% y 89,06% respectivamente).
- Evaluacion comparativa de cuantizaciones: la tabla de KL y top-1 del autor permite a un equipo de investigacion elegir la cuantizacion optima para su corpus antes de desplegar, usando la metrica de prosa reservada como proxy de su dominio.
- Prototipado de pipelines de NLP: al ser un modelo base Apache 2.0, se puede integrar en pipelines de completado, resumen extractivo o clasificacion por perplejidad sin restricciones de licencia comercial.
- Servicio de inferencia con contexto largo: con 32K de contexto y Q8_0 en una RTX 4090 (24 GB), se pueden procesar documentos largos completos en una sola pasada para tareas de analisis o extraccion.
- Base para modelos especializados en codigo o texto juridico: el modelo base permite continuar el preentrenamiento en dominio (continued pretraining) antes de aplicar instrucciones, un flujo habitual cuando se necesita control total sobre los datos.

## Benchmarks y rendimiento

El autor no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K). Lo que si publica es la fidelidad de cada cuantizacion frente a la referencia BF16, que es una metrica de calidad de cuantizacion, no de capacidad del modelo:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Prosa reservada KL | Prosa reservada top-1 |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,10 GB | 0,199882 | 81,28% | 0,305275 | 73,47% |
| Q3_K_M | 4,00 GB | 0,068131 | 89,06% | 0,082745 | 86,28% |
| IQ4_XS | 4,43 GB | 0,027567 | 92,85% | 0,027803 | 91,28% |
| Q4_K_S | 4,69 GB | 0,024077 | 93,07% | 0,024957 | 91,75% |
| Q4_K_M | 4,94 GB | 0,020249 | 93,75% | 0,019896 | 92,84% |
| Q5_K_M | 5,80 GB | 0,007192 | 95,97% | 0,007352 | 95,29% |
| Q6_K | 6,71 GB | 0,002709 | 97,46% | 0,002960 | 97,02% |
| Q8_0 | 8,68 GB | 0,000816 | 98,47% | 0,001057 | 98,07% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde 3,10 GB (Q2_K) hasta 8,68 GB (Q8_0) solo para los pesos; hay que sumar la memoria de la cache KV, que crece con el contexto y con el numero de capas.
- GPU recomendadas segun el autor: RTX 4090 o RTX 3090 (24 GB) con Q8_0 y contexto de 32K; RTX 5090 (32 GB); RTX 6000 Ada (48 GB); H100 (80 GB); RTX PRO 6000 (96 GB); Mac Studio M5 Max (128 GB).
- Cabe en GPU de consumo: si. Q4_K_M (4,94 GB) entra en GPUs de 8 GB; Q5_K_M (5,80 GB) y Q6_K (6,71 GB) entran en GPUs de 8-12 GB; Q8_0 (8,68 GB) requiere 12 GB o mas para pesos mas cache KV.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extension Ollama y cualquier runtime que consuma GGUF. vLLM y TGI no consumen GGUF de forma nativa, por lo que para esos motores habria que usar los pesos originales del modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependen del hardware, de la cuantizacion y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Xylolabs/granite-3.0-8b-base-GGUF | 8,17B | 32K (segun autor) | Apache 2.0 | GGUF | Cuantizaciones imatrix con evaluacion KL publicada |
| ibm-granite/granite-3.0-8b-base | 8,17B | no disponible | Apache 2.0 | safetensors | Modelo original en BF16; sin cuantizar |
| Meta Llama 3.1 8B | 8,03B | 128K | Llama 3.1 Community License | safetensors, GGUF | Mayor contexto; licencia con restricciones de uso |
| Mistral 7B v0.3 | 7,25B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa Apache 2.0 de tamano similar |

La comparativa se limita a parametros, contexto y licencia porque no hay benchmarks de capacidad publicados en la informacion disponible para este modelo. Frente a Llama 3.1 8B, la ventaja de Granite es la licencia Apache 2.0 sin clausulas de uso; frente a Mistral 7B v0.3, el tamano es ligeramente mayor y el contexto declarado por el autor es equivalente (32K).

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones, no mantiene formato de chat y no debe desplegarse directamente como asistente sin ajuste posterior.
- La model card no documenta sesgos conocidos, composicion del dataset ni filtros de seguridad; al ser un modelo base, puede generar contenido problematico si se le guia con el prompt adecuado.
- Riesgo de alucinacion: inherente a cualquier modelo de lenguaje; al no estar alineado, no hay mitigacion por RLHF.
- Idiomas soportados: no disponibles. No se debe asumir multilingue sin verificacion empirica.
- Las cuantizaciones Q2_K y Q3_K_M presentan una perdida de fidelidad considerable (top-1 del 81,28% y 89,06% en WikiText-2); no son adecuadas para tareas sensibles a la precision.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el modelo subyacente ni sobre el proceso de cuantizacion.
- El repositorio tiene 76,0 GB porque contiene las ocho variantes; conviene descargar solo el archivo necesario.
- El contexto de 32K declarado en la tabla de hardware no se confirma en la model card del modelo base incluida aqui; verificar antes de disenar aplicaciones con contextos largos.
- El modelo fue creado y actualizado en diciembre de 2026 segun los metadatos, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente de las metricas de cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
