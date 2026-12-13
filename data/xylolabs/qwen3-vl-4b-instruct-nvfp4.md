# Xylolabs/Qwen3-VL-4B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen3-VL-4B-Instruct-NVFP4 es una cuantizacion de los pesos del modelo multimodal Qwen3-VL-4B-Instruct de Alibaba Qwen, publicada por Xylolabs. Se trata de un modelo vision-lenguaje de 4.437.815.808 parametros (aproximadamente 4,4 mil millones) que procesa entradas de imagen y texto y genera texto, empaquetado en formato NVFP4 (W4A16) mediante la libreria compressed-tensors. El objetivo es reducir el peso del checkpoint a 3,653 GB (frente a los aproximadamente 8,9 GB en BF16) manteniendo una divergencia baja respecto al modelo original.

La relevancia de esta ficha radica en que permite desplegar un modelo vision-lenguaje de la familia Qwen3-VL en hardware con memoria limitada, con un coste de precision medido y documentado por el autor (KL media de 0,024527 y top-1 medio del 94,11% frente a BF16). Es una variante de inferencia, no un modelo nuevo: hereda arquitectura, capacidades y limitaciones del modelo base.

La cuantizacion afecta a las 36 capas del decodificador con OBS/GPTQ; los pesos de vision (model.visual.*), los embeddings, las normas y el lm_head se mantienen en BF16. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL), cuantizacion NVFP4 W4A16 sobre decodificador |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (nvfp4-pack-quantized, W4A16); pesos de vision, embeddings, normas y lm_head en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 1 shard, 3.653 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un transformer multimodal de la familia Qwen3-VL que combina un codificador visual con un decodificador de lenguaje. Esta variante no reentrena el modelo: aplica cuantizacion de pesos post-entrenamiento en formato NVFP4 con metodologia OBS/GPTQ sobre las 36 capas del decodificador, dejando en BF16 el codificador visual, los embeddings, las capas de normalizacion y la cabeza de salida (lm_head). El resultado es un checkpoint W4A16 (pesos de 4 bits, activaciones de 16 bits).

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni sobre si el modelo base uso RLHF o DPO; esos datos corresponden a la model card de Qwen y no se incluyen en la informacion proporcionada. La innovacion tecnica destacable de esta publicacion es el propio esquema de cuantizacion y la documentacion de su impacto en precision (divergencia KL por conjuntos de evaluacion y tasa de acierto en respuestas).

## Capacidades

- Generacion de texto e inferencia conversacional multi-turno.
- Procesamiento de imagen y texto combinados (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y razonamiento sobre contenido grafico.
- Generacion de codigo y matematicas, heredadas del modelo base Qwen3-VL-4B-Instruct.
- Soporte de tool calling y function calling, segun las capacidades del modelo base.
- Razonamiento en varios pasos y uso en flujos de agente, sujeto a las capacidades del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento (thinking mode): no confirmado en la informacion disponible para esta variante.

## Casos de uso

- Analisis de documentos escaneados: el modelo puede recibir una imagen de factura o formulario y extraer campos estructurados en texto, aprovechando su naturaleza vision-lenguaje y su reducido peso para despliegue en servidores modestos.
- Asistencia en soporte tecnico con capturas de pantalla: el usuario envia una imagen de un error y el modelo interpreta el contenido visual y responde con pasos de resolucion en una conversacion multi-turno.
- Moderacion y descripcion de contenido visual: generacion automatica de descripciones y etiquetas para catalogos de imagenes, con un checkpoint de 3,653 GB que reduce los requisitos de memoria frente a BF16.
- Generacion de codigo asistida por diagramas: a partir de una imagen de un diagrama de arquitectura o de un esquema de base de datos, el modelo puede proponer codigo de implementacion.
- Despliegue en entornos con GPU de gama alta pero memoria limitada: al ser W4A16, permite servir el modelo en una sola GPU con menos VRAM que la version BF16, manteniendo una fidelidad medida del 94,11% en top-1 medio.
- Prototipado rapido de aplicaciones vision-lenguaje: su tamano contenido y su licencia Apache 2.0 facilitan la experimentacion y la integracion en pipelines de investigacion sin coste de licencia.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de NVFP4 frente a BF16 y frente a Q4_K_M (el autor reporta 0,53x la KL media de este ultimo).

## Benchmarks y rendimiento

Los datos publicados por el autor miden divergencia respecto a BF16 en NVIDIA H200 con PyTorch y transformers (W4A16):

| Metrica | Xylolabs NVFP4 |
|---|---|
| Tamano | 3.653 GB |
| WikiText-2 KL | 0,025415 |
| Chat KL | 0,023059 |
| Held-out KL | 0,025105 |
| KL media | 0,024527 |
| Top-1 medio | 94,11% |
| Answer check | 31/33 |

El autor indica que la KL media es 0,53x la del baseline Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; los datos anteriores miden fidelidad de cuantizacion, no capacidad absoluta.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 3,653 GB en disco; en memoria, el modelo completo en W4A16 requiere aproximadamente 4-5 GB para pesos, mas overhead de activaciones, cache KV y el codificador visual en BF16. Una estimacion conservadora es de 8-12 GB de VRAM para contexto moderado, aunque no se dispone de cifras oficiales.
- GPU recomendadas: el autor valido en NVIDIA H200. Por tamano, deberia caber en GPUs de consumo como RTX 4090 (24 GB) y potencialmente en RTX 4080 (16 GB) o RTX 4070 Ti Super (16 GB), sujeto a pruebas no documentadas.
- Cabe en GPU de consumo: probablemente si, en modelos con 12-16 GB o mas, aunque no esta verificado en la informacion disponible.
- Opciones de despliegue: el formato compressed-tensors NVFP4 esta pensado para transformers y stacks compatibles con compressed-tensors; no se confirma soporte en vLLM, llama.cpp, Ollama o TGI. El autor publica variantes GGUF y MLX para otros entornos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-NVFP4 | 4.437.815.808 | no disponible | safetensors NVFP4 W4A16 | Apache 2.0 | Cuantizacion del base, 3,653 GB |
| Qwen/Qwen3-VL-4B-Instruct (BF16) | ~4,4 mil millones | no disponible | safetensors BF16 | Apache 2.0 | Modelo original, mayor peso y precision de referencia |
| Xylolabs/Qwen3-VL-4B-Instruct-GGUF | ~4,4 mil millones | no disponible | GGUF | Apache 2.0 | Variante para llama.cpp y entornos GGUF |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit | ~4,4 mil millones | no disponible | MLX | Apache 2.0 | Variante para Apple Silicon |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision: la KL media de 0,024527 y el top-1 del 94,11% implican que aproximadamente un 6% de las predicciones top-1 difieren del modelo BF16.
- El codificador visual permanece en BF16, por lo que el ahorro de memoria es menor de lo que sugiere el tamano del checkpoint; el consumo real depende del peso del modulo visual.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni comportamiento en idiomas distintos del ingles; deben evaluarse con el modelo base como referencia.
- El soporte de despliegue esta limitado a stacks compatibles con compressed-tensors NVFP4; no se confirma funcionamiento en vLLM, llama.cpp u Ollama.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.
- Aunque la licencia es Apache 2.0, conviene revisar los ficheros LICENSE y NOTICE del repositorio antes de uso comercial.
- No se han publicado resultados de benchmarks de tareas estandar, solo metricas de fidelidad de cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit
- Variante Tenstorrent Tensix: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-Tenstorrent-Tensix
- Repositorio de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
