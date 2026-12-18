# Thinking-Space/4Shot-OPD-Math-R1-Distill-1.5B

## Resumen

4Shot-OPD-Math-R1-Distill-1.5B es un modelo de lenguaje de 1.777 millones de parametros (1.5B) desarrollado por Thinking-Space, obtenido mediante destilacion on-policy (On-Policy Distillation, OPD) del profesor JustRL-DeepSeek-1.5B sobre el modelo base DeepSeek-R1-Distill-Qwen-1.5B. El objetivo es mejorar el razonamiento matematico del estudiante utilizando unicamente cuatro prompts semanticamente diversos seleccionados de DAPO-Math-17k, uno por cluster de BGE-M3.

El modelo parte de la arquitectura Qwen2 (transformer denso) y hereda el modo de razonamiento de la familia DeepSeek-R1, que emplea etiquetas think para el razonamiento interno antes de emitir la respuesta final. Su relevancia radica en que demuestra que la destilacion on-policy con un numero muy reducido de ejemplos representativos puede recuperar buena parte de la brecha de rendimiento frente al profesor en tareas de matematicas competitivas, con una licencia MIT permisiva y un tamano que cabe en GPU de consumo.

El entrenamiento se realizo durante 300 pasos con 64 rollouts por paso y una tasa de aprendizaje de 1e-6 (AdamW), con una longitud maxima de prompt de 1.024 tokens y de respuesta de 7.168 tokens. El modelo esta orientado exclusivamente a ingles y a generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (base DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 1.777.088.000 (1.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento usa maximo 1.024 tokens de prompt y 7.168 de respuesta) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3.6 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen2 con 1.777 millones de parametros, inicializado desde DeepSeek-R1-Distill-Qwen-1.5B. Sobre esa base se aplico destilacion on-policy (OPD) con muestreo de tokens (sampled-token) desde el profesor JustRL-DeepSeek-1.5B. El metodo OPD entrena al estudiante sobre secuencias generadas por el propio estudiante, alineando su distribucion con la del profesor en lugar de limitarse a imitar datos estaticos.

Los datos de entrenamiento son cuatro prompts semanticamente diversos de DAPO-Math-17k, seleccionados como representantes de cuatro clusters de BGE-M3 (uno por cluster), exportados en el paso 300. El entrenamiento duro 300 pasos, con 64 rollouts por paso y tasa de aprendizaje de 1e-6 con AdamW. Los limites de longitud fueron 1.024 tokens de prompt y 7.168 tokens de respuesta. El articulo asociado es "Rethinking On-Policy Distillation of Large Language Models II: One Training Example" (arXiv:2609.04172). No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento: el modelo produce cadenas de razonamiento interno delimitadas por etiquetas think antes de la respuesta final.
- Razonamiento matematico step-by-step, orientado a problemas de competicion (MATH-500, AMC, AIME).
- Resolucion de problemas aritmeticos y algebraicos con formato de respuesta final en `\boxed{}`.
- Conversacion multi-turno mediante chat template (`apply_chat_template`).
- Generacion con parametros de muestreo recomendados: temperatura 0.6, top_p 0.95 y hasta 16.384 tokens nuevos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso fuera del propio modo de razonamiento.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documenta vision ni audio.

## Casos de uso

- Resolucion de problemas de matematicas de competicion: el modelo esta ajustado especificamente para problemas tipo MATH-500, AMC y AIME, con modo de razonamiento que mejora la precision en problemas de varios pasos.
- Tutoria matematica automatizada: puede generar explicaciones paso a paso de ecuaciones y problemas algebraicos, integrandose en plataformas educativas que requieren respuestas en formato `\boxed{}`.
- Generacion de conjuntos de datos sinteticos de matematicas: al ser un modelo pequeno con licencia MIT, puede usarse para producir soluciones razonadas a gran escala en pipelines de destilacion o aumentacion de datos.
- Evaluacion de tecnicas de destilacion: sirve como referencia reproducible para investigar el efecto de la destilacion on-policy con pocos ejemplos, ya que el articulo y el repositorio documentan el procedimiento completo.
- Despliegue en entornos con recursos limitados: con 1.5B de parametros cabe en GPU de consumo, adecuado para prototipado y pruebas locales de razonamiento matematico.
- Integracion en pipelines de generacion de texto con transformers y text-generation-inference, gracias a los tags `text-generation-inference` y `endpoints_compatible`.
- Filtrado o verificacion de soluciones matematicas en pipelines de evaluacion, usando el modo de razonamiento para comprobar pasos intermedios.

## Benchmarks y rendimiento

| Benchmark | Student Base | 4Shot-OPD-Math-R1-Distill-1.5B | Teacher (JustRL-1.5B) |
|---|---:|---:|---:|
| MATH-500 | 83.93 | 88.98 | 91.47 |
| AMC 2023 | 70.31 | 85.62 | 88.43 |
| AIME 2025 | 22.92 | 35.00 | 38.33 |
| Promedio | 59.05 | 69.87 | 72.74 |

Los datos proceden de la model card del autor. El modelo recupera aproximadamente 10,82 puntos de promedio sobre el estudiante base y queda a 2,87 puntos del profesor.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp32) el modelo ocupa aproximadamente 7,1 GB; en bf16/fp16 aproximadamente 3,6 GB; en cuantizacion de 8 bits aproximadamente 1,8 GB; en cuantizacion de 4 bits aproximadamente 0,9-1,0 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con vLLM o TGI; RTX 4090 o RTX 3090 para inferencia en bf16 con margen amplio.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 (por ejemplo RTX 3070, RTX 4060 Ti) y en tarjetas con 4-6 GB usando cuantizacion de 4 bits.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp y Ollama no estan documentados en la informacion proporcionada, aunque el formato safetensors permite conversiones.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | AMC 2023 | AIME 2025 | Licencia |
|---|---|---:|---:|---:|---:|---|
| 4Shot-OPD-Math-R1-Distill-1.5B | 1.5B | No disponible | 88.98 | 85.62 | 35.00 | MIT |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1.5B | No disponible | 83.93 | 70.31 | 22.92 | MIT |
| JustRL-DeepSeek-1.5B (profesor) | 1.5B | No disponible | 91.47 | 88.43 | 38.33 | No disponible |

La comparativa se limita a los tres modelos con datos en la model card. No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; al estar entrenado solo con datos de matematicas en ingles, el rendimiento fuera de ese dominio no esta evaluado.
- Riesgo de alucinacion: el modo de razonamiento puede producir cadenas de razonamiento plausibles pero incorrectas; los benchmarks muestran que AIME 2025 sigue en 35,00, lejos de la fiabilidad total.
- Limitaciones de contexto o idioma: solo ingles; la longitud de contexto no esta documentada y el entrenamiento limita prompts a 1.024 tokens y respuestas a 7.168 tokens.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligacion de mantener el aviso de copyright.
- Caveats para produccion: el modelo esta especializado en matematicas y no se ha evaluado en tareas generales de generacion, codigo o conversacion abierta; las descargas y likes son cero en el momento de la consulta, lo que indica un modelo reciente y poco validado por la comunidad.
- El modelo depende del chat template de Qwen2/DeepSeek-R1; un uso incorrecto del template puede degradar el formato de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thinking-Space/4Shot-OPD-Math-R1-Distill-1.5B
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Profesor JustRL-DeepSeek-1.5B: https://huggingface.co/hbx/JustRL-DeepSeek-1.5B
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Articulo arXiv: https://arxiv.org/abs/2609.04172
- PDF del articulo: https://arxiv.org/pdf/2609.04172
- Repositorio GitHub One-Shot-OPD: https://github.com/Thinking-Space/One-Shot-OPD
- Pagina HF Papers: https://huggingface.co/papers/2609.04172
- Coleccion One-Shot-OPD: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Publicacion en X: https://x.com/HBX_hbx/status/2095716853196747175
