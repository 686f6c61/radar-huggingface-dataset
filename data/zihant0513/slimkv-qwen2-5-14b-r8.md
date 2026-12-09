# Zihant0513/SlimKV-Qwen2.5-14B-r8

## Resumen

SlimKV-Qwen2.5-14B-r8 es una variante del modelo Qwen2.5-14B-Instruct de Alibaba, modificada por el autor Zihant0513 para incorporar SlimKV, una tecnica de compresion conjunta del KV cache en las dimensiones de token y de caracteristica (feature). El sufijo r8 indica una compresion de 8x en la dimension de caracteristica de las representaciones KV de tipo beacon, correspondiente a la variante SlimKV-f8 descrita en el paper asociado (arXiv:2610.02953). El modelo conserva la arquitectura transformer densa de Qwen2.5 y sus 16.104 millones de parametros, pero modifica los componentes de atencion para operar sobre memoria KV comprimida.

El problema que aborda es el coste de memoria del KV cache en inferencia de contexto largo: al comprimir tanto el eje de tokens como el de caracteristicas, SlimKV busca reducir la huella del cache historico sin reconstruir las representaciones completas, aplicando atencion en espacio latente directamente sobre la memoria comprimida. El factor de compresion de tokens es configurable mediante el intervalo de beacon, mientras que el factor de caracteristica queda fijado en 8x en este repositorio.

Es relevante para desarrolladores e investigadores que despliegan modelos de 14B con ventanas de contexto extensas y quieren reducir VRAM dedicada al KV cache. No obstante, requiere una implementacion de inferencia especifica de SlimKV; la carga con Transformers sin modificar no esta verificada, lo que limita su uso directo en produccion sin integracion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2) con atencion KV comprimida SlimKV |
| Parametros totales | 16.104.171.520 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-14B-Instruct, no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar en el repo) |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 (pesos); codigo SlimKV bajo licencia NTU no comercial |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-14B-Instruct, un transformer denso de 14B parametros con atencion causal estandar. Sobre esa base, SlimKV modifica el mecanismo de atencion para comprimir el KV cache en dos ejes: el eje de tokens, mediante un intervalo de beacon configurable, y el eje de caracteristicas, mediante compresion de bajo rango aplicada a la rama de beacon. Los rangos latentes se asignan de forma adaptativa por capa bajo un presupuesto global de caracteristicas (seccion 3.3 del paper). Durante la decodificacion se realiza atencion en espacio latente sobre la memoria de beacon sin reconstruccion previa a dimension completa.

La informacion disponible no detalla el volumen de tokens de entrenamiento ni la composicion del dataset empleado para el ajuste SlimKV; el modelo base Qwen2.5-14B-Instruct fue entrenado por Alibaba con datos no especificados en esta ficha. Tampoco se documenta si hubo RLHF o DPO adicional sobre esta variante. La innovacion tecnica principal es la atencion libre de reconstruccion sobre memoria comprimida, que evita el coste de descomprimir el cache antes de cada paso de atencion. El factor de compresion total nominal es el producto del factor de tokens (configurable) por el factor de caracteristicas (8x en este repo), aunque la reduccion real de memoria se ve afectada por la cola de tokens crudos a dimension completa y los sinks.

## Capacidades

- Generacion de texto conversacional y de instrucciones, heredada de Qwen2.5-14B-Instruct.
- Razonamiento y matematicas de nivel 14B, segun las capacidades del modelo base.
- Generacion de codigo, condicionada a las capacidades del modelo base Qwen2.5-14B-Instruct.
- Compresion de KV cache en inferencia: reduccion nominal de hasta 8x en caracteristicas y factor de tokens configurable (por ejemplo t4f8 para 32x total).
- Atencion en espacio latente sin reconstruccion sobre memoria de beacon.
- Soporte multilingue limitado: la model card declara unicamente ingles.
- Tool calling y function calling: no confirmado en la informacion disponible para esta variante.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.

## Casos de uso

- Inferencia de contexto largo con VRAM limitada: al comprimir el KV cache, el modelo permite mantener conversaciones o documentos extensos en GPUs donde el cache sin comprimir de un 14B no cabria; requiere la implementacion SlimKV para cargar los componentes modificados.
- Servicio de chat multi-turno: el factor de compresion de tokens configurable permite ajustar el equilibrio entre calidad y memoria segun la longitud media de las conversaciones atendidas.
- Procesamiento de documentos largos en lote: la reduccion del cache historico facilita procesar varios documentos en paralelo en un mismo nodo, siempre que el backend soporte SlimKV.
- Investigacion en compresion de KV cache: sirve como referencia reproducible de la variante SlimKV-f8 para comparar con otras tecnicas de compresion de cache.
- Evaluacion de trade-offs calidad-memoria: util para medir como afecta la compresion 8x en caracteristicas a tareas de razonamiento y generacion frente al modelo base sin comprimir.
- Despliegue en entornos con presupuesto de memoria estricto: en escenarios donde el throughput no es critico pero la huella de memoria si, la compresion permite ejecutar el modelo en hardware mas ajustado.
- Prototipado de asistentes en ingles: dado que la model card solo declara ingles, es adecuado para aplicaciones en ese idioma con contexto amplio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para pesos: el repo ocupa 32,2 GB en safetensors; en precision completa (bf16) los 16.104 millones de parametros requieren aproximadamente 32 GB solo para pesos.
- VRAM para KV cache: reducida respecto al modelo base gracias a la compresion SlimKV, con factor nominal configurable (por ejemplo 8x con t4f2 o 32x con t4f8); la reduccion efectiva depende de la cola de tokens crudos y los sinks.
- GPU recomendadas: para pesos en bf16 se necesita al menos una GPU de 40-48 GB (A100 40GB, A100 80GB, H100); no cabe en RTX 4090 de 24 GB en bf16 sin cuantizacion adicional.
- Consumer GPU: posible solo con cuantizacion de pesos (no incluida en el repo) y una GPU de 24 GB como la RTX 4090, siempre que el backend soporte SlimKV.
- Opciones de despliegue: se requiere la implementacion SlimKV (repositorio ntuliuteam/SlimKV); no esta verificada la carga con Transformers sin modificar, por lo que vLLM, llama.cpp, Ollama o TGI no estan confirmados como compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Compresion KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SlimKV-Qwen2.5-14B-r8 | 16,1B | no disponible | 8x caracteristicas, tokens configurable | apache-2.0 pesos / NTU no comercial codigo | Hugging Face, requiere backend SlimKV |
| Qwen2.5-14B-Instruct | 14,7B aprox. | 32.768 tokens (segun modelo base) | ninguna | apache-2.0 | Hugging Face, Transformers estandar |
| Otros modelos con compresion de KV cache | no disponible | no disponible | variable | variable | no disponible |

La comparativa con alternativas de compresion de KV cache no esta disponible en la informacion proporcionada; el modelo base Qwen2.5-14B-Instruct es la referencia directa mas fiable.

## Limitaciones y advertencias

- Requiere la implementacion SlimKV para cargar los componentes personalizados; la carga con Transformers sin modificar no esta verificada.
- El codigo SlimKV se distribuye bajo licencia NTU para uso no comercial, mientras que los pesos son apache-2.0; el uso comercial del pipeline completo debe revisarse con cuidado.
- La model card solo declara ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente al modelo base Qwen2.5-14B-Instruct, no evaluado especificamente en esta variante.
- La compresion 8x en caracteristicas puede degradar la calidad en tareas que dependen de informacion detallada del contexto largo; no hay benchmarks publicados que cuantifiquen esa perdida.
- La reduccion real de memoria es menor que el factor nominal por la cola de tokens crudos a dimension completa y los sinks.
- Sesgos conocidos: no documentados en la informacion disponible; se heredan los del modelo base.
- El modelo tiene 191 descargas y 1 like, lo que indica validacion comunitaria muy limitada.
- No se detalla el proceso de entrenamiento ni los datos usados para el ajuste SlimKV, lo que dificulta evaluar su robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zihant0513/SlimKV-Qwen2.5-14B-r8
- Paper SlimKV: https://arxiv.org/abs/2610.02953
- Coleccion SlimKV: https://huggingface.co/collections/Zihant0513/slimkv-6ad04fca65b3da5fceae5a21
- Codigo SlimKV: https://github.com/ntuliuteam/SlimKV
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
