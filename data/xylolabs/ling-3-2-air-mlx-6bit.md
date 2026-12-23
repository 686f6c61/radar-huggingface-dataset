# Xylolabs/Ling-3.2-air-MLX-6bit

## Resumen

Ling-3.2-air-MLX-6bit es una cuantizacion en 6 bits del modelo inclusionAI/Ling-3.2-air, publicada por Xylolabs en formato MLX (safetensors) para su uso con `mlx-lm` en hardware Apple Silicon y, segun la model card, tambien via backend CUDA de MLX. El modelo base es un MoE hibrido de 124B parametros totales con 5,5B activos, arquitectura que combina capas KDA (linear attention) y Gated MLA en proporcion 5:1, con 512 expertos enrutados y 1 compartido.

La relevancia de esta ficha reside en que ofrece una version cuantizada de un modelo de 124B que, en 6 bits, ocupa 104,7 GB y mantiene una divergencia KL media de 0,016242 frente a BF16, con un 95,15% de acuerdo top-1 en WikiText-2. Incluye ademas una cabeza MTP (layer 42) de 1,78 GB para decodificacion especulativa en oMLX. La licencia es MIT, lo que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (35 KDA + 7 Gated MLA, ratio 5:1) |
| Parametros totales | 124B (modelo base) |
| Parametros activos | 5,5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit MLX (6,62 bits por peso) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), incluye `model-mtp.safetensors` |

Datos adicionales de arquitectura del modelo base: 2 capas densas, 512 expertos enrutados, 1 experto compartido, 8 expertos activados, 32 cabezas de atencion, hidden size 2560, expert intermediate size 768, dense intermediate size 6144, vocabulario de 157184 tokens.

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE hibrida con atencion lineal: 35 capas KDA (kernelized linear attention) y 7 capas Gated MLA, en proporcion 5:1, mas 2 capas densas. El enrutamiento activa 8 de 512 expertos enrutados, mas un experto compartido, lo que da 5,5B parametros activos sobre 124B totales. La model card del cuantizador menciona que el archivo `bailing_moe_v3_clamped.py` aplica clamps SwiGLU en las capas 34 a 41, por lo que se requiere `--trust-remote-code`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del cuantizador solo documenta el proceso de cuantizacion: pesos MLX en 6 bits (6,62 bpw) convertidos desde inclusionAI/Ling-3.2-air (`d2c0f18ceafe`), con evaluacion de precision frente a BF16 en WikiText-2, chat y texto held-out sobre NVIDIA H200 con backend CUDA de MLX.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento sobre documentos profesionales y automatizacion de flujos de trabajo (segun los benchmarks de la model card del modelo base).
- Analisis de datos cuantitativo y tareas legales (evaluaciones Harvey LAB-AA y GDP.pdf).
- Tareas de terminal (Terminal-Bench 4.0).
- Decodificacion especulativa mediante la cabeza MTP incluida (layer 42), compatible con oMLX Lightning MTP.
- El modelo base es multimodal nativo (comparte arquitectura con Ling-3.0-flash-VL), pero esta ficha concreta es text-only segun la model card.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de flujos de trabajo profesionales: con una puntuacion de 61% en AutomationBench-AA, el modelo puede encadenar acciones sobre documentos y sistemas en pipelines de back-office.
- Analisis de documentos legales: el 87,7% de tasa de aprobacion de criterios en Harvey LAB-AA v1.1 lo hace adecuado para extraccion y revision de clausulas, aunque el all-pass cae al 0,8% tras el chequeo de alucinaciones materiales, por lo que requiere verificacion humana.
- Analisis cuantitativo de datos: el modelo destaca en evaluaciones de analisis de datos cuantitativo segun la model card, util para generar informes con calculos sobre tablas y series.
- Automatizacion de tareas de terminal: con 27% de pass rate en Terminal-Bench 4.0, puede asistir en scripting y operaciones de linea de comandos en entornos controlados.
- Despliegue local en Apple Silicon: al estar en formato MLX, permite ejecutar un MoE de 124B en equipos con memoria unificada suficiente (104,7 GB en 6 bits) usando `mlx-lm`.
- Decodificacion especulativa de baja latencia: la cabeza MTP incluida permite acelerar la generacion en oMLX, util en aplicaciones interactivas donde la latencia por token es critica.
- Generacion de codigo y razonamiento multi-paso: no hay datos especificos de benchmarks de codigo en la informacion disponible, por lo que su idoneidad en este caso no esta verificada.

## Benchmarks y rendimiento

Resultados de precision de la cuantizacion 6-bit frente a BF16 (medidos en NVIDIA H200, MLX CUDA backend):

| Metrica | WikiText-2 | Chat | Held-out | Media |
|---|---:|---:|---:|---:|
| KL divergence | 0,018666 | 0,012296 | 0,017765 | 0,016242 |
| Top-1 agreement | 95,15% | 96,45% | 95,75% | - |
| Answer check | - | - | - | 40/40 |

Comparativa entre cuantizaciones de la misma serie:

| Cuantizacion | Tamano | Mean KL | Top-1 WikiText-2 | Answer check |
|---|---:|---:|---:|---|
| MLX 3-bit | 59,418 GB | 0,102960 | 85,41% | 40/40 |
| MLX 4-bit | 74,518 GB | 0,041219 | 91,42% | 40/40 |
| MLX 6-bit | 104,717 GB | 0,016242 | 95,15% | 40/40 |
| MLX 8-bit | 134,287 GB | 0,013633 | 96,11% | 40/40 |

Benchmarks del modelo base (no del cuantizado) reportados en la model card: AutomationBench-AA 61% (frente a 15,7% del predecesor), GDP.pdf all-pass 16% (frente a 8,4%), AA-Briefcase v1.1 Elo 1340 (frente a 987), Terminal-Bench 4.0 27% (frente a 0%), Artificial Analysis Intelligence Index v5.0.1 = 23, Harvey LAB-AA v1.1 87,7% criterio y 0,8% all-pass tras chequeo de alucinaciones.

## Requisitos de hardware

- VRAM/memoria estimada: 104,717 GB para los pesos en 6 bits, mas overhead de KV cache y activaciones. En Apple Silicon se usa memoria unificada; en CUDA, VRAM dedicada.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones de precision), H100 y A100 de 80 GB no son suficientes en una sola unidad para los pesos completos en 6 bits; se requiere multi-GPU o memoria unificada de al menos ~110 GB.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en GPUs consumer de gama alta. Solo es viable en equipos Apple Silicon con memoria unificada de 128 GB o superior (Mac Studio M3 Ultra, por ejemplo).
- Opciones de despliegue: `mlx-lm` 0.32.2 o superior (requiere `--trust-remote-code`), oMLX para decodificacion especulativa con la cabeza MTP, y SGLang (imagen `lmsysorg/sglang:dev-Ling-3.0-flash-VL`) para el modelo base en CUDA.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ling-3.2-air-MLX-6bit | 124B totales / 5,5B activos | no disponible | MIT | MLX safetensors | 104,7 GB, mean KL 0,016242 |
| Ling-3.2-air-MLX-4bit | 124B totales / 5,5B activos | no disponible | MIT | MLX safetensors | 74,5 GB, mean KL 0,041219 |
| Ling-3.2-air-MLX-8bit | 124B totales / 5,5B activos | no disponible | MIT | MLX safetensors | 134,3 GB, mean KL 0,013633 |
| inclusionAI/Ling-3.2-air | 124B totales / 5,5B activos | no disponible | MIT | BF16 | Modelo base original |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion material: en Harvey LAB-AA v1.1 el all-pass cae de 8,3% a 0,8% tras el chequeo de alucinaciones, lo que indica una tasa alta de errores factuales en tareas legales.
- Requiere `--trust-remote-code` para cargar `bailing_moe_v3_clamped.py` y aplicar los clamps SwiGLU en capas 34 a 41; sin ello el comportamiento puede diferir del esperado.
- Tamano muy elevado (104,7 GB): no es desplegable en GPUs consumer ni en configuraciones de un solo acelerador de 80 GB.
- La cuantizacion 6-bit introduce una divergencia KL media de 0,016242 frente a BF16, con un 4,85% de desacuerdo top-1 en WikiText-2.
- Idiomas soportados no documentados en la informacion disponible.
- Longitud de contexto no documentada en la informacion disponible.
- Aunque la licencia es MIT, el modelo base proviene de inclusionAI y la model card del cuantizador indica que se convirtio desde ese modelo; conviene revisar el NOTICE incluido.
- El modelo base es multimodal nativo, pero esta ficha concreta es text-only, por lo que no soporta entrada de imagenes.
- No hay informacion sobre sesgos conocidos ni sobre soporte de tool calling.

## Enlaces

- Hugging Face (cuantizacion 6-bit): https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-6bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Cuantizacion 3-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-3bit
- Cuantizacion 4-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-4bit
- Cuantizacion 8-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit
- Repositorio del cuantizador: https://github.com/XylolabsInc/tensix-bfp-gptq
- oMLX (decodificacion especulativa): https://github.com/jundot/omlx
- ModelScope del modelo base: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Organizacion inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
