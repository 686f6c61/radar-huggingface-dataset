# noMushroom/samrpo-figure4_corrupted_length-saw_p0_s44

## Resumen

samrpo-figure4_corrupted_length-saw_p0_s44 es un checkpoint de investigacion publicado por el usuario noMushroom, derivado de Qwen/Qwen2.5-3B-Instruct mediante ajuste fino con aprendizaje por refuerzo (RL) bajo el metodo SAW dentro de los experimentos SA-MRPO. El modelo resuelve un problema de investigacion concreto: estudiar el efecto de recompensas de longitud cuadraticas y corrupciones de longitud en el entrenamiento RL de modelos matematicos, sirviendo como ejecucion de referencia sin corrupcion para la Figura 4 del articulo asociado.

Se trata de un transformer decoder-only de 3.397.103.616 parametros (aproximadamente 3,4 mil millones) en precision float32, con una ventana de contexto heredada de Qwen2.5-3B-Instruct (no declarada explicitamente en la ficha, aunque el limite de respuesta durante el entrenamiento fue de 4096 tokens). El entrenamiento se realizo durante una epoca (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y una recompensa compuesta de correccion mas una recompensa cuadratica de longitud con (L_min, L_max) = (1000, 4000) tokens.

Su relevancia es acotada y experimental: no es un modelo para produccion, sino un artefacto reproducible para investigacion en RL con multiples recompensas y penalizaciones de longitud. La licencia heredada es Qwen Research License, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha (base Qwen2.5-3B-Instruct; limite de respuesta en entrenamiento: 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de la familia Qwen2 con atencion por ventanas deslizantes y RoPE, y se ajusta mediante aprendizaje por refuerzo con el metodo SAW (una variante de optimizacion de politica dentro del marco SA-MRPO, multi-reward). El entrenamiento se ejecuto durante una epoca completa, equivalente a 149 pasos, sobre el dataset DeepScaleR-Preview, con 4 respuestas muestreadas por prompt y 256 prompts por paso, tasa de aprendizaje de 1e-6 y un limite de 4096 tokens por respuesta.

La innovacion tecnica del experimento es la funcion de recompensa: combina una recompensa de correccion (verificacion de la respuesta matematica) con una recompensa cuadratica de longitud con cotas (L_min, L_max) = (1000, 4000) tokens. Este checkpoint corresponde a la ejecucion de referencia sin corrupcion ("uncorrupted reference run") de la Figura 4, con semilla de entrenamiento 44. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa adicionales.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada de Qwen2.5-3B-Instruct.
- Razonamiento matematico: el ajuste RL se realizo especificamente sobre problemas de matematicas (DeepScaleR-Preview) con verificacion de correccion.
- Generacion de cadenas de razonamiento (respuestas largas, hasta 4096 tokens durante el entrenamiento).
- Capacidad multilingue: no disponible en la ficha; heredada del modelo base pero no documentada aqui.
- Soporte de tool calling / function calling: no disponible en la ficha (el modelo base lo soporta, pero no se documenta en este checkpoint).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Reproduccion de experimentos de RL: el checkpoint permite reproducir la curva de la Figura 4 del articulo SA-MRPO y comparar el efecto de recompensas de longitud cuadraticas frente a variantes con corrupcion, usando el script `scripts/eval_math.py` del repositorio de codigo.
- Evaluacion de politicas matematicas: sirve como linea base de referencia para medir exactitud en benchmarks matematicos (MathEval) tras el ajuste RL, con el pipeline `prepare_matheval.py` + `eval_math.py`.
- Estudio de dinamicas de longitud de respuesta: al haberse entrenado con una recompensa que penaliza longitudes fuera de [1000, 4000] tokens, es util para analizar como el RL modula la verbosidad de las cadenas de razonamiento.
- Investigacion sobre colapso de recompensa: al ser la ejecucion "uncorrupted", permite contrastar con checkpoints corruptos del mismo estudio y aislar el efecto de la corrupcion en la recompensa de longitud.
- Generacion de soluciones matematicas paso a paso en entornos de investigacion: el modelo produce razonamientos largos verificables, adecuado para generar datos sinteticos de entrenamiento o para analisis cualitativo de trazas de razonamiento.
- Fine-tuning posterior en investigacion academica: al estar bajo Qwen Research License, puede usarse como punto de partida en proyectos de investigacion no comerciales que necesiten un modelo de 3,4B ya ajustado con RL matematico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 13,6 GB solo para pesos (3,4B x 4 bytes), mas overhead de activaciones y KV cache; en la practica requiere GPU de 24 GB o superior para contexto largo.
- VRAM estimada con cuantizacion: en bf16/fp16 aproximadamente 6,8 GB de pesos; en 8 bits aproximadamente 3,4 GB; en 4 bits aproximadamente 1,7 GB (estimaciones derivadas del numero de parametros, no publicadas en la ficha).
- GPU recomendadas: A100 40/80 GB, H100, L40S para evaluacion con el script oficial (que usa `--tp` con 4 GPUs por defecto); RTX 4090 (24 GB) suficiente para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion 4 bits, en GPUs de 8-12 GB.
- Opciones de despliegue: transformers (soporte oficial en la ficha), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp/Ollama/vLLM no se mencionan en la ficha pero son compatibles con la arquitectura Qwen2.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-figure4_corrupted_length-saw_p0_s44 | 3,4B | no disponible (base Qwen2.5-3B: 32K) | RL matematico (SA-MRPO/SAW) | qwen-research | Hugging Face, 27 descargas |
| Qwen/Qwen2.5-3B-Instruct | 3,1B | 32K (segun ficha del base) | Instruct generalista | qwen-research | Hugging Face, ampliamente usado |
| Checkpoints SA-MRPO del mismo estudio | 3,4B | no disponible | RL matematico con corrupcion de longitud | qwen-research | Hugging Face (mismo autor) |

El checkpoint se diferencia de Qwen2.5-3B-Instruct por el ajuste RL especifico en matematicas y por la recompensa de longitud; frente a otros checkpoints del mismo estudio, este es la referencia sin corrupcion con semilla 44. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigacion con 27 descargas y 0 likes; no hay evidencia de validacion externa ni de uso en produccion.
- Riesgo de alucinacion: inherente a modelos de 3,4B ajustados con RL; no se han publicado tasas de error ni evaluaciones de fidelidad.
- Sesgos conocidos: no disponibles en la ficha; hereda los del modelo base Qwen2.5-3B-Instruct.
- Limitaciones de contexto e idioma: la ficha no declara idiomas soportados ni longitud de contexto; el entrenamiento limito las respuestas a 4096 tokens, lo que puede sesgar la distribucion de longitudes hacia ese rango.
- Restricciones de licencia: Qwen Research License, que restringe el uso comercial; cualquier despliegue comercial requiere revisar los terminos de la licencia enlazada.
- Caveat de produccion: los pesos estan en float32 (13,6 GB de repositorio), lo que incrementa el coste de almacenamiento y carga; se recomienda convertir a bf16 o cuantizar antes de desplegar.
- El modelo esta especializado en matematicas; su comportamiento en tareas generales puede degradarse respecto al base.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-figure4_corrupted_length-saw_p0_s44
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Repositorio de codigo del estudio: no disponible como URL en la informacion proporcionada (se menciona `samrpo/configs/figure4_corrupted_length.yaml` y los scripts `scripts/prepare_matheval.py` y `scripts/eval_math.py`)
