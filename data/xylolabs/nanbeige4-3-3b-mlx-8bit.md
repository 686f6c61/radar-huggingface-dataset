# Xylolabs/Nanbeige4.3-3B-MLX-8bit

## Resumen

Nanbeige4.3-3B-MLX-8bit es una cuantizacion en 8 bits para MLX del modelo Nanbeige4.3-3B, publicada por Xylolabs. El modelo original, desarrollado por Nanbeige, es un modelo compacto orientado a tareas agenticas construido sobre Nanbeige4.2-3B mediante una arquitectura Looped Transformer con 3B parametros no de embedding. Cubre codigo, uso de herramientas, trabajo de oficina profesional, investigacion profunda y razonamiento, y segun su model card supera a todas las baselines de hasta 4B parametros y lidera el conjunto frente a modelos de 9B y 15B.

Esta version concreta es una conversion a formato MLX cuantizada con OBS (segun la model card), pensada para ejecutarse con `mlx-lm` en hardware Apple Silicon y, segun las pruebas del autor, tambien con MLX CUDA. El repositorio ocupa 4,4 GB y contiene un unico `model.safetensors` de 4.399.463.360 bytes con 8,441 bits por peso, lo que ofrece una fidelidad muy alta respecto a BF16 (KL media de 0,005864 y top-1 del 97,12% en held-out).

La relevancia de esta ficha radica en que combina un modelo base pequeno pero con capacidades agenticas declaradas, una licencia permisiva Apache 2.0 y una cuantizacion de 8 bits que preserva casi intacta la distribucion del modelo original, lo que la hace atractiva para despliegues locales en Mac con requisitos de calidad altos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (segun model card del modelo base) |
| Parametros totales | 3B no de embedding (dato del modelo base; el recuento del repo no esta verificado) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el autor ofrece tambien 6 bits, 4 bits, GGUF y NVFP4 en repos separados |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), un unico archivo de 4,4 GB |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura Looped Transformer con 3B parametros no de embedding, construida sobre Nanbeige4.2-3B. Segun la model card, el entrenamiento introduce On-Policy Distillation (OPD) desde el modelo mayor Nanbeige4.3-33B, aplicada entre la fase de SFT y la de RL. Esta destilacion combina alineamiento denso a nivel de token con ponderacion de recompensa a nivel de respuesta, y centra la curacion de datos en turnos criticos y propensos a error donde el profesor destaca y el estudiante aun falla, con el objetivo de cerrar la brecha de capacidad entre escalas antes del refinamiento por RL.

La model card menciona tambien un modo Non-Thinking rapido para flujos de trabajo locales con baja latencia. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni los detalles del proceso de RLHF/DPO mas alla de la mencion a RL.

En cuanto a esta cuantizacion, Xylolabs convierte los pesos a MLX y los cuantiza con OBS. La model card indica que los pesos, tokenizer y config del modelo upstream (revision 3c941ac5) son identicos byte a byte a la revision e46ac262 usada para la calibracion. El archivo unico almacena 8,441 bits por peso, lo que refleja metadatos y escalas de cuantizacion junto a los pesos de 8 bits.

## Capacidades

- Generacion de texto y razonamiento general, incluyendo un modo Non-Thinking rapido y, presumiblemente, un modo de razonamiento extendido (la model card menciona etiquetas think en el contexto del modelo base).
- Codigo: el modelo base declara cobertura de tareas de programacion y se evalua en benchmarks de coding.
- Uso de herramientas (tool calling / function calling): capacidad central del modelo, que se presenta como "agentic model".
- Trabajo de oficina profesional y tareas de productividad.
- Investigacion profunda (deep research) y razonamiento multi-paso.
- Generalizacion entre distintos "agent harnesses" (entornos de agente), segun la model card.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Agentes de codigo en local: el modelo puede integrarse en un harness de agente que ejecute herramientas (lectura de archivos, ejecucion de tests, parches) gracias a su soporte declarado de tool calling y su entrenamiento agentico, con la ventaja de correr en un Mac con MLX.
- Asistente de oficina y productividad: redaccion de correos, resumenes de documentos y generacion de informes estructurados, aprovechando el enfasis del modelo base en "professional office work".
- Automatizacion de flujos de investigacion: busqueda iterativa, sintesis de fuentes y generacion de informes multi-paso en pipelines de deep research, donde el razonamiento multi-turno y el uso de herramientas son necesarios.
- Prototipado rapido en Apple Silicon: desarrolladores que quieran validar un agente o un chatbot sin GPU dedicada pueden usar `mlx-lm` con este checkpoint de 8 bits, que ocupa 4,4 GB y preserva el 97,12% de top-1 frente a BF16.
- Evaluacion de calidad de cuantizaciones: equipos que comparan 4, 6 y 8 bits pueden usar los repositorios del autor (con metricas KL y top-1 publicadas) para decidir el equilibrio entre tamano y fidelidad en sus propios pipelines.
- Despliegue en entornos con MLX CUDA: la model card reporta pruebas en H200 con MLX CUDA, por lo que el checkpoint puede servir para inferencia en servidores NVIDIA mediante esa ruta, aunque con menor madurez que vLLM o TGI.
- Chat local con baja latencia: el modo Non-Thinking del modelo base lo hace adecuado para asistentes conversacionales que priorizan tiempo de respuesta sobre razonamiento profundo.

## Benchmarks y rendimiento

La model card de esta cuantizacion publica metricas de fidelidad frente a BF16 medidas en NVIDIA H200 con MLX CUDA (mlx 0.32.5, mlx-lm), no benchmarks de capacidad del modelo. Se reproducen a continuacion:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL media | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 8-bit (este repo) | 4,40 GB | 0,008645 | 97,07% | 0,002017 | 97,74% | 0,006929 | 97,12% | 0,005864 | 25/33 + 6/7 |
| MLX 6-bit | 3,39 GB | 0,027166 | 94,32% | 0,012319 | 96,18% | 0,030699 | 93,68% | 0,023394 | 24/33 + 5/7 |
| MLX 4-bit | 2,49 GB | 0,178019 | 84,17% | 0,106447 | 87,32% | 0,204412 | 82,04% | 0,162959 | 26/33 + 6/7 |

La model card del modelo base menciona que supera a todas las baselines de hasta 4B en 41 benchmarks y lidera frente a modelos de 9B y 15B, pero no se incluyen en la informacion proporcionada los resultados numericos por benchmark (MMLU, HumanEval, GSM8K, etc.). Por tanto, no se presentan cifras de capacidad del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint de 8 bits ocupa 4,4 GB en disco; en memoria se necesita espacio para pesos, KV cache y overhead de MLX. Como referencia practica, un equipo con 8-16 GB de memoria unificada deberia poder cargarlo, aunque la cifra exacta no esta publicada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 en sus variantes con suficiente memoria unificada) para la ruta MLX nativa; la model card reporta pruebas en NVIDIA H200 mediante MLX CUDA.
- Cabe en GPU de consumo: si, en Mac con memoria unificada suficiente; en GPUs NVIDIA consumer la ruta MLX CUDA es menos habitual y no hay datos publicados de compatibilidad.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), y los formatos alternativos del autor (GGUF para llama.cpp/Ollama, NVFP4 para NVIDIA) en repos separados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-MLX-8bit (este) | 3B no de embedding | no disponible | apache-2.0 | MLX safetensors, 4,4 GB | Cuantizacion 8-bit con KL media 0,005864 frente a BF16 |
| Nanbeige4.3-3B-MLX-6bit | 3B no de embedding | no disponible | apache-2.0 | MLX safetensors, 3,39 GB | Menor tamano, top-1 en held-out 93,68% |
| Nanbeige4.3-3B-MLX-4bit | 3B no de embedding | no disponible | apache-2.0 | MLX safetensors, 2,49 GB | Mayor compresion, top-1 en held-out 82,04% |
| Nanbeige4.3-33B (profesor) | 33B | no disponible | no disponible en la informacion | no disponible | Modelo mayor usado para On-Policy Distillation |

No se dispone de datos de benchmarks de capacidad que permitan comparar de forma cuantitativa con modelos de otras familias (por ejemplo, Qwen o Llama de tamano similar); la informacion proporcionada solo permite comparar entre las distintas cuantizaciones del mismo modelo.

## Limitaciones y advertencias

- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano del modelo ni la VRAM a partir de el.
- No se han publicado datos de sesgos, toxicidad ni evaluaciones de seguridad en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones especificas publicadas para este checkpoint.
- La longitud de contexto e idiomas soportados no estan documentados en la informacion proporcionada, lo que limita la planificacion de despliegues con ventanas largas o requisitos multilingues.
- La licencia Apache 2.0 permite uso comercial, pero debe revisarse el archivo LICENSE y NOTICE del repositorio, ya que la cuantizacion es un trabajo derivado de Xylolabs.
- La ruta MLX CUDA esta menos madura que otros runtimes (vLLM, TGI, llama.cpp); para produccion en NVIDIA conviene valorar el formato NVFP4 o GGUF del mismo autor.
- Las metricas de fidelidad publicadas se midieron en H200 con una version concreta de MLX; el comportamiento en Apple Silicon puede diferir.
- El modelo base se presenta como agentico y su rendimiento depende en gran medida del harness de agente utilizado; no hay garantias de generalizacion a todos los entornos.

## Enlaces

- Repositorio de esta cuantizacion: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-8bit
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revision upstream usada: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/3c941ac514081ebd081626c3cdb8b5c8b89eb6ac
- Modelo predecesor: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Cuantizacion MLX 6-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-6bit
- Cuantizacion MLX 4-bit: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-MLX-4bit
- Cuantizacion GGUF: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-GGUF
- Cuantizacion NVFP4: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-NVFP4
- Organizacion Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organizacion Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Discord de Nanbeige: https://discord.gg/H6pNjbt8Ad
- Twitter/X de Nanbeige: https://x.com/nanbeige
