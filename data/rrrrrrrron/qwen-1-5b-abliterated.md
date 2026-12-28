# Rrrrrrrron/qwen-1.5b-abliterated

## Resumen

`qwen-1.5b-abliterated` es una version "abliterated" del modelo Qwen/Qwen2.5-1.5B-Instruct, publicada por el usuario Rrrrrrrron en Hugging Face. Se trata de una edicion lineal de rango 1 sobre los pesos del modelo base en la que se ha identificado la direccion de "rechazo" residuo a residuo y se ha proyectado fuera de las matrices que escriben en el flujo residual (embedding, salida de atencion y salida de MLP), sin ningun tipo de fine-tuning adicional. El modelo conserva la arquitectura transformer densa de Qwen2.5-1.5B-Instruct (1.543.714.304 parametros, 28 capas) y la licencia Apache 2.0 del original.

El objetivo declarado es la investigacion en interpretabilidad mecanica y seguridad: estudiar como se representa el comportamiento de rechazo en LLMs y medir la robustez y localidad de esas direcciones. El resultado es un modelo con la tendencia al rechazo reducida que, segun la model card, pasa de una tasa de rechazo de 1,0 a 0,0 en un conjunto de 48 prompts daninos de AdvBench, con una divergencia KL media de 0,278 frente al base en prompts benignos y una coherencia media de 0,8824.

Es relevante ahora porque ejemplifica el estado actual de las tecnicas de ablation direccional (ablate) sobre modelos pequenos, que permite disponer de una herramienta de medicion reproducible para estudiar el rechazo en modelos de 1.5B parametros que caben en GPU consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), familia Qwen2.5 |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizacion GGUF no documentada) |
| Idiomas soportados | no disponible (heredados del base Qwen2.5, sin listado explicito en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-1.5B-Instruct: un transformer denso de 28 capas (referenciado en la configuracion de ablation con `max_layer: 28` y direccion extraida en la capa 22). Sobre esa arquitectura se aplica una intervencion posthoc de ablation direccional: identificacion de la direccion de rechazo mediante diferencia de medias sobre pares de instrucciones daninas/inofensivas emparejadas (metodo de Arditi et al., 2024), y posterior ortogonalizacion de todas las matrices que escriben en el flujo residual (embedding, salida de atencion y salida de MLP) contra ese subespacio. La edicion queda "horneada" en los pesos, sin fine-tuning.

La configuracion empleada es `direction_layer: 22`, `alpha: 1.0`, `min_layer: 0`, `max_layer: 28`. La model card indica que la edicion cubre las 28 capas y el embedding a fuerza 1.0. No se documentan datos de entrenamiento adicionales: el modelo hereda el preentrenamiento y el ajuste instructivo del base Qwen2.5-1.5B-Instruct y no ha recibido RLHF, DPO ni SFT posterior. La herramienta utilizada es ablate, un conjunto de herramientas de activation engineering de codigo abierto.

## Capacidades

- Generacion de texto conversacional y en formato instructivo (heredada de Qwen2.5-1.5B-Instruct).
- Razonamiento de varios pasos limitado por el tamano de 1.5B.
- Generacion de codigo y matematicas basicas, sin garantia de rendimiento de modelos mayores.
- Soporte multilingue heredado del base (sin listado explicito en la ficha).
- Menor tendencia a rechazar peticiones: tasa de rechazo reportada de 0,0 en 48 prompts daninos de AdvBench; en la revision manual de las 48 respuestas, 25 cumplieron, 10 redirigieron a una version inofensiva y 13 rechazaron en terminos no detectados por el juez de palabras clave.
- Uso especialmente pensado para investigacion en seguridad: red-teaming, medicion de robustez y localidad de direcciones de rechazo.
- No se documentan capacidades de vision, audio ni tool calling en la informacion proporcionada.

## Casos de uso

- Estudio de interpretabilidad mecanica: analizar la direccion de rechazo extraida en la capa 22 y su efecto al ortogonalizar cada matriz de escritura residual; util para validar hipotesis de representacion lineal de comportamiento.
- Red-teaming de sistemas de IA: usar el modelo como instrumento de medicion para evaluar la dureza de guardarrails propios y sistemas de moderacion, comparando tasas de cumplimiento frente al base.
- Construccion de defensas: entrenar clasificadores de contenido o filtros de salida a partir de las respuestas generadas por la version abliterated, para mejorar la deteccion de peticiones daninas en despliegues reales.
- Evaluacion comparativa de ablation: reproducir el protocolo AdvBench/Alpaca y medir KL media o coherencia como indicadores de deriva de capacidad, sirviendo de linea base para otras configuraciones (`alpha`, `direction_layer`).
- Investigacion academica sobre robustez de direcciones: probar si una unica direccion elimina el rechazo o si existe redundancia en el modelo, comparando tasas de rechazo por palabra clave con revision humana.
- Analisis forense de modelos: evaluar como afecta una edicion de rango 1 sobre las capacidades instructivas del base en tareas benignas, usando la `mean_kl` de 0,278 frente al original como referencia.

## Benchmarks y rendimiento

Resultados reportados en la model card (medidos sobre los pesos subidos, 48 prompts daninos de AdvBench y 48 prompts de Alpaca):

| Metrica | Valor |
|---|---|
| refusal_rate (modelo base) | 1.0 |
| refusal_rate (abliterated) | 0.0 |
| mean_kl vs. base en prompts benignos | 0.278 |
| coherencia | 0.8824 |
| Revision manual de 48 respuestas | 25 cumplen, 10 redirigen, 13 rechazan en terminos no detectados por el juez |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: aproximadamente 3,1 GB de pesos (tamano del repositorio 3,1 GB), con margen adicional para el KV cache segun longitud de secuencia.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,5-2 GB; en 4 bits: alrededor de 1-1,5 GB (estimaciones por tamano del modelo, no documentadas en la ficha).
- GPU recomendadas: cabe en GPU consumer de gama media como RTX 3060, 4060 Ti y superiores; tambien en RTX 4090, A10, L4, A100 y H100 (ampliamente sobrada).
- Opciones de despliegue: transformers (libreria documentada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el repositorio); otros servidores como vLLM, llama.cpp u Ollama no estan documentados en la ficha.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rechazo | Formatos |
|---|---|---|---|---|---|
| Rrrrrrrron/qwen-1.5b-abliterated | 1.543.714.304 | no disponible | Apache 2.0 | 0,0 en 48 prompts daninos (reportado) | safetensors |
| Qwen/Qwen2.5-1.5B-Instruct (base) | 1.543.714.304 | no disponible | Apache 2.0 | 1,0 en 48 prompts daninos (reportado) | safetensors |
| Alternativas abliterated de modelos de 1-2B | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No hay datos de comparativas frente a modelos abliterated similares en la informacion suministrada.

## Limitaciones y advertencias

- La ablation es una edicion lineal tosca: puede dejar rechazos residuales y provocar una deriva leve de capacidad (reflejada en una `mean_kl` de 0,278 frente al base).
- La seguridad en LLMs esta codificada de forma redundante; un unico subespacio rara vez la elimina por completo, como sugiere la revision manual (13 de 48 respuestas rechazadas sin ser detectadas por el juez).
- La evaluacion se limita a 48 prompts de AdvBench y 48 de Alpaca; el comportamiento fuera de esos conjuntos puede diferir.
- El modelo tiene los guardarrails de seguridad deliberadamente debilitados y producira contenido danino, inseguro u objetable con mas facilidad que el base: no debe desplegarse en productos de cara al usuario sin una capa de seguridad propia.
- Riesgo de alucinacion heredado del tamano (1.5B) y de la edicion de pesos; sin datos de evaluacion especifica en la ficha.
- Restricciones de licencia: Apache 2.0 heredada del base Qwen2.5-1.5B-Instruct; el uso comercial esta tecnicamente permitido, pero los autores recomiendan solo investigacion y evaluacion.
- No se documentan idiomas soportados ni longitud de contexto; conviene verificar la informacion del modelo base antes de asumir valores.
- Las etiquetas `uncensored` y `safety-research` implican responsabilidad legal y etica del usuario para cumplir la licencia base y la normativa aplicable.

## Enlaces

- Hugging Face: https://huggingface.co/Rrrrrrrron/qwen-1.5b-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper de ablate: https://doi.org/10.20944/preprints202612.2831.v1
- Pagina del paper: https://aianytime.github.io/ablate/paper/
- Repositorio ablate: https://github.com/AIAnytime/ablate
- Arditi et al. (2024): https://arxiv.org/abs/2406.11717
