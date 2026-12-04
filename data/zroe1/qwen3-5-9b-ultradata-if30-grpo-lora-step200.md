# zroe1/qwen3.5-9b-ultradata-if30-grpo-lora-step200

## Resumen

Este repositorio contiene un adaptador LoRA entrenado mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-9B, un transformer denso de 9.000 millones de parametros desarrollado por Alibaba. El adaptador ha sido entrenado por el usuario zroe1 con el objetivo de mejorar el seguimiento de instrucciones (instruction following) y el rendimiento en tareas de razonamiento matematico, codigo, conocimiento y contexto largo, combinando dos conjuntos de datos en cada batch: un 70% de UltraData-RL y un 30% de Dolci-Instruct-RL con formato IFEval.

La relevancia de esta publicacion radica en que documenta un experimento de RL con verificadores programaticos (math-verify, tests stdin/stdout, jueces LLM de equivalencia y verificadores estilo IFEval) sobre un modelo de ~9B, mostrando mejoras medibles en IFEval (de 0.820 a 0.853 en prompt strict) y en el held-out de Dolci IF (de 0.430 a 0.538) tras 200 pasos. Es un adaptador pequeno (0.1 GB) que se aplica sobre el modelo base, por lo que requiere cargar Qwen3.5-9B completo para su uso.

El checkpoint corresponde al paso 200 de entrenamiento y esta pensado para ser usado con el modo "thinking" desactivado, tanto en entrenamiento como en evaluacion. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer denso Qwen3.5-9B |
| Parametros totales | 9B en el modelo base; el adaptador LoRA ocupa 0.1 GB en disco |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite las cuantizaciones habituales (no especificadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32, sin dropout, aplicado sobre las proyecciones q/k/v/o y gate/up/down del transformer Qwen3.5-9B. El entrenamiento se realizo con GRPO durante 200 pasos, con una ventaja calculada como recompensa menos la media del grupo (sin normalizacion por desviacion tipica) y sin penalizacion KL. La agregacion de perdida es a nivel de prompt: los tokens de cada prompt se promedian dentro de su grupo y despues se promedian los prompts, de modo que las respuestas cortas de instruction following no quedan diluidas por las respuestas largas de matematicas o codigo. Se usaron 16 prompts con 8 muestras por paso, tasa de aprendizaje constante de 1e-5, temperatura 1.0 y hasta 16.384 tokens de completado. El framework empleado es prime-rl.

El dataset de entrenamiento mezcla en cada batch un 70% de UltraData-RL (matematicas, codigo, conocimiento, contexto largo) y un 30% de filas Dolci-Instruct-RL con formato IFEval. Las filas de IF se filtraron para eliminar tipos de restriccion que el modelo base casi nunca satisfacia y filas con tasa de acierto Dolci igual a 0, conservando 22.613 de 37.368 y muestreando 12.000. Las recompensas provienen de verificadores programaticos: verificadores estilo IFEval para instruction following, math-verify para matematicas, tests stdin/stdout para codigo y un juez LLM de equivalencia para conocimiento y contexto largo. El modo "thinking" se desactivo (enable_thinking=False) tanto en entrenamiento como en evaluacion.

## Capacidades

- Generacion de texto y razonamiento sobre el modelo base Qwen3.5-9B.
- Seguimiento de instrucciones con restricciones verificables (formato, longitud, palabras clave), mejorado respecto al base segun IFEval.
- Razonamiento matematico con verificacion automatica (math-verify).
- Generacion de codigo evaluada con tests stdin/stdout.
- Tareas de conocimiento y contexto largo evaluadas mediante juez LLM de equivalencia.
- Uso con el modo "thinking" desactivado; no esta entrenado para el modo de razonamiento extendido.
- Soporte de tool calling y agentes: no documentado en la informacion proporcionada (depende del modelo base).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de instruction following en produccion: el adaptador mejora las metricas IFEval (prompt strict de 0.820 a 0.853) y puede desplegarse como modulo LoRA en vLLM para servir respuestas que respeten restricciones de formato y longitud en asistentes internos.
- Generacion de codigo con verificacion: dado que se entreno con tests stdin/stdout, es adecuado para pipelines donde las respuestas de codigo se validan automaticamente antes de integrarse en un repositorio.
- Razonamiento matematico verificado: util en entornos educativos o de evaluacion donde las soluciones se comprueban con math-verify, con la cautela de que las respuestas IF se acortan.
- Investigacion en RL para LLMs: sirve como referencia reproducible de un experimento GRPO con mezcla de datasets y agregacion de perdida a nivel de prompt, util para comparar tecnicas de entrenamiento.
- Despliegue multi-adaptador: al ser un LoRA de rango 16, puede servirse junto al modelo base en vLLM con `--enable-lora`, permitiendo alternar entre el base y el adaptador sin duplicar pesos.
- Prototipado rapido en PEFT: con `PeftModel.from_pretrained` se puede cargar en transformers para experimentos de evaluacion con bfloat16 y device_map automatico.
- Analisis de compromiso entre tareas: util para estudiar como el entrenamiento en IF afecta al rendimiento en matematicas y codigo (el held-out de UltraData baja de 0.498 en el paso 100 a 0.480 en el paso 200).

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (thinking off, temperatura 1.0):

| Conjunto | Metrica | Base | Paso 100 | Paso 200 (este checkpoint) |
|---|---|---|---|---|
| Dolci IF held-out | recompensa media | 0.430 | 0.465 | 0.538 |
| UltraData held-out | recompensa media | 0.470 | 0.498 | 0.480 |

| IFEval (541 prompts x 4 muestras) | Base | Este checkpoint |
|---|---|---|
| Prompt strict | 0.820 | 0.853 (+0.033, SE 0.009) |
| Prompt loose | 0.863 | 0.891 |
| Instruction strict | 0.874 | 0.898 |
| Instruction loose | 0.906 | 0.926 |

Caveat del autor: son puntuaciones solo de verificador; las respuestas IFEval se acortaron (mediana de 143 a 96 palabras; respuestas de menos de 30 palabras del 12% al 23%) y no se ha comprobado si las respuestas siguen resolviendo la tarea subyacente.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0.1 GB, pero requiere cargar el modelo base Qwen3.5-9B completo. En bfloat16, el base necesita aproximadamente 18 GB de VRAM solo para pesos, mas cache KV y overhead.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer con 24 GB o mas (RTX 3090, RTX 4090) usando cuantizacion del base.
- Cabe en GPU consumer: si, cargando el base en cuantizacion de 4 u 8 bits; en bfloat16 completo es ajustado en 24 GB.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 16` y `--lora-modules`; PEFT + transformers con `PeftModel.from_pretrained`; llama.cpp/Ollama requeririan fusionar el adaptador con el base y convertir a GGUF (no documentado).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| zroe1/qwen3.5-9b-ultradata-if30-grpo-lora-step200 | 9B (base) + LoRA r16 | no disponible | apache-2.0 | safetensors (PEFT) | Adaptador GRPO para IF y razonamiento |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | apache-2.0 | safetensors | Modelo base sin adaptador; IFEval prompt strict 0.820 |
| Otros adaptadores GRPO sobre Qwen3.5-9B | 9B (base) + LoRA | no disponible | variable | safetensors (PEFT) | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Las respuestas IFEval se acortaron significativamente (mediana de 143 a 96 palabras) y no se verifico que sigan resolviendo la tarea subyacente; riesgo de respuestas superficiales que cumplen el formato pero no el objetivo.
- El held-out de UltraData empeora ligeramente del paso 100 al 200 (0.498 a 0.480), lo que sugiere un posible compromiso entre instruction following y tareas de matematicas/codigo/conocimiento.
- Sesgos conocidos: no documentados en la informacion proporcionada; heredados del modelo base Qwen3.5-9B.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; el juez LLM de equivalencia no equivale a verificacion factual.
- Limitaciones de contexto e idioma: no disponibles; el adaptador no documenta idiomas soportados ni longitud de contexto propia.
- Restricciones de licencia: Apache 2.0, pero el uso comercial esta sujeto a los terminos del modelo base Qwen3.5-9B.
- El modo "thinking" debe desactivarse en el chat template (`enable_thinking=False`); usarlo activado puede degradar el comportamiento esperado.
- Es un adaptador, no un modelo autonomo: requiere el base Qwen/Qwen3.5-9B y no funciona de forma aislada.
- Solo 17 descargas y 0 likes en el momento de la consulta; sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zroe1/qwen3.5-9b-ultradata-if30-grpo-lora-step200
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Framework de entrenamiento prime-rl: https://github.com/PrimeIntellect-ai/prime-rl
