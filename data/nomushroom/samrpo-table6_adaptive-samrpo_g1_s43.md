# noMushroom/samrpo-table6_adaptive-samrpo_g1_s43

## Resumen

samrpo-table6_adaptive-samrpo_g1_s43 es un checkpoint de investigacion publicado por el usuario noMushroom, derivado mediante ajuste fino con RL (SA-MRPO, con gamma = 1) del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B. Se trata de un modelo de 7.615.616.512 parametros orientado a generacion de texto y razonamiento matematico, entrenado con una recompensa multiple que combina correccion y una penalizacion cuadratica de longitud con (L_min, L_max) = (1024, 2048) tokens. La semilla de entrenamiento es 43 y corresponde a la configuracion `samrpo/configs/table6_adaptive.yaml` del codigo de los autores, usada en la Tabla 6 y la Figura 2 (izquierda) del articulo asociado.

El modelo hereda la arquitectura Qwen2 del modelo base (transformer decoder-only) y se distribuye en formato safetensors en float32, con un tamano de repositorio de 30,5 GB. Su relevancia es principalmente academica: sirve para reproducir y evaluar un metodo concreto de RL con recompensas multiples en tareas de matematicas, no como un modelo de proposito general listo para produccion. La licencia es MIT, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, heredada de DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso un limite de respuesta de 4096 tokens) |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos en float32; no se publican variantes cuantizadas) |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-7B, un transformer decoder-only de la familia Qwen2 con 7.615.616.512 parametros. Sobre esa base se aplico un ajuste fino con aprendizaje por refuerzo mediante SA-MRPO (gamma = 1), un metodo de optimizacion de politica con recompensas multiples. La recompensa combina la correccion de la respuesta con una penalizacion cuadratica de longitud, con umbrales (L_min, L_max) = (1024, 2048) tokens, lo que incentiva respuestas de razonamiento de longitud controlada dentro de ese rango.

El entrenamiento se realizo durante una epoca (149 pasos) sobre el conjunto DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un limite de respuesta de 4096 tokens. El checkpoint publicado corresponde a la politica final en float32. No se detallan en la informacion disponible la composicion exacta del dataset, el uso de RLHF/DPO adicional ni innovaciones tecnicas mas alla del propio esquema SA-MRPO.

## Capacidades

- Generacion de texto y razonamiento matematico, con enfasis en problemas de competicion (AIME, AMC, MATH, Minerva).
- Razonamiento multi-paso con cadenas de pensamiento, heredado del modelo destilado de DeepSeek-R1.
- Respuestas de longitud controlada gracias al termino cuadratico de la recompensa de longitud.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (no se especifican idiomas).
- Capacidades especiales (vision, audio, modo thinking explicito): no disponibles; el modelo base emplea etiquetas think en su formato de razonamiento, pero la model card no lo detalla para este checkpoint.

## Casos de uso

- Evaluacion academica de metodos de RL con recompensas multiples: el checkpoint permite reproducir los resultados de la Tabla 6 y la Figura 2 (izquierda) del articulo usando `scripts/eval_math.py` con `--ckpt noMushroom/samrpo-table6_adaptive-samrpo_g1_s43`, comparando directamente con otras variantes del mismo estudio.
- Investigacion sobre control de longitud en razonamiento: el entrenamiento con (L_min, L_max) = (1024, 2048) lo hace adecuado para estudiar el equilibrio entre precision y coste de tokens en tareas de matematicas.
- Generacion de soluciones matematicas paso a paso en entornos de investigacion: puede resolver problemas de nivel AIME, AMC y MATH500 con cadenas de razonamiento, util como linea base en experimentos de destilacion o RL posterior.
- Analisis de trade-off precision/latencia: con una media de 955 tokens de respuesta en la evaluacion externa, sirve para medir como afecta la penalizacion de longitud al coste de inferencia frente al modelo base.
- Fine-tuning posterior como punto de partida: al ser un checkpoint MIT de 7,6B en safetensors, puede usarse como inicializacion para nuevos experimentos de RL o SFT en dominios matematicos.
- Docencia y formacion en tecnicas de RL: el codigo de evaluacion y la configuracion `table6_adaptive.yaml` permiten ilustrar un pipeline completo de entrenamiento y evaluacion con recompensas multiples.

## Benchmarks y rendimiento

Evaluacion externa con decodificacion greedy y limite de 4096 tokens, segun la model card:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 30,00 | 1618 |
| AMC23 | 83 | 63,86 | 1017 |
| MATH500 | 500 | 75,80 | 635 |
| Minerva | 272 | 27,57 | 550 |
| Media | | 49,31 | 955 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: alrededor de 30 GB solo para pesos, mas memoria para el contexto y activaciones; se recomienda al menos 40-48 GB para inferencia comoda.
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU; el script de evaluacion usa `--tp` con 4 GPUs por defecto.
- En GPU de consumo: no cabe en RTX 4090 (24 GB) en float32; seria necesario cuantizar a 8 o 4 bits (no se publican variantes cuantizadas) para acercarse a ese rango.
- Opciones de despliegue: transformers (segun la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y potencialmente vLLM o llama.cpp tras conversion a otros formatos, aunque no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-samrpo_g1_s43 | 7,62B | no disponible | Media 49,31% en AIME24/AMC23/MATH500/Minerva | MIT | Hugging Face (38 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | ~7,6B | no disponible | no disponible en la informacion proporcionada | MIT | Hugging Face (modelo base) |
| Otros checkpoints SA-MRPO del mismo autor | ~7,6B | no disponible | no disponible | MIT | Hugging Face |

La comparativa se limita al modelo base y a variantes del mismo estudio; no se dispone de datos de rendimiento de alternativas externas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigacion con 38 descargas y 0 likes; no hay evidencia de validacion en produccion.
- Riesgo de alucinacion inherente a los modelos de razonamiento destilados; la evaluacion se limita a cuatro benchmarks matematicos.
- La precision media del 49,31% indica un rendimiento modesto; en Minerva (27,57%) y AIME24 (30,00%) los resultados son bajos para uso fiable sin verificacion.
- No se especifican idiomas soportados ni longitud de contexto; el entrenamiento uso un limite de respuesta de 4096 tokens, lo que puede afectar a tareas de contexto largo.
- Licencia MIT: permite uso comercial, pero el modelo base y este checkpoint no incluyen garantias ni soporte.
- Los pesos estan en float32 (30,5 GB de repositorio), lo que encarece el despliegue y requiere cuantizacion propia para GPUs de consumo.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-samrpo_g1_s43
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios de codigo o demos.
