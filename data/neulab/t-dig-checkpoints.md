# neulab/t-dig-checkpoints

## Resumen

T-DIG (Text-Conditioned Diversity for Image Generation) es un conjunto de adaptadores LoRA que implementan políticas de expansión de prompts para modelos de texto-a-imagen. Lo desarrolla el laboratorio Neulab (Simran Khanuja, Rohit Gandikota, Gaurav Parmar y Graham Neubig) y se publica bajo licencia Apache 2.0. El problema que resuelve es la falta de diversidad controlada: dado un prompt y un eje de variación (por ejemplo, "la hora del día"), la política genera K prompts distintos que varían solo ese eje y mantienen el resto constante, de modo que el modelo T2I produce imágenes diversas sin modificar el modelo de imagen subyacente.

Los adaptadores se entrenan con GRPO contra modelos T2I concretos (Qwen-Image-2512, Stable Diffusion 3.5 Large/Medium y FLUX.2 [klein] 9B) y existen en tres tamaños de política (4B, 9B y 35B-A3B) que se montan sobre la familia Qwen3.5 como modelo base. El repositorio ocupa 3,5 GB e incluye checkpoints de generación y de edición, con un archivo `selection.json` por checkpoint que documenta métricas retenidas y la regla de selección. Es relevante ahora porque aborda un problema práctico de los pipelines de generación de imágenes (diversidad controlada y reproducible) mediante adaptadores ligeros que no requieren reentrenar el modelo T2I.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelos base Qwen3.5 (4B, 9B y 35B-A3B) |
| Parametros totales | No disponible (adaptadores LoRA de rango 32; el modelo base varía entre 4B, 9B y 35B-A3B) |
| Parametros activos | No disponible (para la variante 35B-A3B el modelo base es MoE, pero el número de parámetros activos no se detalla) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA: `adapter_model.safetensors`, `adapter_config.json`, `selection.json`) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 32 montados sobre Qwen3.5 en tres tamaños (4B, 9B y 35B-A3B). Cada política se entrena con GRPO con tamaño de conjunto K=4 y 8 completions por par (prompt, eje), con learning rate 2e-5 y sin término KL. La recompensa combina diversidad TPIPS-Vendi a lo largo del eje solicitado, un hinge sobre VQAScore de alineación por debajo del nivel i.i.d. del modelo T2I, una penalización por presupuesto de palabras y un hinge pequeño sobre HPSv3 por debajo del nivel i.i.d.

El conjunto de entrenamiento consta de aproximadamente 76.000 pares (prompt, eje) procedentes de 19.800 prompts, publicados como `neulab/t-dig-train`. Existen dos tipos de política: *generation*, que produce K prompts nuevos a partir de un prompt y un eje, y *editing*, que produce una instrucción de edición por cada imagen de un conjunto existente. Además, el escalado de los pesos `lora_B` por un factor α entre 0 y 1 interpola entre el modelo sin entrenar (α=0) y la política entrenada (α=1), lo que permite ajustar la fuerza de diversidad.

## Capacidades

- Generación de K prompts de texto-a-imagen que varían un eje solicitado y mantienen el resto del prompt.
- Políticas de edición que generan instrucciones de edición para un conjunto de imágenes existente.
- Control de diversidad ajustable mediante el escalado α de los pesos LoRA.
- Integración con vLLM mediante `LoRARequest` y con `transformers` para el tokenizador y la plantilla de chat.
- Selección de checkpoints documentada por `selection.json` con métricas retenidas (758 pares prompt-eje) y regla de selección fija.
- Compatibilidad con modelos T2I concretos: Qwen-Image-2512, Stable Diffusion 3.5 Large, Stable Diffusion 3.5 Medium y FLUX.2 [klein] 9B.
- No se dispone de información sobre tool calling, capacidades de agente, visión o audio.

## Casos de uso

- Generación de variantes controladas en pipelines de marketing: dado un prompt de producto y un eje como "iluminación" o "fondo", la política produce K prompts que varían solo ese eje, permitiendo al equipo creativo generar un set de imágenes coherente sin editar manualmente cada prompt.
- Exploración de conceptos en investigación de T2I: con el eje "estilo artístico" o "hora del día", el modelo genera prompts diversos para evaluar la cobertura del espacio de imágenes de un modelo T2I concreto.
- Edición por lotes de conjuntos existentes: la política de edición genera una instrucción por imagen para aplicar un cambio consistente (por ejemplo, "convertir a acuarela") manteniendo el resto de cada imagen.
- Control de diversidad en producción con ajuste fino: el factor α permite deslizar entre diversidad nula y máxima, útil para equilibrar coherencia de marca y variedad según el caso de uso.
- Aumento de datos sintéticos para entrenamiento de modelos T2I: generar pares (prompt, eje) diversos a partir de un corpus de prompts para construir datasets de evaluación o entrenamiento.
- Integración en frameworks interactivos: el repositorio de código sirve la fuerza de diversidad como un slider, lo que permite a diseñadores ajustar el grado de variación en tiempo real con vLLM como backend.
- Evaluación comparativa de modelos T2I: entrenar o usar políticas específicas por modelo T2I para medir cuánta diversidad controlada soporta cada uno en un eje dado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye `selection.json` por checkpoint con métricas retenidas (VQAScore, diversidad TPIPS-Vendi, D_a) sobre 758 pares (prompt, eje), pero no se detallan valores numéricos concretos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base elegido (Qwen3.5-4B, 9B o 35B-A3B) y de la cuantización aplicada. Los adaptadores LoRA son ligeros (rango 32) y añaden poca memoria sobre el modelo base.
- GPU recomendadas: no disponible. El ejemplo de la model card usa vLLM con `enable_lora=True` y `max_lora_rank=32`, lo que requiere una GPU compatible con vLLM (A100, H100, RTX 4090, etc., según el tamaño del modelo base).
- Cabe en consumer GPU: no disponible de forma explícita; para el modelo base de 4B es plausible en GPUs consumer con cuantización, pero no se confirma en la información.
- Opciones de despliegue: vLLM (ejemplo oficial con `LoRARequest`), `transformers` para tokenizador y plantilla de chat, y el framework interactivo del repositorio de código. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA para expansión de prompts en T2I) ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Adiciones no solicitadas: las políticas entrenadas a veces añaden contenido que el usuario no pidió (con mayor frecuencia personas extra) o, para algunos modelos T2I, piden texto en la imagen. `selection.json` reporta la frecuencia por checkpoint.
- Las políticas de edición de SD3.5 Medium muestran estas adiciones con mayor frecuencia.
- Entrenar más allá de los checkpoints recomendados tiende a inflar las puntuaciones automáticas mediante atajos en lugar de mejorar las imágenes.
- Cada política se entrena contra un modelo T2I concreto; funciona con otros, pero rinde mejor con el suyo.
- La política espera la instrucción exacta con la que se entrenó; `tdig.instruction` del repositorio de código la construye.
- No se dispone de información sobre sesgos, riesgo de alucinación, limitaciones de contexto o idioma.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos base (Qwen3.5) y de los modelos T2I con los que se combine.

## Enlaces

- Hugging Face: https://huggingface.co/neulab/t-dig-checkpoints
- Paper (arXiv): https://arxiv.org/abs/2610.29003
- Repositorio de código: https://github.com/simran-khanuja/t-dig
- Dataset de entrenamiento: https://huggingface.co/datasets/neulab/t-dig-train
