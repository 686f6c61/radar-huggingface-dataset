# Vxtzq/Crowd-v2

## Resumen

Crowd-v2 (publicado en el repositorio como Crowd-v1.5) es un modelo de lenguaje de aproximadamente 1.007 millones de parametros desarrollado por CrowdGPT, un proyecto comunitario de entrenamiento distribuido de IA. El modelo se distribuye con pesos parcialmente entrenados: su proposito principal no es la inferencia directa, sino servir como definicion comun de arquitectura y formato de pesos que los clientes de CrowdGPT descargan para entrenar colectivamente de forma distribuida. Segun la model card, se han procesado unos 25.000 millones de tokens hasta la fecha y el entrenamiento sigue en curso.

Arquitectura transformer decoder-only de tipo denso con 24 capas, atencion con Grouped-Query Attention (16 cabezas de consulta y 4 de clave/valor), RoPE como codificacion posicional, SwiGLU en el bloque MLP y weight tying entre la capa de embedding y la de salida. Incorpora un componente adicional denominado "EngramMemory", una tabla de embeddings dispersa en CPU con 227.865 buckets y 350 millones de parametros, que actua como memoria asociativa de n-gramas (engrams) fuera del flujo principal del transformer.

El modelo es relevante en el contexto de los proyectos de entrenamiento descentralizado tipo community-distributed training: propone un formato abierto (MIT), un vocabulario amplio de 151.669 tokens y un esquema de pesos safetensors que cualquier participante puede cargar. No obstante, al estar en fase de preentrenamiento, la coherencia del texto generado es limitada y no debe evaluarse como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso con GQA, RoPE, SwiGLU y modulo EngramMemory |
| Parametros totales | 1.007.787.392 (~1B) en el transformer; ~350M adicionales en la tabla de engrams en CPU |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos en bf16: `model_bf16.safetensors` y `engram_bf16.safetensors`) |
| Idiomas soportados | "ia" (codigo ISO declarado en la model card; no se especifica que idioma natural representa) |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16) con `custom_code` para la definicion del modelo |

Otros parametros tecnicos declarados:

| Parametro | Valor |
|---|---|
| Vocabulario | 151.669 tokens |
| Dimension oculta | 1536 |
| Capas | 24 |
| Cabezas de atencion | 16 |
| Cabezas KV | 4 |
| Dimension por cabeza | 96 |
| Dimension MLP | 2560 |
| Atencion | Causal / chunked, Grouped-Query Attention |
| Codificacion posicional | RoPE (theta = 10000.0) |
| MLP | SwiGLU |
| Weight tying | Si |
| Buckets de engrams | 227.865 |
| Inicializacion | Distribucion normal, sigma = 0.02 |
| Tamano del repositorio | 517,7 GB |

## Arquitectura y entrenamiento

El transformer sigue un diseno clasico tipo Llama: bloques con LayerNorm previo a la atencion y al MLP, atencion causal con GQA (4 cabezas KV para 16 cabezas Q, factor de repeticion 4) y RoPE aplicado a consultas y claves. El MLP SwiGLU usa tres proyecciones (`w1`, `w2`, `w3`) con dimension intermedia 2560. El vocabulario de 151.669 tokens y la dimension oculta de 1536 con 24 capas encajan en el rango de los modelos de ~1B parametros con weight tying.

La innovacion destacable es el modulo `EngramMemory`: una `nn.Embedding` dispersa alojada en CPU con 227.865 buckets y dimension 1536 (unos 350M parametros) que se consulta con un hash determinista de pares de tokens consecutivos (`(prev * 1000003 + curr) % NUM_BUCKETS`). Funciona como una memoria asociativa de bigramas que complementa al transformer sin consumir VRAM de GPU, y se distribuye en un fichero safetensors separado (`engram_bf16.safetensors`). El codigo de inferencia publicado es explicito en que se trata de una version de prueba que sera deprecada en futuras versiones.

En cuanto a datos, la model card declara entrenamiento sobre `openbmb/Ultra-FineWeb-L3`, `HuggingFaceFW/fineweb` y `Vxtzq/CrowdGPT`, con 25.000 millones de tokens procesados hasta la fecha. No se documenta la composicion exacta del dataset, el uso de RLHF/DPO ni tecnicas de decodificacion especulativa. El estado declarado es "training in progress".

## Capacidades

- Generacion de texto autoregresiva basica, limitada por el estado parcial de entrenamiento.
- Modelado de lenguaje a nivel de token con un vocabulario amplio de 151.669 entradas.
- Memoria asociativa de bigramas mediante el modulo EngramMemory, que puede mejorar la coherencia local en secuencias cortas.
- Entrenamiento distribuido: el modelo esta disenado para ser descargado y entrenado colectivamente por clientes de CrowdGPT.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue mas alla del codigo "ia" declarado.
- No se documenta modo thinking, vision ni audio.
- No se documenta soporte de conversacion multi-turno estructurada, pese al tag `conversational`.

## Casos de uso

- Investigacion en entrenamiento distribuido: el caso de uso principal es servir como definicion de arquitectura y pesos para que participantes de CrowdGPT contribuyan computo al entrenamiento colectivo. El formato safetensors y el codigo de inferencia publicado facilitan la integracion en los clientes.
- Experimentacion academica con arquitecturas hibridas: el modulo EngramMemory permite estudiar el efecto de memorias asociativas de n-gramas en CPU combinadas con un transformer pequeno, sin necesidad de GPUs de gran capacidad.
- Pruebas de pipelines de preentrenamiento: util como banco de pruebas para validar infraestructura de data loading, checkpointing y sincronizacion de pesos en entornos distribuidos antes de escalar a modelos mayores.
- Reproducibilidad de arquitecturas de ~1B: al estar todos los hiperparametros documentados (dimensiones, cabezas, RoPE theta, inicializacion), sirve para replicar y comparar variantes de transformers densos con GQA.
- Desarrollo de herramientas de inferencia personalizadas: el codigo de inferencia en PyTorch puro, sin dependencia de frameworks de alto nivel, es util para quienes quieran implementar su propio runtime o adaptar el modelo a otros backends.
- Docencia sobre entrenamiento de LLMs: el modelo permite ilustrar el ciclo completo de preentrenamiento, desde la inicializacion normal hasta el estado parcial de aprendizaje, con un coste de computo asumible.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni tareas que requieran coherencia alta, dado el estado de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 2 GB para los pesos del transformer (~1B parametros a 2 bytes), mas overhead de activaciones y cache KV. La cache KV con 4 cabezas KV, dimension 96 y 2048 tokens es pequena (del orden de decenas de MB por secuencia).
- Los ~350M parametros de la tabla de engrams se alojan en CPU (embedding disperso), por lo que no consumen VRAM.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM deberia poder cargar los pesos en bf16 o fp16 (RTX 3060, RTX 4060, RTX 4090). Para entrenamiento distribuido se recomiendan A100 o H100 por ancho de banda y capacidad de sincronizacion.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 6 GB o mas.
- Opciones de despliegue: el codigo publicado es PyTorch puro con `transformers` solo para el tokenizer y `safetensors` para la carga. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al usar `custom_code` y un modulo EngramMemory no estandar, la integracion con esos frameworks requeriria trabajo adicional.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Disponibilidad |
|---|---|---|---|---|---|
| Crowd-v2 (Crowd-v1.5) | ~1B (+350M engrams) | 2048 | MIT | Preentrenamiento en curso | Hugging Face, safetensors bf16 |
| TinyLlama-1.1B | ~1.1B | 2048 | Apache 2.0 | Entrenado y afinado | Hugging Face, GGUF, multiples runtimes |
| Llama 3.2 1B | ~1.2B | 128k | Llama 3.2 Community License | Entrenado e instruido | Hugging Face, Ollama, vLLM |
| Qwen2.5-1.5B | ~1.5B | 32k | Apache 2.0 | Entrenado e instruido | Hugging Face, GGUF, vLLM |

Crowd-v2 se diferencia de estas alternativas por su proposito (entrenamiento distribuido comunitario) y por el modulo EngramMemory, pero se encuentra en una fase mucho mas temprana: no hay benchmarks publicados y la coherencia del texto es limitada. TinyLlama, Llama 3.2 1B y Qwen2.5-1.5B son opciones maduras para inferencia en produccion con contextos mayores y soporte amplio de runtimes.

## Limitaciones y advertencias

- Modelo en fase de preentrenamiento: la model card advierte explicitamente que los pesos contienen solo conocimiento parcial del lenguaje y que no debe esperarse texto coherente.
- Riesgo alto de alucinacion y de generacion de texto incoherente o repetitivo.
- Contexto limitado a 2048 tokens, inferior al de modelos comparables de su categoria.
- Idioma declarado como "ia", sin documentacion sobre que lengua natural cubre ni sobre calidad multilingue.
- Sin datos de sesgos: no se documenta evaluacion de sesgo, toxicidad ni alineacion.
- Sin RLHF/DPO documentado: no hay garantia de comportamiento alineado ni de rechazo de peticiones daninas.
- El codigo de inferencia publicado se declara como de prueba y sera deprecado; puede requerir ajustes y no es estable para produccion.
- La dependencia de `custom_code` y del modulo EngramMemory limita la compatibilidad con runtimes estandar (vLLM, llama.cpp, TGI).
- El repositorio ocupa 517,7 GB, lo que puede encarecer la descarga y el almacenamiento en comparacion con el tamano efectivo de los pesos.
- La licencia MIT permite uso comercial, pero el estado del modelo hace desaconsejable su uso en produccion sin un entrenamiento adicional.
- Discrepancia entre el nombre del repositorio (Crowd-v2) y el de la model card (Crowd-v1.5), lo que puede generar confusion en la trazabilidad de versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vxtzq/Crowd-v2
- Repositorio GitHub de CrowdGPT: https://github.com/Vxtzq/CrowdGPT
- Sitio web de CrowdGPT: https://crowdgpt.net
- Dataset openbmb/Ultra-FineWeb-L3: https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3
- Dataset HuggingFaceFW/fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset Vxtzq/CrowdGPT: https://huggingface.co/datasets/Vxtzq/CrowdGPT
