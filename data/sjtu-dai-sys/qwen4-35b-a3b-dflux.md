# SJTU-DAI-Sys/Qwen4-35B-A3B-DFlux

## Resumen

Qwen4-35B-A3B-DFlux es un modelo borrador (draft model) para decodificacion especulativa, desarrollado por SJTU-DAI-Sys como complemento del modelo objetivo Qwen/Qwen4-35B-A3B. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo objetivo verifica mediante rejection sampling, acelerando la inferencia sin alterar la distribucion de salida del modelo objetivo. Implementa la arquitectura DFlux, presentada en el articulo LEGOSpec (arXiv:2611.33004), un marco componible para el diseno y entrenamiento de borradores especulativos.

El checkpoint contiene 452,8 millones de parametros en pesos safetensors (1,8 GB de repositorio) y se entrena sobre 1,45 millones de muestras de datos de texto y multimodal, con respuestas regeneradas por el propio Qwen4-35B-A3B a temperatura 1 y esfuerzo de razonamiento alto. Su relevancia radica en que mejora de forma consistente la longitud de aceptacion (accept length tau) frente a los borradores MTP del modelo objetivo, lo que se traduce en mayor throughput de decodificacion en despliegues de Qwen4-35B-A3B.

La ficha describe este checkpoint de texto original, anterior al ajuste fino multimodal posterior. La licencia y los idiomas soportados no estan declarados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone hibrido SWA-GQA con convolucion local por bloque (4 capas de sliding-window attention + 1 capa densa GQA de atencion completa) y R-Corrector residual |
| Parametros totales | 452.831.744 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado con entradas de 32K-64K tokens en benchmarks de contexto largo) |
| Tipos de cuantizacion | no disponible (checkpoint en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 1,8 GB) |

## Arquitectura y entrenamiento

DFlux es una arquitectura de borrador especulativo de proposito general que combina tres componentes. El backbone es un hibrido SWA-GQA con convolucion local por bloque: cuatro capas de sliding-window attention seguidas de una capa densa GQA de atencion completa, cada una con una convolucion agrupada local por bloque que preserva dependencias dentro del bloque tanto en contextos cortos como largos mientras acota el crecimiento de la KV cache historica. El R-Corrector (Residual Corrector) calcula correcciones residuales paralelas predecesor-sucesor sobre los 16 candidatos principales, manteniendo los logits base de vocabulario completo para preservar la distribucion exacta del modelo objetivo bajo rejection sampling. La supervision jerarquica entrena conjuntamente el backbone con KL forward para cobertura de candidatos y la salida final con perdida D-PAL para optimizar directamente la longitud de aceptacion a nivel de bloque.

El entrenamiento utiliza 1,45 millones de muestras: 900K de Open-PerfectBlend, 300K de Nemotron-Post-Training-Dataset-v2, 200K de WildChat, 150K de LLaVA-Instruct-150K (multimodal) y 20K de EST-VQA (multimodal). Los prompts se conservan y las respuestas se regeneran con Qwen/Qwen4-35B-A3B a T=1 con reasoning effort high. Se entreno en 16 GPU NVIDIA H800 con batch global de 128, usando Adam (lr 6e-4) y Muon (lr 0.01). La captura del estado oculto del modelo objetivo se realiza tras la lectura mHC aprendida y la RMSNorm nativa, inmediatamente antes de la atencion.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen4-35B-A3B; no genera texto de forma autonoma.
- Verificacion mediante rejection sampling con preservacion exacta de la distribucion del modelo objetivo.
- Cobertura de dominios de texto, matematicas, codigo y contexto largo, segun los benchmarks evaluados (Alpaca, MT-Bench, GSM8K, MATH-500, HumanEval, MBPP, LCB, MD-QA, SD-QA, L-ICL, SWE-bench).
- Soporte multimodal en evaluacion (MMBench en) gracias a las muestras multimodales del dataset de entrenamiento.
- Integracion con SGLang para serving y evaluacion a traves del repositorio LEGOSpec.
- No se declara soporte de tool calling, function calling ni agentes en la informacion disponible.

## Casos de uso

- Aceleracion de inferencia de Qwen4-35B-A3B en produccion: el borrador propone bloques de tokens que el modelo objetivo verifica en paralelo, reduciendo el numero de pasos de decodificacion. Con accept length tau de 4,89 en HumanEval y 6,18 en GSM8K (bloque 8), el ahorro de pasos es sustancial frente a los borradores MTP.
- Serving de codigo asistido en IDE: para tareas de autocompletado y generacion de funciones, la longitud de aceptacion en HumanEval y MBPP (4,89 y 4,59) reduce la latencia por token percibida por el usuario.
- Razonamiento matematico en pipelines batch: en tareas tipo GSM8K y MATH-500, donde el tau alcanza 6,18 y 5,45 respectivamente, el borrador amortiza el coste del modelo objetivo en cargas de alto volumen.
- Evaluacion de contexto largo (32K-64K tokens): los benchmarks MD-QA, SD-QA, L-ICL y SWE-bench muestran tau entre 3,21 y 3,97, lo que permite servir consultas sobre documentos extensos con menor coste por token generado.
- Despliegue con SGLang: el repositorio LEGOSpec incluye scripts de serving, por lo que el borrador se integra en infraestructuras existentes de Qwen4-35B-A3B sin cambiar la API del modelo objetivo.
- Investigacion en decodificacion especulativa: el checkpoint sirve como referencia reproducible para comparar configuraciones de bloque (3-1-4 frente a 7-1-8) y estrategias de supervision jerarquica.
- Evaluacion multimodal: el checkpoint de texto original permite medir el efecto del ajuste fino multimodal posterior sobre la aceptacion en tareas como MMBench.

## Benchmarks y rendimiento

Longitud de aceptacion tau con tamano de bloque 8, longitud maxima de generacion 4096 tokens, reasoning_effort=high y rejection sampling. Los benchmarks de contexto largo usan entradas de 32K-64K tokens.

| Metodo | Alpaca | MT-Bench | GSM8K | MATH-500 | HumanEval | MBPP | LCB | MD-QA | SD-QA | L-ICL | SWE | MMBench(en) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MTP 314 | 2,13 | 2,21 | 2,87 | 2,74 | 2,64 | 2,52 | 2,34 | 2,33 | 2,32 | 2,45 | 2,43 | 2,34 |
| MTP 718 | 2,15 | 2,23 | 3,05 | 2,84 | 2,73 | 2,63 | 2,38 | 2,36 | 2,37 | 2,57 | 2,49 | 2,35 |
| DFlux | 2,89 | 3,17 | 6,18 | 5,45 | 4,89 | 4,59 | 3,88 | 3,22 | 3,21 | 3,79 | 3,97 | 3,31 |

DFlux supera a MTP en todos los benchmarks bajo la configuracion estandar 3-1-4 y logra longitudes de aceptacion mayores en todos los benchmarks bajo la configuracion 7-1-8 con el mismo presupuesto de tokens de borrador.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 0,9 GB en bfloat16 para los 452,8 M de parametros, mas la KV cache del backbone hibrido. El modelo objetivo Qwen4-35B-A3B requiere su propio presupuesto de memoria, no disponible en la informacion proporcionada.
- GPU recomendadas: el entrenamiento se realizo en 16 NVIDIA H800; para inferencia se recomienda una GPU con soporte bfloat16 y memoria suficiente para el modelo objetivo mas el borrador (A100, H100 o H800).
- GPU de consumo: el borrador por si solo cabe en GPUs de consumo, pero el modelo objetivo de 35B parametros no cabe en una RTX 4090 sin cuantizacion; no se proporcionan datos de cuantizacion.
- Opciones de despliegue: SGLang mediante el repositorio LEGOSpec. No se declara soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el beneficio se expresa como longitud de aceptacion tau, que reduce el numero de pasos de decodificacion del modelo objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tau medio (benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlux (Qwen4-35B-A3B-DFlux) | 452,8 M | no disponible (evaluado 32K-64K) | 3,17-6,18 en tareas de texto | no disponible | Hugging Face, 207 descargas |
| MTP 314 (borrador del modelo objetivo) | no disponible | no disponible | 2,13-2,87 | no disponible | integrado en Qwen4-35B-A3B |
| MTP 718 (borrador del modelo objetivo) | no disponible | no disponible | 2,15-3,05 | no disponible | integrado en Qwen4-35B-A3B |

No se dispone de datos de otros borradores especulativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint no es autonomo: requiere Qwen/Qwen4-35B-A3B para embeddings compartidos, cabeza de salida y verificacion. No puede usarse como modelo de generacion independiente.
- La licencia no esta declarada, lo que impide confirmar si el uso comercial esta permitido; debe verificarse antes de desplegarlo en produccion.
- Los idiomas soportados no estan declarados; el rendimiento fuera del ingles no esta evaluado en los benchmarks publicados.
- La longitud de contexto del borrador no esta declarada; aunque se evalua con entradas de 32K-64K tokens, el limite real de la ventana no se especifica.
- El checkpoint corresponde al entrenamiento de texto original, anterior al ajuste fino multimodal; su rendimiento en tareas multimodales puede diferir del checkpoint final.
- Como todo borrador especulativo, el rendimiento depende de la distribucion de tokens del modelo objetivo y de la carga; las cifras de tau son medias sobre los benchmarks indicados y no garantizan el mismo ahorro en dominios fuera de ellos.
- No se declara soporte de tool calling, function calling ni agentes; estas capacidades dependen del modelo objetivo, no del borrador.

## Enlaces

- Hugging Face: https://huggingface.co/SJTU-DAI-Sys/Qwen4-35B-A3B-DFlux
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio LEGOSpec: https://github.com/SJTU-DAI-Sys/LEGOSpec
- Articulo LEGOSpec: https://arxiv.org/abs/2611.33004
- Dataset Open-PerfectBlend: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset WildChat: https://huggingface.co/datasets/allenai/WildChat
- Dataset LLaVA-Instruct-150K: https://huggingface.co/datasets/liuhaotian/LLaVA-Instruct-150K
- Dataset EST-VQA: https://github.com/xinke-wang/EST-VQA
