# RedHatAI/GLM-5.3-speculator.dspark

## Resumen

RedHatAI/GLM-5.3-speculator.dspark es un modelo borrador (*draft model*) para decodificación especulativa del modelo objetivo zai-org/GLM-5.3, desarrollado por Red Hat AI con la librería Speculators (version `0.7.0.dev108`). No es un modelo generativo autonomo: su funcion es proponer hasta 8 tokens por paso de decodificacion que el modelo objetivo verifica en paralelo, reduciendo la latencia de inferencia sin alterar la distribucion de salida.

La arquitectura es `DSparkDraftModel`, un backbone de 3 capas estilo Qwen3 que consume estados ocultos auxiliares de las capas 2, 20, 39, 58 y 75 de GLM-5.3. Incorpora una cabeza Markov (rango 256) para modelar dependencias intra-bloque y una cabeza de confianza que predice la aceptacion por posicion. El checkpoint tiene 1.249.565.313 parametros en bfloat16 (repo de 2,5 GB) y soporta la ventana nativa de GLM-5.3 de 1.048.576 tokens.

Su relevancia es practica: en el tramo de 524K a 1M tokens de la evaluacion MRCR alcanza una tasa de aceptacion del 41,16% con una longitud media aceptada de 4,293 tokens, lo que se traduce en aceleracion medible en cargas de contexto largo donde la decodificacion autoregresiva es el cuello de botella.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSparkDraftModel (backbone de 3 capas estilo Qwen3; modelo objetivo GlmMoeDsaForCausalLM) |
| Parametros totales | 1.249.565.313 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (heredada de GLM-5.3) |
| Tipos de cuantizacion | no disponible (checkpoint en bfloat16; el modelo objetivo tiene variante NVFP4) |
| Idiomas soportados | no disponible |
| Licencia | glm-5.3 (licencia personalizada de GLM-5.3, etiquetada como `other`) |
| Formato de pesos | safetensors, bfloat16 |
| Libreria | speculators |
| Longitud maxima de borrador | 8 tokens |
| Capas objetivo auxiliares | 2, 20, 39, 58, 75 |
| Cabeza Markov | Vanilla, rango 256 |
| Cabeza de confianza | Activada, con caracteristicas Markov |
| Vocabulario del borrador | 154880 |
| Longitud de secuencia de entrenamiento | 8192 |
| Anclas maximas | 1024 |
| Fecha de publicacion | 2026-09-16 (version 1.0) |
| Hardware de validacion | 8x NVIDIA B300, TP=4 |

## Arquitectura y entrenamiento

El modelo implementa el algoritmo de decodificacion especulativa DSpark, una extension de DFlash que anade dos componentes: una cabeza Markov que modela las dependencias entre tokens dentro del bloque propuesto y una cabeza de confianza que estima la probabilidad de aceptacion de cada posicion, lo que permite al verificador ajustar dinamicamente cuantos tokens aceptar. El borrador de 3 capas consume los estados ocultos de las capas 2, 20, 39, 58 y 75 del objetivo GLM-5.3, de modo que dispone de informacion intermedia del modelo grande sin duplicar su coste de computo.

El entrenamiento se realizo con la libreria Speculators: se partio de un checkpoint D-Spark de GLM-5.3 (*warm start*) y se entreno durante una epoca completa sobre 1.811.739 secuencias de 8.192 tokens. La extraccion de estados ocultos se ejecuto mediante vLLM mientras cuatro rangos FSDP entrenaban el borrador, con funcion de perdida combinada `ce: 0.1` y `tv: 0.9`, tasa de aprendizaje 1e-4 y 88.226 pasos de optimizador completados. El computo de entrenamiento fue proporcionado por Verda.

## Capacidades

- Decodificacion especulativa: propone hasta 8 tokens por paso de decodificacion para el objetivo GLM-5.3, verificados en paralelo por el modelo grande.
- Prediccion de aceptacion por posicion mediante cabeza de confianza con caracteristicas Markov, lo que permite truncar el borrador antes de la verificacion.
- Modelado de dependencias intra-bloque mediante cabeza Markov de rango 256.
- Soporte de contexto largo: ventana nativa de 1.048.576 tokens, con evaluacion especifica en el tramo de 524K a 1M tokens (MRCR).
- Integracion con vLLM mediante `--speculative-config` con `method: "dspark"` y `num_speculative_tokens: 8`.
- No genera texto de forma autonoma ni soporta tool calling, agentes, vision o audio por si mismo: esas capacidades residen en el modelo objetivo GLM-5.3.

## Casos de uso

- Aceleracion de inferencia en produccion con vLLM: se sirve GLM-5.3 con `--speculative-config` apuntando a este borrador para reducir la latencia por token en despliegues existentes, sin cambiar el modelo servido ni la calidad de las respuestas.
- Procesamiento de documentos largos (RAG a escala de cientos de miles de tokens): en el tramo de 524K a 1M tokens de MRCR la tasa de aceptacion es del 41,16% con longitud media de 4,293 tokens; en el conjunto `rag` la longitud aceptada es de 3,74 tokens, lo que amortiza el coste de decodificacion en contextos extensos.
- Generacion de codigo en pipelines de CI/CD: en HumanEval la longitud aceptada es de 4,76 tokens (85,4% en la primera posicion), por lo que tareas de autocompletado y generacion de codigo se benefician de forma notable.
- Razonamiento matematico y STEM: `math_reasoning` presenta la mayor longitud aceptada de la tabla (6,13 tokens, 92,7% en posicion 0), lo que hace al borrador especialmente adecuado para cargas de razonamiento paso a paso.
- Resumen de documentos: el conjunto `summarization` alcanza 3,92 tokens de longitud aceptada y 83,4% en la primera posicion; en Speedbench, summarization es la categoria con mayor tasa de aceptacion (40,51%).
- Traduccion automatica de alto volumen: el conjunto `translation` logra 4,16 tokens de longitud aceptada, util en servicios de traduccion con muchas peticiones concurrentes donde el throughput es critico.
- Despliegue combinado con cuantizacion NVFP4: la model card propone sustituir GLM-5.3 por RedHatAI/GLM-5.3-NVFP4 con TP=4 y el mismo borrador, reduciendo requisitos de VRAM del objetivo manteniendo la aceleracion especulativa.

## Benchmarks y rendimiento

Tasas de aceptacion por posicion del borrador sobre el modelo objetivo GLM-5.3:

| Dataset | Longitud aceptada | Pos 0 | Pos 1 | Pos 2 | Pos 3 | Pos 4 | Pos 5 | Pos 6 | Pos 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| HumanEval | 4,76 | 85,4% | 70,0% | 56,9% | 46,4% | 38,1% | 31,6% | 26,2% | 21,8% |
| math_reasoning | 6,13 | 92,7% | 83,9% | 75,3% | 66,4% | 59,3% | 51,8% | 44,7% | 38,3% |
| qa | 3,18 | 74,5% | 51,9% | 34,8% | 22,8% | 14,8% | 9,4% | 5,9% | 3,8% |
| question | 3,20 | 73,1% | 49,7% | 33,6% | 22,8% | 15,9% | 11,2% | 8,0% | 5,8% |
| rag | 3,74 | 78,8% | 59,5% | 43,6% | 32,0% | 23,4% | 16,8% | 11,9% | 8,2% |
| summarization | 3,92 | 83,4% | 65,3% | 48,5% | 35,5% | 25,0% | 16,8% | 10,6% | 6,4% |
| tool_call | 4,01 | 79,2% | 60,1% | 45,3% | 34,6% | 26,9% | 21,6% | 17,9% | 15,0% |
| translation | 4,16 | 82,7% | 66,1% | 52,1% | 39,6% | 29,7% | 20,8% | 14,7% | 10,2% |
| writing | 3,19 | 72,8% | 49,4% | 33,4% | 22,8% | 15,9% | 11,2% | 8,1% | 6,0% |

Aceptacion cualitativa en Speedbench:

| Categoria | Peticiones | Longitud aceptada | Tasa de aceptacion |
|---|---:|---:|---:|
| Coding | 89 | 3,4982 | 31,23% |
| Humanities | 88 | 2,5214 | 19,02% |
| Math | 98 | 3,2884 | 28,61% |
| Multilingual | 80 | 3,3527 | 29,41% |
| QA | 80 | 2,8791 | 23,49% |
| RAG | 105 | 3,5632 | 32,04% |
| Reasoning | 190 | 2,7324 | 21,66% |
| Roleplay | 158 | 2,3956 | 17,45% |
| STEM | 86 | 2,8352 | 22,94% |
| Summarization | 80 | 4,2409 | 40,51% |
| Writing | 84 | 2,5305 | 19,13% |

Evaluacion de contexto largo: en el tramo de 524K a 1M tokens de MRCR, tasa de aceptacion del 41,16% y longitud media aceptada de 4,293 tokens.

## Requisitos de hardware

- VRAM del borrador: el checkpoint pesa 2,5 GB en bfloat16 (1.249.565.313 parametros); en la practica se anaden unos pocos GB al despliegue del modelo objetivo, no lo sustituyen.
- VRAM del objetivo GLM-5.3: no disponible en la informacion proporcionada; la model card valida con 8x NVIDIA B300 y TP=4, y propone la variante NVFP4 con TP=4.
- GPU recomendadas: la validacion oficial usa 8x NVIDIA B300 con tensor parallelism 4; el despliegue de referencia de GLM-5.3 usa TP=8. No se documenta funcionamiento en GPU de consumo.
- Cabe en consumer GPU: no disponible; el borrador por si solo es pequeno, pero requiere el modelo objetivo GLM-5.3 en memoria, cuyos requisitos no se detallan.
- Opciones de despliegue: vLLM con `--speculative-config '{"model":"RedHatAI/GLM-5.3-speculator.dspark","num_speculative_tokens":8,"method":"dspark"}'`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas de latencia o tokens por segundo; el rendimiento se reporta en forma de tasas y longitudes de aceptacion (ver seccion de benchmarks).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/GLM-5.3-speculator.dspark | Borrador especulativo DSpark para GLM-5.3 | 1.249.565.313 | 1.048.576 (heredado del objetivo) | glm-5.3 | Hugging Face, libreria speculators |
| zai-org/GLM-5.3 | Modelo objetivo (generativo) | no disponible | 1.048.576 | glm-5.3 | Hugging Face |
| RedHatAI/GLM-5.3-NVFP4 | Modelo objetivo cuantizado en NVFP4 | no disponible | no disponible | glm-5.3 | Hugging Face |

No se dispone de datos de otros borradores especulativos comparables (por ejemplo, variantes DFlash o EAGLE para GLM-5.3) en la informacion proporcionada, ni de cifras de rendimiento de los modelos objetivo que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo autonomo: solo tiene sentido acoplado a zai-org/GLM-5.3 (o a su variante NVFP4); no genera respuestas por si mismo.
- La aceleracion depende de la tasa de aceptacion, que varia mucho por dominio: en Speedbench va del 17,45% (Roleplay) al 40,51% (Summarization); en dominios creativos o de rol el beneficio es limitado.
- La licencia es la licencia personalizada de GLM-5.3 (`other`, `license_name: glm-5.3`); deben revisarse sus terminos antes de cualquier uso comercial, y las restricciones del modelo objetivo se heredan.
- Los idiomas soportados no estan documentados en la ficha; la evaluacion multilingue de Speedbench muestra una tasa de aceptacion del 29,41%, inferior a la de summarization o RAG.
- El contexto maximo de 1.048.576 tokens depende de que el servidor vLLM y el modelo objetivo lo soporten; el entrenamiento del borrador se hizo con secuencias de 8.192 tokens y anclas maximas de 1.024.
- Requiere versiones concretas de software: Speculators `0.7.0.dev108` y una version de vLLM con soporte del metodo `dspark`; no se documenta compatibilidad con otros motores de inferencia.
- La validacion oficial se realizo en hardware de gama alta (8x NVIDIA B300, TP=4); el comportamiento en configuraciones menores o con cuantizacion del borrador no esta documentado.
- Al ser un modelo de decodificacion especulativa, no introduce sesgos adicionales en la salida siempre que la verificacion sea exacta, pero cualquier discrepancia en la implementacion del verificador podria alterar la distribucion del modelo objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/GLM-5.3-speculator.dspark
- Modelo objetivo GLM-5.3: https://huggingface.co/zai-org/GLM-5.3
- Variante cuantizada NVFP4 del objetivo: https://huggingface.co/RedHatAI/GLM-5.3-NVFP4
- Libreria Speculators: https://github.com/vllm-project/speculators
- Proveedor de computo de entrenamiento: https://verda.com/
