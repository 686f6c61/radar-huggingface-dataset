# Thinking-Space/OneShot-OPD-Math-Llama-3.2-3B

## Resumen

OneShot-OPD-Math-Llama-3.2-3B es un ajuste fino (finetune) de meta-llama/Llama-3.2-3B-Instruct desarrollado por Thinking-Space, orientado a razonamiento matematico. El modelo se obtiene mediante destilacion on-policy (On-Policy Distillation, OPD) desde un modelo profesor, GT-Llama-3.2-3B-Instruct-MATH, utilizando un unico prompt de dificultad media (identificado como `t22`) extraido del dataset BytedTsinghua-SIA/DAPO-Math-17k.

Su relevancia radica en que demuestra que la destilacion on-policy puede transferir capacidades de razonamiento matematico con un solo ejemplo de entrenamiento: el estudiante pasa de una media de 28,20 a 40,18 en los benchmarks evaluados, acercandose al profesor (40,50) con un coste de entrenamiento minimo (300 pasos). La arquitectura es la de Llama 3.2 3B (transformer decoder-only denso), con aproximadamente 3.606 millones de parametros y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento usa max prompt 1.024 y max response 7.168 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.606 millones de parametros. Sobre esa base se aplica destilacion on-policy (OPD, variante sampled-token) desde el profesor GT-Llama-3.2-3B-Instruct-MATH (referido en la model card como GT-Llama-3B-Math). El entrenamiento utiliza un unico prompt de dificultad media (`t22`) del dataset DAPO-Math-17k, exportado en el paso 300, con 300 pasos de optimizacion, 64 rollouts por paso, tasa de aprendizaje 1e-6 con AdamW, y limites de 1.024 tokens de prompt y 7.168 tokens de respuesta.

La innovacion tecnica principal es el regimen "one-shot" de OPD: en lugar de requerir un corpus amplio de prompts, el estudiante aprende a imitar la distribucion del profesor sobre las trayectorias generadas por el propio estudiante a partir de un solo ejemplo. El articulo asociado (arXiv:2609.04172, "Rethinking On-Policy Distillation of Large Language Models II: One Training Example") documenta el metodo y su comparativa con alternativas como OLMo-3-7B-Instruct-DPO.

## Capacidades

- Generacion de texto conversacional (hereda el formato de chat de Llama 3.2 Instruct).
- Razonamiento matematico paso a paso, con salida de respuesta final en formato `\boxed{}`.
- Resolucion de problemas de competicion y aritmetica de nivel escolar y preuniversitario (MATH-500, AMC 2023).
- Generacion de cadenas de razonamiento largas (hasta 7.168 tokens de respuesta en entrenamiento; la model card sugiere `max_new_tokens=16384` en inferencia).
- Soporte de plantilla de chat (`apply_chat_template`) para uso conversacional.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo solo texto).
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Tutoria matematica automatizada: el modelo puede resolver problemas de algebra, calculo y competicion mostrando el razonamiento paso a paso y devolviendo la respuesta en `\boxed{}`, lo que facilita la evaluacion automatica en plataformas educativas.
- Generacion de soluciones para datasets de entrenamiento: al producir cadenas de razonamiento de alta calidad, puede usarse para sintetizar datos de tipo chain-of-thought que alimenten otros modelos o pipelines de RL.
- Evaluacion de sistemas de razonamiento: sirve como baseline ligero (3B) para comparar metodos de destilacion o ajuste en tareas de MATH-500 y AMC sin requerir GPUs de gran memoria.
- Integracion en asistentes de resolucion de problemas en produccion: con 3.606 millones de parametros cabe en GPUs de consumo, lo que permite desplegar un asistente matematico local con latencia baja.
- Investigacion en destilacion on-policy: el modelo es un artefacto reproducible del metodo one-shot OPD, util para replicar experimentos y estudiar la transferencia de capacidades con un solo ejemplo.
- Generacion de explicaciones didacticas: puede convertir enunciados de problemas en explicaciones detalladas para materiales educativos o bancos de ejercicios.
- Filtrado y verificacion de soluciones: combinado con un verificador simbolico, el modelo puede proponer soluciones candidatas que luego se validan automaticamente.

## Benchmarks y rendimiento

| Benchmark | Student Base (Llama-3.2-3B-Instruct) | OneShot-OPD-Math-Llama-3.2-3B | Teacher (GT-Llama-3B-Math) |
|---|---:|---:|---:|
| MATH-500 | 38,90 | 51,60 | 51,90 |
| AMC 2023 | 17,50 | 28,75 | 29,10 |
| Media | 28,20 | 40,18 | 40,50 |

Los datos provienen de la model card del autor. El estudiante mejora +12,70 puntos en MATH-500 y +11,25 en AMC 2023 respecto a la base, quedando a 0,30 y 0,35 puntos del profesor respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,2 GB en fp16/bf16 (pesos de 3.606 millones de parametros); en cuantizacion de 8 bits, alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (estimaciones basadas en el tamano del repo de 7,2 GB, no confirmadas por el autor).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue en produccion con lotes grandes; RTX 4090 (24 GB) para inferencia en fp16 con margen amplio.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y, con cuantizacion 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: transformers (metodo de referencia en la model card), text-generation-inference (etiqueta `text-generation-inference` en el Hub), endpoints compatibles; llama.cpp, Ollama y vLLM no estan confirmados en la informacion proporcionada, aunque el formato safetensors y la arquitectura Llama 3.2 son compatibles con ellos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | AMC 2023 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| OneShot-OPD-Math-Llama-3.2-3B | 3,6B | No disponible | 51,60 | 28,75 | llama3.2 | Hugging Face |
| Llama-3.2-3B-Instruct (base) | 3,2B | No disponible | 38,90 | 17,50 | llama3.2 | Hugging Face |
| GT-Llama-3.2-3B-Instruct-MATH (profesor) | 3,2B | No disponible | 51,90 | 29,10 | No disponible | Hugging Face |
| OLMo-3-7B-Instruct-DPO | 7B | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los modelos mencionados en la informacion proporcionada. OLMo-3-7B-Instruct-DPO aparece citado en el articulo asociado como referencia, pero no se ofrecen resultados numericos en la model card.

## Limitaciones y advertencias

- Entrenado con un unico prompt (`t22`) de DAPO-Math-17k: el dominio de especializacion es estrecho y puede degradar capacidades generales fuera de matematicas.
- Solo soporta ingles segun los metadatos; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion en problemas fuera de la distribucion de entrenamiento; no se han publicado evaluaciones de robustez ni de calibracion.
- La licencia llama3.2 impone restricciones de uso comercial y requiere cumplir la Llama 3.2 Community License, incluida la politica de uso aceptable de Meta.
- No hay informacion sobre sesgos, seguridad o filtrado de contenido en la model card.
- El modelo esta disenado para generar cadenas de razonamiento largas (hasta 7.168 tokens en entrenamiento); conviene limitar `max_new_tokens` en produccion para controlar coste y latencia.
- No se han publicado datos de cuantizacion oficiales ni de despliegue con vLLM o llama.cpp.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no cuenta con validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thinking-Space/OneShot-OPD-Math-Llama-3.2-3B
- Articulo asociado (arXiv): https://arxiv.org/abs/2609.04172
- Version HTML del articulo: https://arxiv.org/html/2609.04172v1
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- Pagina del articulo en Hugging Face: https://huggingface.co/papers/2609.04172
- Coleccion One-Shot-OPD: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Modelo profesor: https://huggingface.co/zhang-wei-cheng/GT-Llama-3.2-3B-Instruct-MATH
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Anuncio en X: https://x.com/HBX_hbx/status/2095716853196747175
