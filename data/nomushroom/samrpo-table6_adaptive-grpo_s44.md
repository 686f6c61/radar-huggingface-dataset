# noMushroom/samrpo-table6_adaptive-grpo_s44

## Resumen

samrpo-table6_adaptive-grpo_s44 es un checkpoint experimental de ajuste fino (fine-tuning) mediante aprendizaje por refuerzo, publicado por el usuario noMushroom como parte de los experimentos SA-MRPO (un marco de optimizacion de politicas con multiples recompensas). El modelo parte de deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, un transformer denso de 7.615.616.512 parametros derivado de la familia Qwen2, y aplica un entrenamiento GRPO (Group Relative Policy Optimization) orientado a razonamiento matematico con una recompensa adaptativa que combina correccion y una penalizacion cuadratica de longitud entre 1024 y 2048 tokens.

Su relevancia es principalmente metodologica: sirve como reproducibilidad de la fila 6 (Table 6) del estudio SA-MRPO, con semilla 44 y configuracion `samrpo/configs/table6_adaptive.yaml`. El entrenamiento se realizo durante una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y limite de respuesta de 4096 tokens. El checkpoint se distribuye en float32 y bajo licencia MIT, lo que permite inspeccionar el efecto del esquema de recompensas sobre el rendimiento en tareas de matematica competitiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen2, derivado de DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usa un limite de respuesta de 4096 tokens |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en float32; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (los metadatos del Hub no declaran idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 7.615.616.512 parametros, inicializado desde deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, que a su vez es un destilado de razonamiento de DeepSeek-R1 sobre una base Qwen2 de 7B. No se trata de una arquitectura MoE ni hibrida: todo el peso esta activo en cada paso de inferencia. La model card no detalla la configuracion interna (numero de capas, dimensiones de atencion, cabezas) ni la composicion del dataset original del modelo base.

El ajuste se realizo con GRPO, un algoritmo de optimizacion de politica sin critic que estima ventajas relativas dentro de un grupo de respuestas generadas por prompt. En este experimento se usaron 4 respuestas por prompt y 256 prompts por paso, con una epoca completa (149 pasos) sobre DeepScaleR-Preview, tasa de aprendizaje 1e-6 y limite de generacion de 4096 tokens. La recompensa es escalarizada e incluye tres componentes: correccion de la respuesta, una recompensa de formato y una penalizacion cuadratica de longitud con (L_min, L_max) = (1024, 2048) tokens, que incentiva respuestas dentro de esa ventana. Ademas, se anade un termino KL a nivel de recompensa con coeficiente 0.001. La model card advierte explicitamente de que el objetivo de GRPO usado (recompensa escalarizada de verl) no es identico al de los demas metodos comparados en el estudio, lo que limita comparaciones directas.

## Capacidades

- Generacion de texto autoregresiva en ingles y, presumiblemente, multilingue heredada del modelo base (no declarada en metadatos).
- Razonamiento matematico de varios pasos, con cadenas de pensamiento (etiquetas think heredadas del destilado de DeepSeek-R1).
- Resolucion de problemas de competicion (AIME, AMC, MATH, Minerva) con respuestas de hasta 4096 tokens.
- Generacion de codigo y matematicas basicas como capacidad derivada del modelo base (no evaluada en la model card).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso con herramientas.
- No se documenta capacidad de vision, audio ni multimodalidad.
- Compatible con text-generation-inference y endpoints_compatible segun los tags del Hub.

## Casos de uso

- Reproduccion de experimentos de RL para matematicas: el checkpoint permite replicar la fila 6 de SA-MRPO ejecutando `scripts/eval_math.py` con `--ckpt noMushroom/samrpo-table6_adaptive-grpo_s44`, util para validar el efecto de la recompensa cuadratica de longitud.
- Investigacion sobre control de longitud en razonamiento: al haberse entrenado con (L_min, L_max) = (1024, 2048), sirve para estudiar como penalizar respuestas excesivamente largas sin degradar la precision en problemas de competicion.
- Evaluacion comparativa de algoritmos de RL: al compartir base con otros checkpoints del mismo estudio, permite aislar el efecto de GRPO frente a otras variantes bajo el mismo dataset (DeepScaleR-Preview) y presupuesto de pasos.
- Generacion de soluciones matematicas paso a paso en entornos educativos experimentales: el modelo produce cadenas de razonamiento con etiquetas think, adecuadas para analizar trazas de resolucion en problemas tipo MATH500.
- Base para ajuste fino posterior en dominios cientificos: al estar en float32 y bajo licencia MIT, es un punto de partida limpio para SFT o DPO adicional en tareas de STEM.
- Estudio de formatos de recompensa: la inclusion de una recompensa de formato y un termino KL de 0.001 lo convierte en un caso practico para analizar trade-offs entre adherencia al formato y precision final.

## Benchmarks y rendimiento

Evaluacion externa con decodificacion greedy y limite de 4096 tokens, segun la model card:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 13.33 | 990 |
| AMC23 | 83 | 45.78 | 851 |
| MATH500 | 500 | 58.00 | 746 |
| Minerva | 272 | 18.38 | 697 |
| Media | | 33.87 | 821 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para pesos (7.615.616.512 parametros x 4 bytes), mas overhead de activaciones y cache KV; en la practica requiere GPU de 40 GB o superior (A100 40GB/80GB, H100).
- En bfloat16 (si se convierte manualmente): unos 15,2 GB de pesos, cabe en una RTX 4090 de 24 GB con margen limitado para contexto largo.
- En cuantizacion de 8 bits: unos 7,6 GB; en 4 bits: unos 3,8 GB, aunque el repo no publica variantes cuantizadas y habria que generarlas con herramientas externas.
- Opciones de despliegue: transformers (uso documentado en la model card), text-generation-inference (tag `text-generation-inference`), y potencialmente vLLM o llama.cpp tras conversion, aunque no estan documentadas por el autor.
- El script de evaluacion del autor usa `--tp` con 4 GPUs por defecto, lo que sugiere que el flujo previsto es tensor parallelism sobre 4 aceleradores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media math) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-grpo_s44 | 7,6B | no disponible (limite de respuesta 4096) | 33,87% (AIME24/AMC23/MATH500/Minerva) | MIT | Hugging Face, 39 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (base) | 7,6B | no disponible en esta ficha | no disponible en esta ficha | MIT | Hugging Face |
| Otros checkpoints SA-MRPO del mismo autor | 7,6B | no disponible | no disponible | MIT | Hugging Face |

La comparativa con alternativas de la misma categoria (destilados de 7B para razonamiento matematico) no puede completarse con datos de la informacion disponible; solo se conoce el modelo base y el resto de checkpoints del estudio SA-MRPO.

## Limitaciones y advertencias

- El objetivo de entrenamiento no es identico al de los demas metodos del estudio (recompensa escalarizada de verl con recompensa de formato y termino KL de 0.001), por lo que las comparaciones directas con otras variantes pueden no ser justas.
- Los resultados en AIME24 (13,33%) y Minerva (18,38%) son bajos en terminos absolutos; el modelo no es adecuado para produccion en tareas de matematica competitiva sin verificacion.
- Riesgo de alucinacion en cadenas de razonamiento largas, comun en destilados de R1 con decodificacion greedy.
- El checkpoint se publica en float32, lo que multiplica el coste de almacenamiento (30,5 GB de repo) y de inferencia frente a versiones en bf16.
- No se declaran idiomas soportados en los metadatos; el comportamiento multilingue no esta verificado.
- Licencia MIT heredada del modelo base: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Es un checkpoint de investigacion con 39 descargas y 0 likes; no hay evidencia de uso en produccion ni de validacion independiente.
- La model card no documenta contexto maximo de entrada, por lo que no se puede garantizar el comportamiento con prompts largos.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran llamadas a funciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-grpo_s44
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuracion de entrenamiento citada: `samrpo/configs/table6_adaptive.yaml` (en el repositorio de codigo del autor, no enlazado en la model card)
- Script de evaluacion citado: `scripts/eval_math.py` (en el repositorio de codigo del autor, no enlazado en la model card)
