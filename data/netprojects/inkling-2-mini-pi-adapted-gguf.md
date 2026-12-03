# netprojects/Inkling-2-Mini-pi-adapted-GGUF

## Resumen

Inkling-2-Mini-pi-adapted-GGUF es una colección de cuantizaciones GGUF del modelo Inkling-2-Mini-pi-adapted, publicado por NetProjects (Internet Projects Ltd). El modelo subyacente es un adaptador LoRA entrenado por Harness Hub sobre thinkingmachines/Inkling-2-Mini, el modelo de Thinking Machines Lab. El adaptador se entrenó con aprendizaje por refuerzo (AsyncGRPO de TRL) para operar el agente de programación pi con esfuerzo de razonamiento alto, y resuelve más tareas de programación agéntica consumiendo aproximadamente un 40% menos de tokens de salida y un tercio menos de llamadas a herramientas.

Este repositorio no contiene el modelo original, sino builds GGUF de 2 a 6 bits del modelo fusionado (merged) que Harness Hub publica en Q8_0 (27,8 GB). NetProjects genera cada tamaño con su propia matriz de importancia (importance matrix) calculada sobre el modelo fusionado y con tipos por tensor que siguen las recetas UD de Unsloth para Inkling 2 Mini. Para cada tamaño se construyeron tanto la mezcla estilo UD como una cuantización estándar de llama.cpp con la misma matriz de importancia, conservando la que queda más cerca del Q8_0.

El modelo es de arquitectura MoE (mixture of experts) con 26.070.385.152 parámetros totales, pipeline image-text-to-text (incluye proyector de visión), licencia Apache-2.0 y soporte de tool calling mediante plantilla Jinja en llama.cpp. Es relevante para quienes quieren ejecutar localmente un agente de programación con capacidades multimodales en hardware de consumo, con opciones desde unos 10 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); etiqueta `inkling2_loop` en el repo |
| Parametros totales | 26.070.385.152 (26,07 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (según el ejemplo de uso con `-c 131072`) |
| Tipos de cuantizacion | Q2_K_XL, IQ3_XXS, Q3_K_XL, Q4_K_XL, Q5_K_M, Q6_K; proyector de visión Q8_0; builds MLX de 2 a 8 bits en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0, sujeta además a la Model Acceptable Use Policy de Thinking Machines |
| Formato de pesos | GGUF (llama.cpp); builds MLX en repos aparte |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini, de Thinking Machines Lab, es un transformer con mezcla de expertos (MoE) de 26,07 mil millones de parámetros totales y capacidades multimodales de imagen y texto (pipeline image-text-to-text). Sobre él, Harness Hub entrenó un adaptador LoRA mediante aprendizaje por refuerzo con AsyncGRPO de TRL, con el objetivo de que el modelo opere el agente de programación pi con esfuerzo de razonamiento alto. El adaptador se entrenó y evaluó con la API `openai-completions` de pi, no con la Responses API.

NetProjects parte del modelo fusionado en Q8_0 publicado por Harness Hub y genera las cuantizaciones con su propia matriz de importancia calculada sobre ese modelo fusionado. Los tipos por tensor siguen las recetas UD de Unsloth para Inkling 2 Mini. Para cada tamaño se compararon la mezcla estilo UD y una cuantización estándar de llama.cpp con la misma matriz de importancia, y se conservó la de menor KLD a tamaño similar. El proyector de visión (`mmproj-Inkling-2-Mini-Q8_0.gguf`) es el de ggml-org, sin cambios.

## Capacidades

- Generación de texto y razonamiento con esfuerzo de razonamiento alto (el adaptador no fue entrenado para esfuerzo `none`).
- Programación agéntica: resolución de tareas de ingeniería de software y uso de terminal mediante el agente pi.
- Tool calling / function calling, habilitado en llama.cpp con la opción `--jinja`.
- Entrada de imágenes mediante el proyector de visión (`--mmproj`), con pipeline image-text-to-text.
- Operación como agente multi-paso con llamadas a herramientas y razonamiento encadenado.
- Etiquetas think para el modo de razonamiento, según la model card.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agente de programación local: desplegar el modelo con `llama-server` y apuntar el agente pi a la API `openai-completions` en `http://localhost:8000/v1`; el adaptador fue entrenado específicamente para este flujo y reduce el consumo de tokens y llamadas a herramientas.
- Automatización de tareas de terminal: el adaptador mejora Terminal-Bench 2.1 (56,9% avg@3 frente a 44,2% del base), por lo que encaja en flujos que requieren ejecutar comandos y corregir errores sobre la marcha.
- Resolución de issues de software: con SWE-bench Pro en 70,6% a un intento, es adecuado para pipelines que reciben una descripción de bug y deben producir un parche verificable.
- Asistencia de código en CI/CD: integrado como servidor compatible con la API de chat completions de OpenAI, puede conectarse a herramientas que ya hablan ese protocolo para revisar cambios o generar correcciones.
- Análisis de capturas y diagramas: gracias al proyector de visión, puede recibir imágenes junto con texto para tareas como interpretar errores en capturas de pantalla o diagramas de arquitectura.
- Despliegue en hardware de consumo: las builds de 2 a 4 bits (desde 10,28 GB) permiten ejecutar el agente en una GPU de consumo o en Apple Silicon con las builds MLX, manteniendo una fidelidad razonable respecto al Q8_0.
- Prototipado de agentes sin conexión: al ejecutarse con llama.cpp en local, sirve para desarrollar y probar flujos agénticos sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados publicados por Harness Hub (bf16 + adaptador en vLLM, pi 1.7.0, razonamiento `high`, comparación emparejada):

| Benchmark | Inkling 2 Mini | pi-adapted | Diferencia |
|---|---|---|---|
| Terminal-Bench 2.1, avg@3, 1 h | 44,2% | 56,9% | +12,7 ± 6,4 |
| Terminal-Bench 2.1, pass@3, 1 h | 56,2% | 70,8% | +14,6 ± 8,0 |
| SWE-bench Pro (hard 51), 1 intento, 2 h | 66,7% | 70,6% | +3,9 ± 14,5 |
| Tokens de salida en tareas resueltas por ambos, Terminal-Bench 2.1 | 15,8k | 9,8k | −38% |
| Tokens de salida en tareas resueltas por ambos, SWE-bench Pro | 39,2k | 23,6k | −40% |
| Llamadas a herramientas en tareas resueltas por ambos, SWE-bench Pro | 72 | 48 | −33% |

Fidelidad de las cuantizaciones respecto al Q8_0 (KLD y mismo token superior, medidos con `llama-perplexity` sobre texto reservado, fragmentos de 512 tokens):

| Archivo | Tamano | KLD vs Q8_0 | Mismo token superior | Receta |
|---|---|---|---|---|
| Q2_K_XL | 10,28 GB | 0,0610 | 89,0% | mezcla UD, 34% menos KLD que Q2_K estándar |
| IQ3_XXS | 11,66 GB | 0,0299 | 92,2% | mezcla UD, 45% menos KLD que IQ3_XXS estándar |
| Q3_K_XL | 13,63 GB | 0,0160 | 94,1% | mezcla UD, 44% menos KLD que Q3_K_M estándar |
| Q4_K_XL | 17,63 GB | 0,0079 | 95,8% | mezcla UD, 38% menos KLD que Q4_K_M estándar |
| Q5_K_M | 19,91 GB | 0,0059 | 96,5% | Q5_K_M estándar + matriz de importancia propia |
| Q6_K | 23,49 GB | 0,0037 | 97,1% | Q6_K estándar + matriz de importancia propia |

## Requisitos de hardware

- VRAM estimada: aproximadamente 10,3 GB para Q2_K_XL, 11,7 GB para IQ3_XXS, 13,6 GB para Q3_K_XL, 17,6 GB para Q4_K_XL, 19,9 GB para Q5_K_M y 23,5 GB para Q6_K, más el proyector de visión si se usa entrada de imágenes.
- GPU recomendadas: no disponible de forma explícita en la información proporcionada; por tamaño, las builds de 2 a 4 bits caben en GPUs de consumo con 16-24 GB, y las de 5 y 6 bits requieren GPUs de 24 GB o profesionales.
- Cabe en GPU de consumo: sí, al menos las builds Q2_K_XL, IQ3_XXS y Q3_K_XL en tarjetas de 12-16 GB; Q4_K_XL en 24 GB.
- Apple Silicon: builds MLX específicas en repos separados (4-8 bits, LayerFit de 4, 3, 2.5 y 2 bits).
- Opciones de despliegue: llama.cpp (`llama-server`, con `--jinja` para tool calls y `--mmproj` para imágenes); vLLM para el modelo fusionado en bf16 (usado en la evaluación de Harness Hub); MLX en Apple Silicon.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento agéntico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-pi-adapted (este repo, GGUF) | 26,07 mil millones | 131.072 | Terminal-Bench 2.1: 56,9% avg@3; SWE-bench Pro: 70,6% | Apache-2.0 | GGUF de 2 a 6 bits, MLX |
| Inkling-2-Mini (base, Thinking Machines) | 26,07 mil millones | no disponible | Terminal-Bench 2.1: 44,2% avg@3; SWE-bench Pro: 66,7% | Apache-2.0 | modelo base |
| Inkling-2-Mini-pi-adapted (Q8_0 de Harness Hub) | 26,07 mil millones | no disponible | mismas cifras que el adaptador | Apache-2.0 | Q8_0 (27,8 GB) |

No se dispone en la información proporcionada de comparaciones con modelos de otros desarrolladores de la misma categoría.

## Limitaciones y advertencias

- El adaptador se entrenó con esfuerzo de razonamiento `high`; no fue entrenado para esfuerzo `none`, por lo que usar ese modo puede degradar el comportamiento.
- Se entrenó y evaluó con la API `openai-completions` de pi, no con la Responses API; usarlo con esta última no está validado.
- Requiere una versión reciente de llama.cpp con soporte para Inkling 2 Mini.
- El tool calling depende de `--jinja`; sin esa opción no funcionará.
- Los benchmarks publicados corresponden al modelo en bf16 + adaptador en vLLM; las cuantizaciones GGUF introducen pérdida adicional, cuantificada por el KLD frente al Q8_0 (de 0,0037 en Q6_K a 0,0610 en Q2_K_XL).
- Las builds de 2 y 3 bits conservan solo el 89-94% del token superior del Q8_0, lo que puede afectar a tareas sensibles a la precisión.
- Licencia Apache-2.0, pero el uso está además sujeto a la Model Acceptable Use Policy de Thinking Machines.
- Sesgos conocidos, riesgo de alucinación e idiomas soportados: no disponible en la información proporcionada.
- NetProjects no está afiliado a Thinking Machines, Hugging Face ni Unsloth.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-GGUF
- Modelo base (adaptador): https://huggingface.co/harness-hub/Inkling-2-Mini-pi-adapted
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Agente pi: https://github.com/earendil-works/pi
- Builds UD de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Build MLX 4-8 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-MLX-4-8bit
- Build MLX LayerFit 4 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-4bit
- Build MLX LayerFit 3 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-3bit
- Build MLX LayerFit 2.5 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2.5bit
- Build MLX LayerFit 2 bits: https://huggingface.co/netprojects/Inkling-2-Mini-pi-adapted-LayerFit-MLX-2bit
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
- Más builds de NetProjects: https://huggingface.co/netprojects
- Sitio de NetProjects: https://netprojects.com
