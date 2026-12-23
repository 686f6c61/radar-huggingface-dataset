# PeterPetir/Qwen4-35B-A3B-DeepSeek-v4.1-Flash-DPO-Q4KM-GGUF

## Resumen

Qwen4-35B-A3B-DeepSeek-v4.1-Flash-DPO-Q4KM-GGUF es una cuantizacion GGUF en formato Q4_K_M (33,59 GiB) de un ajuste fino derivado de Qwen/Qwen4-35B-A3B, un modelo de arquitectura Mixture-of-Experts (MoE) con 35B parametros totales y 3B parametros activos. El ajuste combina destilacion de conocimiento a partir de 1.408 filas doradas generadas con deepseek-v4.1-flash, QLoRA y DPO (Direct Preference Optimization), y ha sido publicado por el usuario PeterPetir.

El objetivo declarado del ajuste es un comportamiento "reasoning-first": respuestas mas concisas, con un formato consistente de pasos de razonamiento seguidos de la respuesta final, y sin fugas de etiquetas think ni bucles. Segun la model card, el modelo mantiene la precision del base (10/10 en un conjunto privado de 10 preguntas) mientras reduce un 38,5% los tokens de respuesta y acelera la finalizacion 1,6x en A100-40GB.

Su relevancia practica es que ofrece un artefacto GGUF autonomo, ejecutable directamente con llama.cpp u Ollama sin Python ni PEFT, sobre un modelo base MoE con licencia Apache 2.0. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que se trata de una publicacion reciente y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con modulos n-gram/MTP segun la model card |
| Parametros totales | 35B (segun el nombre del modelo; no verificado) |
| Parametros activos | 3B (segun el nombre del modelo; no verificado) |
| Longitud de contexto | No disponible en la model card (el ejemplo de llama-server usa --ctx-size 8192) |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repo) |
| Idiomas soportados | Indonesio (id) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico Q4_K_M, 33,59 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 35B parametros totales y 3B activos por token. La model card menciona que el archivo GGUF incluye modulos n-gram/MTP propios de la arquitectura del base, lo que explica que el Q4_K_M pese 33,59 GiB. No se proporcionan detalles sobre el numero de capas, dimensiones ocultas, numero de expertos ni mecanismo de atencion.

El ajuste se realizo en tres fases segun la model card: destilacion de conocimiento sobre 1.408 filas doradas generadas con deepseek-v4.1-flash, QLoRA sobre 20 de 20 matrices LoRA (merge completo) y una fase final de DPO. El autor indica explicitamente que parte de Qwen4-35B-A3B estandar, no de una version uncensored o abliterated, y que no se aplico NKC. El adaptador LoRA original (4,1 MB) esta publicado por separado. No se especifican hiperparametros, tasas de aprendizaje, numero de epocas ni composicion detallada del dataset.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles.
- Razonamiento en modo "reasoning-first": la model card describe un formato consistente de pasos de razonamiento seguidos de respuesta final, con cero fugas de etiquetas think y cero bucles en las pruebas del autor.
- Reduccion de verbosidad: segun la model card, un 38,5% menos de tokens de respuesta frente al base en el conjunto de prueba privado.
- Capacidad de codigo y matematicas: no documentada de forma especifica; el conjunto de evaluacion son 10 preguntas no descritas.
- Tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado; el formato de pasos sugiere cierta estructura, pero no hay evidencia de integracion con frameworks de agentes.
- Capacidades multilingues: limitadas a indonesio e ingles segun los metadatos.
- Capacidades especiales (vision, audio, thinking mode explicito): no disponibles.

## Casos de uso

- Asistente conversacional en indonesio e ingles: el modelo esta ajustado para respuestas concisas y estructuradas, lo que reduce coste de tokens en produccion frente al base. Adecuado para chatbots de soporte en esos dos idiomas con hardware de 48-64 GB de RAM o 40-48 GB de VRAM.
- Razonamiento con presupuesto de tokens ajustado: la reduccion del 38,5% en tokens de respuesta y el 1,6x de aceleracion en finalizacion lo hacen util en entornos donde la latencia y el coste por consulta son criticos.
- Despliegue local en estaciones de trabajo con GPU dual: el formato GGUF Q4_K_M permite ejecutarlo con llama.cpp u Ollama en configuraciones de doble RTX 3090/4090 o A6000, sin dependencias de Python.
- Prototipado de pipelines de razonamiento estructurado: el formato de pasos de razonamiento seguido de respuesta final facilita el parseo de salidas en aplicaciones que necesitan separar el razonamiento de la respuesta.
- Evaluacion comparativa de tecnicas de destilacion y DPO: el autor publica notebook, scripts de benchmark y PoC en GitHub, por lo que el modelo sirve como caso reproducible para investigar el efecto de DPO sobre modelos MoE.
- Fine-tuning posterior: al estar bajo Apache 2.0 y derivar de un base abierto, puede usarse como punto de partida para nuevos ajustes con QLoRA en dominios especificos.
- Educacion e investigacion en eficiencia de inferencia: la comparativa BEFORE/AFTER del autor es un ejemplo documentado de como el DPO afecta a la verbosidad de un modelo MoE.

## Benchmarks y rendimiento

La model card reporta una evaluacion head-to-head privada en NVIDIA A100-SXM4-40GB, Bfloat16, max_new_tokens=180, do_sample=False, sobre 10 preguntas identicas (incluyendo 3 de holdout):

| Metrica | Base Qwen4-35B-A3B | DeepSeek v4.1 Flash + DPO | Cambio |
|---|---:|---:|---|
| Aciertos (10 preguntas, 3 holdout) | 10/10 | 10/10 | 0% |
| Tokens totales de respuesta | 1.131 (2 truncadas a 180) | 696 (10/10 completas) | -38,5% |
| Tiempo preguntas 2-10 | 333,1 s | 206,9 s | 1,6x mas rapido |
| Fugas de etiquetas think, LaTeX o bucles | Presentes, con emojis | 0 | Eliminadas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores proceden de un conjunto privado de 10 preguntas no descrito, por lo que no son comparables con evaluaciones publicas.

## Requisitos de hardware

- VRAM/RAM: la model card indica minimo 48-64 GB de RAM (CPU-only o Apple Silicon con memoria unificada) o 40-48 GB de VRAM en GPU.
- GPU recomendadas: A100 40/80GB, A6000, configuraciones de doble RTX 3090 o doble RTX 4090.
- Consumer GPU: no cabe en una unica RTX 4090 (24 GB) ni en GPUs de 16 GB; requiere reparto entre dos GPUs o descarga a memoria del sistema.
- Despliegue: llama.cpp (llama-server con --flash-attn on y cache KV en q8_0), Ollama mediante Modelfile incluido en el repo. No se documenta soporte para vLLM ni TGI en la model card.
- Latencia y throughput: la model card reporta 206,9 s para 9 preguntas en A100-40GB con max_new_tokens=180 y decodificacion greedy; no se proporciona throughput en tokens por segundo.
- Nota: el recuento de parametros del repositorio no esta verificado; las estimaciones de VRAM se basan en el tamano del archivo (33,59 GiB) y en las cifras declaradas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DeepSeek-v4.1-Flash-DPO (este) | 35B totales / 3B activos (segun nombre) | No disponible | 10/10 en conjunto privado; -38,5% tokens vs base | Apache 2.0 | GGUF Q4_K_M, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | 10/10 en el mismo conjunto privado | Apache 2.0 | Modelo base oficial |
| Qwen3.5-2B-DeepSeek-Distill-DPO-NKC (mismo autor) | 2B (segun nombre) | No disponible | No disponible | No disponible | GGUF Q6_K, 1,56 GB |
| DeepSeek v4.1 Flash (profesor de destilacion) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (MoE de ~35B con ~3B activos) en parametros, contexto y rendimiento. La unica comparativa documentada es la del propio autor frente al modelo base.

## Limitaciones y advertencias

- Evaluacion muy limitada: los benchmarks provienen de 10 preguntas privadas no descritas, sin conjunto publico ni metricas estandar; no hay evidencia de generalizacion.
- Repositorio sin validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta; el ajuste no ha sido verificado por terceros.
- Idiomas restringidos: solo indonesio e ingles; el rendimiento en castellano no esta documentado.
- Contexto no especificado: la model card no declara la longitud de contexto del base; el ejemplo usa 8192 tokens, pero no confirma el maximo.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de tasas de alucinacion; el ajuste con DPO puede favorecer respuestas concisas a costa de omitir matices.
- Sesgos: no hay analisis de sesgos; el dataset de destilacion (1.408 filas) es pequeno y su composicion no se detalla.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y el profesor de destilacion (deepseek-v4.1-flash) tienen sus propias condiciones que deben verificarse antes de uso comercial.
- Requisitos de hardware elevados: 33,59 GiB en Q4_K_M exigen 48-64 GB de RAM o 40-48 GB de VRAM; no es desplegable en GPUs consumer de una sola unidad.
- Formato de salida impuesto: el ajuste fuerza un esquema de pasos de razonamiento seguido de respuesta final; puede no ser adecuado para tareas que requieran otro formato.
- Parametros no verificados: el recuento de 35B/3B proviene del nombre del modelo y no ha sido confirmado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/PeterPetir/Qwen4-35B-A3B-DeepSeek-v4.1-Flash-DPO-Q4KM-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador LoRA: https://huggingface.co/PeterPetir/Qwen4-35B-A3B-DeepSeek-Distill-DPO-LoRA
- Repositorio GitHub (notebook, scripts de benchmark y PoC): https://github.com/peterpetir123/qwen4-35b-a3b-deepseek-distill-dpo
- Portfolio del autor: https://peterpetir123.github.io
- Modelo hermano de 2B: https://huggingface.co/PeterPetir/Qwen3.5-2B-DeepSeek-Distill-DPO-NKC-Q6K-GGUF
