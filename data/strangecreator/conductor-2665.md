# strangecreator/Conductor-2665

## Resumen
Conductor-2665 es un fine-tune directo de Qwen4-35B-A3B, un modelo mixtura de expertos (MoE) multimodal desarrollado por el usuario strangecreator. El modelo se obtiene mediante ajuste fino con steering de activaciones basado en preferencias sobre los pesos originales de Qwen4, modificando las capas 14 a 27 del backbone. Conserva la naturaleza multimodal image-text-to-text y la arquitectura MoE del modelo base.

Con 56.823.261.843 parametros almacenados en pesos (formato BF16, 113,7 GB en el repositorio), el modelo esta orientado a tareas de razonamiento complejo, matematicas y programacion en Python, asi como busqueda y recuperacion de memoria. Su relevancia radica en que mejora ligeramente las metricas del Qwen4 original en varios regimenes de esfuerzo de razonamiento, con la ventaja de distribuirse tambien en cuantizaciones GGUF y MLX para hardware de consumo y Apple Silicon.

El repositorio ofrece builds empaquetados para distintos entornos: BF16 original para Transformers y vLLM, MLX en 8 y 4 bits, y GGUF en Q8_0 y Q4_K_M con un proyector de vision compartido en F16 (0,90 GB). La licencia es Apache 2.0.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) multimodal image-text-to-text, basada en Qwen4 |
| Parametros totales | 56.823.261.843 (pesos completos en el Hub) |
| Parametros activos | no disponible (el nombre del base sugiere 3B activos, no confirmado) |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en la model card) |
| Tipos de cuantizacion | BF16, MLX 8-bit, MLX 4-bit, GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16/MLX), GGUF |
| Proyector de vision | GGUF F16 compartido (0,90 GB) para los builds GGUF |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento
Conductor-2665 parte de Qwen4-35B-A3B, un transformer MoE multimodal. El proceso de ajuste fino descrito en la model card consiste en "steering de activaciones basado en preferencias", aplicado especificamente sobre las capas 14 a 27 (de las 28 que indica la imagen del cabezal). No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; la informacion disponible indica unicamente el metodo (activation steering) y las capas editadas.

El modelo conserva la compatibilidad con el ecosistema Qwen4, incluida la modalidad de razonamiento configurable con niveles `off`, `low`, `high` y `xhigh`, el parser de razonamiento y la eleccion automatica de tool calls de vLLM, y una "tabla de consulta de n-gramas" que puede residir en memoria host mediante `--engram-config '{"cpu_offload":true}'`. Para inferencia multimodal con GGUF se requiere emparejar el modelo con el proyector de vision F16.

## Capacidades
- Generacion de texto y razonamiento complejo con niveles de esfuerzo configurables (off, low, high, xhigh).
- Razonamiento matematico avanzado, evaluado en AIME 2024 y 2025.
- Generacion y resolucion de problemas de programacion en Python (LiveCodeBench Lite).
- Capacidades multimodales image-text-to-text (requiere proyector de vision en builds GGUF).
- Soporte de tool calling y tool choice automatico en vLLM (parser qwen4).
- Agentes de busqueda y recuperacion de memoria (evaluado en BrowseComp-Plus y BFCL).
- Capacidad de sesiones precargadas y recuperacion de informacion de corpus indexados.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso
- Razonamiento matematico asistido: el modelo alcanza 90,00% en AIME a esfuerzo high y 88,33% a low, lo que lo hace util para pipelines de verificacion de problemas matematicos en entornos educativos o de investigacion.
- Generacion de codigo en produccion: con soporte de tool calling y parser qwen4 en vLLM, puede integrarse en agentes de auto-reparacion de codigo que editan repositorios y ejecutan tests.
- Agentes de busqueda documental: el rendimiento de 34,53% en BrowseComp-Plus (esfuerzo off, 6 rondas) lo hace adecuado para agentes que consultan indices BM25 sobre corpus locales como el de 100.195 documentos usado en la evaluacion.
- Asistentes con razonamiento multi-turno: los cuatro niveles de esfuerzo permiten ajustar la latencia y el presupuesto de tokens segun la dificultad de la tarea, desde consultas rapidas hasta tareas de xhigh.
- Analisis de imagenes con preguntas en texto: el pipeline image-text-to-text y el proyector F16 permiten clasificacion y extraccion de informacion de capturas o documentos escaneados.
- Despliegue en Apple Silicon: los builds MLX 4-bit (35,27 GB) y 8-bit (60,33 GB) permiten ejecutar localmente el modelo en Macs con memoria unificada suficiente para trabajo offline.
- Entornos con recursos limitados: el GGUF Q4_K_M (37,11 GB) con el proyector F16 (0,90 GB) permite ejecutar inferencia en GPU de consumo de gama alta con llama.cpp.

## Benchmarks y rendimiento
Los datos de la model card comparan Conductor-2665 BF16 con Qwen4 original. Las columnas de esfuerzo corresponden a los niveles de razonamiento. En negrita se muestran los valores medidos de Conductor.

| Benchmark | Protocolo | Items | Esfuerzo | max_tokens | Qwen4 | Conductor BF16 |
|---|---|---:|---|---:|---:|---:|
| AIME 2024 + 2025 | Entero, 30 por año | 60 | off | 32.768 | 55,00% | **63,33%** |
| AIME 2024 + 2025 | Entero, 30 por año | 60 | low | 32.768 | 83,33% | **88,33%** |
| AIME 2024 + 2025 | Entero, 30 por año | 60 | high | 32.768 | 88,33% | **90,00%** |
| AIME 2024 + 2025 | Entero, 30 por año | 60 | xhigh | 32.768 | **88,33%** | 83,33% |
| LiveCodeBench Lite | Hard sample, Python pass@1 | 32 | off | 32.768 | 9,38% | **12,50%** |
| LiveCodeBench Lite | Hard sample, Python pass@1 | 32 | low | 32.768 | 25,00% | **28,12%** |
| LiveCodeBench Lite | Hard sample, Python pass@1 | 32 | high | 32.768 | 21,88% | **25,00%** |
| LiveCodeBench Lite | Hard sample, Python pass@1 | 32 | xhigh | 32.768 | 18,75% | **25,00%** |
| LiveCodeBench Lite | Hard test5–6, Python pass@1 | 154 | low | 32.768 | **30,52%** | 24,68% |
| BrowseComp-Plus | Shard 1, BM25, 6 rondas | 139 | off | 6.144 | 31,65% | **34,53%** |
| BrowseComp-Plus | Shard 1, BM25, 6 rondas | 139 | low | 6.144 | 33,09% | **35,25%** |

Notas de protocolo: en LiveCodeBench Lite, los 32 problemas forman parte del subconjunto de 154 problemas dificiles; a esfuerzo xhigh, Qwen4 alcanzo el limite de tokens en 23 de 32 problemas y Conductor en 21. En BrowseComp-Plus, con esfuerzo xhigh, Qwen4 finalizo 59 de 139 respuestas y Conductor 68; los intentos incompletos cuentan como fallo. La evaluacion de BrowseComp-Plus uso el juez Qwen3-32B y un indice local de 100.195 documentos.

## Requisitos de hardware
- VRAM estimada en BF16: 113,65 GB de pesos, lo que exige multiples GPU o aceleradores con memoria agregada suficiente (por ejemplo, 2 x 80 GB o 4 x 48 GB).
- VRAM estimada en GGUF Q8_0: 59,51 GB, mas 0,90 GB del proyector F16; requiere GPU de 80 GB o reparto entre dos GPU.
- VRAM estimada en GGUF Q4_K_M: 37,11 GB, mas 0,90 GB del proyector; viable en una GPU de 48 GB o en RTX 4090/5090 con offload parcial en CPU.
- MLX 8-bit: 60,33 GB, adecuado para Mac con memoria unificada de 64 GB o superior.
- MLX 4-bit: 35,27 GB, adecuado para Mac con memoria unificada de 36 GB o superior.
- GPU recomendadas: para BF16 conviene H100/A100 de 80 GB o configuraciones multi-GPU; para cuantizaciones GGUF, RTX 4090 (24 GB) con offload parcial o GPU de 48 GB.
- Motores de despliegue: vLLM (recomendado para CUDA), Transformers, llama.cpp (GGUF) y MLX para Apple Silicon.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Conductor-2665 | 56.823.261.843 totales; activos no disponibles | 32.768 | AIME xhigh/high 88,33%/90,00%; LCB hard low 28,12% | Apache 2.0 | HF, GGUF, MLX |
| Qwen4-35B-A3B | no disponible | 32.768 | AIME xhigh 88,33%; LCB hard low 30,52% | no disponible | HF (modelo base) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; la model card no documenta analisis de sesgo ni evaluaciones de toxicidad.
- Riesgo de alucinacion: el modelo puede generar respuestas incorrectas en tareas de programacion, donde LiveCodeBench Lite registra 24,68% a 30,52% en problemas dificiles, lo que implica riesgo de codigo incorrecto en produccion.
- En el regimen de esfuerzo xhigh, Conductor rinde por debajo de Qwen4 en AIME (83,33% frente a 88,33%) y alcanza el limite de tokens en 21 de 32 problemas de codigo, lo que puede provocar respuestas truncadas.
- El repositorio original ocupa 113,7 GB; el despliegue completo en BF16 requiere hardware especializado.
- La informacion sobre idiomas soportados no esta disponible en el Hub ni en la model card.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base Qwen4-35B-A3B, no detalladas en esta ficha.
- El proyector de vision F16 (0,90 GB) es imprescindible para uso multimodal con GGUF; sin el, las capacidades de imagen no funcionan.
- El despliegue en vLLM requiere una version compatible con Qwen4, parser qwen4 y tokenizer en modo qwen4; versiones incompatibles pueden generar errores de formato.
- El modelo ha recibido 133 descargas y 2 likes desde su creacion el 28 de diciembre de 2026; la validacion comunitaria es limitada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/strangecreator/Conductor-2665
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Recetas vLLM para Qwen4: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Build MLX 8-bit: https://huggingface.co/strangecreator/Conductor-2665-MLX-8bit
- Build MLX 4-bit: https://huggingface.co/strangecreator/Conductor-2665-MLX-4bit
- Build GGUF (Q8_0 y Q4_K_M): https://huggingface.co/strangecreator/Conductor-2665-GGUF
- Proyector de vision F16: https://huggingface.co/strangecreator/Conductor-2665-GGUF/blob/main/mmproj-Conductor-2665-F16.gguf
- Dataset AIME 2024: https://huggingface.co/datasets/HuggingFaceH4/aime_2024
- Dataset AIME 2025: https://huggingface.co/datasets/math-ai/aime25
- Dataset LiveCodeBench Lite: https://huggingface.co/datasets/livecodebench/code_generation_lite/tree/0fe84c3912ea0c4d4a78037083943e8f0c4dd505
- Dataset BrowseComp-Plus: https://huggingface.co/datasets/Tevatron/browsecomp-plus/tree/144cff8e35b5eaef7e526346aa60774a9deb941f
- Corpus BrowseComp-Plus: https://huggingface.co/datasets/Tevatron/browsecomp-plus-corpus/tree/b27b02bc3e45511b8b82a13e6f90ce761df726f6
- Juez Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
