# Zihant0513/SlimKV-Llama3.1-8B-r4

## Resumen

SlimKV-Llama3.1-8B-r4 es una variante del modelo meta-llama/Llama-3.1-8B-Instruct en la que se ha aplicado SlimKV, una tecnica de compresion conjunta del KV cache en las dimensiones de token y de caracteristica (feature). El autor del repositorio es Zihant0513 y el modelo corresponde a la variante SlimKV-f4 descrita en el paper "SlimKV: Joint Token-Feature KV Cache Compression with Reconstruction-Free Beacon Attention" (arXiv:2610.02953). La compresion de caracteristicas aplicada es de 4x sobre las representaciones KV de los beacons.

El modelo parte de la arquitectura transformer decoder-only de Llama 3.1 con 8.651.022.336 parametros y ventana de contexto de 128.000 tokens (heredada de Llama 3.1, aunque la model card no la detalla explicitamente). Su proposito es reducir el consumo de memoria del KV cache durante la decodificacion, un cuello de botella critico en el despliegue de modelos de 8B con contextos largos y multiples peticiones concurrentes.

La relevancia actual reside en que la compresion del KV cache es una de las lineas mas activas para abaratar la inferencia de LLM en produccion. SlimKV combina compresion en la dimension de token (mediante un intervalo de beacon configurable) y compresion de bajo rango en la dimension de feature, con atencion en espacio latente sin reconstruccion sobre la memoria de beacons. El resultado nominal de compresion total es el producto del factor de token y el factor de feature (por ejemplo, 16x con t4f4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con KV cache comprimido SlimKV |
| Parametros totales | 8.651.022.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (base Llama 3.1: 128.000 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura transformer decoder-only de Llama-3.1-8B-Instruct, con 8.651 millones de parametros. La modificacion introducida por SlimKV afecta al mecanismo de atencion y a la gestion del KV cache: se comprime conjuntamente la dimension de token (mediante un intervalo de beacon que fija el factor de compresion de tokens) y la dimension de feature (mediante compresion de bajo rango aplicada a la rama de beacons). En esta variante r4 el factor de feature es 4x, correspondiente a SlimKV-f4 en el paper.

Los rangos latentes se asignan de forma adaptativa por capa bajo un presupuesto global de caracteristicas (seccion 3.3 del paper). Durante la decodificacion se realiza atencion en espacio latente sobre la memoria de beacons sin reconstruccion, lo que evita el coste de descomprimir las representaciones antes de atender. El factor de compresion total nominal es el producto del factor de token y el de feature (por ejemplo, t4f4 da 16x), aunque la reduccion real de memoria del cache depende tambien de la cola de tokens crudos y de los sinks, que se mantienen a dimension completa.

La model card no detalla el volumen de datos de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO adicionales sobre el modelo base. Tampoco especifica si los pesos se obtuvieron mediante entrenamiento de los modulos de compresion o mediante post-entrenamiento sobre Llama-3.1-8B-Instruct; unicamente indica que los pesos contienen componentes personalizados que requieren la implementacion de inferencia de SlimKV.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Llama-3.1-8B-Instruct.
- Razonamiento multi-turno con contexto largo, beneficiado por la reduccion del KV cache.
- Compresion configurable del KV cache: el factor de token se ajusta mediante el intervalo de beacon, mientras que el factor de feature queda fijado en 4x en esta variante.
- Atencion en espacio latente sobre la memoria de beacons sin reconstruccion, lo que reduce el coste computacional de la atencion sobre historicos largos.
- Capacidades del modelo base (codigo, matematicas, tool calling) potencialmente presentes, aunque la model card no las verifica explicitamente para esta variante comprimida.
- Soporte de tool calling y function calling: no confirmado en la model card para esta variante.
- Capacidades multimodales o de audio: no disponibles.

## Casos de uso

- Despliegue de asistentes conversacionales con contexto largo: la compresion del KV cache permite mantener historicos de conversacion mas extensos en memoria, reduciendo el coste por sesion en comparacion con Llama-3.1-8B-Instruct sin comprimir.
- Servicio de inferencia con alta concurrencia: al reducir el tamano del KV cache por peticion, se pueden atender mas solicitudes simultaneas en la misma GPU, lo que mejora el throughput agregado en entornos de atencion al cliente.
- Procesamiento de documentos largos: tareas de resumen o extraccion sobre textos extensos se benefician de la ventana de contexto de Llama 3.1 con un cache mas ligero, aunque la calidad bajo compresion debe validarse empiricamente.
- Investigacion en compresion de KV cache: el modelo sirve como referencia reproducible para comparar variantes r2/r4/r8 y distintos intervalos de beacon en experimentos academicos.
- Evaluacion de trade-offs calidad-memoria: util para medir la degradacion de perplexity o exactitud en tareas downstream a medida que se incrementa el factor de compresion total (8x, 16x, 32x).
- Prototipado de pipelines RAG con contextos largos: la reduccion de memoria del cache facilita mantener multiples documentos recuperados en contexto sin agotar la VRAM.
- Despliegue en entornos con VRAM limitada: la menor huella del cache permite ejecutar sesiones de contexto largo en GPUs de gama consumer alta, siempre que se use la implementacion de inferencia adecuada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper (arXiv:2610.02953, secciones 3.3 y 5.1 y tabla 2) para las definiciones de compresion, pero no incluye cifras de MMLU, HumanEval, GSM8K ni metricas de latencia o throughput para esta variante concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, Llama-3.1-8B-Instruct en FP16 requiere aproximadamente 16 GB solo para pesos; la ventaja de SlimKV es la reduccion del KV cache, no de los pesos.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria esperar A100, H100 o RTX 4090 para FP16, sujeto a validacion.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) o superiores en FP16, y en GPUs de 16 GB con cuantizacion, aunque no hay datos confirmados.
- Opciones de despliegue: requiere la implementacion de inferencia de SlimKV (https://github.com/ntuliuteam/SlimKV). La model card advierte que la carga con Transformers sin modificar no ha sido verificada, por lo que vLLM, llama.cpp, Ollama o TGI no estan confirmados como compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Compresion KV cache | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SlimKV-Llama3.1-8B-r4 | 8.651 M | no disponible (base 128k) | 4x feature + token configurable | llama3.1 | Hugging Face (97 descargas) |
| meta-llama/Llama-3.1-8B-Instruct | 8.030 M | 128.000 | ninguna | llama3.1 | Hugging Face (oficial) |
| SlimKV-Llama3.1-8B-r2 | 8.651 M (estimado) | no disponible | 2x feature + token configurable | llama3.1 | Hugging Face (coleccion SlimKV) |
| SlimKV-Llama3.1-8B-r8 | 8.651 M (estimado) | no disponible | 8x feature + token configurable | llama3.1 | Hugging Face (coleccion SlimKV) |

## Limitaciones y advertencias

- La model card solo declara soporte para ingles; el rendimiento en otros idiomas no esta verificado.
- No se han publicado benchmarks que cuantifiquen la perdida de calidad por la compresion 4x de features; el trade-off calidad-memoria debe evaluarse en el caso de uso concreto.
- Requiere la implementacion de inferencia de SlimKV; la carga con Transformers estandar no ha sido verificada, lo que limita la compatibilidad con herramientas habituales.
- Riesgo de alucinacion inherente al modelo base Llama-3.1-8B-Instruct, potencialmente agravado por la compresion del cache en contextos largos.
- Sesgos conocidos del modelo base no documentados especificamente para esta variante.
- Licencia llama3.1: los pesos estan sujetos a la Llama 3.1 Community License y a la Acceptable Use Policy; el uso comercial esta permitido bajo los terminos de dicha licencia, pero el codigo de SlimKV se distribuye aparte bajo licencia NTU solo para uso no comercial.
- La reduccion real de memoria es menor que el factor nominal, ya que la cola de tokens crudos y los sinks se mantienen a dimension completa.
- Repositorio con muy poca traccion (97 descargas, 0 likes) y sin validacion comunitaria; tratar como material de investigacion mas que como modelo listo para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Zihant0513/SlimKV-Llama3.1-8B-r4
- Coleccion SlimKV: https://huggingface.co/collections/Zihant0513/slimkv-6ad04fca65b3da5fceae5a21
- Paper: https://arxiv.org/abs/2610.02953
- Repositorio de codigo: https://github.com/ntuliuteam/SlimKV
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
