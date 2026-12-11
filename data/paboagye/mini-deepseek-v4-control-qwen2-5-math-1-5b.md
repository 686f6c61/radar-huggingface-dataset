# paboagye/mini-deepseek-v4-control-qwen2.5-math-1.5b

## Resumen

Akontabu es un ajuste fino por aprendizaje por refuerzo de Qwen2.5-Math-1.5B, publicado por el desarrollador independiente paboagye como parte de su serie divulgativa "Mini DeepSeek V4: Building an LLM From Scratch". Se trata del checkpoint de control (actualización 100) de un pipeline de RL construido originalmente para un modelo MoE desde cero, que en este caso se ejecuta sobre un modelo denso ya publicado para verificar que la infraestructura reproduce resultados conocidos. El modelo conserva la arquitectura transformer densa de Qwen2.5 (1.543.714.304 parametros, contexto nativo de 32.768 tokens en la familia Qwen2.5) y solo modifica los pesos mediante optimizacion GSPO sobre datos, prompt, grader y forma de batch de PocketRL.

Su relevancia es fundamentalmente metodologica y educativa: demuestra que un pipeline de RL con Megatron-LM, tasa de aprendizaje, penalizacion KL y clipping propios puede replicar aproximadamente la curva publicada de PocketRL (53,95% frente a ~53,5% en MATH-500 avg@8). No es un modelo pensado para produccion general, sino un artefacto reproducible de investigacion sobre razonamiento matematico. La licencia Apache 2.0 y el formato estandar Qwen2 facilitan su inspeccion y reutilizacion.

El modelo esta especializado en matematicas y solo declara soporte de ingles. Se distribuye en safetensors bf16 (3,1 GB de pesos) y en formato Megatron-LM, con scripts de exportacion y verificacion de paridad incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (la familia Qwen2.5 declara 32.768 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en bf16; el layout Qwen2 es compatible con cuantizacion GGUF/AWQ mediante herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16) y Megatron-LM torch (`model_optim_rng.pt`) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-Math-1.5B sin cambios estructurales: transformer denso decoder-only con atencion causal estandar, config.json identico al del modelo base. El entrenamiento consistio en 100 actualizaciones de RL con el algoritmo GSPO (Group Sequence Policy Optimization, una variante de GRPO) implementado sobre Megatron-LM (commit `d6316eb45` con un parche propio), usando los datos, prompt, grader y forma de batch de PocketRL. El prompt de sistema de entrenamiento es "Please reason step by step, and put your final answer within \boxed{}", y la decodificacion de entrenamiento y evaluacion usa temperatura 1.0 sin top-k ni top-p, con un maximo de 3.584 tokens.

El proceso modifico el 9,69% de los pesos respecto al modelo base. La exportacion a Hugging Face se valido con tres comprobaciones: mapeo inverso bit a bit de los 198 tensores entrenados, paridad de log-probabilidades entre `transformers` y el motor de Megatron sobre 29.307 tokens (diferencia media de 0,0052 nats por token, ningun token por encima de 0,5), y verificacion de que los pesos difieren efectivamente del base. El vocabulario se relleno de 151.936 a 151.680 filas en el layout de Megatron, con 256 filas sin token que se conservan del base.

## Capacidades

- Razonamiento matematico paso a paso con respuesta final en formato `\boxed{}`.
- Generacion de texto en ingles con estilo de cadena de pensamiento.
- Escritura espontanea de codigo Python como apoyo al razonamiento, seguida de bloques `output` simulados (el codigo no se ejecuta; la salida es una prediccion del modelo).
- Soporte de plantilla de chat conversacional (`apply_chat_template`).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso orquestado.
- No dispone de vision, audio ni modo thinking explicito con etiquetas think.
- Multilingue: no, solo ingles declarado.

## Casos de uso

- Investigacion en RL para LLM: reproducir y auditar la curva de entrenamiento de PocketRL sobre un modelo denso, usando los checkpoints de las actualizaciones 50 y 100 incluidos en el repositorio.
- Evaluacion de pipelines de RL: comparar la implementacion propia de GSPO sobre Megatron-LM con resultados publicados, gracias a los scripts de paridad de log-probabilidades y de exportacion.
- Generacion de soluciones matematicas verificables: el formato `\boxed{}` permite extraer y validar automaticamente la respuesta final en tareas tipo MATH-500, AIME o AMC.
- Docencia y divulgacion: el modelo sirve como ejemplo tangible de como el RL modifica un modelo base, con un 9,69% de pesos alterados y checkpoints intermedios para inspeccion.
- Prototipado de tutores matematicos en ingles: con 3,1 GB en bf16 cabe en GPUs de consumo y permite desplegar un asistente de resolucion de problemas paso a paso en local.
- Pruebas de regresion de infraestructura: validar que un stack de entrenamiento (Megatron-LM, exportacion a safetensors, paridad con transformers y vLLM) funciona de extremo a extremo antes de escalar a modelos mayores.
- Experimentos de decodificacion: comparar muestreo a temperatura 1.0 frente a decodificacion greedy (`do_sample=False`) para medir la varianza en exactitud matematica.

## Benchmarks y rendimiento

| Checkpoint | MATH-500 avg@8 | Media de seis conjuntos de test |
|---|---|---|
| Base (Qwen2.5-Math-1.5B) | 21,77% | 9,67% |
| Actualizacion 50 (`iter_0000050`) | 41,4% (+19,65 puntos) | no medido |
| Actualizacion 100 (`iter_0000100`, pesos HF) | 53,95% (+32,17 puntos; SE 1,41, t pareada 22,9) | 23,21% (+13,54 puntos, t 15,2) |

Los seis conjuntos de test son MATH-500, AIME 2024, AIME 2025, AMC 2023, Minerva Math y OlympiadBench. Referencia externa citada por el autor: el brazo Dense de PocketRL en el mismo punto ronda el 53,5% en MATH-500 y el 23% en la media de seis conjuntos, leidos de sus figuras. Ruido de evaluacion: repetir la evaluacion de los mismos pesos movio MATH-500 avg@8 en 0,33 puntos (SE 0,86, p 0,72). Advertencia del autor: se trata de una sola semilla.

## Requisitos de hardware

- VRAM estimada: 3,1 GB para los pesos en bf16; en torno a 4-5 GB con overhead de activaciones y cache KV para respuestas de hasta 3.584 tokens.
- Cabe en GPUs de consumo: el autor lo ejecuta en una RTX 3060 de 6 GB (una respuesta de 669 tokens tardo 11 s).
- GPUs recomendadas: RTX 3060 o superior para inferencia local; A100/H100 no son necesarias para este tamano, pero aceleran el barrido de evaluacion.
- Opciones de despliegue: `transformers` 4.57 o superior, vLLM, SGLang y text-generation-inference (el layout es el estandar de Qwen2). El repositorio incluye `generation_config.json` con temperatura 1.0, sin top-k ni top-p, y maximo de 3.584 tokens.
- Latencia y throughput: 11 s por respuesta de 669 tokens en RTX 3060 segun el autor; no se publican cifras de throughput agregado.
- Tambien se puede cargar en Megatron-LM con los scripts del repositorio publico del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Akontabu (este modelo) | 1,54 B | no disponible (familia Qwen2.5: 32.768) | 53,95% avg@8 | Apache 2.0 | Hugging Face |
| Qwen2.5-Math-1.5B (base) | 1,54 B | 32.768 (familia) | 21,77% avg@8 | Apache 2.0 | Hugging Face |
| PocketRL brazo Dense (referencia citada) | no disponible | no disponible | ~53,5% avg@8 | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada; las cifras de PocketRL proceden de las figuras citadas por el autor y no de una evaluacion independiente.

## Limitaciones y advertencias

- Entrenado con una sola semilla; el autor advierte explicitamente de que no hay replicas.
- Solo declara ingles; el rendimiento en castellano no esta evaluado.
- Especializado en matematicas: degradara el rendimiento en tareas generales de texto respecto a un modelo de proposito general del mismo tamano.
- Riesgo de alucinacion en los bloques `output` de codigo: el modelo escribe Python y una salida simulada que nunca se ejecuta; esa salida es una prediccion y puede ser incorrecta.
- La evaluacion se hizo con el prompt de sistema exacto de PocketRL; usar otro prompt puede alterar sustancialmente los resultados.
- El checkpoint de control esta pensado como verificacion metodologica, no como modelo de produccion; no hay garantias de robustez ni de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero se heredan las condiciones y avisos del modelo base Qwen2.5-Math-1.5B.
- El repositorio ocupa 9,3 GB por incluir checkpoints Megatron ademas de los safetensors; conviene descargar solo los archivos necesarios.
- La demo publica del autor solo esta en linea mientras su portatil esta encendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/paboagye/mini-deepseek-v4-control-qwen2.5-math-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B
- Serie de blog "Mini DeepSeek V4": https://poaboagye.github.io/blog/00-start-here/
- Entrada de la ejecucion de control (Parte 14): https://poaboagye.github.io/blog/14-control-run/
- Demo interactiva: https://poaboagye.github.io/demo/
- Repositorio de codigo: https://github.com/poaboagye/mini-deepseek-v4-public
- Guia de la ejecucion de control: https://poaboagye.github.io/guide/control-run/
- Guia de conversion de checkpoints: https://poaboagye.github.io/guide/conv
