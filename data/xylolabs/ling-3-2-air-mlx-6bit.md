# Xylolabs/Ling-3.2-air-MLX-6bit

## Resumen

Ling-3.2-air-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo inclusionAI/Ling-3.2-air, publicada por Xylolabs. Se trata de un modelo de texto (pipeline text-generation) pensado para ejecutarse con `mlx-lm`, la libreria de Apple para inferencia en silicio de Apple, y tambien con el backend CUDA de MLX. El checkpoint ocupa 104,7 GB en disco y va acompanado de un sidecar MTP de 1,78 GB que habilita decodificacion especulativa en oMLX.

El modelo base, Ling-3.2-air, es un MoE hibrido lineal desarrollado por inclusionAI (vinculado a Ant Group), con 124.000 millones de parametros totales y 5.500 millones activos por token. Su arquitectura combina 35 capas KDA (atencion lineal) con 7 capas de Gated MLA en proporcion 5:1, ademas de 2 capas densas y 512 expertos enrutados (8 activos mas 1 compartido). El modelo base es multimodal nativo, pero esta publicacion es solo de texto.

La relevancia de esta ficha radica en que ofrece una degradacion medida y cuantificada frente al BF16 original: la KL media sobre WikiText-2, chat y texto reservado es de 0,016242, con una tasa de acuerdo top-1 por encima del 95%. La licencia MIT y la posibilidad de ejecutar el modelo con un backend unificado MLX (Apple Silicon y CUDA) lo hacen especialmente interesante para entornos heterogeneos de desarrollo e investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (35 capas KDA + 7 capas Gated MLA, 2 capas densas) |
| Parametros totales | 124 mil millones (modelo base) |
| Parametros activos | 5.500 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit (esta publicacion); el autor tambien ofrece 3-bit, 4-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX); sidecar MTP en `model-mtp.safetensors` |
| Tamano del repo | 104,7 GB |
| Libreria | mlx (mlx-lm 0.32.2 o superior) |
| Modelo base | inclusionAI/Ling-3.2-air |
| Vocabulario | 157.184 tokens |
| Cabezas de atencion | 32 |
| Hidden size | 2560 |
| Expertos enrutados / activos | 512 / 8 + 1 compartido |
| Intermedio denso / experto | 6144 / 768 |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura hibrida de mezcla de expertos: de las 44 capas totales (35 KDA + 7 Gated MLA + 2 densas), la mayor parte utiliza atencion lineal KDA, lo que reduce el coste de inferencia secuencial frente a un transformer tradicional con atencion completa, mientras que las capas Gated MLA mantienen la capacidad expresiva. El MoE cuenta con 512 expertos enrutados con 8 activos por token mas un experto compartido, de modo que pese a sus 124 mil millones de parametros totales solo se activan 5.500 millones por paso de decodificacion.

La publicacion de Xylolabs es una cuantizacion de 6 bits por peso elaborada con su herramienta `tensix-bfp-gptq` (GPTQ con BFP). El codigo de modelo incluido aplica los clamps SwiGLU definidos en `config.json`. Existe tambien un fichero auxiliar `model-mtp.safetensors` de 1,78 GB para decodificacion especulativa MTP (NEXTN) en oMLX. No hay informacion disponible sobre el dataset de preentrenamiento del modelo base, el numero de tokens consumidos ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y de formato general en ingles y otros idiomas no especificados.
- Razonamiento sobre documentos profesionales y automatizacion de flujos de trabajo (segun las evaluaciones del modelo base).
- Analisis cuantitativo de datos y tareas legales (evaluados en Harvey LAB-AA con un 87,7% de criterios superados).
- Uso de terminal y tareas en linea de comandos (Terminal-Bench 4.0: 27% de tasa de aprobacion).
- Decodificacion especulativa MTP mediante el sidecar opcional en oMLX.
- El modelo base Ling-3.2-air es multimodal nativo; esta publicacion concreta es solo texto.
- Soporte de tool calling, agentes y modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: al estar empaquetado en MLX 6-bit, el modelo se ejecuta con `mlx-lm` mediante un solo comando, lo que permite usar un MoE de 124B en estaciones de trabajo Apple con memoria unificada elevada.
- Servidores CUDA con MLX: el backend CUDA de MLX permite desplegar el mismo checkpoint en GPUs NVIDIA (H200 en las pruebas del autor), lo que facilita pipelines unificados entre equipos Apple y servidores.
- Automatizacion de flujos de trabajo documentales: el modelo base destaca en AutomationBench-AA (61%) y AA-Briefcase v1.1 (Elo 1340), por lo que es adecuado para agentes que rellenan formularios, extraen datos de documentos y encadenan acciones.
- Analisis legal asistido: con un 87,7% de criterios superados en Harvey LAB-AA, puede emplearse como primera pasada de revision de contratos o extraccion de clausulas, siempre con verificacion humana.
- Cuantizacion de calidad controlada para investigacion: al ofrecer KL media de 0,016242 frente a BF16 y versiones de 3, 4 y 8 bits del mismo autor, es un banco de pruebas para estudiar el impacto de la precision en un MoE hibrido.
- Tareas en terminal para agentes: con un 27% de exito en Terminal-Bench 4.0, puede integrarse en asistentes de linea de comandos para diagnosticos y automatizacion acotada.
- Decodificacion especulativa en produccion ligera: el sidecar MTP de 1,78 GB permite acelerar la generacion en oMLX sin modificar el checkpoint principal.

## Benchmarks y rendimiento

Datos de fidelidad de cuantizacion medidos por el autor contra BF16 en una NVIDIA H200 con el backend CUDA de MLX (`mlx 0.32.5`, `mlx-lm 0.32.3.dev27+g7b35ab571`). Las columnas KL son divergencia KL menor es mejor; top-1 es el acuerdo con BF16.

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL media | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 6-bit | 104,717 GB | 0,018666 | 95,15% | 0,012296 | 96,45% | 0,017765 | 95,75% | 0,016242 | 40/40 |
| Xylolabs MLX 3-bit | 59,418 GB | 0,158470 | 85,41% | 0,069223 | 91,07% | 0,081186 | 88,94% | 0,102960 | 40/40 |
| Xylolabs MLX 4-bit | 74,518 GB | 0,060078 | 91,42% | 0,028995 | 94,41% | 0,034585 | 93,30% | 0,041219 | 40/40 |
| Xylolabs MLX 8-bit | 134,287 GB | 0,014297 | 96,11% | 0,010946 | 96,73% | 0,015656 | 95,75% | 0,013633 | 40/40 |

Resultados del modelo base Ling-3.2-air (no de esta cuantizacion):

| Evaluacion | Valor |
|---|---|
| Artificial Analysis Intelligence Index v5.0.1 | 23 |
| AutomationBench-AA | 61% (predecesor: 15,7%) |
| AA-Briefcase v1.1 (Elo) | 1340 (predecesor: 987) |
| Terminal-Bench 4.0 | 27% (predecesor: 0%) |
| Harvey LAB-AA v1.1 (criterios) | 87,7% |
| Harvey LAB-AA v1.1 (all-pass) | 8,3% antes del chequeo de alucinacion, 0,8% despues |
| GDP.pdf (all-pass) | 16% (predecesor: 8,4%) |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 104,7 GB solo para los pesos en 6 bits; con el sidecar MTP (1,78 GB) y la cache KV se necesitan aproximadamente 110-120 GB de memoria disponible para contexto moderado.
- GPU recomendadas: NVIDIA H200 (usada por el autor para las mediciones) o A100 de 80 GB no bastan solos para el checkpoint de 6 bits sin offload; en Apple Silicon, un Mac Studio o Mac Pro con 128 GB o mas de memoria unificada.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs consumer actuales. La variante MLX 3-bit (59,4 GB) sigue sin caber en una 4090 y requiere al menos 64 GB de memoria unificada o multi-GPU.
- Opciones de despliegue: `mlx-lm` 0.32.2 o superior (con `--trust-remote-code`), oMLX con el sidecar MTP, y SGLang para el modelo base en Hopper (imagen day-0 `lmsysorg/sglang:dev-Ling`).
- Latencia y throughput: no disponible; el autor solo publica fidelidad de cuantizacion, no velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cuantizacion | Notas |
|---|---|---|---|---|---|
| Ling-3.2-air-MLX-6bit | 124B totales / 5,5B activos | no disponible | MIT | MLX 6-bit | Esta ficha |
| Xylolabs/Ling-3.2-air-MLX-4bit | 124B / 5,5B | no disponible | MIT | MLX 4-bit | 74,5 GB, KL media 0,041219 |
| Xylolabs/Ling-3.2-air-MLX-8bit | 124B / 5,5B | no disponible | MIT | MLX 8-bit | 134,3 GB, KL media 0,013633 |
| inclusionAI/Ling-3.2-air | 124B / 5,5B | no disponible | no disponible en esta informacion | BF16 | Modelo base y multimodal nativo |

No se proporcionan datos de modelos comparables de otros fabricantes en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion en 6 bits introduce una divergencia KL media de 0,016242 frente a BF16; aunque el acuerdo top-1 supera el 95%, tareas sensibles a precision (matematicas, codigo, extraccion exacta) pueden degradarse.
- La evaluacion Harvey LAB-AA del modelo base muestra una caida del all-pass del 8,3% al 0,8% tras el chequeo de alucinacion, lo que indica un riesgo alto de fabricacion de material en tareas legales.
- La distribucion por idiomas no esta documentada; no hay garantia de rendimiento uniforme fuera del ingles.
- La longitud de contexto no se publica en la informacion disponible, por lo que no debe asumirse una ventana concreta.
- Esta publicacion es solo texto: cualquier capacidad de vision del modelo base no esta soportada por estos pesos.
- Requiere confiar en el codigo remoto (`--trust-remote-code`) de `mlx-lm` y en el repositorio del autor; conviene auditar antes de produccion.
- La licencia MIT no restringe el uso comercial, pero los datos de entrenamiento del modelo base no se documentan en esta informacion; no se puede confirmar su idoneidad para entornos regulatorios.
- Tamano de memoria muy alto (104,7 GB) en 6 bits, lo que limita su uso a servidores o estaciones con memoria unificada elevada.
- La version 3-bit del autor indica explicitamente que es para entornos con memoria limitada, por debajo de 4,5 bits por peso; no se recomienda como sustituto sin verificar la precision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-6bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Organizacion inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- ModelScope del modelo base: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Ling-3.0-flash-VL: https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-3bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.2-air-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- oMLX (sidecar MTP): https://github.com/jundot/omlx
- Herramienta de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Imagen SGLang para Ling-3.2-air: `lmsysorg/sglang:dev-Ling`
- BENCHMARKS.md del repo: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-6bit/blob/main/BENCHMARKS.md
- Graficas de fidelidad: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-6bit/resolve/main/accuracy-mean-kl-dark.png y https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-6bit/resolve/main/accuracy-top1-dark.png
