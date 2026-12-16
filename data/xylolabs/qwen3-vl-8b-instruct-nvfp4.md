# Xylolabs/Qwen3-VL-8B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen3-VL-8B-Instruct-NVFP4 es una version cuantizada en NVFP4 (formato de 4 bits con escalado por bloque, empaquetado como `nvfp4-pack-quantized` dentro de `compressed-tensors`) del modelo multimodal Qwen/Qwen3-VL-8B-Instruct, desarrollado por Alibaba Qwen y cuantizado por Xylolabs. El modelo base es un vision-language de ~8.000 millones de parametros capaz de procesar imagen y texto y generar texto, con arquitectura transformer y 36 capas de decodificador.

El problema que resuelve esta variante es el coste de memoria y de ancho de banda en inferencia: al aplicar cuantizacion W4A16 (pesos en 4 bits, activaciones en 16 bits) con GPTQ/OBS sobre las 36 capas del decodificador, el repositorio ocupa 7,550 GB, lo que reduce de forma marcada la huella de pesos frente al BF16 del modelo original. Los pesos de vision (`model.visual.*`), embeddings, normalizaciones y `lm_head` se mantienen en BF16, de modo que la cuantizacion se concentra en las capas lineales del decodificador, donde el impacto en calidad es menor.

Es relevante ahora porque permite desplegar un modelo vision-language de 8B en GPUs de consumo o en nodos con memoria limitada, manteniendo una divergencia KL media de 0,018354 frente al BF16 medido en H200, con un top-1 medio del 94,76% y 31/33 aciertos en la comprobacion de respuestas. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language), 36 capas de decodificador; pesos de vision en BF16 |
| Parametros totales | no disponible (el recuento de parametros figura como no verificado; el repo ocupa 7,550 GB en NVFP4) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (`compressed-tensors`, `nvfp4-pack-quantized`, W4A16); pesos de vision, embeddings, norms y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-VL-8B-Instruct) |
| Formato de pesos | safetensors (2 shards, 7,550 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-8B-Instruct es un transformer multimodal de tipo vision-language: un codificador visual (`model.visual.*`) procesa las imagenes y el decodificador de 36 capas genera texto condicionado por las representaciones visuales y por el prompt textual. La variante NVFP4 de Xylolabs no reentrena el modelo: aplica cuantizacion post-entrenamiento con GPTQ/OBS (metodo basado en el error de reconstruccion por bloques) sobre las 36 capas del decodificador, dejando en BF16 las componentes sensibles a la precision (codificador visual, embeddings, normalizaciones y `lm_head`).

El esquema es W4A16: los pesos se almacenan en 4 bits con escalado por bloque en formato NVFP4 y las activaciones se mantienen en 16 bits durante la inferencia. La cuantizacion se exporta con el formato `compressed-tensors` (`nvfp4-pack-quantized`), consumible por las herramientas de vLLM y el ecosistema que soporta ese formato. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron RLHF o DPO; tampoco sobre innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto condicionada por imagen (pipeline `image-text-to-text`): describir, responder preguntas sobre imagenes y extraer informacion de contenido visual.
- Razonamiento y comprension multimodal a partir de la combinacion de imagen y prompt textual.
- Conversacion multi-turno: el modelo esta etiquetado como `conversational`.
- Generacion de codigo y matematicas: capacidad heredada del modelo base Qwen3-VL-8B-Instruct, aunque no se aportan benchmarks especificos en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (los idiomas no figuran en la informacion).
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis documental con imagenes: el modelo puede recibir capturas, escaneos o fotos de documentos y responder preguntas sobre su contenido, combinando el codificador visual con el decodificador de 36 capas; el formato NVFP4 reduce la memoria necesaria para servir el modelo en GPUs de gama media.
- Atencion al cliente con soporte visual: un asistente que recibe imagenes del usuario (capturas de error, fotos de producto) y mantiene una conversacion multi-turno; el etiquetado `conversational` lo respalda.
- Extraccion de informacion de imagenes en pipelines de datos: procesar lotes de imagenes para generar descripciones o extraer campos estructurados, aprovechando el menor tamano del repo (7,550 GB) para paralelizar instancias en una misma GPU.
- Moderacion y clasificacion de contenido visual: revisar imagenes y emitir juicios textuales sobre su contenido, con la ventaja de que la cuantizacion W4A16 mantiene un top-1 medio del 94,76% frente al BF16 en las pruebas del autor.
- Asistentes de accesibilidad: describir imagenes o leer texto contenido en fotografias para usuarios con discapacidad visual, desplegando el modelo en hardware de consumo gracias a la reduccion de memoria.
- Prototipado e investigacion en vision-language: evaluar el comportamiento de Qwen3-VL-8B-Instruct en entornos con VRAM limitada, comparando la variante NVFP4 con el modelo BF16 y con las variantes GGUF y MLX del mismo autor.
- Despliegue en entornos con aceleracion NVFP4: servir el modelo con vLLM u otras herramientas que soportan `compressed-tensors` y `nvfp4-pack-quantized`, aprovechando el formato nativo de 4 bits en GPUs compatibles.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los del autor, medidos en NVIDIA H200 con PyTorch y `transformers` (W4A16) frente a BF16:

| Metrica | Xylolabs NVFP4 |
|---|---|
| Tamano | 7,550 GB |
| WikiText-2 KL | 0,017562 |
| Chat KL | 0,019235 |
| Held-out KL | 0,018264 |
| Mean KL | 0,018354 |
| Mean top-1 | 94,76% |
| Answer check | 31/33 |

El autor indica ademas que el baseline `Q4_K_M` estandar obtiene 0,59x el Mean KL de esta version NVFP4, y remite a BENCHMARKS.md, accuracy-by-size.csv y MANIFEST para detalles de W4A4. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo de pesos ocupa 7,550 GB en NVFP4; a ello hay que sumar la memoria de activaciones, KV cache y el codificador visual en BF16, que no se cuantiza. No se proporciona una cifra de VRAM total en la informacion disponible.
- GPU recomendadas: NVIDIA H200 es la GPU usada por el autor para las mediciones. El formato NVFP4 requiere soporte de hardware compatible con NVFP4 (generaciones recientes de NVIDIA); no se especifican modelos concretos en la informacion disponible.
- GPU de consumo: no disponible; no se confirma compatibilidad con RTX 4090 u otras GPU de consumo, ya que NVFP4 no es un formato universal.
- Opciones de despliegue: el formato `compressed-tensors` / `nvfp4-pack-quantized` esta pensado para vLLM y el ecosistema que lo soporta; el autor publica variantes alternativas para otros entornos: GGUF (llama.cpp/Ollama), MLX (Apple Silicon) y Tenstorrent Tensix.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-8B-Instruct-NVFP4 | 8B (repo 7,550 GB) | no disponible | NVFP4 W4A16, safetensors | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct (base) | 8B | no disponible | BF16, safetensors | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-8B-Instruct-GGUF | 8B | no disponible | GGUF (Q4_K_M como baseline) | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit/6bit/4bit/3bit | 8B | no disponible | MLX cuantizado | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion disponible no incluye modelos de otros desarrolladores. Frente al BF16, la variante NVFP4 reduce el tamano del repo a 7,550 GB con un Mean KL de 0,018354; frente a la variante GGUF Q4_K_M, el autor reporta 0,59x el Mean KL.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto al BF16 (Mean KL 0,018354; 31/33 en answer check), por lo que puede haber degradacion en tareas sensibles a la precision numerica.
- Los pesos de vision, embeddings, norms y `lm_head` permanecen en BF16; la VRAM real de inferencia es mayor que el tamano de los pesos cuantizados.
- El formato NVFP4 depende de soporte de hardware y software especifico (vLLM con `compressed-tensors`); no es portable a GPU sin soporte NVFP4.
- El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), solo metricas de divergencia KL y top-1.
- No se dispone de informacion sobre sesgos, idiomas soportados, longitud de contexto ni riesgo de alucinacion especifico de esta variante.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y el NOTICE del modelo base.
- El recuento de parametros figura como no verificado en la informacion de Hugging Face; no deben inferirse tamano de pesos ni VRAM a partir de el.
- El modelo tiene 45 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-GGUF
- Variantes MLX: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit, https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit, https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit, https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-3bit
- Variante Tenstorrent Tensix: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-Tenstorrent-Tensix
- Repositorio de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks del autor (referenciada en la model card): BENCHMARKS.md, accuracy-by-size.csv y MANIFEST en el repositorio de Hugging Face
