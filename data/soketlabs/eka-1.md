# soketlabs/EKA-1

## Resumen

EKA-1 es un modelo de lenguaje de tipo texto especializado en matematicas, codigo y razonamiento (MCR, por sus siglas en ingles), desarrollado por Soket Labs en el marco del Project EKA y financiado por la IndiaAI Mission. Se distribuye con licencia Apache 2.0 y esta disponible en Hugging Face. Con 26.300 millones de parametros totales y 3.600 millones activos por token, es un modelo MoE hibrido que combina capas Mamba-2, capas de mezcla de expertos latente (Latent MoE) y capas de atencion multi-latente (MLA) bajo una arquitectura propia denominada RASLNet.

La propuesta central del modelo es ofrecer la capacidad de un modelo grande con el coste de inferencia de uno mucho mas pequeno en contextos largos. Emplea una ventana de contexto de 65.536 tokens y, segun el autor, su ventaja de velocidad frente a modelos de tamano similar crece a medida que aumenta la longitud del contexto, gracias a que la mayoria de sus capas son bloques Mamba-2 con estado de tamano fijo.

El modelo incorpora un tokenizador Unigram con vocabulario de 256.000 entradas, disenado para lenguas morfologicamente ricas como las indias y las del Sur Global, donde las palabras se forman por inflexion, aglutinacion, composicion y sandhi. El modelo se entreno con 8,93 billones de tokens en total, repartidos entre preentrenamiento, mid-training, annealing y SFT. Es relevante ahora por su enfoque hibrido SSM-atencion-MoE y por su orientacion explicita a lenguas con poca representacion en los grandes corpus de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RASLNet (Recursive Attentive Sparse Latent Network): hibrida con capas Mamba-2, Latent MoE y Multi-Latent Attention (MLA) |
| Parametros totales | 26.300.483.392 (26,3 B) |
| Parametros activos | 3,6 B por token |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en BF16; no se detallan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (el autor menciona enfasis en lenguas indias y del Sur Global, sin listado concreto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, con `trust_remote_code`; soporte para vLLM y llama.cpp) |

## Arquitectura y entrenamiento

RASLNet es una arquitectura de decodificador causal de 52 capas que intercala tres tipos de bloque: 23 capas Mamba-2, 23 capas Latent MoE y 6 capas con atencion multi-latente (MLA). Cada capa contiene un unico bloque primario con pre-normalizacion y conexion residual. El orden de capas es `MEMEM*EMEMEM*EMEMEM*EMEMEM*EMEMEM*EMEMEMEM*EMEMEMEME`, donde `M` es un mezclador Mamba-2, `E` un bloque feed-forward MoE latente y `*` un bloque de atencion MLA. El tamano oculto es 2.688, la activacion es SiLU y la precision de entrenamiento e inferencia es BF16, con embeddings y cabecera LM no atados.

La configuracion Mamba-2 usa dimension de estado 128, dimension de cabeza 64, 8 grupos, 64 cabezas y kernel de convolucion 4. El bloque MoE latente tiene 128 expertos, tamano intermedio de experto 1.856, tamano latente 1.344, top-k de 6 expertos activados por token y un experto compartido con tamano intermedio 3.712. La parte MLA usa 32 cabezas de atencion, rango LoRA de query 512, rango LoRA de clave-valor 256, dimension de cabeza query-key 128 y dimension de RoPE 64. Ademas, incorpora prediccion multi-token (MTP) con 1 capa y factor de escalado de perdida 0,1.

El entrenamiento se estructuro en tres fases: 6,52 billones de tokens de preentrenamiento, 629.990 millones de tokens de mid-training y annealing (7,15 billones combinados) y 1,78 billones de tokens de SFT, para un total de 8,93 billones de tokens. El tokenizador es un Unigram de 256.000 entradas orientado a segmentar palabras por morfemas en lenguas aglutinantes. La model card no detalla el uso de RLHF o DPO, ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (`apply_chat_template`).
- Razonamiento matematico, generacion de codigo y tareas de razonamiento general, segun la orientacion MCR declarada por el autor.
- Procesamiento de contextos largos de hasta 65.536 tokens, con coste de inferencia que crece menos que en modelos densos equivalentes gracias a las capas Mamba-2.
- Prediccion multi-token (MTP) integrada en la arquitectura, orientada a acelerar la decodificacion.
- Tokenizacion optimizada para lenguas morfologicamente ricas (indias y del Sur Global).
- Soporte de inferencia en transformers con `trust_remote_code`, en vLLM mediante un hotpatch oficial y en llama.cpp segun las etiquetas del repositorio.
- Soporte de tool calling, function calling y comportamiento agentico: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de varios pasos y explicar el procedimiento, aprovechando su orientacion MCR y su contexto de 65.536 tokens para mantener el enunciado y los pasos intermedios en una sola ventana.
- Generacion y revision de codigo: adecuado para completar funciones, explicar fragmentos y proponer refactorizaciones; su naturaleza MoE con 3,6 B de parametros activos reduce el coste por token frente a modelos densos de 26 B.
- Analisis de documentos largos: informes, articulos o expedientes de decenas de miles de tokens pueden procesarse en una unica pasada, algo viable por la ventana de 64K y por el estado fijo de las capas Mamba-2.
- Procesamiento de lenguas indias y del Sur Global: el tokenizador Unigram de 256.000 entradas segmenta por morfemas, lo que mejora la representacion de textos en hindi, tamil, telugu u otras lenguas aglutinantes frente a tokenizadores genericos.
- Despliegue en infraestructura limitada: con 3,6 B de parametros activos por token, el modelo puede servirse en GPUs de gama alta consumer o en un nodo con una sola GPU profesional, reduciendo el coste frente a un denso de 26 B.
- Chatbot de dominio tecnico: conversaciones multi-turno sobre matematicas, programacion o ingenieria, manteniendo el historial dentro de la ventana de contexto.
- Servicio de inferencia de alto rendimiento: con soporte para vLLM (mediante hotpatch) y llama.cpp, puede integrarse en pipelines de produccion con decodificacion especulativa basada en MTP.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 52,6 GB solo para los pesos (el repositorio ocupa 52,6 GB), mas overhead de activaciones y cache KV; en la practica requiere una GPU de 80 GB (A100, H100) o varias GPUs con tensor parallelism.
- Cuantizacion: no se publican pesos GGUF oficiales en la informacion disponible; con cuantizacion de 8 bits los pesos rondarian los 26 GB y con 4 bits unos 13-14 GB, lo que permitiria ejecucion en GPUs consumer de 24 GB (RTX 3090, RTX 4090) si se generan dichos pesos.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16; RTX 4090 o RTX 3090 solo con cuantizacion.
- Opciones de despliegue: transformers con `trust_remote_code`, vLLM (soporte nativo en curso; mientras tanto, hotpatch oficial con vLLM 0.31.0 y `--max-model-len 65536`) y llama.cpp segun las etiquetas del repositorio.
- Latencia y throughput: no disponibles. El autor afirma que la ventaja de velocidad frente a modelos de tamano similar crece con la longitud del contexto, pero no publica cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EKA-1 | 26,3 B / 3,6 B | 65.536 | Hibrida Mamba-2 + Latent MoE + MLA | Apache 2.0 | Hugging Face, vLLM (hotpatch), llama.cpp |
| Qwen3-30B-A3B | 30 B / 3 B (aproximado) | no disponible en esta ficha | MoE transformer | Apache 2.0 | Hugging Face, vLLM, llama.cpp |
| Mixtral 8x7B | 46,7 B / 12,9 B | 32.768 | MoE transformer | Apache 2.0 | Hugging Face, vLLM, llama.cpp |
| Jamba-1.5 Mini | 52 B / 12 B | 256.000 | Hibrida Mamba + atencion + MoE | Apache 2.0 | Hugging Face |

La comparativa con Qwen3-30B-A3B y Jamba-1.5 Mini se ofrece como referencia de categoria (modelos MoE o hibridos de tamano comparable); los datos de rendimiento de EKA-1 no estan publicados, por lo que no es posible una comparacion cuantitativa.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks, por lo que el rendimiento real en matematicas, codigo y razonamiento no puede verificarse de forma independiente.
- La model card no detalla la composicion del dataset de entrenamiento ni el uso de RLHF o DPO; se desconoce el grado de alineacion y de filtrado de datos.
- Riesgo de alucinacion: inherente a los modelos generativos; no hay evaluaciones publicadas de fidelidad factual.
- Idiomas: aunque el autor destaca el diseno para lenguas indias y del Sur Global, no se publica un listado concreto de idiomas soportados ni evaluaciones por idioma.
- El soporte nativo en vLLM esta en curso; hasta su integracion requiere aplicar un hotpatch y una version concreta de vLLM (0.31.0), lo que anade complejidad operativa.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor en el entorno de inferencia; conviene auditar dicho codigo antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero no se ofrece garantia ni indemnizacion por parte del autor.
- El modelo es exclusivamente de texto; no soporta vision ni audio.
- No se dispone de informacion sobre sesgos conocidos ni sobre evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/soketlabs/EKA-1
- Web del proyecto: https://soket.ai/project-eka
- Acceso anticipado a futuras versiones: https://soket.ai/early-access
- Repositorio de vLLM (para el hotpatch): https://github.com/vllm-project/vllm
