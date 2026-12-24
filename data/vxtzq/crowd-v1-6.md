# Vxtzq/Crowd-v1.6

## Resumen

Crowd-v1.6 es la tercera arquitectura oficial del proyecto comunitario CrowdGPT, un modelo de lenguaje de tipo decoder-only transformer desarrollado por Vxtzq y entrenado mediante cómputo distribuido entre participantes de la comunidad. Con aproximadamente 1.007 millones de parámetros, un vocabulario de 151.669 tokens y una ventana de contexto de 2.048 tokens, se publica como un conjunto de pesos parcialmente entrenados (99.000 millones de tokens) destinados a servir de punto de partida para el entrenamiento colectivo posterior.

A diferencia de un lanzamiento convencional de pesos finales, el propósito explícito de Crowd-v1.6 es actuar como definición canónica de arquitectura y formato de pesos que los clientes de CrowdGPT descargan y continúan entrenando de forma colaborativa. El autor advierte que el modelo ha terminado el preentrenamiento pero que sus pesos solo contienen conocimiento lingüístico parcial, por lo que no cabe esperar una generación de texto coherente.

Su relevancia ahora reside en el modelo de gobernanza y de infraestructura más que en el rendimiento: es un caso raro de release de LLM con entrenamiento distribuido comunitario, repo de 1.451,2 GB y una implementación de inferencia propia que incluye un módulo de memoria de "engrams" alojado en CPU. La licencia declarada en la model card (MIT) discrepa con la metadato de Hugging Face y el tag del repositorio (GPL-3.0), discrepancia que conviene resolver antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (atención agrupada GQA), con memoria auxiliar de engrams |
| Parametros totales | 1.007.787.392 (~1B); adicionalmente ~350M de parámetros CPU para la memoria de engrams |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16: `model_bf16.safetensors`, `engram_bf16.safetensors`) |
| Idiomas soportados | "ia" (etiqueta declarada; no se detalla cobertura real) |
| Licencia | GPL-3.0 (tag de HF y repositorio); la model card indica MIT, discrepancia no resuelta |
| Formato de pesos | safetensors (bf16), con código de inferencia propio (`custom_code`) |
| Dimension oculta | 1.536 |
| Capas | 24 |
| Cabeceras de atencion | 16 Q, 4 KV (head dim 96) |
| Dimension MLP | 2.560 (SwiGLU) |
| Vocabulario | 151.669 tokens |
| Codificacion posicional | RoPE (theta = 10.000) |
| Weight tying | Sí |
| Buckets de engram | 227.865 |
| Inicializacion | Normal con sigma = 0,02 |
| Tamano del repo | 1.451,2 GB |
| Descargas / likes | 32.955 / 9 |

## Arquitectura y entrenamiento

Crowd-v1.6 sigue un diseño transformer convencional con normalización por capa pre-norm (`LayerNorm`), atención causal agrupada con 16 cabeceras de consulta y 4 de clave/valor, RoPE con theta 10.000 y bloque MLP SwiGLU con dimension intermedia 2.560. El sesgo se elimina en todas las proyecciones lineales, hay weight tying entre embeddings de entrada y salida, y la longitud máxima de secuencia es de 2.048 tokens. La atención se describe como "causal / chunked".

La innovación más peculiar es el módulo `EngramMemory`: una tabla de embedding dispersa con 227.865 buckets alojada en CPU, con unos 350M de parámetros adicionales, que mapea pares de tokens previos al actual mediante el hash `(px * 1000003 + idx) % 227865` para recuperar memorias de n-gramas. El código de inferencia publicado (marcado como temporal y sujeto a deprecación) carga `model_bf16.safetensors` y `engram_bf16.safetensors` desde el repo.

El entrenamiento se realizó sobre 99.000 millones de tokens usando tres conjuntos de datos: `openbmb/Ultra-FineWeb-L3`, `HuggingFaceFW/fineweb` y `Vxtzq/CrowdGPT`. No se documenta el reparto proporcional entre ellos, ni si hubo fases de ajuste fino, RLHF o DPO, ni datos sobre la composición lingüística. El estado declarado es "training in progress", y la model card insiste en que el modelo no debe esperarse que genere texto muy coherente: es un checkpoint intermedio para entrenamiento distribuido, no un modelo listo para producción.

## Capacidades

- Generación de texto autoregresiva y conversacional a nivel de arquitectura (`text-generation`, `conversational`), aunque el autor advierte de coherencia limitada en el estado actual de los pesos.
- Etiquetas de chat y plantilla conversacional no documentadas; no se especifica formato de prompt ni tokens especiales.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible; la ventana de 2.048 tokens limita tareas de contexto largo.
- Capacidades multilingües: no documentadas; la única etiqueta de idioma es "ia".
- Capacidad especial: memoria de engrams en CPU con 227.865 buckets que inyecta información de n-gramas en cada paso de inferencia.
- No dispone de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Base para entrenamiento comunitario distribuido: el caso de uso principal declarado. Clientes de CrowdGPT descargan la definición de arquitectura y los pesos bf16 y aportan cómputo para seguir entrenando el modelo, con la ventaja de que todos parten del mismo checkpoint y formato.
- Investigación sobre entrenamiento colaborativo de LLM: el repo y el código de inferencia permiten reproducir la arquitectura de 1B con GQA y medir cómo evoluciona la perplejidad a medida que la comunidad añade tokens.
- Experimentación con memorias de n-gramas ("engrams"): el módulo `EngramMemory` es una implementación autocontenida y de código abierto para estudiar cómo una tabla de n-gramas en CPU complementa a un transformer pequeño en tareas de completado local.
- Benchmarking de infraestructura de descarga y distribución: con un repo de 1.451,2 GB y pesos bf16 de 1B, sirve para probar pipelines de `huggingface_hub`, `hf_hub_download` y almacenamiento en caché en entornos de entrenamiento distribuido.
- Prototipado educativo de un transformer completo: el código de inferencia expone en unas pocas clases `GroupedQueryAttention`, `SwiGLU`, `Block` y `EngramMemory`, útil como material docente para mostrar la implementación desde cero de GQA + RoPE + SwiGLU.
- Filtrado o análisis de datos de preentrenamiento: al haberse entrenado sobre `Ultra-FineWeb-L3` y `fineweb`, puede emplearse como sonda para estudiar qué señales del corpus quedan reflejadas en un modelo de 1B tras 99.000 millones de tokens.
- No se recomienda para atención al cliente, generación de código en producción ni aplicaciones donde se exija coherencia discursiva: el propio autor descarta ese uso con los pesos actuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni métricas de perplejidad; únicamente declara el volumen de entrenamiento (99.000 millones de tokens) y advierte de la coherencia limitada de los pesos.

## Requisitos de hardware

- VRAM estimada para inferencia con pesos bf16: en torno a 2 GB para el transformer de 1.007.787.392 parámetros (2 bytes por parámetro) más los buffers de activación y KV cache para 2.048 tokens con 24 capas y 4 cabeceras KV (head dim 96), lo que añade algunas décimas de GB.
- Memoria de engrams: la tabla dispersa de 227.865 buckets x 1.536 dimensiones se aloja en CPU; con 350M de parámetros en bf16 son unos 0,7 GB de RAM, además de la memoria para índices y operaciones `torch.unique`.
- GPU: no se especifican GPUs recomendadas. Por tamaño, cualquier GPU consumer con 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) debería poder ejecutar el transformer; la limitación práctica es el módulo de engrams en CPU y el coste de transferencia de índices.
- Cabe en GPU consumer: sí, con holgura, siempre que se disponga de RAM suficiente para la tabla de engrams.
- Opciones de despliegue: no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El único camino documentado es el código PyTorch propio publicado en la model card con `transformers.AutoTokenizer`, `huggingface_hub.hf_hub_download` y `safetensors.torch.load_file`, y con `CUDA_LAUNCH_BLOCKING=1` activado.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Estado / uso |
|---|---|---|---|---|---|
| Crowd-v1.6 | 1.007.787.392 (+350M engrams) | 2.048 | Transformer GQA + SwiGLU + RoPE + engrams | GPL-3.0 (tag) / MIT (model card) | Checkpoint intermedio de entrenamiento distribuido |
| Llama 3.2 1B | ~1,2B | 128.000 | Transformer GQA | Llama Community License | Modelo final, instruido y listo para producción |
| Qwen2.5-1.5B | ~1,5B | 32.768 | Transformer GQA | Apache 2.0 | Modelo final con versiones base e instruct |
| SmolLM2-1.7B | ~1,7B | 8.192 | Transformer GQA | Apache 2.0 | Modelo final con datos de entrenamiento públicos |

La comparación debe leerse con cautela: Crowd-v1.6 no es un modelo final sino un punto de partida para entrenamiento colectivo, con un contexto cuatro a sesenta veces menor que los modelos de su clase y sin benchmarks publicados. Su interés diferencial es el esquema de entrenamiento comunitario y la memoria de engrams, no el rendimiento.

## Limitaciones y advertencias

- Coherencia limitada: la propia model card advierte de que los pesos contienen conocimiento lingüístico parcial y que no debe esperarse generación de texto muy coherente. No es apto para producción sin entrenamiento adicional.
- Estado "training in progress": el modelo puede cambiar y el código de inferencia publicado se declara temporal y sujeto a deprecación en futuras versiones.
- Conflicto de licencia: el tag de Hugging Face y el repositorio indican GPL-3.0, mientras que la model card indica MIT. GPL-3.0 impone obligaciones copyleft relevantes para uso comercial y distribución; hay que aclarar la licencia aplicable antes de integrarlo.
- Contexto muy corto (2.048 tokens): insuficiente para conversaciones multi-turno largas, RAG con muchos documentos o razonamiento multi-paso extenso.
- Idiomas: solo se declara la etiqueta "ia"; no hay evidencia de cobertura multilingüe ni de calidad en castellano.
- Riesgo de alucinación: no evaluado; al ser un checkpoint intermedio, la probabilidad de generar contenido incoherente o inventado es alta.
- Sesgos: no se documenta análisis de sesgos ni composición del dataset de entrenamiento, más allá de los tres conjuntos citados.
- Dependencia de código propio: requiere ejecutar la implementación `custom_code` en PyTorch con `CUDA_LAUNCH_BLOCKING=1`, sin soporte declarado en runners estándar como vLLM, llama.cpp u Ollama.
- Coste de infraestructura: el repo ocupa 1.451,2 GB, lo que implica requisitos de descarga y almacenamiento considerables para un modelo de 1B.
- No se documenta plantilla de chat, tokens especiales ni formato de prompt, lo que complica la integración conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/Vxtzq/Crowd-v1.6
- Repositorio GitHub: https://github.com/Vxtzq/CrowdGPT
- Sitio del proyecto: https://crowdgpt.net
- Dataset `openbmb/Ultra-FineWeb-L3`: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset `HuggingFaceFW/fineweb`: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset `Vxtzq/CrowdGPT`: https://huggingface.co/datasets/Vxtzq/CrowdGPT
