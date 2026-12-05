# sristi101/TigerLLM-1B-Bangla-FakeNews-Q4_K_M-GGUF

## Resumen

TigerLLM-1B-Bangla-FakeNews-Q4_K_M-GGUF es la distribucion cuantizada en formato GGUF del modelo sristi101/TigerLLM-1B-Bangla-FakeNews, un ajuste fino de tipo LoRA sobre una base de la familia Gemma 3 con aproximadamente mil millones de parametros (999.885.952 segun los pesos en safetensors). Lo desarrolla el usuario sristi101 y esta orientado a la deteccion de noticias falsas en bengali (bangla), una tarea de clasificacion de texto que en la practica se sirve a traves de una interfaz de generacion de texto.

El modelo resuelve un problema concreto: la verificacion automatica de contenido informativo en bengali, un idioma con menos recursos que el ingles en el ecosistema de modelos abiertos. El autor declara metricas de accuracy de 0,97 y Macro F1 de 0,97 sobre el conjunto BanglaFakeNews2025, aunque estas cifras no estan verificadas de forma independiente.

Esta version GGUF Q4_K_M esta pensada para inferencia local y despliegue ligero con llama.cpp, lo que reduce los requisitos de memoria frente a los pesos originales y permite ejecutar el modelo en hardware de consumo. El repositorio ocupa 0,8 GB y se distribuye bajo licencia CC-BY-4.0. La relevancia actual reside en la combinacion de un tamano pequeno, un caso de uso acotado y un formato listo para produccion en entornos sin GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (base de la familia Gemma 3, ajuste fino LoRA) |
| Parametros totales | 999.885.952 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de servidor usa -c 2048) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repositorio) |
| Idiomas soportados | bengali (bn) e ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (repo derivado); el modelo base publica pesos en safetensors |

## Arquitectura y entrenamiento

El modelo parte de una base de la familia Gemma 3, segun indican las etiquetas de la model card, y se ha adaptado mediante un ajuste fino LoRA (herramienta Unsloth) para la tarea de deteccion de noticias falsas en bengali. El pipeline declarado en Hugging Face es text-generation, aunque la tarea real del model-index es text-classification: el modelo se ha entrenado para emitir una decision de clasificacion (noticia falsa o veridica) a traves de la interfaz de generacion, no como una cabeza de clasificacion separada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset BanglaFakeNews2025 ni sobre si se aplicaron fases de RLHF o DPO. La model card original no detalla hiperparametros de entrenamiento ni la configuracion del adaptador LoRA. La innovacion tecnica destacable es la propia conversion a GGUF mediante el espacio GGUF-my-repo de ggml.ai, que permite ejecutar el modelo con llama.cpp en CPU y GPU de consumo.

## Capacidades

- Clasificacion binaria de noticias en bengali (falsa o veridica) mediante generacion de texto.
- Generacion de texto general, heredada de la base Gemma 3 de aproximadamente 1B de parametros.
- Comprension de texto en bengali e ingles.
- Uso como modelo conversacional segun la etiqueta conversational del repositorio.
- Inferencia local mediante llama.cpp (CLI y servidor HTTP).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta vision ni audio.
- No se documenta modo thinking.

## Casos de uso

- Moderacion de contenido informativo en bengali: el modelo puede clasificar articulos o publicaciones como falsas o veridicas antes de su publicacion, aprovechando las metricas declaradas de accuracy y F1 cercanas a 0,97 sobre BanglaFakeNews2025.
- Verificacion de noticias en redacciones: integrado en un pipeline previo a la revision humana, permite priorizar que piezas requieren comprobacion manual, reduciendo el volumen de revision.
- Filtrado de bulos en redes sociales: el modelo puede procesar lotes de publicaciones en bengali y marcar candidatas sospechosas para su escalado a verificadores.
- Servicio de API ligero: al ser un GGUF Q4_K_M de 0,8 GB, se puede desplegar con llama-server en una maquina modesta y exponer un endpoint HTTP para clasificacion bajo demanda.
- Investigacion en PLN de bajo recursos: sirve como punto de partida para experimentos de deteccion de desinformacion en bengali, con posibilidad de reajuste fino sobre el adaptador original.
- Despliegue en el borde o en entornos sin GPU: la cuantizacion Q4_K_M permite ejecutar el modelo en portatiles o servidores de CPU, util para organizaciones con infraestructura limitada.
- Prototipado rapido de clasificadores: al usar la interfaz de generacion, se puede integrar en aplicaciones existentes basadas en llama.cpp sin necesidad de una libreria de clasificacion especifica.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente) sobre el dataset BanglaFakeNews2025, tarea de deteccion de noticias falsas en bengali:

| Metrica | Valor |
|---|---|
| Accuracy | 0,97 |
| Macro F1 | 0,97 |
| MCC (coeficiente de correlacion de Matthews) | 0,94 |
| AUC-ROC | 0,9877 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 0,8 GB, por lo que la VRAM necesaria ronda 1-1,5 GB incluyendo overhead de contexto y KV cache.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4060 o superior es mas que suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo, e incluso en iGPU con memoria compartida.
- Despliegue en CPU: viable con llama.cpp; el modelo puede ejecutarse en portatiles sin GPU dedicada.
- Opciones de despliegue: llama.cpp (CLI y llama-server), Ollama (previa importacion del GGUF), y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y de la longitud de contexto configurada (el ejemplo de servidor usa 2048 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| TigerLLM-1B-Bangla-FakeNews-Q4_K_M-GGUF | ~1B | no disponible | Deteccion de noticias falsas en bengali | CC-BY-4.0 | GGUF |
| Gemma 3 1B (base) | ~1B | no disponible | Generacion de texto general | Gemma terms | safetensors, GGUF |
| Modelos de clasificacion bengali especializados | no disponible | no disponible | Clasificacion de texto | variable | variable |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa. La comparativa con la base Gemma 3 1B es estructural (mismo origen), no de rendimiento en la tarea especifica.

## Limitaciones y advertencias

- Las metricas declaradas (accuracy 0,97, F1 0,97, MCC 0,94, AUC-ROC 0,9877) no estan verificadas de forma independiente; deben tratarse como cifras del autor.
- El modelo se sirve como text-generation aunque su tarea real es clasificacion; esto puede introducir variabilidad en las respuestas si no se controla el prompt.
- No se documenta la longitud de contexto real del modelo; el ejemplo de servidor usa 2048 tokens, lo que limita el procesamiento de articulos largos.
- Riesgo de alucinacion inherente a los modelos generativos: al no ser una cabeza de clasificacion dedicada, puede producir salidas no deterministas.
- Sesgos potenciales derivados del dataset BanglaFakeNews2025 y de la base Gemma 3, no documentados por el autor.
- El soporte de idiomas se limita a bengali e ingles; el rendimiento en otros idiomas no esta garantizado.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene revisar los terminos de la base Gemma 3 subyacente, que pueden imponer condiciones adicionales.
- No hay informacion sobre el proceso de entrenamiento, hiperparametros ni composicion del dataset, lo que dificulta la reproducibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio GGUF: https://huggingface.co/sristi101/TigerLLM-1B-Bangla-FakeNews-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/sristi101/TigerLLM-1B-Bangla-FakeNews
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Unsloth: no disponible enlace directo en la informacion proporcionada
- Gemma 3: no disponible enlace directo en la informacion proporcionada
