# Xylolabs/Ornith-1.5-9B-MLX-6bit

## Resumen

Ornith-1.5-9B-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo denso Ornith-1.5-9B, desarrollado por Xylolabs a partir de los pesos originales de ornith-ai. El modelo base pertenece a la familia Ornith-1.5, que se construye mediante un bucle de auto-mejora end-to-end sobre arquitecturas derivadas de Qwen3.5 y Gemma4, con preentrenamiento continuado adicional y post-entrenamiento. Esta version cuantizada esta pensada para ejecucion eficiente en Apple Silicon a traves de la libreria mlx-lm.

El modelo resuelve el problema de desplegar un LLM de 9B parametros en hardware de consumo con memoria unificada limitada, reduciendo el peso del repositorio a 7,3 GB frente a los aproximadamente 9,5 GB de la variante de 8 bits. La cuantizacion emplea OBS/GPTQ con precision afin (6 bits afines, group_size=64) en las proyecciones de atencion y MLP, manteniendo en BF16/FP32 las normas y los parametros especificos de las capas de atencion lineal (GatedDeltaNet).

Es relevante ahora porque la familia Ornith-1.5 introduce optimizacion conjunta de generacion de tareas, construccion de scaffolds y rollouts de solucion mediante aprendizaje por refuerzo, y esta variante de 6 bits permite probar el modelo en un Mac con 16-32 GB de memoria unificada sin renunciar a una calidad cercana a la referencia BF16 (KL de 0,005471 en WikiText-2 y 97,25% de acuerdo top-1 en prosa retenida).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (self_attn + linear_attn tipo GatedDeltaNet); base Qwen3.5/Gemma4 segun model card |
| Parametros totales | 9B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afines, group_size=64 (OBS/GPTQ); variantes 4 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B es un transformer denso de 9B parametros que combina capas de atencion estandar (`self_attn` con proyecciones q, k, v, o) con capas de atencion lineal (`linear_attn`, con parametros `A_log`, `dt_bias` y `conv1d` caracteristicos de GatedDeltaNet). La model card indica que la familia Ornith-1.5 se desarrolla sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-entrenamiento adicionales. El entrenamiento de Ornith-1.5 amplia el bucle de auto-mejora de Ornith-1.0 para optimizar conjuntamente la generacion de tareas, la construccion de scaffolds y los rollouts de solucion mediante aprendizaje por refuerzo, en lugar de depender de un conjunto fijo de tareas curadas manualmente.

Esta variante concreta no entrena el modelo, sino que cuantiza los pesos originales (commit `489cb97981b8`) con OBS/GPTQ en MLX. Las proyecciones de atencion y MLP se almacenan en 6 bits afines con group_size=64, mientras que las normas y los parametros de GatedDeltaNet (`A_log`, `dt_bias`, `conv1d`) se conservan en BF16/FP32. La model card reporta metricas de divergencia KL y acuerdo top-1 frente a la referencia PyTorch BF16, lo que permite caracterizar la perdida de calidad de forma cuantitativa.

## Capacidades

- Generacion de texto conversacional y continuacion de prosa, segun el pipeline `text-generation` y la evaluacion en WikiText-2 y prosa retenida.
- Razonamiento y resolucion de tareas de codigo en terminal: la model card del modelo base reporta resultados en Terminal-Bench 2.1 (Terminus-2).
- Capacidades de agente y razonamiento multi-paso derivadas del entrenamiento con scaffolds y rollouts de solucion.
- Capacidad de auto-mejora en el proceso de entrenamiento (generacion de tareas y estrategias), aunque no es una capacidad de inferencia directa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: el modelo puede ejecutarse con `mlx_lm.generate` en Apple Silicon con 16-32 GB de memoria unificada, permitiendo autocompletado y explicacion de codigo sin conexion.
- Automatizacion de tareas de terminal y agentes CLI: los resultados en Terminal-Bench 2.1 sugieren uso en entornos de agente que ejecutan comandos y resuelven tareas de shell de forma iterativa.
- Prototipado rapido de chatbots conversacionales: el pipeline `text-generation` y la naturaleza conversacional del modelo permiten desplegar un asistente multi-turno en portatiles Apple.
- Evaluacion de cuantizacion en pipelines de investigacion: las metricas KL y top-1 frente a BF16 permiten comparar el impacto de 4, 6 y 8 bits en tareas de generacion antes de fijar una configuracion de produccion.
- Generacion de prosa y documentacion tecnica: el acuerdo top-1 del 97,25% en prosa retenida indica que la cuantizacion de 6 bits preserva la calidad de generacion de texto largo.
- Despliegue en edge y dispositivos moviles: la model card menciona una variante Ornith-1.5-9B-Mobile, lo que sitúa a la familia en escenarios de inferencia en dispositivo; esta variante MLX sirve como paso intermedio en ese tipo de despliegue.
- Experimentacion con modelos de auto-mejora: investigadores pueden usar el modelo para estudiar el comportamiento de politicas entrenadas con RL sobre tareas generadas automaticamente.

## Benchmarks y rendimiento

La model card de esta variante cuantizada reporta metricas de fidelidad frente a la referencia PyTorch BF16 (8 bits evaluado en fp16) en WikiText-2 (80x512), chat de texto plano (37x512) y prosa retenida (40x512), con decodificacion greedy en mlx-lm y un answer check de 6/7 para BF16.

| Quant | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 7,276 | 0,005471 | 96,83% | 0,003193 | 97,86% | 0,004809 | 97,25% | 6/7 |
| Xylolabs MLX 8-bit | 9,515 | 0,002737 | 97,41% | 0,001107 | 98,42% | 0,001484 | 98,12% | no disponible |
| Xylolabs MLX 4-bit | 5,141 | 0,046265 | 90,18% | 0,032751 | 92,47% | 0,046145 | 90,61% | 6/7 |

La model card del modelo base incluye una tabla comparativa con Ornith-1.0-9B, Qwen3.5-9B, Qwen3.6-35B-A3B y Gemma-4-31B en Terminal-Bench 2.1 (Terminus-2), donde Ornith-1.5-9B obtiene 46,2 frente a 43,1 de Ornith-1.0-9B. El resto de filas de esa tabla no esta disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 7,3 GB en 6 bits; en inferencia MLX se necesita memoria unificada suficiente para los pesos mas el estado de activaciones y KV cache, por lo que se recomienda un minimo de 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4, especialmente variantes Pro/Max/Ultra) por el uso de MLX; en GPUs NVIDIA no es el formato nativo y requeriria conversion.
- Cabe en GPU de consumo: si, en Mac con 16 GB o mas de memoria unificada; la variante de 4 bits (5,1 GB) reduce aun mas el requisito.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`), con soporte de la libreria MLX; vLLM, llama.cpp o Ollama no estan indicados para este formato en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-MLX-6bit | 9B (sin verificar) | no disponible | MLX safetensors, 6 bits | MIT | Hugging Face |
| Ornith-1.5-9B-MLX-8bit | 9B (sin verificar) | no disponible | MLX safetensors, 8 bits | MIT | Hugging Face |
| Ornith-1.5-9B-MLX-4bit | 9B (sin verificar) | no disponible | MLX safetensors, 4 bits | MIT | Hugging Face |
| ornith-ai/Ornith-1.5-9B (base) | 9B (sin verificar) | no disponible | safetensors BF16 | MIT | Hugging Face |

En Terminal-Bench 2.1, Ornith-1.5-9B (46,2) supera a Ornith-1.0-9B (43,1) segun la model card del modelo base. Los datos de Qwen3.5-9B, Qwen3.6-35B-A3B y Gemma-4-31B en esa tabla no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 6 bits introduce divergencia respecto a BF16: KL de 0,005471 en WikiText-2 y 0,004809 en prosa retenida, con un acuerdo top-1 del 96,83% y 97,25% respectivamente; no es identico al modelo original.
- El answer check de 6/7 indica que una de las siete comprobaciones falla incluso en la referencia BF16, por lo que existe margen de error en tareas de respuesta exacta.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo hereda los sesgos de los datos de entrenamiento de Ornith-1.5 y de las bases Qwen3.5/Gemma4.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo LLM generativo, puede producir contenido plausible pero incorrecto.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion proporcionada.
- Restricciones de licencia: MIT permite uso comercial, pero se debe conservar el aviso de licencia y atribuir tanto a Xylolabs como al modelo base ornith-ai.
- El formato MLX limita el despliegue a ecosistema Apple; para produccion en NVIDIA se requiere conversion a otro formato.
- La model card advierte que el recuento de parametros no esta verificado, por lo que el tamano efectivo debe confirmarse antes de dimensionar infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Variante 8 bits: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Blog de Ornith 1.5: https://ornith.ai/ornith_1_5.html
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit/blob/main/BENCHMARKS.md
