# SLM-Records/OPENGCM__GTM-3-base

## Resumen

GTM-3-base es un modelo de lenguaje de tipo GPT, solo decodificador, desarrollado por OpenGCM y publicado en el Hub bajo el identificador `SLM-Records/OPENGCM__GTM-3-base`. Se trata de un modelo base preentrenado desde cero («from scratch») en una única GPU RTX Pro 6000, con aproximadamente 75 millones de parámetros y una ventana de contexto de 1024 tokens. Su principal cambio arquitectónico respecto a la generación anterior (GTM-v2-base) es la sustitución de los embeddings posicionales absolutos aprendidos por RoPE (rotary position embeddings).

El modelo está pensado como pieza de investigación y experimentación en el ámbito de los modelos de lenguaje pequeños (SLM), no como sistema de producción. Es un modelo base sin ajuste por instrucciones ni por preferencias: continúa texto, pero no sigue instrucciones de forma fiable ni responde preguntas en formato conversacional. No incluye datos de código en su mezcla de preentrenamiento, y el autor advierte explícitamente de que no tiene fiabilidad factual.

Su interés actual radica en que documenta una receta completa de preentrenamiento reproducible en un solo equipo: tokenizador GPT-2 de tiktoken, optimizador híbrido Muon + AdamW, atención con el kernel fusionado de PyTorch (`scaled_dot_product_attention`) y una mezcla de datos curada con FineWeb-Edu, Cosmopedia-v2, FineMath, TxT360 y Wikipedia. La licencia Apache 2.0 sobre los pesos facilita su uso experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo nanoGPT con RoPE; 10 capas, 8 cabezas de atencion, dimension de embedding 608 |
| Parametros totales | ~74,9 M segun la model card; 105.552.448 segun los metadatos del Hub (105.552.448 cuentan vocab 50.257 x 608 x 2 con pesos atados, mas capas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (los pesos se publican en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 para los pesos, `model.py` y README |
| Formato de pesos | safetensors (fp32); requiere `model.py` incluido en el repo, no es un `AutoModel` de transformers |

Otros datos tecnicos: tokenizador `tiktoken` con codificacion BPE de GPT-2 y vocabulario de 50.257 tokens; pesos atados entre embedding de entrada y cabeza de salida; entrenamiento con autocast en bf16 y publicación de pesos en fp32; tamano del repositorio de 0,4 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer solo decodificador al estilo nanoGPT, con 10 capas, 8 cabezas de atencion y dimension de embedding de 608. La unica modificacion estructural respecto a GTM-v2-base es el uso de RoPE en lugar de embeddings posicionales absolutos aprendidos; el MLP, las LayerNorm y el resto del bloque se mantienen iguales. La atencion utiliza la funcion fusionada `scaled_dot_product_attention` de PyTorch (kernel de tipo flash-attention). El tokenizador es el BPE de GPT-2 de `tiktoken`, sin entrenamiento de vocabulario propio.

El entrenamiento emplea un esquema de optimizacion hibrido: Muon para las matrices de pesos bidimensionales y AdamW para embeddings, LayerNorm y sesgos. Los datos se transmiten en streaming mediante `datasets` de HuggingFace y se mezclan y tokenizan al vuelo, con la siguiente composicion: FineWeb-Edu (`sample-10BT`) 35 %, Cosmopedia-v2 25 %, FineMath (`finemath-4plus`) 15 %, TxT360 (config `default`) 15 % y Wikipedia estructurada (`enwiki_namespace_0`) 10 %, aplanada de JSON anidado a texto plano. Esta mezcla sustituye el segmento de FineWeb en bruto de versiones anteriores por TxT360, mas deduplicado, y anade Wikipedia para intentar mejorar el recuerdo factual. No se incluyo ningun corpus de codigo porque los disponibles en BigCode estan sujetos a aceptacion de terminos en HuggingFace; el autor planea una version SFT separada (GTM-3-coder).

## Capacidades

- Generacion y continuacion de texto en ingles con contexto de 1024 tokens.
- Razonamiento y matematicas: la mezcla incluye un 15 % de FineMath (`finemath-4plus`), orientado a contenido matematico, aunque no se publican evaluaciones que cuantifiquen el resultado.
- Capacidad de generar texto con forma de codigo (sintaxis verosimil), pero sin correccion funcional, ya que no se entreno con datos de codigo.
- Multilingue: no disponible; solo ingles.
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Modo thinking o capacidades especiales (vision, audio): no disponible.
- Generacion con parametros de decodificacion: temperatura, `top_k` y `repetition_penalty` implementados en la funcion `generate` del `model.py` del repositorio.

## Casos de uso

- Investigacion en preentrenamiento de modelos pequenos: replicar o ampliar la receta (RoPE, Muon + AdamW, mezcla de datos) en un unico equipo para estudiar el efecto de cada decision sobre los resultados. Es adecuado porque toda la configuracion y el `model.py` estan incluidos en el repositorio.
- Experimentos de ablacion sobre RoPE frente a embeddings posicionales aprendidos: comparar GTM-3-base con GTM-v2-base bajo la misma receta permite aislar el efecto de RoPE en un modelo de ~75 M de parametros.
- Prototipado educativo de modelos de lenguaje: sirve para explicar el ciclo completo tokenizacion, forward, generacion con `top_k` y penalizacion de repeticion sobre un modelo de 0,4 GB que se ejecuta en CPU o en una GPU consumer.
- Generacion y aumento de texto de dominio general en ingles: sirve para tareas de continuacion y expansion de texto donde no se requiere exactitud factual, con control de repeticion mediante `repetition_penalty`.
- Base para ajuste supervisado (SFT) en tareas acotadas: el modelo es un punto de partida preentrenado con licencia Apache 2.0, adecuado para quien quiera aplicar SFT propio sobre un corpus especifico (por ejemplo, un dominio tecnico en ingles).
- Evaluacion de infraestructura de inferencia: su tamano y su carga en fp32 permiten validar pipelines de carga con safetensors y `tiktoken` sin coste de GPU significativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de perplejidad sobre conjuntos de validacion.

## Requisitos de hardware

- El modelo tiene ~75 M de parametros; en fp32 ocupa aproximadamente 0,3 GB de pesos (el repositorio completo son 0,4 GB). El checkpoint con estado de optimizacion no se distribuye.
- Inferencia cabe holgadamente en cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4060, RTX 4090) e incluso en CPU; la memoria necesaria en bf16 o fp16 ronda los 150-200 MB.
- El entrenamiento original se realizo en una unica RTX Pro 6000, segun la model card.
- Opciones de despliegue: el autor solo documenta carga directa con PyTorch (`model.py` + `safetensors` + `tiktoken`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni existe un `AutoModel` de transformers, por lo que esas rutas requeririan conversion previa a GGUF o adaptacion del codigo.
- Latencia y throughput: no disponible; no se publican datos de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| GTM-3-base (este) | ~75 M | 1024 | Ingles | Apache 2.0 | Base from-scratch, RoPE, sin datos de codigo |
| GTM-v2-base | No disponible en la informacion | No disponible | Ingles | No disponible | Version anterior citada por el autor; misma receta sin RoPE |
| Alternativas del mismo tamano | No disponible | No disponible | No disponible | No disponible | No se proporcionan modelos comparables en la informacion disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos equivalentes en la informacion suministrada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no sigue ordenes ni responde preguntas en formato de chat; solo continua texto.
- Sin fiabilidad factual: el autor indica que la salida puede ser fluida y verosimil pero incorrecta; el ejemplo citado es que ante «The capital of France is» no garantiza producir «Paris». El aporte de Wikipedia a este problema no esta verificado.
- Sin capacidad de codigo: no se incluyeron datos de codigo en el preentrenamiento; puede generar texto con sintaxis plausible pero no codigo funcional.
- Tendencia a la repeticion: con decodificacion voraz o temperaturas bajas puede entrar en bucles o fijarse en plantillas; se recomienda `repetition_penalty` (el ejemplo de uso emplea 1.3).
- Solo ingles; no hay soporte multilingue documentado.
- Contexto limitado a 1024 tokens, lo que restringe tareas de razonamiento de contexto largo.
- Tamano inferior al de versiones anteriores de GTM: el autor lo describe como una decision deliberada, pero implica menor capacidad bruta en terminos absolutos.
- Licencia: Apache 2.0 para pesos, `model.py` y README, sin restricciones de uso comercial en esos contenidos; los datos de entrenamiento conservan sus propias licencias (FineWeb-Edu, Cosmopedia-v2, FineMath y TxT360 bajo ODC-BY-1.0; Wikipedia via `wikimedia/structured-wikipedia` bajo CC-BY-SA-4.0 + GFDL), con los requisitos de atribucion que correspondan.
- Advertencia de produccion: el propio autor lo califica como modelo de investigacion/hobby y no como sistema de produccion.
- No existe integracion estandar con transformers: requiere el `model.py` del repositorio, lo que anade mantenimiento al integrarlo en pipelines.
- El recuento de parametros discrepa entre la model card (~74,9 M) y los metadatos del Hub (105.552.448); conviene verificar el conteo real al planificar recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/OPENGCM__GTM-3-base
- Imagen de portada del repositorio: https://cdn-uploads.huggingface.co/production/uploads/6a487897487a4a16ab1124f2/oYt7b8MRWjfCq_BonwBRL.png
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Cosmopedia-v2: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia-v2
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset TxT360: https://huggingface.co/datasets/LLM360/TxT360
- Dataset Wikipedia estructurada: https://huggingface.co/datasets/wikimedia/structured-wikipedia
- Tokenizador tiktoken: https://github.com/openai/tiktoken
- Paper de Muon (referencia citada en la receta de optimizacion): no disponible en la informacion proporcionada
