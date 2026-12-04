# pollis/Qwen-2.5_1.5B_GRPO

## Resumen

Qwen-2.5_1.5B_GRPO es un ajuste fino del modelo Qwen2.5-1.5B publicado por el usuario pollis en Hugging Face. El nombre indica que se ha aplicado GRPO (Group Relative Policy Optimization), una técnica de aprendizaje por refuerzo empleada habitualmente para mejorar el razonamiento y el cumplimiento de instrucciones en modelos de lenguaje. El modelo base, Qwen2.5-1.5B, es un transformer decoder-only desarrollado por Alibaba Qwen con aproximadamente 1.540 millones de parámetros.

El repositorio tiene un tamaño de 3,1 GB en formato safetensors, lo que corresponde a los pesos en precisión de 16 bits del modelo de 1.5B. La licencia declarada es Apache 2.0, heredada del modelo base. El pipeline no está especificado en la información disponible, aunque por la arquitectura qwen2 se trata de un modelo de generación de texto.

La relevancia de esta ficha es limitada: se trata de un modelo de nicho con 17 descargas y sin model card sustantiva (el README solo contiene la declaración de licencia). No hay información publicada sobre el dataset de entrenamiento, la configuración del GRPO, los hiperparámetros ni los resultados de evaluación, por lo que cualquier dato más allá de los parámetros y el formato debe considerarse no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-1.5B soporta 32.768 tokens, dato no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se han subido variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Qwen2: un transformer decoder-only con atención causal, normalización RMSNorm, activación SwiGLU y embeddings de posición rotatorios (RoPE). El modelo base Qwen2.5-1.5B tiene 28 capas, dimensión oculta de 1536, 12 cabezas de atención y 2 cabezas KV (GQA), con un vocabulario de aproximadamente 151.000 tokens. Estos datos provienen del modelo base, no de la model card de este repositorio.

El ajuste declarado en el nombre es GRPO, un algoritmo de optimización de política relativa a grupos que se usa para reforzar el razonamiento sin necesidad de un modelo crítico separado. Sin embargo, la model card no documenta el dataset de entrenamiento, el número de pasos, la recompensa utilizada, ni si hubo una fase previa de SFT. Tampoco se indica si se aplicaron técnicas de decodificación especulativa u otras optimizaciones. Toda esta información debe considerarse no disponible.

## Capacidades

- Generación de texto autoregresiva en la línea del modelo base Qwen2.5-1.5B.
- Razonamiento de múltiples pasos, presumiblemente reforzado mediante GRPO (no verificado con evaluaciones publicadas).
- Generación de código y resolución de problemas matemáticos, capacidades heredadas del modelo base.
- Soporte de tool calling y function calling: el modelo base Qwen2.5 lo soporta, pero no hay confirmación de que este ajuste lo preserve.
- Capacidades multilingües: el modelo base cubre varios idiomas, pero no se especifica qué idiomas mantiene este ajuste.
- Modo de razonamiento extendido: no confirmado; la model card no menciona etiquetas think ni modo thinking.

## Casos de uso

- Prototipado de razonamiento en local: al ser un modelo de 1.5B en safetensors, se puede cargar en una GPU de consumo para experimentar con salidas reforzadas por GRPO en tareas de lógica sencilla.
- Generación de texto en aplicaciones de bajo coste: adecuado para resúmenes, reescritura y respuestas conversacionales donde el presupuesto de cómputo es reducido.
- Asistente de código en entornos con recursos limitados: puede emplearse para autocompletado o explicación de fragmentos, aunque la calidad es inferior a modelos mayores.
- Fines educativos y de investigación: útil para estudiar el efecto del GRPO sobre un modelo pequeño comparándolo con el Qwen2.5-1.5B original.
- Tareas de clasificación o extracción con prompts: se puede usar como motor de generación para etiquetado y extracción de entidades en pipelines ligeros.
- Evaluación de técnicas de RL: sirve como punto de partida para reproducir experimentos de GRPO con recompensas personalizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 3,1 GB en FP16/BF16 (tamaño del repo safetensors); aproximadamente 1,6 GB en cuantización de 8 bits y 0,9 GB en 4 bits, aunque no se han publicado variantes cuantizadas oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16, como RTX 3050, RTX 4060 o superiores; A100/H100 no son necesarias.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: transformers, vLLM, TGI, llama.cpp y Ollama (estos dos últimos requieren convertir los pesos a GGUF, ya que el repo solo incluye safetensors).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pollis/Qwen-2.5_1.5B_GRPO | 1.543.714.304 | no disponible | Apache 2.0 | Hugging Face, 17 descargas |
| Qwen/Qwen2.5-1.5B | 1.543.714.304 (aprox.) | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-1.5B-Instruct | 1.543.714.304 (aprox.) | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| meta-llama/Llama-3.2-1B | 1.240 millones | 128.000 tokens | Llama 3.2 Community License | Hugging Face |

La comparación se limita a parámetros, contexto y licencia; no hay datos de rendimiento publicados para el modelo de pollis que permitan una comparación cuantitativa con las alternativas.

## Limitaciones y advertencias

- Ausencia de model card sustantiva: no se documentan datos de entrenamiento, hiperparámetros, evaluación ni limitaciones declaradas por el autor.
- Riesgo de alucinación: como cualquier modelo de 1.5B, la tasa de alucinación es alta en tareas de conocimiento factual.
- Sesgos: no se han documentado sesgos específicos; se heredan los del modelo base Qwen2.5-1.5B, que no están caracterizados en este repositorio.
- Contexto e idiomas: no se confirma la ventana de contexto ni los idiomas soportados tras el ajuste GRPO.
- Licencia: Apache 2.0 permite uso comercial, pero al ser un ajuste derivado conviene verificar las condiciones del modelo base Qwen2.5.
- Producción: con 17 descargas y sin evaluaciones, no es recomendable para entornos de producción sin una validación propia exhaustiva.
- Reproducibilidad: al no publicarse la receta de entrenamiento, no es posible reproducir el ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pollis/Qwen-2.5_1.5B_GRPO
- Modelo base Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Modelo base instructivo Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
