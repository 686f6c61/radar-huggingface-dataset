# noMushroom/samrpo-figure4_corrupted_length-dvao_p0_s43

## Resumen

`samrpo-figure4_corrupted_length-dvao_p0_s43` es un checkpoint de investigacion publicado por el usuario noMushroom, derivado del modelo base Qwen2.5-3B-Instruct mediante aprendizaje por refuerzo con multiples recompensas (SA-MRPO). El modelo se entreno con el metodo DVAO sobre el conjunto DeepScaleR-Preview, combinando una recompensa de correccion y una recompensa cuadratica de longitud con cotas (L_min, L_max) = (1000, 4000) tokens. Corresponde a la ejecucion de referencia sin corrupcion de la Figura 4 del proyecto.

Con 3.397.103.616 parametros, arquitectura Qwen2 (transformer denso) y pesos en float32, este checkpoint esta pensado para reproducir experimentos de investigacion sobre control de longitud en razonamiento matematico, no para despliegue en produccion. Su interes radica en que permite auditar como el algoritmo de RL penaliza o premia la extension de las respuestas en tareas de matematicas, y se distribuye bajo la Qwen Research License, lo que restringe su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only denso) |
| Parametros totales | 3.397.103.616 (3,4 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso limite de respuesta de 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License (heredada del modelo base) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only denso de 3,4 B de parametros con atencion causal estandar. Sobre ese base se aplico un proceso de aprendizaje por refuerzo con multiples recompensas (SA-MRPO, multi-reward RL) con el metodo DVAO y semilla 43. La recompensa combina una senal de correccion (respuesta matematica correcta) con una recompensa cuadratica de longitud acotada entre 1000 y 4000 tokens, disenada para estudiar el efecto de la corrupcion de la senal de longitud en el comportamiento del policy.

El entrenamiento se realizo durante una epoca (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un limite de respuesta de 4096 tokens. El repositorio contiene unicamente la politica final en float32, sin checkpoints intermedios ni datos de recompensa registrados en la model card. No se documenta en la informacion disponible si hubo etapas adicionales de RLHF o DPO mas alla del RL descrito.

## Capacidades

- Generacion de texto y razonamiento matematico, heredadas del base Qwen2.5-3B-Instruct y reforzadas mediante RL sobre DeepScaleR-Preview.
- Resolucion de problemas de matematicas con respuestas controladas en longitud (objetivo de 1000 a 4000 tokens).
- Conversacion multi-turno (el base es un modelo instruct, con formato de chat de Qwen).
- Generacion de codigo y uso de herramientas: capacidades del base que no se documentan como reforzadas en este checkpoint.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan modo de pensamiento explicito, vision ni audio.

## Casos de uso

- Reproduccion de experimentos de RL: el checkpoint permite replicar la Figura 4 del proyecto SA-MRPO y comparar el efecto de la recompensa de longitud frente a ejecuciones con senal corrupta.
- Estudio de control de longitud en razonamiento: util para investigar como un modelo de 3,4 B ajusta la extension de sus cadenas de razonamiento matematico cuando se le aplica una recompensa cuadratica acotada.
- Evaluacion comparativa de algoritmos de RL: sirve como linea base para comparar DVAO con otras variantes (PPO, GRPO, etc.) sobre el mismo base y dataset.
- Analisis de sesgos de recompensa: permite medir si el modelo sacrifica correccion para acercarse a la ventana de longitud objetivo, un fenomeno relevante en el diseno de recompensas.
- Generacion de soluciones matematicas en entornos de investigacion: adecuado para pilotos academicos donde se requiere una politica entrenada especificamente con recompensa de longitud.
- Evaluacion con el codigo del proyecto: integrable en el pipeline `scripts/eval_math.py` del repositorio para obtener metricas de matematicas sobre matheval.csv.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 13,6 GB solo para pesos (3,4 B x 4 bytes), mas overhead de activaciones y KV cache; en la practica se recomienda cargar en bf16/fp16 (~6,8 GB) o cuantizar a 8/4 bits.
- GPU recomendadas: A100 40 GB, H100, L40S o cualquier GPU con 16 GB o mas en bf16; el script de evaluacion del proyecto usa `--tp` con 4 GPU por defecto.
- Compatible con GPU de consumo: si, en bf16 cabe en RTX 4090 (24 GB) y en RTX 3090; en cuantizacion 4 bits puede caber en GPU de 8-12 GB (RTX 3060 12 GB, RTX 4070).
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag `text-generation-inference`), endpoints compatibles del Hub; vLLM, llama.cpp y Ollama no estan documentados en la informacion disponible, aunque el formato safetensors es convertible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-figure4_corrupted_length-dvao_p0_s43 | 3,4 B | no disponible | sin benchmarks publicados | Qwen Research License | Hugging Face (35 descargas) |
| Qwen/Qwen2.5-3B-Instruct | 3,4 B | no disponible en esta ficha | benchmarks publicados por Qwen | Qwen Research License | Hugging Face |
| Otros checkpoints SA-MRPO del mismo autor | 3,4 B | no disponible | sin benchmarks publicados | Qwen Research License | Hugging Face |

La comparativa se limita al modelo base y a variantes del mismo proyecto; no se dispone de datos de rendimiento de este checkpoint para comparar con alternativas de terceros.

## Limitaciones y advertencias

- Es un checkpoint de investigacion con 0 likes y 35 descargas; no hay evidencia de validacion en produccion.
- No se publican benchmarks ni evaluaciones de calidad; el rendimiento real en matematicas es desconocido.
- La recompensa de longitud puede inducir respuestas artificialmente largas o cortas segun la ventana (1000-4000 tokens), con riesgo de verbosidad o de truncamiento.
- Riesgo de alucinacion inherente a un modelo de 3,4 B, especialmente en razonamiento matematico fuera de distribucion.
- Licencia Qwen Research License: restringe el uso comercial; revisar los terminos antes de cualquier despliegue.
- Idiomas soportados no documentados; el entrenamiento se realizo sobre un dataset en ingles (DeepScaleR-Preview).
- Pesos en float32: el repositorio ocupa 13,6 GB, lo que complica su descarga y despliegue sin cuantizacion.
- No se documenta la longitud de contexto efectiva tras el ajuste; el limite de respuesta de 4096 tokens no equivale necesariamente al contexto maximo del base.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-figure4_corrupted_length-dvao_p0_s43
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Config del proyecto: `samrpo/configs/figure4_corrupted_length.yaml` (referenciada en la model card; no se proporciona URL del repositorio de codigo)
