# noMushroom/samrpo-table6_adaptive-gdpo_s45

## Resumen

samrpo-table6_adaptive-gdpo_s45 es un checkpoint de investigacion derivado de deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, publicado por el usuario noMushroom como parte de los experimentos SA-MRPO (multi-reward reinforcement learning). El modelo aplica un ajuste fino con GDPO (una variante de optimizacion de politica con multiples recompensas) orientado a razonamiento matematico, combinando una recompensa de correccion con una recompensa cuadratica de longitud en el rango de 1024 a 2048 tokens.

Se trata de un modelo de 7.615.616.512 parametros (aproximadamente 7,6 mil millones) con arquitectura Qwen2, entrenado durante una epoca (149 pasos) sobre DeepScaleR-Preview con 4 respuestas por prompt y 256 prompts por paso. Su interes radica en que ilustra una tecnica concreta de control de la longitud de la cadena de razonamiento en modelos de tipo thinking, un problema relevante para reducir coste de inferencia sin degradar la precision en tareas de matematicas.

El checkpoint se distribuye en float32 con licencia MIT y esta pensado para reproducir los resultados de las Tablas 4 y 6 y las Figuras 2-3 del trabajo asociado, mas que para uso productivo general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (limite de respuesta usado en evaluacion: 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del checkpoint base DeepSeek-R1-Distill-Qwen-7B, un transformer decoder-only con atencion causal estandar y 7,6 mil millones de parametros. No se introducen modificaciones estructurales: el cambio respecto al base es exclusivamente de ajuste de pesos mediante aprendizaje por refuerzo.

El entrenamiento usa GDPO con multiples recompensas: una recompensa de correccion (veracidad de la respuesta final) y una recompensa cuadratica de longitud con limites (L_min, L_max) = (1024, 2048) tokens, en el marco de "razonamiento adaptativo". Se entreno durante una epoca (149 pasos) sobre el conjunto DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y un limite de respuesta de 4096 tokens. La semilla de entrenamiento fue 45 y la configuracion corresponde a `samrpo/configs/table6_adaptive.yaml` en el codigo liberado. La innovacion principal es el uso de una penalizacion cuadratica de longitud para empujar las cadenas de razonamiento hacia una ventana objetivo, reduciendo tokens medios por respuesta (498 de media en evaluacion) frente a enfoques sin control de longitud.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento (etiquetas think heredadas del modelo base DeepSeek-R1-Distill).
- Razonamiento matematico de competicion: aritmetica, algebra, geometria y problemas de tipo olimpiada (AIME, AMC, MATH, Minerva).
- Resolucion de problemas en varios pasos con cadenas de razonamiento de longitud controlada.
- Generacion de codigo basica, heredada del modelo base, aunque no es el foco del ajuste.
- Capacidad conversacional (tag `conversational` en el Hub).
- Compatibilidad con endpoints de text-generation-inference.
- No se documenta soporte de tool calling, function calling, vision, audio ni capacidades de agente en la informacion disponible.

## Casos de uso

- Evaluacion reproducible de tecnicas de RL multi-recompensa: el checkpoint permite reproducir las Tablas 4 y 6 y las Figuras 2-3 del trabajo SA-MRPO ejecutando `scripts/eval_math.py` con `--ckpt noMushroom/samrpo-table6_adaptive-gdpo_s45`, lo que facilita comparar GDPO con otras variantes bajo el mismo protocolo.
- Control de coste en inferencia de modelos de razonamiento: al estar entrenado con una recompensa de longitud en (1024, 2048) tokens, produce respuestas mas cortas (498 tokens de media) que el modelo base sin penalizacion, util en entornos donde el coste por token es critico.
- Investigacion sobre "overthinking" en LLMs: sirve como linea base para estudiar el equilibrio entre precision y longitud de la cadena de pensamiento en tareas de matematicas.
- Generacion de soluciones paso a paso para problemas de MATH500 y AMC23 en pipelines de evaluacion academica, con precision reportada del 71,20 % y 50,60 % respectivamente.
- Fine-tuning posterior como punto de partida para experimentos de RL en dominios distintos de las matematicas, aprovechando que la licencia MIT permite modificacion y redistribucion.
- Docencia y formacion en tecnicas de RLHF/RLAIF: el checkpoint y su configuracion YAML asociada son un ejemplo concreto de diseno de funciones de recompensa combinadas.

## Benchmarks y rendimiento

Evaluacion externa con decodificacion greedy y limite de 4096 tokens, segun la model card:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 26,67 | 633 |
| AMC23 | 83 | 50,60 | 550 |
| MATH500 | 500 | 71,20 | 415 |
| Minerva | 272 | 26,47 | 392 |
| Media | | 43,73 | 498 |

No se han publicado en la informacion disponible resultados comparativos frente al modelo base u otras variantes SA-MRPO en esta misma ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica requiere al menos 40 GB (A100 40GB, A6000 48GB) o descarga en CPU con `device_map="auto"`.
- Si se convierte a bfloat16 (no publicado en el repo), los pesos ocuparian unos 15,2 GB, lo que permitiria inferencia en una RTX 4090 (24 GB) o A10G (24 GB) con margen para cache KV.
- En cuantizacion de 8 bits (no publicada) cabria en GPUs consumer de 16-24 GB; en 4 bits (no publicada) cabria en 12 GB.
- El script de evaluacion del autor usa por defecto `--tp 4` (4 GPUs), lo que sugiere un entorno multi-GPU para reproducir resultados.
- Opciones de despliegue: transformers (soporte oficial), text-generation-inference (tag `endpoints_compatible`), y potencialmente vLLM o llama.cpp tras conversion a GGUF, aunque no se documenta conversion en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-gdpo_s45 | 7,6 B | no disponible | MIT | RL multi-recompensa con control de longitud (GDPO) | Hugging Face, 54 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B | 7,6 B | no disponible en esta ficha | MIT | Destilado de R1 sobre Qwen2-7B | Hugging Face, ampliamente usado |
| Otros checkpoints SA-MRPO del mismo autor | 7,6 B (por herencia) | no disponible | MIT | Variantes de recompensa (p. ej. sin control adaptativo) | no disponible en detalle |

La comparativa directa con el modelo base es la mas relevante: mismo tamano y arquitectura, pero el checkpoint ajustado reduce la longitud media de respuesta a 498 tokens gracias a la recompensa de longitud, a costa de una precision que debe contrastarse con la del base en el mismo protocolo de evaluacion (dato no incluido en la informacion disponible).

## Limitaciones y advertencias

- Modelo de investigacion: es un checkpoint intermedio de un estudio de RL, no un modelo afinado para produccion ni con alineacion de seguridad documentada.
- Precision moderada en matematicas de competicion: 26,67 % en AIME24 y 26,47 % en Minerva, insuficiente para uso autonomo en dominios de alta exigencia.
- Riesgo de alucinacion en razonamientos largos: no hay documentacion sobre mitigaciones de seguridad ni filtros de contenido.
- Idiomas soportados no documentados; el ajuste se realizo sobre un dataset matematico en ingles (DeepScaleR-Preview), por lo que el rendimiento fuera del ingles puede degradarse respecto al base.
- Longitud de contexto no especificada en la informacion disponible; el limite de 4096 tokens usado en evaluacion es un limite de generacion, no necesariamente el contexto maximo del modelo.
- Pesos en float32 (30,5 GB en el repo): requiere conversion a bfloat16 o cuantizacion para despliegue en GPUs consumer, y dichas conversiones no estan publicadas ni validadas por el autor.
- Licencia MIT heredada del base: permite uso comercial, pero el usuario debe verificar el cumplimiento de la licencia del modelo base DeepSeek-R1-Distill-Qwen-7B y de los terminos de DeepScaleR-Preview si redistribuye datos derivados.
- Sin garantia de soporte a largo plazo: el repositorio tiene 54 descargas y 0 likes, con mantenimiento incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-gdpo_s45
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuracion de entrenamiento citada en la model card: `samrpo/configs/table6_adaptive.yaml` (repositorio de codigo no enlazado en la informacion disponible)
- Paper, blog, repositorio de codigo y demos: no disponibles en la informacion proporcionada
