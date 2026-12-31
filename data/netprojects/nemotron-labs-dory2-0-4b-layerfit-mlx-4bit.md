# netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-4bit

## Resumen

Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo NVIDIA Nemotron-Labs Dory 2.0 4B (BF16), realizada por Paris Michalas para NetProjects y destinada a equipos Mac con Apple Silicon. Se trata de un modelo de lenguaje de 4B parámetros con arquitectura de tipo "looped": un bloque compartido de 24 capas que se ejecuta entre una y cuatro veces por token, lo que permite ajustar el equilibrio entre velocidad y precisión sin cambiar de checkpoint.

La conversión aplica la receta LayerFit de NetProjects: cada capa recibe un ancho de bits propio en función de su sensibilidad medida y cada peso se redondea según la importancia de la entrada sobre texto de muestra. La maquinaria del bucle (condicionamiento, entrada y salida, actualización de estado y adaptadores por capa) se mantiene a 8 bits. Con ello, el repo ocupa 2,40 GB y reduce el KL frente al original de 0,081 a 0,051 respecto a una cuantización de 4 bits estándar.

El modelo es relevante porque concentra en un único fichero de 2,4 GB capacidades de razonamiento (thinking activado por defecto), tool calling y contextos validados por NVIDIA de hasta 256K tokens, ejecutables de forma local en Apple Silicon a 116 tokens por segundo a 2 bucles y 3,1 GB de memoria pico. El número de bucles se elige en tiempo de carga (1 a 4) sin reentrenar ni cambiar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloque compartido de 24 capas en bucle (looped), combinando capas recurrentes Gated DeltaProduct con seis capas de atención |
| Parametros totales | 4B (según nombre del checkpoint; el conjunto exacto de parámetros no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens (validados por NVIDIA en el modelo base) |
| Tipos de cuantizacion | 4 bits con precisión mixta por capa (receta LayerFit); maquinaria de bucle en 8 bits |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | MLX en safetensors, con código personalizado (`dory2.py`) |

## Arquitectura y entrenamiento

Dory 2.0 es un modelo de lenguaje de 4B parámetros con una arquitectura "looped": un único bloque compartido de 24 capas se ejecuta de 1 a 4 veces por token, de modo que un mismo checkpoint puede operar en distintos regímenes de precisión y coste computacional. Dentro del bloque se combinan capas recurrentes del tipo Gated DeltaProduct con seis capas de atención estándar, una configuración híbrida que NVIDIA ha validado con contextos de hasta 256K tokens. El modelo está entrenado para "pensar antes de responder" (etiquetas think) y soporta tool calling.

Esta build de MLX no modifica el entrenamiento de NVIDIA, sino que cuantiza el checkpoint BF16 original (`nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`). La receta LayerFit asigna un ancho de bits distinto a cada capa según su sensibilidad medida y redondea cada peso ponderando la importancia de la entrada correspondiente. En un modelo con bucles, las capas del bloque compartido reciben gradiente en cada pasada, por lo que el redondeo se calcula considerando cómo se usan realmente los pesos tanto a 2 como a 4 bucles; los componentes específicos del mecanismo de bucle se conservan a 8 bits. El resultado medido frente al BF16: KL de 0,051 (frente a 0,081 en una cuantización 4-bit estándar) y coincidencia del siguiente token del 90,1% frente al 86,9% de la build estándar.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si NVIDIA empleó RLHF o DPO en Dory 2.0.

## Capacidades

- Generación de texto en modo conversacional, con pipeline `text-generation` y soporte de chat template.
- Razonamiento con modo "thinking" activado por defecto; se puede desactivar con `enable_thinking: false` en los argumentos del chat template.
- Tool calling y function calling, con llamadas a herramientas verificadas por el autor de la build.
- Razonamiento de varios pasos y trabajo de tipo agente, reforzado al aumentar el número de bucles (por ejemplo, mejoras en τ³-Banking y Terminal-Bench al pasar de 1 a 3 bucles).
- Matemáticas y resolución de problemas cuantitativos (94,6 en AIME25 a 4 bucles según NVIDIA).
- Ingeniería de software sobre repositorios: SWE-bench Verified de 65,5 a 4 bucles según NVIDIA.
- Contextos largos de hasta 256K tokens, gracias a la mezcla de capas recurrentes Gated DeltaProduct y capas de atención.
- Control del coste computacional mediante el parámetro `n_recurrent_loops` (1 a 4), ajustable en carga, en servidor (`DORY2_LOOPS`) o entre peticiones (`model.set_loops`).
- Idiomas soportados: no disponible en la información proporcionada.

## Casos de uso

- Asistente local de razonamiento en Mac: ejecuta `mlx_lm.server` con el modelo y 2-4 bucles para obtener una API compatible con OpenAI que una aplicación de escritorio consume sin salida a la nube, aprovechando los 256K tokens de contexto para mantener conversaciones muy largas.
- Automatización de tareas sobre repositorios de código: con tool calling y 4 bucles, se integra en un flujo que lee ficheros, ejecuta comandos en terminal y aplica parches, en escenarios donde la precisión importa más que la latencia.
- Atención al cliente con memoria amplia: el contexto de hasta 256K tokens permite cargar historiales extensos o documentación de producto y responder con tool calling para consultar sistemas internos, todo en un equipo Apple Silicon.
- Generación y revisión de código en portátil: 4B parámetros y 2,4 GB de pesos hacen viable trabajar sin conexión en un MacBook; la receta LayerFit limita la pérdida de calidad frente al modelo BF16.
- Evaluación e investigación de cuantización: el repo incluye `layerfit-recipe.json` y la tabla comparativa entre builds de 2 a 8 bits, ideal para reproducir experimentos sobre precisión mixta en modelos con bucles.
- Ejecución de tareas de conocimiento con calidad ajustable: el barrido de 1 a 4 bucles permite pasar de un modo rápido de baja latencia (116 tok/s, 3,1 GB) a un modo de máxima precisión con pocas líneas de configuración, útil para procesar lotes nocturnos o tareas interactivas según la necesidad.
- Prototipado de agentes con terminal: los resultados de Terminal-Bench 2.1 (14,5 a 1 bucle, 30,8 a 3 bucles) lo colocan como candidato para entornos de desarrollo acotados en los que el modelo comanda herramientas locales.

## Benchmarks y rendimiento

Resultados publicados por NVIDIA en la model card del modelo base (puntuaciones absolutas por número de bucles):

| Benchmark | 1 bucle | 2 bucles | 3 bucles | 4 bucles |
|---|---|---|---|---|
| GDPval (trabajo de conocimiento, Elo) | 651 | 878 | 941 | 943 |
| τ³-Banking | 10,7 | 18,4 | 20,0 | 19,7 |
| Terminal-Bench 2.1 | 14,5 | 25,8 | 30,8 | — |

Según NVIDIA, a 4 bucles el modelo obtiene 94,6 en AIME25 y 65,5 en SWE-bench Verified.

Métricas de fidelidad de esta build frente al BF16 original, medidas en un MacBook Pro M5 Max (128 GB) el 23 de diciembre de 2026 sobre 8.192 posiciones de token de documentos y código no usados en la cuantización:

| Build | Tamaño | Siguiente token igual (2 bucles) | Siguiente token igual (4 bucles) | KL (2 bucles) | KL (4 bucles) | Velocidad (2 bucles) | Memoria pico |
|---|---|---|---|---|---|---|---|
| 8-bit | 4,39 GB | 98,3% | 98,1% | 0,002 | 0,001 | 77 tok/s | 5,1 GB |
| 6-bit (recomendada) | 3,41 GB | 96,3% | 96,2% | 0,006 | 0,006 | 88 tok/s | 4,1 GB |
| 4-bit LayerFit (esta build) | 2,40 GB | 90,1% | 90,5% | 0,051 | 0,050 | 116 tok/s | 3,1 GB |
| 4-bit estándar | 2,42 GB | 86,9% | 87,3% | 0,081 | 0,079 | 115 tok/s | 3,1 GB |
| 3-bit LayerFit TCQ | 1,75 GB | 85,2% | 84,9% | 0,114 | 0,112 | 103 tok/s | 2,4 GB |
| 3-bit LayerFit | 1,91 GB | 79,7% | 79,6% | 0,258 | 0,266 | 129 tok/s | 2,6 GB |
| 3-bit estándar | 1,92 GB | 74,4% | 76,0% | 0,334 | 0,324 | — | — |
| 2-bit estándar | 1,43 GB | 37,4% | 38,6% | 2,417 | 2,351 | — | — |

La velocidad se mide con una petición que genera 128 tokens. Según el autor, todas las builds de NetProjects de la tabla responden a una pregunta matemática y ejecutan correctamente una llamada a herramienta.

## Requisitos de hardware

- Memoria pico medida: 3,1 GB a 2 bucles en un MacBook Pro M5 Max (128 GB); es la build de 4 bits más ligera después de las variantes de 3 y 2 bits.
- Tamaño del repo: 2,40 GB, adecuado para Macs con 16 GB o más de memoria unificada.
- GPU/SOC recomendados: cualquier Apple Silicon; las mediciones publicadas se realizaron en un MacBook Pro con M5 Max.
- No se proporcionan requisitos para GPU NVIDIA u otras plataformas: el formato MLX está orientado exclusivamente a Apple Silicon.
- Despliegue: librería `mlx` de Apple con `mlx-lm==0.32.2`; se ofrece CLI (`mlx_lm.generate`) y servidor compatible con OpenAI (`mlx_lm.server`) con soporte de razonamiento y tool calling.
- Latencia/throughput: 116 tokens/s a 2 bucles en M5 Max (generación de 128 tokens, una petición); no se publican datos de latencia ni rendimiento a 1, 3 o 4 bucles.
- Precisa `--trust-remote-code` porque incluye el módulo `dory2.py` como implementación MLX de la arquitectura.

## Comparativa con modelos similares

| Build | Parámetros | Contexto | Licencia | Formato | Tamaño | Rendimiento (2 bucles) |
|---|---|---|---|---|---|---|
| Nemotron-Labs Dory 2.0 4B BF16 (original) | 4B | 256K | OpenMDW-1.1 | BF16 (safetensors) | No disponible | Referencia de calidad (KL = 0) |
| Esta build, 4-bit LayerFit | 4B | 256K | OpenMDW-1.1 | MLX safetensors 4-bit mixto | 2,40 GB | 90,1% de coincidencia de siguiente token, KL 0,051 |
| Build 6-bit LayerFit (recomendada por el autor) | 4B | 256K | OpenMDW-1.1 | MLX safetensors 6-bit | 3,41 GB | 96,3% de coincidencia, KL 0,006 |
| Build 3-bit LayerFit TCQ | 4B | 256K | OpenMDW-1.1 | MLX safetensors 3-bit | 1,75 GB | 85,2% de coincidencia, KL 0,114 |

No se dispone en la información proporcionada de datos para comparar con otros modelos de 4B no derivados de Dory 2.0.

## Limitaciones y advertencias

- Es una cuantización a 4 bits: la coincidencia del siguiente token con el BF16 original es del 90,1% a 2 bucles, por lo que existe deriva medible respecto al modelo completo. Quien requiera mayor fidelidad debe usar la build de 6 u 8 bits.
- El número de bucles no cambia los pesos, pero sí el coste computacional y los resultados; cambiar de bucles entre peticiones obliga a reiniciar la caché de prompt.
- Requiere `--trust-remote-code` (código personalizado `dory2.py`) y `mlx-lm==0.32.2`: versión de librería fijada por el autor.
- Solo funciona en Apple Silicon con MLX; no hay pesos GGUF en este repo, aunque el autor menciona que los ficheros GGUF del modelo base están enlazados desde la model card de 6 bits.
- El modo de razonamiento (thinking) está activado por defecto, lo que incrementa la longitud de la respuesta y el coste de inferencia si no se desactiva de forma explícita.
- NetProjects no está afiliado a NVIDIA; no se garantiza el soporte del fabricante para esta build.
- Los idiomas soportados no se documentan en la información disponible, por lo que no debe asumirse cobertura multilingüe sin verificación.
- Riesgo de alucinación no cuantificado en la información proporcionada; como en cualquier modelo de 4B con razonamiento, conviene validar salidas en tareas críticas.
- Licencia OpenMDW-1.1: revisar los términos del vínculo antes de su uso comercial; no se detallan restricciones específicas en la información disponible.

## Enlaces

- Repositorio Hugging Face de esta build: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-4bit
- Repositorio del modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Build 6-bit (recomendada): https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-3bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-3bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2bit
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Sitio del autor: https://netprojects.com
