# xedeon/the-reviewer-glimmer-30b-lora

## Resumen

The Reviewer es un adaptador LoRA de tipo PEFT desarrollado por el usuario xedeon sobre el modelo base meta-models/Muse-Glimmer-30B. Su proposito es especializar al modelo en revision de codigo Python con deteccion de bugs "proof-carrying": para cada bug que reporta, el adaptador debe emitir un testigo (witness) consistente en una llamada minima que actua como contraejemplo y que se ejecuta en un sandbox contra la implementacion de referencia limpia. Un hallazgo solo cuenta si queda demostrado mecanicamente.

El adaptador se creo para la White Circle Halo Competition (pista ft-meta) y se entreno mediante SFT con LoRA (r=64, alpha=128, bf16, 3 epocas planificadas, batch efectivo 16, learning rate 1e-4 con scheduler coseno, semilla 17, longitud maxima 2048) sobre 1.052 filas de un corpus emparejado de 1.228 elementos, con mutaciones AST de un solo operador sobre funciones reales de codigo abierto y funciones sinteticas. El checkpoint publicado corresponde a una ejecucion interrumpida en el paso 100 de 197 (epoca 1,52, perdida de entrenamiento aproximada de 0,03), por lo que no es un modelo entrenado de forma completa.

Su relevancia radica en que aborda un problema practico de los asistentes de codigo: reducir las acusaciones falsas de bugs mediante verificacion ejecutable. Con el adaptador, la tasa de fallos de formato baja a 0,000 en todos los conjuntos evaluados y la precision en pares fuera de distribucion es de 1,000, aunque el recall sobre bugs reales de historial de commits es muy bajo (0,074).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer meta-models/Muse-Glimmer-30B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 30B segun su nombre) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (max_length de entrenamiento: 2048) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), tamano del repo 3,1 GB |
| Rango LoRA | r=64, alpha=128 |
| Modelo base | meta-models/Muse-Glimmer-30B |
| Libreria | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador emplea LoRA de rango 64 y alpha 128 en precision bf16 sobre el modelo base Muse-Glimmer-30B, siguiendo la receta "Halo LoRA SFT" de la familia whitecircle/halo. El entrenamiento se realizo durante 3 epocas planificadas, con batch efectivo 16, learning rate 1e-4 con decaimiento coseno, semilla 17 y longitud maxima de 2048 tokens, sobre una unica GPU NVIDIA B200 en Modal. La ejecucion se interrumpio en el paso 100 de 197 (epoca 1,52) cuando murio la sesion cliente que la controlaba; el repositorio publicado es el checkpoint de ese paso 100, no un entrenamiento completo.

Los datos de entrenamiento provienen del dataset xedeon/the-reviewer-sft, con 1.052 filas filtradas de un corpus emparejado de 1.228 elementos. De ellas, 824 filas son mutaciones AST de un solo operador sobre funciones reales de codigo abierto (biblioteca estandar de CPython, pyrsistent, python-slugify, sortedcontainers, wcwidth, attrs, funcy y jmespath) y 228 filas mutan 31 funciones sinteticas escritas a mano. No se entrenan commits reales de correccion de bugs; estos solo aparecen en los conjuntos de evaluacion retenidos, cuyos repositorios son disjuntos de las fuentes de entrenamiento. No se menciona RLHF ni DPO en la informacion disponible.

La innovacion tecnica destacable es el enfoque de "proof-carrying bug detection": el modelo no solo reporta un bug, sino que debe generar un witness ejecutable que se valida en un sandbox contra la implementacion de referencia. Esto convierte la evaluacion en una comprobacion mecanica en lugar de una valoracion subjetiva.

## Capacidades

- Revision de funciones Python individuales con deteccion de bugs.
- Generacion de witnesses ejecutables (contraejemplos minimos) para cada bug reportado.
- Formato de salida estructurado y consistente: tasa de fallos de formato de 0,000 en todos los conjuntos evaluados.
- Generacion de texto conversacional (pipeline text-generation).
- Razonamiento sobre mutaciones AST de un solo operador.
- Capacidad multilingue: no disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Revision automatizada en pipelines de CI/CD: el adaptador puede analizar cada funcion Python modificada en un pull request y emitir un witness que se ejecuta en un sandbox; si el witness falla contra la implementacion de referencia, el bug queda demostrado mecanicamente antes de mergear.
- Filtrado de falsos positivos en linters: gracias a su precision de 1,000 en el conjunto fuera de distribucion (cero acusaciones falsas), puede usarse como segunda etapa que confirma o descarta alertas de herramientas estaticas tradicionales.
- Generacion de tests de regresion: cada witness emitido es, en la practica, un test minimo que reproduce el bug y puede incorporarse a la suite de pruebas del repositorio.
- Formacion y evaluacion de revisores: el modelo puede servir de asistente en entornos educativos para mostrar a desarrolladores junior contraejemplos concretos de por que una funcion es incorrecta.
- Benchmarking interno de calidad de codigo: el adaptador permite medir de forma objetiva (recall verificado de bugs) la calidad de funciones generadas por otros modelos o por desarrolladores.
- Demos interactivas en navegador: el espacio the-reviewer-demo ejecuta los witnesses en el navegador del usuario, lo que permite validar hallazgos sin infraestructura de backend.
- Auditoria de funciones de bibliotecas pequenas: es adecuado para revisar funciones aisladas de utilidades (como las bibliotecas presentes en el corpus de entrenamiento: slugify, sortedcontainers, wcwidth), donde el patron de bugs de un solo operador es frecuente.

## Benchmarks y rendimiento

Resultados publicados con scorer congelado, semilla 17 y decodificacion greedy:

| Conjunto | Modelo | Balanced acc | Bug recall | Format-failure rate |
|---|---|---|---|---|
| Mutaciones sinteticas (n=91) | base Glimmer | 0,508 | 0,016 | 0,912 |
| Mutaciones sinteticas (n=91) | este adaptador | 0,975 | 0,951 | 0,000 |
| Pares reales OOD (n=108) | base Glimmer | 0,000 | 0,000 | 1,000 |
| Pares reales OOD (n=108) | este adaptador | 0,537 | 0,074 | 0,000 |
| Localizacion regtest (n=74) | este adaptador | 0,541 | 0,081 | 0,000 |

Recall verificado de bugs (hallazgos con witness validado en sandbox): 0,721 en el conjunto sintetico y 0,019 en el conjunto OOD de historial real. La precision en OOD es 1,000, con cero acusaciones falsas. No hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador pesa 3,1 GB en el repositorio, pero requiere cargar el modelo base de 30B; en bf16 esto supone del orden de 60 GB de pesos, y en cuantizacion de 4 bits aproximadamente 15-18 GB, aunque estos calculos son estimaciones y no datos publicados.
- GPU recomendadas: el entrenamiento se realizo en 1x NVIDIA B200. Para inferencia del modelo base de 30B se necesitan GPUs de clase A100 80 GB, H100 o B200 en bf16; con cuantizacion podria caber en RTX 4090 (24 GB) o similares, aunque no hay datos publicados que lo confirmen.
- Cabe en GPU consumer: no confirmado; probablemente solo con cuantizacion agresiva del modelo base.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria peft sobre el modelo base; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible, aunque el modelo base podria ser compatible con frameworks estandar de transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| The Reviewer (este adaptador) | LoRA sobre base de 30B | No disponible (entrenamiento a 2048) | Revision de codigo con witnesses ejecutables | Apache 2.0 | Hugging Face, 44 descargas |
| Base Muse-Glimmer-30B | 30B | No disponible | Modelo generalista | No disponible | Hugging Face (meta-models) |
| Alternativas de revision de codigo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada. El unico punto de comparacion disponible es el propio modelo base: el adaptador mejora la balanced accuracy de 0,508 a 0,975 en mutaciones sinteticas y de 0,000 a 0,537 en pares OOD, y elimina la tasa de fallos de formato (de 0,912 y 1,000 a 0,000).

## Limitaciones y advertencias

- Solo procesa funciones Python individuales; no detecta bugs a nivel de multiples ficheros o de repositorio completo.
- Los bugs de entrenamiento son mutaciones AST de un solo operador; los fallos reales con multiples ediciones quedan fuera de distribucion, como reflejan los numeros OOD (recall de 0,074 y recall verificado de 0,019).
- El checkpoint publicado es una ejecucion interrumpida en el paso 100 de 197, no el entrenamiento completo de la receta.
- Riesgo de alucinacion: no disponible de forma explicita, aunque el mecanismo de witnesses en sandbox esta disenado para mitigar acusaciones no verificables.
- Sesgos conocidos: el corpus de entrenamiento procede de un conjunto reducido de bibliotecas Python concretas y de 31 funciones sinteticas, lo que puede limitar la generalizacion a otros dominios.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base tiene su propia licencia no detallada en la informacion disponible y debe verificarse antes de produccion.
- No hay informacion sobre idiomas soportados ni sobre capacidades multilingues.
- El numero de descargas (44) y likes (0) indica un modelo muy reciente y poco validado por la comunidad.
- No se han publicado datos de cuantizacion, latencia, throughput ni requisitos de hardware especificos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xedeon/the-reviewer-glimmer-30b-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Dataset de entrenamiento: https://huggingface.co/datasets/xedeon/the-reviewer-sft
- Dataset de evaluacion: https://huggingface.co/datasets/xedeon/the-reviewer-evals
- Demo interactiva (witnesses en navegador): https://huggingface.co/spaces/xedeon/the-reviewer-demo
- Repositorio de la competicion (rama work, carpeta competition/the_reviewer/): https://github.com/josephbolus/halo
