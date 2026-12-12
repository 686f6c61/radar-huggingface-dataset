# rudkoLA/gemma-3-4b-uk-math-pal-exp2a_sft_distilled

## Resumen

`gemma-3-4b-uk-math-pal-exp2a_sft_distilled` es un adaptador LoRA sobre `google/gemma-3-4b-it` desarrollado por el usuario rudkoLA en el contexto de la asignatura UCU Artificial Intelligence 2026 (Homework 4). Su objetivo es resolver problemas de enunciado matematicos de quinto de primaria en ucraniano mediante Program-Aided Language (PAL), es decir, generando codigo Python que se ejecuta en un sandbox para calcular la respuesta final en lugar de razonar directamente en lenguaje natural.

El adaptador se entrena con destilacion desde un modelo profesor (`Qwen/Qwen3-4B`) que genera soluciones PAL verificadas por ejecucion. Solo se retienen los scripts Python cuyo resultado normalizado coincide exactamente con la respuesta de referencia, lo que produce un conjunto de 1.210 ejemplos verificados de los 1.220 del split de entrenamiento. Sobre el split de validacion fijo de 306 problemas, el adaptador alcanza un 99,67% de acierto, frente al 91,83% del prompting PAL con normalizacion IEEE-754 sobre el modelo base sin ajustar.

Se trata de un artefacto de investigacion docente, no de un modelo de proposito general: el repositorio contiene unicamente los pesos del adaptador (0,2 GB), requiere descargar el modelo base y esta especializado en un unico dominio y un unico idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptador LoRA |
| Parametros totales | 4B en el modelo base; adaptador LoRA con r=16 sobre 7 modulos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de gemma-3-4b-it) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | ucraniano (uk); el modelo base es multilingue |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | google/gemma-3-4b-it |
| Modelo profesor | Qwen/Qwen3-4B |
| Configuracion LoRA | r=16, alpha=32, dropout=0.05 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-4b-it`, un transformer decoder-only de 4.000 millones de parametros. El ajuste es un LoRA de rango 16 y alpha 32 con dropout 0,05, aplicado sobre las proyecciones de atencion (q, k, v, o) y las proyecciones del bloque feed-forward (gate, up, down). El entrenamiento se realizo en una NVIDIA L4 de 24 GB en Google Colab con `bfloat16` nativo.

El conjunto de entrenamiento se construyo exclusivamente a partir del split estratificado fijo de entrenamiento (1.220 filas, `seed=42`, estratificado por la variable `skill`), sin solapamiento con el split de validacion (306 filas) ni con `test.csv`. Para cada problema, el modelo profesor `Qwen/Qwen3-4B` genero k=4 candidatos de script Python PAL; cada script se ejecuto en un sandbox restringido (con acceso a `math`, `Fraction`, `Decimal`, `ROUND_HALF_UP`, `gcd` y `lcm`) y solo se conservo si su salida normalizada coincidia exactamente con la respuesta correcta. Se obtuvieron 1.210 ejemplos verificados. El SFT se ejecuto durante 3 epocas con LR coseno de 0,0002, batch efectivo de 16 y enmascaramiento de perdida solo en la completion (completion-only loss masking), de modo que el modelo aprende a producir el codigo PAL y no a reproducir el enunciado.

La innovacion principal es el uso combinado de destilacion con verificacion por ejecucion y PAL: el modelo no aprende a calcular directamente, sino a emitir codigo Python correcto cuyo resultado es la respuesta. Esto traslada la aritmetica al interprete y reduce los errores de calculo tipicos de los modelos pequenos.

## Capacidades

- Generacion de codigo Python para resolver problemas aritmeticos de enunciado (PAL) en ucraniano.
- Razonamiento matematico de nivel de quinto de primaria: operaciones con enteros, fracciones, decimales, redondeo, MCD y MCM.
- Soporte de tool calling heredado del modelo base (`gemma-3-4b-it`) y del formato `tool_use` usado en el prompting PAL.
- Capacidades multilingues heredadas del modelo base, aunque el ajuste esta orientado a ucraniano.
- Capacidades de vision heredadas del modelo base (Gemma 3 es multimodal), no evaluadas ni ajustadas en este adaptador.
- No se documenta modo thinking explicito ni etiquetas think en la model card.

## Casos de uso

- Evaluacion academica de tecnicas PAL: el adaptador sirve como referencia para comparar prompting PAL frente a SFT con destilacion verificada en un benchmark controlado de 306 problemas.
- Tutoria matematica en ucraniano: el modelo puede generar la solucion paso a paso en codigo Python y ejecutarla para dar una respuesta verificable a problemas de primaria.
- Generacion de datasets sinteticos verificados: el pipeline (profesor genera k candidatos, sandbox verifica, se retienen los correctos) puede reutilizarse para crear corpus de entrenamiento en otros dominios.
- Investigacion sobre destilacion con verificacion por ejecucion: permite estudiar como la verificacion programatica mejora la precision frente al razonamiento en lenguaje natural.
- Prototipado de asistentes educativos: integrado en una aplicacion de refuerzo escolar para alumnado ucraniano de primaria, con ejecucion del codigo en un interprete aislado.
- Baseline para experimentos de LoRA en modelos de 4B: la configuracion (r=16, alpha=32, 7 modulos) y los resultados de validacion sirven como punto de partida reproducible en una GPU de 24 GB.
- Demostracion docente de pipelines SFT con PEFT: el repositorio ilustra el flujo completo desde la generacion de datos hasta la evaluacion sobre un split fijo.

## Benchmarks y rendimiento

Resultados sobre el split de validacion fijo de 306 problemas estratificados (`seed=42`), segun la model card:

| Experimento | Metodo | Precision de validacion | Correctos / 306 |
|---|---|---|---|
| Part 1: Gemma-3-4B CoT | Prompting (CoT) | 79,74% | 244 / 306 |
| Part 1: Gemma-3-4B PAL (Raw) | Prompting (tool_use, raw) | 90,85% | 278 / 306 |
| Part 1: Gemma-3-4B PAL (Same Norm) | Prompting (tool_use, normalizacion IEEE-754) | 91,83% | 281 / 306 |
| Part 2: Gemma-3-4B LoRA SFT | PAL verificado con Qwen3-4B + LoRA SFT | 99,67% | 305 / 306 |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 4B en `bfloat16` requiere aproximadamente 8-9 GB; el adaptador anade unos pocos cientos de MB. En cuantizacion de 4 bits, la huella se reduce a unos 3-4 GB, aunque no se documentan cuantizaciones oficiales del adaptador.
- GPU recomendadas: NVIDIA L4 (24 GB, usada en el entrenamiento), A100, H100 o RTX 4090 para inferencia en `bfloat16` sin cuantizar.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en `bfloat16` (por ejemplo RTX 3070/4060 Ti) y en tarjetas con 4-6 GB si se cuantiza el modelo base.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card); vLLM y TGI pueden servir el modelo base fusionando el adaptador, aunque no se documenta el procedimiento; llama.cpp y Ollama requeririan convertir el adaptador a GGUF, no documentado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-3-4b-uk-math-pal-exp2a_sft_distilled (este) | 4B + LoRA r=16 | no disponible | PAL + SFT destilado, ucraniano, matematicas de primaria | Gemma | Hugging Face (adaptador) |
| google/gemma-3-4b-it | 4B | no disponible | Modelo base instructivo multimodal | Gemma | Hugging Face |
| Qwen/Qwen3-4B (profesor) | 4B | no disponible | Modelo generalista usado como profesor | no disponible | Hugging Face |

La comparacion directa con otros adaptadores especializados en matematicas en ucraniano no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador esta entrenado solo para problemas de matematicas de quinto de primaria en ucraniano; su rendimiento fuera de ese dominio no esta evaluado y probablemente degrade las capacidades generales del modelo base.
- Riesgo de sobreajuste al split: el 99,67% se mide sobre el mismo split de validacion usado para guiar el desarrollo; no hay resultados en `test.csv` en la informacion disponible.
- Dependencia de ejecucion: el modelo asume un entorno con interprete Python y las librerias del sandbox (`math`, `Fraction`, `Decimal`, `gcd`, `lcm`); sin ejecucion, la respuesta no esta verificada.
- Riesgo de alucinacion: el modelo puede generar codigo Python sintacticamente valido pero logicamente incorrecto en problemas fuera de la distribucion de entrenamiento.
- Sesgos: no documentados; al derivar de Gemma 3 y de un corpus academico ucraniano, puede reflejar sesgos del modelo base y del dataset.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Google para la familia Gemma; es necesario revisarlos antes de desplegar en produccion.
- Idiomas: el ajuste esta orientado a ucraniano; el soporte de otros idiomas depende del modelo base y no se ha evaluado.
- Repositorio de investigacion: 0 descargas y 0 likes en el momento de la consulta, sin mantenimiento documentado ni versionado posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rudkoLA/gemma-3-4b-uk-math-pal-exp2a_sft_distilled
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-4B
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms
