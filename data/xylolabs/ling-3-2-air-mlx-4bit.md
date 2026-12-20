# Xylolabs/Ling-3.2-air-MLX-4bit

## Resumen

Ling-3.2-air-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo inclusionAI/Ling-3.2-air, publicada por Xylolabs para su uso con la libreria mlx-lm de Apple. El modelo base es un transformer hibrido lineal-MoE de 124.000 millones de parametros totales con 5.500 millones activos por token, disenado para tareas de razonamiento, automatizacion de flujos de trabajo y analisis de documentos profesionales. La cuantizacion ocupa 72,742 GB y se distribuye en 4,68 bits por peso.

Esta version cuantizada esta pensada para ejecutar el modelo en hardware Apple Silicon mediante MLX, manteniendo una fidelidad alta respecto al modelo BF16 original: el KL medio en WikiText-2 es 0,060 y la coincidencia top-1 es del 91,42%, con 40/40 en la comprobacion de respuestas. Es relevante porque permite desplegar un MoE de 124B en estaciones de trabajo con memoria unificada, algo inviable con los pesos en precision completa.

La ficha describe la variante MLX 4-bit; las especificaciones del modelo base se indican cuando estan documentadas en la model card del repositorio, y se marcan como no disponibles cuando no aparecen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (35 capas KDA + 7 capas Gated MLA, proporcion 5:1; 2 capas densas) |
| Parametros totales | 124B |
| Parametros activos | 5,5B |
| Longitud de contexto | 256K (receta recomendada en SGLang) |
| Tipos de cuantizacion | 4-bit MLX (4,68 bits por peso); existen variantes 3-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 72,742 GB |

Otros datos de arquitectura del modelo base: 512 expertos enrutados, 1 experto compartido, 8 expertos activados por token, 32 cabezas de atencion, hidden size 2560, tamano intermedio de experto 768, tamano intermedio denso 6144, vocabulario de 157.184 tokens.

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE hibrida que combina capas KDA (atencion lineal) con capas Gated MLA en una proporcion 5:1, lo que reduce el coste de atencion en contextos largos manteniendo capacidad de recuperacion de informacion. El MoE tiene 512 expertos enrutados y 1 compartido, con 8 activados por token, lo que da un ratio de activacion de aproximadamente 5,5B sobre 124B. La model card menciona tambien decodificacion especulativa MTP (NEXTN) soportada en SGLang.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que Ling-3.2-air comparte la misma arquitectura multimodal nativa que Ling-3.0-flash-VL, pero esta variante MLX-4bit se distribuye como text-only.

La cuantizacion MLX 4-bit requiere `mlx-lm` 0.32.2 o superior y `--trust-remote-code`, que carga `bailing_moe_v3_clamped.py` para aplicar los clamps SwiGLU de las capas 34 a 41 definidos en `config.json`.

## Capacidades

- Generacion de texto conversacional y razonamiento en contextos largos (hasta 256K tokens en la receta recomendada).
- Automatizacion de flujos de trabajo: la model card reporta una mejora de AutomationBench-AA de 15,7% a 61% respecto al modelo anterior.
- Razonamiento sobre documentos profesionales: GDP.pdf all-pass del 16%, AA-Briefcase v1.1 Elo 1340, Harvey LAB-AA v1.1 con 87,7% de criterios aprobados.
- Tareas de terminal y agentes: Terminal-Bench 4.0 con 27% de tasa de exito.
- Analisis cuantitativo de datos y trabajo legal, segun las evaluaciones especializadas de la model card.
- Capacidad multimodal nativa en el modelo base (comparte arquitectura con Ling-3.0-flash-VL), aunque esta variante MLX-4bit se publica como text-only.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de flujos de trabajo con agentes: el modelo puede encadenar pasos multi-turno y ejecutar tareas estructuradas, con un 61% en AutomationBench-AA, adecuado para pipelines internos de operaciones.
- Analisis de documentos legales y financieros: el 87,7% de criterios aprobados en Harvey LAB-AA v1.1 lo hace util para extraccion y revision de contratos o informes, siempre con verificacion humana por la tasa de alucinacion material reportada.
- Ejecucion de tareas en terminal: el 27% en Terminal-Bench 4.0 permite integrarlo como agente de automatizacion de shell en entornos controlados, con supervision.
- Razonamiento sobre contextos largos: la ventana de 256K tokens permite procesar informes extensos o repositorios completos en una sola pasada.
- Analisis cuantitativo de datos: la model card destaca su rendimiento en analisis de datos cuantitativos, aplicable a generacion de informes y resumenes de conjuntos tabulares.
- Despliegue local en Apple Silicon: al ser una cuantizacion MLX de 72,742 GB, permite ejecutar un MoE de 124B en Macs con memoria unificada alta mediante `mlx-lm`, sin depender de GPUs NVIDIA.
- Prototipado y evaluacion en estacion de trabajo: la variante 4-bit ofrece un equilibrio entre memoria y fidelidad (KL medio 0,041) para iterar sobre prompts antes de pasar a la version 8-bit o al modelo BF16.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200 con el backend MLX CUDA (`mlx 0.32.5`, `mlx-lm 0.32.3.dev27+g7b35ab571`):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 4-bit (esta) | 72,742 GB | 0,060078 | 91,42% | 0,028995 | 94,41% | 0,034585 | 93,30% | 0,041219 | 40/40 |
| MLX 3-bit | 57,642 GB | 0,158470 | 85,41% | 0,069223 | 91,07% | 0,081186 | 88,94% | 0,102960 | 40/40 |
| MLX 6-bit | 102,941 GB | 0,018666 | 95,15% | 0,012296 | 96,45% | 0,017765 | 95,75% | 0,016242 | 40/40 |
| MLX 8-bit | 131,001 GB | 0,014297 | 96,11% | 0,010946 | 96,73% | 0,015656 | 95,75% | 0,013633 | 40/40 |

Resultados del modelo base reportados en la model card:

| Benchmark | Resultado |
|---|---|
| Artificial Analysis Intelligence Index v5.0.1 | 23 |
| AutomationBench-AA | 61% (antes 15,7%) |
| GDP.pdf all-pass | 16% (antes 8,4%) |
| AA-Briefcase v1.1 Elo | 1340 (antes 987) |
| Terminal-Bench 4.0 | 27% (antes 0%) |
| Harvey LAB-AA v1.1 criterios | 87,7% |
| Harvey LAB-AA v1.1 all-pass | 8,3% antes del control de alucinacion material; 0,8% despues |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: los pesos 4-bit ocupan 72,742 GB; hay que anadir la cache KV para el contexto elegido, que crece con la longitud de secuencia.
- GPU recomendadas: la model card del modelo base cita 4x GPUs de clase 141 GB (H20-3e o H200) o nodos Blackwell de 4 GPUs (B300/GB300) para la receta con contexto de 256K en SGLang. La cuantizacion se midio en NVIDIA H200 con el backend MLX CUDA.
- Apple Silicon: al ser formato MLX, el destino natural son Macs con memoria unificada de al menos 96 GB para cargar los 72,742 GB de pesos con margen para cache KV; no se especifican modelos concretos en la informacion proporcionada.
- Cabe en GPU consumer: no con los 72,742 GB de pesos en una unica GPU de 24 GB; se requiere memoria unificada alta o configuraciones multi-GPU.
- Opciones de despliegue: `mlx-lm` (0.32.2 o superior, con `--trust-remote-code`) para MLX; SGLang (imagen `lmsysorg/sglang:dev-Ling-3.0-flash-VL`) para el modelo base con decodificacion especulativa MTP y optimizaciones Hopper.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ling-3.2-air-MLX-4bit | 124B totales / 5,5B activos | 256K | MIT | MLX safetensors 4-bit, 72,742 GB | Esta ficha; KL medio 0,041 frente a BF16 |
| Ling-3.2-air-MLX-3bit | 124B / 5,5B | 256K | MIT | MLX 3-bit, 57,642 GB | Menor huella, KL medio 0,103; pensado para memoria limitada |
| Ling-3.2-air-MLX-8bit | 124B / 5,5B | 256K | MIT | MLX 8-bit, 131,001 GB | Mayor fidelidad, KL medio 0,0136 |
| inclusionAI/Ling-3.2-air (BF16) | 124B / 5,5B | 256K | MIT | safetensors BF16 | Modelo base sin cuantizar |

No se dispone de datos de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion material: en Harvey LAB-AA v1.1 la tasa all-pass cae de 8,3% a 0,8% tras el control de alucinacion material, lo que indica que las respuestas pueden contener afirmaciones no sustentadas en los documentos.
- La cuantizacion 4-bit introduce degradacion medible: KL medio de 0,0412 y top-1 del 91,42% en WikiText-2 frente a BF16; para tareas sensibles a la precision conviene usar 6-bit u 8-bit.
- Requiere `--trust-remote-code` para cargar `bailing_moe_v3_clamped.py` y aplicar los clamps SwiGLU de las capas 34 a 41; sin ello el comportamiento del modelo puede diferir.
- Esta variante se publica como text-only, aunque el modelo base tenga arquitectura multimodal nativa; no se garantiza soporte de vision en este repositorio.
- Idiomas soportados no documentados en la informacion disponible; no se puede asumir cobertura multilingue.
- Licencia MIT: permite uso comercial, pero conviene revisar el archivo `NOTICE` del repositorio por si incluye atribuciones adicionales.
- El repositorio tiene 140 descargas y 0 likes en el momento de la consulta; es una cuantizacion de terceros, no oficial de inclusionAI.
- El recuento de parametros del repositorio no esta verificado; no debe usarse para inferir tamano de pesos o VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-3bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit
- Benchmarks completos: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-4bit/blob/main/BENCHMARKS.md
- Organizacion inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- Modelo base en ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Modelo relacionado: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
