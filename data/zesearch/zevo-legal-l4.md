# Zesearch/Zevo-Legal-L4

## Resumen

Zevo-Legal-L4 es un adaptador LoRA para el modelo Qwen/Qwen3-8B, especializado en tareas de derecho y publicado por Zesearch dentro de su programa de evolucion autonoma de modelos. El adaptador se ha generado mediante un proceso automatizado en el que el propio sistema Zevo selecciona el modelo base, el metodo de entrenamiento, los datos y los detalles de ejecucion; en este caso, la iteracion seleccionada es la 15 y el metodo de entrenamiento de la etapa final es GRPO (Group Relative Policy Optimization). El resultado es un adaptador de aproximadamente 0,4 GB que no incluye los pesos del modelo base y que debe cargarse sobre Qwen3-8B.

El modelo aborda la necesidad de disponer de asistentes especializados en dominio juridico con un coste de entrenamiento y despliegue reducido, ya que al ser un adaptador PEFT se puede superponer a un Qwen3-8B ya desplegado. La model card reporta resultados en tres benchmarks juridicos (MMLU-Law, MMLU-Pro-Law y CaseHOLD) tanto en validacion como en test, con una media de suite de 56,93 % en validacion y 60,62 % en test, por encima del baseline inicial reportado (53,86 %) y de la referencia humana de entrenamiento (48,63 %).

Es relevante ahora porque ejemplifica una tendencia creciente: la generacion de adaptadores de dominio mediante pipelines de evolucion autonoma, con trazabilidad publica del run de entrenamiento y evaluacion independiente del checkpoint seleccionado. No obstante, se trata de un artefacto de investigacion con solo 23 descargas y sin likes, orientado al estudio de la evolucion autonoma de modelos mas que a un uso productivo inmediato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter sobre transformer decoder-only (Qwen3-8B) |
| Parametros totales | no disponible (adaptador de ~0,4 GB; el base Qwen3-8B tiene 8 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-8B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; admite las cuantizaciones del base) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3-8B, un transformer decoder-only de 8 mil millones de parametros. El repositorio contiene unicamente el adaptador LoRA (0,4 GB), no los pesos del modelo base, por lo que la inferencia requiere cargar Qwen3-8B y superponer el adaptador mediante `peft.PeftModel`. El tokenizer y la plantilla de chat incluidos en el repositorio deben usarse tal cual, segun indica el autor.

El entrenamiento se realizo mediante evolucion autonoma de modelos a nivel L4: el sistema Zevo eligio el modelo base, el metodo de entrenamiento, los datos y los detalles de ejecucion. La etapa final seleccionada emplea GRPO, un algoritmo de optimizacion por politicas con recompensas relativas dentro de grupos, habitualmente usado para ajuste de razonamiento y respuestas. El checkpoint liberado es el retenido y seleccionado por validacion, que no tiene por que coincidir con la ultima iteracion entrenada; los resultados de test se evaluaron de forma independiente y no se usaron para la seleccion. El run publico incluye el diario del experimento y el historial de entrenamiento, aunque el repositorio excluye el estado del optimizador y los logs internos de ejecucion.

## Capacidades

- Generacion de texto en dominio juridico, orientada a preguntas de opcion multiple sobre derecho.
- Razonamiento juridico guiado: la plantilla de sistema del autor pide identificar la regla o doctrina aplicable y aplicarla a los hechos en un maximo de cuatro frases.
- Formato de respuesta estructurado con linea final `Final Answer: X` para tareas de eleccion multiple.
- Capacidad conversacional (etiqueta `conversational` en los tags del repositorio).
- Entrenamiento con GRPO, lo que sugiere optimizacion hacia respuestas correctas y razonamiento acotado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card (`language: en`).
- Capacidades especiales (vision, audio, modo thinking): no disponible; las capacidades del base Qwen3-8B no se documentan en esta ficha.

## Casos de uso

- Evaluacion de investigacion en evolucion autonoma de modelos: el adaptador sirve como artefacto reproducible para estudiar como un pipeline autonomo selecciona base, datos y metodo (GRPO) y que resultados obtiene en benchmarks juridicos, con run publico trazable.
- Respuesta a preguntas juridicas de opcion multiple: el modelo esta ajustado para identificar la regla aplicable y emitir una respuesta final con formato `Final Answer: X`, lo que encaja en entornos de evaluacion tipo MMLU-Law y CaseHOLD.
- Prototipado de asistentes legales en ingles: al ser un adaptador ligero sobre Qwen3-8B, permite experimentar con un asistente de dominio juridico sin entrenar un modelo desde cero ni duplicar los pesos base.
- Clasificacion y analisis de casos legales: la capacidad de razonar sobre doctrina y hechos en pocas frases puede usarse para tareas de analisis de supuestos y seleccion de la opcion mas adecuada en conjuntos de casos.
- Investigacion comparativa de adaptadores de dominio: permite comparar el rendimiento de un adaptador entrenado por evolucion autonoma frente a alternativas entrenadas manualmente sobre el mismo base.
- Integracion en pipelines de evaluacion juridica: el formato de salida estructurado facilita el parseo automatico de respuestas en harness de evaluacion y en pruebas de regresion de modelos legales.
- Experimentacion con PEFT en produccion controlada: al ser un adaptador pequeno (0,4 GB), se puede superponer a un despliegue existente de Qwen3-8B para pruebas A/B de especializacion juridica.

## Benchmarks y rendimiento

Los datos proceden de la model card. Las puntuaciones son porcentajes; la media de suite da el mismo peso a cada benchmark dentro del split. Validacion y test usan conjuntos distintos y no deben compararse como intercambiables.

| Metrica | Puntuacion (%) |
|---|---:|
| Media de suite en validacion | 56,93 |
| Media de suite en test | 60,62 |
| Baseline inicial en test (comparacion del paper) | 53,86 |
| Referencia humana en test (comparacion del paper) | 48,63 |

| Benchmark | Validacion (%) | Test (%) |
|---|---:|---:|
| MMLU-Law | 54,71 | 66,56 |
| MMLU-Pro-Law | 39,89 | 39,82 |
| CaseHOLD | 76,20 | 75,48 |

Nota del autor: el baseline y la referencia humana siguen las tablas del paper; los baselines compartidos del modelo inicial se promedian entre sus evaluaciones de referencia, se excluye el baseline marcado de Medicine L2 y L4 usa el baseline de su modelo base seleccionado. "Human Ref." denota un checkpoint de referencia disenado por humanos, no la precision humana, y las comparaciones pueden implicar modelos base distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al requerir Qwen3-8B completo, se necesita memoria suficiente para los 8 mil millones de parametros del base mas el adaptador (0,4 GB). En fp16 el base ronda los 16 GB; en cuantizaciones de 8 o 4 bits se reduce aproximadamente a la mitad o a un cuarto, respectivamente.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del base, GPUs de 24 GB o mas (por ejemplo RTX 4090, A100, H100) son las candidatas habituales para fp16, y GPUs consumer de 8-16 GB podrian alojar versiones cuantizadas del base.
- Cabe en consumer GPU: probablemente si, mediante cuantizacion del base; no confirmado en la informacion disponible.
- Opciones de despliegue: carga mediante `transformers` + `peft` segun el ejemplo del autor; otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Legal-L4 | Adaptador sobre Qwen3-8B (8B base) | no disponible | LoRA + GRPO para derecho, evolucion autonoma | apache-2.0 | Hugging Face (23 descargas) |
| Qwen/Qwen3-8B (base) | 8B | no disponible en esta ficha | Modelo generalista | no disponible en esta ficha | Hugging Face |
| Alternativas juridicas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa fiable mas alla del baseline y la referencia humana reportados por el autor.

## Limitaciones y advertencias

- El modelo se libera para investigacion sobre evolucion autonoma de modelos; las puntuaciones describen la suite evaluada y no garantizan fiabilidad en entradas arbitrarias.
- No sustituye el juicio legal profesional; las salidas pueden ser incorrectas o sesgadas.
- Solo soporta ingles segun la model card, lo que limita su uso en castellano u otros idiomas.
- El repositorio contiene solo el adaptador; es imprescindible cargar exactamente Qwen/Qwen3-8B y usar el tokenizer y la plantilla de chat incluidos.
- El checkpoint seleccionado es el retenido por validacion, no necesariamente el ultimo entrenado; los resultados de test no se usaron para la seleccion, pero validacion y test no son conjuntos intercambiables.
- El uso esta sujeto a la licencia y terminos del modelo base ademas de la licencia apache-2.0 del adaptador.
- Riesgo de alucinacion juridica: el ajuste a formato de opcion multiple puede producir respuestas con formato correcto pero contenido erroneo.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Popularidad muy baja (23 descargas, 0 likes) y ausencia de validacion externa, lo que desaconseja su uso en produccion sin evaluacion propia.
- El repositorio excluye el estado del optimizador y los logs internos, lo que limita la reproducibilidad completa del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zesearch/Zevo-Legal-L4
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Run publico del experimento: https://console.zevoai.dev/runs/33aa2626-ec50-4e1b-b6c3-271966861ae1?from=public
- Coleccion Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Coleccion Law: https://huggingface.co/collections/Zesearch/zevo-law-6b14a9ed55c6efc2c72165ff
