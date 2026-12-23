# netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2.5bit

## Resumen

Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2.5bit es una cuantizacion de 2,5 bits del modelo NVIDIA Nemotron-Labs-Dory 2.0 4B, realizada por NetProjects (Paris Michalas) para su ejecucion en Macs con Apple Silicon mediante MLX. El modelo base es un transformer "looped" de NVIDIA: un bloque compartido de 24 capas que se ejecuta entre una y cuatro veces por token, de modo que un unico checkpoint permite intercambiar velocidad por precision sin cargar un segundo modelo. La arquitectura combina capas recurrentes Gated DeltaProduct con seis capas de atencion, y NVIDIA valida contextos de hasta 256K tokens.

Esta build concreta aplica la receta LayerFit con cuantizacion TCQ (trellis-coded quantization), que codifica las matrices de pesos principales a 2,5 bits por peso a lo largo de una trellis, ponderando por la importancia de cada entrada en texto de muestra. El resultado ocupa 1,55 GB de descarga y 2,2 GB de memoria pico, con un 80,7% de coincidencia de siguiente token frente al bf16 a 2 loops y una divergencia KL de 0,192. Es relevante porque permite ejecutar un modelo de razonamiento y tool calling de 4B, con contexto muy largo, en memoria muy reducida de Apple Silicon, manteniendo un comportamiento funcional en tareas de matematicas y llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped: bloque compartido de 24 capas (Gated DeltaProduct recurrente + 6 capas de atencion), con 1 a 4 loops configurables por token |
| Parametros totales | 4B (modelo base); no disponible el desglose exacto de parametros activos del checkpoint cuantizado |
| Parametros activos | no disponible (no es un MoE; el bloque compartido se reutiliza en cada loop) |
| Longitud de contexto | Hasta 256K tokens (validado por NVIDIA en el modelo base) |
| Tipos de cuantizacion | 2,5 bits TCQ/LayerFit en matrices principales; 8 bits en proyecciones de gate y maquinaria de loop; 3 bits en embeddings y capa de salida |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiqueta "other" en el repo) |
| Formato de pesos | safetensors para MLX (libreria mlx, custom_code con `dory2_tcq.py`) |

## Arquitectura y entrenamiento

El modelo base es un transformer looped de NVIDIA en el que un bloque compartido de 24 capas se aplica de una a cuatro veces por token. Las capas mezclan Gated DeltaProduct (recurrentes) con seis capas de atencion, lo que permite contextos largos con coste recurrente acotado. La maquinaria de loop (condicionamiento de loop, entrada y salida de loop, actualizacion de estado y adaptadores de loop por capa) se mantiene a 8 bits en esta build. El numero de loops se selecciona en tiempo de ejecucion (`DORY2_LOOPS`, `n_recurrent_loops` o `model.set_loops`), sin cambiar los pesos.

La cuantizacion LayerFit TCQ codifica las matrices principales a 2,5 bits por peso a lo largo de una trellis, usando la importancia de cada entrada en texto de muestra; el decodificador (`dory2_tcq.py`) desempaqueta los pesos en la GPU dentro de la multiplicacion. Las matrices cuya forma no admite el formato trellis (dos proyecciones de gate pequenas en cada capa recurrente) quedan a 8 bits, y embeddings y capa de salida a 3 bits. Para este modelo looped, las capas del bloque compartido se redondean considerando como las usan los loops a 2 y 4 pasadas. La receta esta en `layerfit-recipe.json`. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto (etiquetas think); se puede desactivar con `enable_thinking: false`.
- Tool calling / function calling: la model card indica que las llamadas a herramientas funcionan en esta build.
- Razonamiento multi-paso y agentes, con precision ajustable mediante el numero de loops (1 a 4).
- Matematicas: la model card menciona respuesta correcta a una pregunta de matematicas en todas las builds de NetProjects.
- Contexto largo: hasta 256K tokens validados por NVIDIA en el modelo base.
- Capacidades multilingues: no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente local de razonamiento en Mac: ejecutar el modelo con 3 o 4 loops en un MacBook con Apple Silicon para resolver problemas de matematicas y logica sin conexion, aprovechando que el checkpoint ocupa 1,55 GB y 2,2 GB de memoria pico.
- Agente con tool calling en local: usar `mlx_lm.server` en modo compatible con OpenAI para exponer el modelo a un orquestador de agentes que necesite llamadas a funciones, con `DORY2_LOOPS=4` cuando la precision importa.
- Procesamiento de documentos largos: aprovechar el contexto de hasta 256K tokens del modelo base para resumir o consultar repositorios de codigo y documentacion extensa en una sola pasada.
- Generacion de codigo asistida en el portatil: integrar el modelo en un flujo de edicion de codigo local con MLX, ajustando el numero de loops segun latencia tolerada (1 loop para maxima velocidad, 3-4 para mayor exactitud).
- Prototipado de agentes multi-paso en investigacion: comparar el comportamiento del modelo a 1, 2, 3 y 4 loops sin cambiar de checkpoint, util para estudiar el compromiso precision-coste computacional en modelos looped.
- Despliegue en entornos con memoria muy limitada: usar la build de 2,5 bits en Macs con poca memoria unificada donde una build de 8 bits (4,39 GB, 5,1 GB pico) no cabria, aceptando la perdida de fidelidad frente al bf16 (KL 0,192).

## Benchmarks y rendimiento

Datos de la model card de NVIDIA para el modelo base (la tabla de la model card de NetProjects aparece truncada en la informacion proporcionada):

| Benchmark | 1 loop | 2 loops | 4 loops |
|---|---|---|---|
| AIME25 | no disponible | no disponible | 94,6 |
| SWE-bench Verified | no disponible | no disponible | 65,5 |

Metricas de fidelidad de esta build frente al bf16, medidas por NetProjects en un MacBook Pro M5 Max (128 GB) el 23 de diciembre de 2026 sobre 8.192 posiciones de tokens de documentos y codigo no usados para construir las builds:

| Metrica | Valor |
|---|---|
| Mismo siguiente token, 2 loops | 80,7% |
| Mismo siguiente token, 4 loops | 81,2% |
| KL, 2 loops | 0,192 |
| KL, 4 loops | 0,189 |
| Velocidad a 2 loops (1 peticion, 128 tokens) | 103 tok/s |
| Memoria pico | 2,2 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 2,2 GB de memoria pico segun la model card (medido en Apple Silicon).
- Hardware objetivo: Macs con Apple Silicon (la libreria es MLX); no se indica soporte para GPU NVIDIA en esta build.
- Cabe en GPU consumer: si, en Macs con Apple Silicon; no hay datos de ejecucion en RTX 4090 u otras GPU consumer NVIDIA.
- Opciones de despliegue: `mlx-lm==0.32.2` (`mlx_lm.generate` y `mlx_lm.server` compatible con OpenAI), con `--trust-remote-code` para cargar `dory2_tcq.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: 103 tok/s a 2 loops en un MacBook Pro M5 Max (128 GB) para una peticion de 128 tokens; no disponible para otros loops o hardware.

## Comparativa con modelos similares

Builds del mismo modelo base cuantizado por NetProjects (mismo hardware de medida):

| Build | Tamano | Mismo siguiente token, 2 loops | KL, 2 loops | Velocidad a 2 loops | Memoria pico |
|---|---|---|---|---|---|
| 8-bit | 4,39 GB | 98,3% | 0,002 | 77 tok/s | 5,1 GB |
| 6-bit (recomendada) | 3,41 GB | 96,3% | 0,006 | 88 tok/s | 4,1 GB |
| 4-bit LayerFit | 2,40 GB | 90,1% | 0,051 | 116 tok/s | 3,1 GB |
| 3-bit LayerFit | 1,91 GB | 79,7% | 0,258 | 129 tok/s | 2,6 GB |
| 2,5-bit LayerFit TCQ (esta build) | 1,55 GB | 80,7% | 0,192 | 103 tok/s | 2,2 GB |
| 2-bit LayerFit TCQ | 1,36 GB | 75,2% | 0,350 | 107 tok/s | 2,0 GB |
| 2-bit plano | 1,43 GB | 37,4% | 2,417 | no disponible | no disponible |

Frente a la build 3-bit LayerFit, esta 2,5-bit TCQ es 0,36 GB mas pequena y tiene mejor KL (0,192 frente a 0,258) y mayor coincidencia de siguiente token a 2 loops (80,7% frente a 79,7%). Frente al 2-bit plano, la mejora es muy grande (80,7% frente a 37,4% de coincidencia; KL 0,192 frente a 2,417). No se dispone de comparativas con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de fidelidad frente al bf16: 80,7% de coincidencia de siguiente token a 2 loops y KL de 0,192; puede degradar tareas sensibles a precision.
- La cuantizacion TCQ requiere `--trust-remote-code` y el decodificador `dory2_tcq.py` incluido en el repo; no es compatible con cargadores MLX estandar sin ese codigo personalizado.
- Solo soportada en Apple Silicon con MLX; no hay soporte documentado para GPU NVIDIA ni para llama.cpp/Ollama.
- El numero de loops debe fijarse al arrancar o entre peticiones (`model.set_loops`), y tras cambiarlo hay que iniciar una cache de prompt nueva.
- El modelo base tiene el modo de pensamiento activado por defecto, lo que incrementa el numero de tokens generados salvo que se desactive.
- Licencia openmdw-1.1 (etiqueta "other" en el repo): revisar los terminos antes de uso comercial.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingue.
- Riesgo de alucinacion inherente a modelos de 4B, agravado por la cuantizacion agresiva a 2,5 bits.
- La model card indica que el proyecto no esta afiliado a NVIDIA; LayerFit es marca registrada de NetProjects.
- Repo con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2.5bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Build 6-bit (recomendada, con enlaces a bf16 y GGUF): https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-4bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-3bit
- Build 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2bit
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- NetProjects: https://netprojects.com
