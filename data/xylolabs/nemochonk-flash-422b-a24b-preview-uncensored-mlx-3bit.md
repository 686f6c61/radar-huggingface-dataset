# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit es una cuantizacion en 3 bits para MLX del modelo NemoChonk-Flash-422B-A24B-Preview-Uncensored, una variante "abliterated" (sin rechazos) del Mistral 5 Flash Preview de Mistral AI. El modelo original es un transformer de arquitectura de mezcla de expertos (MoE) con 422,1 mil millones de parametros totales y 24,1 mil millones activos, entrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition. Resuelve cargas de trabajo agenticas y de programacion de proposito general con una ventana de contexto de 1 millon de tokens y entrada multimodal (texto e imagen).

La relevancia de esta ficha concreta reside en que permite ejecutar un modelo de 422B en memoria unificada de Apple Silicon de 256 GB mediante cuantizacion 3-bit sobre el framework MLX. El repositorio ocupa 198,48 GB y, segun la model card, mantiene una fidelidad alta respecto al modelo sin modificar (KL medio de 0,0685 y 91,2% de acuerdo top-1). La variante "uncensored" reduce los rechazos en pruebas de seguridad declaradas por el autor (HarmBench-24 de 24/24 a 1/24), lo que implica consideraciones importantes de uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la model card del modelo base |
| Parametros totales | 422,1B (del modelo base; el recuento de parametros del repo MLX no esta verificado) |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 3-bit (MLX); existen variantes 2-bit y 4-bit del mismo autor |
| Idiomas soportados | 49 idiomas segun tags: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (otra, con LICENSE.md y NOTICE) |
| Formato de pesos | safetensors (MLX), tamano del repo 198,5 GB |

Otros datos: tokenizador n4-v6 (~262k vocabulario), pipeline image-text-to-text, esfuerzo de razonamiento low/high/max (por defecto high), precision de servicio del modelo base no documentada ("TBD" en la model card original).

## Arquitectura y entrenamiento

El modelo base Mistral 5 Flash Preview pertenece a la familia NemoChonk y emplea una arquitectura de mezcla de expertos con 422,1B de parametros totales y 24,1B activos, lo que reduce el coste de inferencia frente a modelos densos de tamano comparable. Fue preentrenado conjuntamente con NVIDIA dentro de la Nemotron Coalition. La model card del modelo base no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos se consideran no disponibles.

La variante "Uncensored" es un ajuste de abliteracion que, segun el autor, reduce los rechazos en HarmBench-24 de 24/24 a 1/24, con 0/12 en XSTest-12 y una divergencia KL de 0,0187 respecto al original (dato correspondiente a la version 4-bit). La cuantizacion 3-bit para MLX se evalua con KL respecto al modelo MXFP4/BF16 en WikiText-2 (0,0923), chat de Mistral v15 (0,0342) y prosa reservada (0,0790), con un acuerdo top-1 del 91,2%. Incluye un cargador Metal propio (`mlx_mistral_large5`), ya que `mlx-lm` no puede cargar la arquitectura `mistral_large5`.

## Capacidades

- Generacion de texto y razonamiento con tres niveles de esfuerzo configurables (low, high, max).
- Programacion y tareas agenticas de horizonte largo, con uso de herramientas multi-paso.
- Entrada multimodal: texto e imagen como entrada, texto como salida.
- Ventana de contexto de 1 millon de tokens para documentos extensos y sesiones agenticas prolongadas.
- Soporte multilingue en 49 idiomas, incluido espanol.
- Modo de razonamiento ajustable por peticion para equilibrar latencia y precision.
- Ejecucion local en Apple Silicon mediante MLX y Metal.
- Variante sin rechazos (abliterated) que reduce las negativas del modelo a peticiones sensibles.

## Casos de uso

- Copiloto de programacion en local: el modelo puede integrarse en un flujo de edicion de codigo en Apple Silicon con 24,1B parametros activos, ofreciendo generacion y refactorizacion con contexto de hasta 1M tokens para repositorios completos.
- Agentes autonomos de multiples pasos: su entrenamiento orientado a cargas agenticas y el soporte de tool calling permiten orquestar tareas largas con llamadas a herramientas encadenadas.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar contratos, informes o bases de codigo completas sin fragmentacion agresiva.
- Asistencia multimodal: entrada de imagenes (capturas, diagramas, documentos escaneados) combinada con texto para extraccion de informacion y respuesta.
- Generacion de codigo en pipelines de CI/CD: integrable como servicio local para revisiones automatizadas o generacion de pruebas.
- Atencion al cliente multilingue: cobertura de 49 idiomas y contexto largo para conversaciones multi-turno con historial extenso.
- Investigacion sobre seguridad y alineacion: la variante abliterated permite estudiar el comportamiento de modelos sin filtros de rechazo en entornos controlados.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion respecto al modelo sin modificar (MXFP4 y BF16), no benchmarks de tareas estandar:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 2-bit | 125,39 GB | 0,4435 | 0,1604 | 0,3488 | 0,3176 | 81,2% |
| MLX 3-bit | 198,48 GB | 0,0923 | 0,0342 | 0,0790 | 0,0685 | 91,2% |
| MLX 4-bit | 236,53 GB | 0,0192 | 0,0155 | 0,0213 | 0,0187 | 95,1% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria: la model card indica que la version 3-bit cabe en 256 GB de memoria unificada de Apple Silicon; el repositorio ocupa 198,48 GB.
- GPU recomendadas para el modelo base: 8xH100, 4xH200, 2xB200 o 2xB300 (segun la model card de Mistral 5 Flash Preview).
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) por el tamano del modelo; requiere hardware Apple Silicon de gama alta con al menos 256 GB de memoria unificada.
- Despliegue: cargador Metal propio `mlx_mistral_large5` con `mlx`, `mistral-common` y `huggingface-hub`. `mlx-lm` no es compatible con la arquitectura `mistral_large5`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit | 422,1B / 24,1B (base) | 1M tokens | Mistral 5 Ecosystem Open-Weight | Hugging Face, MLX 3-bit |
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit | 422,1B / 24,1B (base) | 1M tokens | Mistral 5 Ecosystem Open-Weight | Hugging Face, MLX 4-bit (236,53 GB) |
| NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit | 422,1B / 24,1B (base) | 1M tokens | Mistral 5 Ecosystem Open-Weight | Hugging Face, MLX 2-bit (125,39 GB) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B / 24,1B | 1M tokens | Mistral 5 Ecosystem Open-Weight | Hugging Face (modelo base original) |

La comparativa con modelos de otras familias no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "uncensored/abliterated" reduce deliberadamente los rechazos, lo que incrementa el riesgo de generar contenido danino o inapropiado; requiere salvaguardas externas en produccion.
- La cuantizacion 3-bit introduce perdida de fidelidad respecto al original (KL medio 0,0685, acuerdo top-1 del 91,2%); puede degradar tareas sensibles a precision.
- Riesgo de alucinacion inherente a modelos de lenguaje de gran escala; la model card del base advierte contra su uso en diagnostico medico, asesoramiento legal o decisiones de alto impacto sin revision humana.
- La licencia Mistral 5 Ecosystem Open-Weight License impone condiciones de uso (ver LICENSE.md y NOTICE); revisar restricciones comerciales antes de desplegar.
- El modelo solo esta disponible en formato MLX, por lo que requiere Apple Silicon; no es portable directamente a CUDA sin reconversion.
- La compatibilidad con herramientas estandar (`mlx-lm`) es limitada; requiere el cargador Metal propio.
- Los datos de entrenamiento del modelo base (tokens, composicion, RLHF/DPO) no estan documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit
- Modelo base: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo original Mistral: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Variante MLX 2-bit: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-2bit
- Variante MLX 4-bit: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-4bit
- Metodologia de benchmarks: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit/blob/main/BENCHMARKS.md
- Grafico KL medio: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit/resolve/main/accuracy-mean-kl-dark.png
- Grafico Top-1: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-MLX-3bit/blob/main/LICENSE.md
