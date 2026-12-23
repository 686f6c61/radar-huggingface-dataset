# netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-3bit

## Resumen

Nemotron-Labs Dory 2.0 4B LayerFit MLX 3bit es una cuantizacion de 3 bits en formato MLX del modelo NVIDIA Nemotron-Labs Dory 2.0 4B, preparada por NetProjects (Paris Michalas) para Macs con Apple Silicon. El modelo base es un transformer con arquitectura de bucle ("looped model"): un bloque compartido de 24 capas que se ejecuta entre una y cuatro veces por token, lo que permite ajustar el equilibrio entre velocidad y precision en tiempo de ejecucion sin cambiar los pesos. Combina capas recurrentes Gated DeltaProduct con seis capas de atencion y NVIDIA ha validado contextos de hasta 256K tokens.

La cuantizacion emplea LayerFit, una receta de precision mixta que asigna un ancho de bits distinto a cada capa segun su sensibilidad medida y redondea cada peso segun la importancia de cada entrada en texto de muestra. En este modelo concreto, la maquinaria del bucle (condicionamiento, entrada y salida, actualizacion de estado y adaptadores por capa) se mantiene en 8 bits. El resultado ocupa 1,91 GB de descarga y reduce la divergencia KL frente al original de 0,334 a 0,266 respecto a una cuantizacion 3-bit plana del mismo tamano.

Es relevante porque permite ejecutar un modelo de razonamiento con soporte de tool calling y modo de pensamiento en hardware de consumo Apple Silicon con un presupuesto de memoria de 2,6 GB pico. El modelo base piensa antes de responder por defecto y escala su rendimiento con el numero de bucles: a cuatro bucles alcanza 94,6 en AIME25 y 65,5 en SWE-bench Verified segun NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle de 24 capas compartidas (Gated DeltaProduct recurrente + 6 capas de atencion), ejecutadas de 1 a 4 veces por token |
| Parametros totales | 4B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens validados por NVIDIA |
| Tipos de cuantizacion | 3-bit con precision mixta LayerFit (maquinaria del bucle en 8 bits) |
| Idiomas soportados | no disponibles |
| Licencia | openmdw-1.1 |
| Formato de pesos | MLX safetensors con codigo personalizado (`dory2.py`, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo base Dory 2.0 4B es un "looped model": un bloque compartido de 24 capas que se recorre entre una y cuatro veces por token. Dentro del bloque se alternan capas recurrentes Gated DeltaProduct con seis capas de atencion. El numero de bucles se configura al cargar el modelo (`DORY2_LOOPS` o `n_recurrent_loops`) o entre peticiones (`model.set_loops`), y no modifica los pesos. NVIDIA indica que con mas bucles el modelo razona mejor y suele necesitar menos tokens para terminar.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la ficha disponible corresponde a la cuantizacion y no al modelo base. La innovacion tecnica destacable de esta build es LayerFit: asignacion de ancho de bits por capa segun sensibilidad medida y redondeo de pesos ponderado por la importancia de cada entrada en texto de muestra. En un modelo con bucle, las capas del bloque compartido aprenden de cada pasada (a 2 y 4 bucles), por lo que cada peso se redondea segun como lo usan realmente los bucles. La receta esta en `layerfit-recipe.json` y el codigo en el repositorio github.com/internet-projects/layerfit.

## Capacidades

- Generacion de texto y razonamiento en modo de pensamiento activado por defecto (etiquetas think), desactivable con `enable_thinking: false`.
- Razonamiento matematico y de conocimiento avanzado, con mejora significativa al aumentar el numero de bucles (AIME25 de 74,8 a 1 bucle hasta 94,6 a 4 bucles).
- Soporte de tool calling / function calling; el autor confirma que las llamadas a herramientas funcionan en esta build.
- Razonamiento multi-paso y uso de agentes, evidenciado por resultados en Terminal-Bench 2.1 y tau3-Banking.
- Capacidades de trabajo de conocimiento evaluadas en GDPval (Elo 943 a 4 bucles).
- Capacidades multilingues: no disponibles (no se especifican idiomas soportados).
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de razonamiento local en Mac: ejecutar el modelo con 3 o 4 bucles mediante `mlx_lm.server` para tareas de matematicas o analisis que requieren precision, aprovechando el modo de pensamiento y el bajo consumo de memoria (2,6 GB pico).
- Agente con tool calling en escritorio: usar la API compatible con OpenAI de `mlx_lm.server` para conectar el modelo a herramientas locales (calendario, terminal, ficheros) en un flujo de trabajo personal con privacidad total.
- Generacion de codigo asistida en local: el modelo obtiene 65,5 en SWE-bench Verified a 4 bucles segun NVIDIA, lo que lo hace adecuado para tareas de edicion de codigo en repositorios pequenos dentro de un IDE o pipeline local.
- Prototipado rapido de aplicaciones de IA en Apple Silicon: con 129 tok/s a 2 bucles y 1,91 GB de descarga, sirve para iterar sobre prompts y plantillas de chat sin depender de la nube.
- Evaluacion de arquitecturas con bucle: investigadores pueden comparar el comportamiento a 1, 2, 3 y 4 bucles con el mismo checkpoint para estudiar el compromiso entre coste computacional y calidad.
- Atencion al cliente o chat multi-turno en dispositivos: el contexto validado de 256K tokens permite mantener conversaciones largas con historial extenso en un Mac, aunque la cuantizacion 3-bit reduce la fidelidad frente al bf16.
- Procesamiento de documentos largos: analisis de contratos, informes o bases de codigo que requieren contexto amplio, ejecutado localmente con el modelo en modo de 2 bucles por defecto.

## Benchmarks y rendimiento

Resultados del modelo base publicados por NVIDIA en la model card (segun la informacion disponible):

| Benchmark | 1 bucle | 2 bucles | 3 bucles | 4 bucles |
|---|---|---|---|---|
| GDPval (Elo) | 651 | 878 | 941 | 943 |
| tau3-Banking | 10,7 | 18,4 | 20,0 | 19,7 |
| Terminal-Bench 2.1 | 14,5 | 25,8 | 30,8 | 30,1 |
| HLE | 8,5 | 13,7 | 15,7 | 15,8 |
| GPQA | 65,7 | 72,5 | 74,6 | 75,6 |
| AIME25 | 74,8 | 91,4 | 93,2 | 94,6 |
| AIME26 | 72,8 | 89,6 | 91,4 | 93,4 |
| IMO-AnswerBench | 59,2 | 76,6 | 81,4 | 82,0 |

Metricas de fidelidad de la cuantizacion frente al bf16 (medidas por el autor en un MacBook Pro M5 Max de 128 GB el 23 de diciembre de 2026, sobre 8.192 posiciones de tokens de documentos y codigo no usados para construir las builds):

| Metrica | 2 bucles | 4 bucles |
|---|---|---|
| Mismo siguiente token | 79,7 % | 79,6 % |
| KL | 0,258 | 0,266 |
| Velocidad (128 tokens, 1 peticion) | 129 tok/s | no disponible |
| Memoria pico | 2,6 GB | no disponible |

## Requisitos de hardware

- VRAM (memoria unificada) estimada: 2,6 GB pico segun medicion del autor; descarga de 1,91 GB.
- GPU recomendadas: Apple Silicon (Macs con chip M-series); el autor midio en un MacBook Pro M5 Max de 128 GB. No se proporcionan datos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon con al menos 3-4 GB de memoria unificada disponible.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 recomendada) con `--trust-remote-code`; `mlx_lm.generate` para CLI y `mlx_lm.server` para servidor compatible con OpenAI. No es compatible con vLLM, llama.cpp, Ollama ni TGI al ser formato MLX.
- Latencia y throughput: 129 tok/s a 2 bucles para una peticion de 128 tokens en M5 Max. No hay datos de latencia para otros chips ni para 1, 3 o 4 bucles en esta build.

## Comparativa con modelos similares

Comparativa entre las builds de cuantizacion del mismo modelo base, segun la tabla del autor:

| Build | Tamano | Mismo token (2 bucles) | Mismo token (4 bucles) | KL (2 bucles) | KL (4 bucles) | Velocidad (2 bucles) | Memoria pico |
|---|---|---|---|---|---|---|---|
| 8-bit | 4,39 GB | 98,3 % | 98,1 % | 0,002 | 0,001 | 77 tok/s | 5,1 GB |
| 6-bit (recomendada) | 3,41 GB | 96,3 % | 96,2 % | 0,006 | 0,006 | 88 tok/s | 4,1 GB |
| 4-bit LayerFit | 2,40 GB | 90,1 % | 90,5 % | 0,051 | 0,050 | 116 tok/s | 3,1 GB |
| 4-bit plana | 2,42 GB | 86,9 % | 87,3 % | 0,081 | 0,079 | 115 tok/s | 3,1 GB |
| 3-bit LayerFit (esta) | 1,91 GB | 79,7 % | 79,6 % | 0,258 | 0,266 | 129 tok/s | 2,6 GB |
| 3-bit plana | 1,92 GB | 74,4 % | 76,0 % | 0,334 | 0,324 | no disponible | no disponible |
| 2,5-bit LayerFit TCQ | 1,55 GB | 80,7 % | 81,2 % | 0,192 | 0,189 | 103 tok/s | 2,2 GB |
| 2-bit LayerFit TCQ | 1,36 GB | 75,2 % | 75,7 % | 0,350 | 0,344 | 107 tok/s | 2,0 GB |
| 2-bit plana | 1,43 GB | 37,4 % | 38,6 % | 2,417 | 2,351 | no disponible | no disponible |

No se dispone de comparativas con modelos de otros autores o familias en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion 3-bit degrada notablemente la fidelidad: solo coincide con el bf16 en el 79,7 % de los siguientes tokens y la KL es de 0,258 frente a 0,002 de la build 8-bit. Para tareas sensibles a la precision (matematicas, codigo) el autor recomienda la build 6-bit.
- La licencia openmdw-1.1 es "other": deben revisarse los terminos en openmdw.ai/license/1-1/ antes de uso comercial.
- Requiere `trust_remote_code` para cargar el codigo personalizado `dory2.py` incluido en el repositorio, lo que implica ejecutar codigo del autor.
- Solo funciona con MLX en Apple Silicon; no hay soporte para CUDA, GGUF ni otros runtimes en esta build.
- El modelo base piensa antes de responder por defecto, lo que incrementa el consumo de tokens; es necesario desactivar `enable_thinking` para respuestas directas.
- El numero de bucles afecta a la calidad: a 1 bucle los resultados caen drasticamente (AIME25 de 94,6 a 74,8; GDPval Elo de 943 a 651).
- No se han publicado datos sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos en la informacion disponible.
- El autor no esta afiliado a NVIDIA; es una cuantizacion de terceros, no una publicacion oficial.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de pesos o la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Build 6-bit (recomendada): https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-4bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2bit
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Licencia: https://openmdw.ai/license/1-1/
- NetProjects: https://netprojects.com
