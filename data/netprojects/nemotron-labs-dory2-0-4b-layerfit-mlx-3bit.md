# netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-3bit

## Resumen
Nemotron-Labs-Dory2.0-4B es un modelo de lenguaje de 4.000 millones de parametros desarrollado por NVIDIA Labs dentro de la familia Nemotron. Su rasgo distintivo es que se trata de un modelo "looped" (con bucle): un bloque compartido de 24 capas se ejecuta entre una y cuatro veces por token, de modo que un unico checkpoint permite intercambiar velocidad por precision sin descargar un segundo modelo. La arquitectura combina capas recurrentes Gated DeltaProduct con seis capas de atencion, y NVIDIA ha validado contextos de hasta 256.000 tokens.

El modelo esta pensado para razonamiento y uso de herramientas (tool calling), con modo de pensamiento activado por defecto y soporte de agentes. NVIDIA reporta que al aumentar el numero de bucles el modelo razona mejor y ademas genera menos tokens; con cuatro bucles alcanza 94,6 en AIME25 y 65,5 en SWE-bench Verified, segun la model card del autor.

La ficha corresponde a la publicacion de NetProjects (Paris Michalas), no afiliada a NVIDIA: una cuantizacion de 3 bits en formato MLX para Apple Silicon, realizada con la receta propia LayerFit (precision mixta por capas) sobre el checkpoint base BF16 de NVIDIA. El repositorio ocupa 1,91 GB y esta orientado a equipos Mac con chip de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido recurrente con bucle: bloque compartido de 24 capas (capas Gated DeltaProduct + 6 capas de atencion), ejecutado de 1 a 4 veces por token |
| Parametros totales | 4B (segun nombre del modelo base; no detallado en la model card) |
| Parametros activos | no disponible (no es un MoE; el bucle reutiliza el mismo bloque de capas) |
| Longitud de contexto | Hasta 256K tokens validados por NVIDIA |
| Tipos de cuantizacion | 3 bits, precision mixta por capa (LayerFit); el mecanismo de bucle (loop conditioning, entrada/salida de bucle, actualizacion de estado y adaptadores por capa) se mantiene a 8 bits |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | MLX (safetensors), con codigo personalizado `dory2.py` (custom_code) |

## Arquitectura y entrenamiento
Dory 2.0 es un modelo de 4.000 millones de parametros con arquitectura de bucle: un bloque compartido de 24 capas se ejecuta de una a cuatro veces por token. Ese bloque mezcla capas recurrentes Gated DeltaProduct con seis capas de atencion convencional, una combinacion hibrida orientada a contextos largos y eficiencia en la decodificacion. El numero de bucles es configurable en tiempo de ejecucion (variables de entorno `DORY2_LOOPS`, parametro `n_recurrent_loops` o metodo `set_loops`), lo que permite escoger entre 1 bucle (maxima velocidad) y 3-4 bucles (maxima precision) sin cambiar los pesos. El valor por defecto recomendado por NVIDIA es 2.

Esta version concreta es una cuantizacion de 3 bits en MLX creada por NetProjects aplicando la receta LayerFit: cada capa recibe su propio ancho de bits segun su sensibilidad medida y cada peso se redondea ponderando la importancia de cada entrada sobre texto de muestra. En un modelo con bucle, las capas del bloque compartido aprenden de todas las pasadas, por lo que el redondeo tiene en cuenta el uso real a 2 y 4 bucles. La receta esta publicada en `layerfit-recipe.json`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de RLHF o DPO del modelo base en la informacion proporcionada.

## Capacidades
- Generacion de texto y razonamiento con modo de pensamiento activado por defecto (etiquetas think); se puede desactivar con `enable_thinking: false` en el chat template.
- Razonamiento matematico y de conocimiento experto: NVIDIA reporta 94,6 en AIME25 con cuatro bucles y 943 puntos Elo en GDPval.
- Resolucion de tareas de ingenieria de software: 65,5 en SWE-bench Verified con cuatro bucles (segun la model card del autor).
- Soporte de tool calling y function calling; la model card indica que las llamadas a herramientas funcionan en este build de 3 bits.
- Capacidades de agente y razonamiento multi-paso, con benchmarks como τ³-Banking y Terminal-Bench 2.1.
- Ajuste dinamico de esfuerzo de computo mediante el numero de bucles (1 a 4) sin cambiar de modelo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se mencionan capacidades de vision ni de audio.

## Casos de uso
- Asistente local en Mac para razonamiento y matematicas: con 1,91 GB de pesos y 2,6 GB de memoria pico, el modelo cabe en MacBook con Apple Silicon y permite alternar entre 1 y 4 bucles segun la tarea en la misma sesion.
- Automatizacion de llamadas a herramientas en agentes locales: la model card confirma soporte de tool calling en este build de 3 bits, por lo que puede servir como planificador que invoca APIs desde `mlx_lm.server` (compatible con la API de OpenAI) sin salir de la maquina.
- Analisis de documentos extensos: los contextos validados de hasta 256K tokens permiten pasar contratos o bases de codigo completas en una sola ventana, con la advertencia de que la calidad tras cuantizacion de 3 bits a contextos largos no esta medida en la informacion disponible.
- Prototipado de agentes de terminal o de conocimiento profesional: el modelo base puntua en Terminal-Bench 2.1 y GDPval; en un Mac resulta util para evaluar rapido comportamientos de agente antes de comprometer GPUs en produccion.
- Servidor OpenAI-compatible para desarrollo de aplicaciones: `mlx_lm.server` expone el modelo con razonamiento y tool calls, lo que permite integrarlo en entornos de prueba de aplicaciones de chat o pipelines RAG.
- Experimentacion academica con modelos de bucle: al soportar 1, 2, 3 y 4 pasadas sin cambiar de pesos, es una herramienta didactica para medir el compromiso entre computo recurrente y precision en demostraciones de laboratorio.
- Investigacion de tecnicas de cuantizacion: la comparativa de precision publicada por NetProjects (KL, coincidencia de siguiente token, velocidad) permite reproducir y contrastar metodologias de cuantizacion de precision mixta en hardware de consumo.

## Benchmarks y rendimiento
Resultados del modelo base publicados en la model card de NVIDIA, recogidos en la ficha del autor:

| Benchmark | 1 bucle | 2 bucles | 3 bucles | 4 bucles |
|---|---|---|---|---|
| GDPval (Elo) | 651 | 878 | 941 | 943 |
| τ³-Banking | 10,7 | 18,4 | 20,0 | 19,7 |
| Terminal-Bench 2.1 | 14,5 | 25,8 | no disponible | no disponible |

La model card del autor cita ademas, para cuatro bucles, 94,6 en AIME25 y 65,5 en SWE-bench Verified, sin desglose por numero de bucles.

Metricas de fidelidad de esta cuantizacion frente al modelo BF16 (8.192 posiciones de tokens de documentos y codigo no usados en la construccion del build, medido en un MacBook Pro M5 Max):

| Metrica | 3-bit LayerFit (este build) | 3-bit plano (mismo tamano) |
|---|---|---|
| Coincidencia de siguiente token, 2 bucles | 79,7% | 74,4% |
| Coincidencia de siguiente token, 4 bucles | 79,6% | 76,0% |
| KL, 2 bucles | 0,258 | 0,334 |
| KL, 4 bucles | 0,266 | 0,324 |

No se han publicado resultados de estos benchmarks para la version cuantizada a 3 bits en MLX en la informacion disponible.

## Requisitos de hardware
- Memoria pico en inferencia: 2,6 GB segun el autor (medido en MacBook Pro M5 Max de 128 GB). El tamano del repositorio es de 1,91 GB.
- Hardware objetivo: chips de Apple Silicon; la libreria es `mlx` y los datos de velocidad se midieron en un M5 Max.
- GPU recomendadas: modelos Apple M (M-series). No hay informacion sobre GPUs NVIDIA u otras en la informacion disponible.
- Cabe en GPUs de consumo de Apple Silicon; en GPUs de consumo convencionales (RTX, etc.) no disponibles datos.
- Despliegue: `mlx-lm` (version recomendada 0.32.2), con `mlx_lm.generate` y `mlx_lm.server` (API compatible con OpenAI). Requiere `--trust-remote-code` por el codigo `dory2.py`. No se mencionan integraciones con llama.cpp, Ollama, vLLM ni TGI.
- Rendimiento: 129 tokens/s a 2 bucles (una peticion generando 128 tokens); a modo de referencia, otros builds de la misma serie alcanzan 77 tok/s (8 bits) a 116 tok/s (4 bits). La velocidad a 1, 3 y 4 bucles no esta disponible.
- Memoria y velocidad de otros builds de la serie, para dimensionar: 8 bits 4,39 GB / 5,1 GB pico; 6 bits, recomendado, 3,41 GB / 4,1 GB pico; 4 bits LayerFit 2,40 GB / 3,1 GB pico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | FLOPs | Complicaciones |
|---|---|---|---|---|---|---|
| Este build: Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-3bit | 4B | 256K validados | MLX, 3 bits | openmdw-1.1 | N/A | Solo Apple Silicon; requiere trust_remote_code |
| Nemotron-Labs-Dory2.0-4B-MLX-6bit (recomendado por NetProjects) | 4B | 256K validados | MLX, 6 bits | openmdw-1.1 | 88 tok/s, 96,3% de coincidencia | - |
| Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-4bit | 4B | 256K validados | MLX, 4 bits | openmdw-1.1 | 116 tok/s, 90,1% de coincidencia | - |
| NVIDIA Nemotron-Labs-Dory2.0-4B-BF16 (modelo base) | 4B | 256K validados | BF16 | openmdw-1.1 | Referencia de calidad | Requiere mas memoria y GPU o hardware potente |

Las alternativas de la misma categoria (modelos de 4B para Mac) no proveen datos de comparacion en la informacion; la serie NetProjects de esta misma arquitectura es la referencia directa mas completa. Ademas de los builds MLX citados, la model card menciona ficheros GGUF vinculados desde la ficha del 6-bit.

## Limitaciones y advertencias
- Cuantizacion agresiva: a 3 bits, frente a un 3-bit plano mejora el KL de 0,334 a 0,258 a 2 bucles, pero la coincidencia de siguiente token frente al BF16 es del 79,7% (frente al 96,3% del build de 6 bits). Se recomienda el build de 6 bits si la calidad es prioritaria.
- Solo Apple Silicon: depende de `mlx` y de codigo personalizado `dory2.py` con `trust_remote_code`; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni servidores CUDA.
- Idiomas soportados no disponibles: no se dispone de datos sobre el rendimiento multilingue, y no se puede asumir soporte de espanol u otros idiomas en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de este build cuantizado; las calidades de los benchmarks (AIME25, SWE-bench Verified) corresponden al modelo base y no al 3-bit.
- Licencia openmdw-1.1: hay que revisar sus terminos antes de uso comercial o redistribucion; la model card la etiqueta como "other".
- Repositorio de terceros: publicado por NetProjects (Paris Michalas), sin afiliacion con NVIDIA; la receta LayerFit es propia y la marca es de NetProjects.
- Modo de pensamiento activado por defecto: consume tokens extra; para aplicaciones de baja latencia hay que desactivarlo mediante `enable_thinking: false`.
- Contexto de 256K validado por NVIDIA, pero la calidad a contextos extremos con el build de 3 bits no esta verificada en la informacion disponible.
- Sin web de datos de entrenamiento ni evaluaciones de sesgo: no disponibles.

## Enlaces
- Ficha del modelo (build 3-bit LayerFit MLX): https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-3bit
- Modelo base BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Build 6-bit (recomendado): https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-4bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-3bit
- Build 2.5-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2bit
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Web de NetProjects: https://netprojects.com
