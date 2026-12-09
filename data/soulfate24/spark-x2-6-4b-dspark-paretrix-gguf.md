# Soulfate24/Spark-X2.6-4B-DSpark-Paretrix-GGUF

## Resumen

Spark-X2.6-4B-DSpark-Paretrix-GGUF es una familia de cuantizaciones GGUF del modelo Spark-X2.6-4B (XHToken), publicada por Soulfate24 bajo el paraguas de su suite Paretrix. El modelo base es un transformer de 4.112.079.360 parámetros (aproximadamente 4,1 mil millones) orientado a generación de texto, agentes y conversación, con soporte declarado de inglés y chino. La particularidad de esta publicación no es el modelo en sí, sino el método de cuantización: Paretrix planifica cada nivel de compresión tensor a tensor mediante un knapsack exacto sobre mediciones empíricas de perplejidad y divergencia KL frente a los logits en BF16, en lugar de aplicar una familia de bitwidth uniforme a toda la red.

La release incluye además dos módulos de decodificación especulativa (drafts) para el esquema DSpark: el draft oficial y una reconstrucción Lite obtenida podando capas del oficial y reentrenando una readout sobre los 32.768 tokens más frecuentes del modelo. Según las mediciones del autor, el draft Lite conserva la aceleración del oficial con la mitad de tamaño en MiB.

Es relevante ahora porque demuestra una vía práctica para exprimir modelos de 4B en hardware de consumo: el nivel Compact-33pc ocupa 2.648 MiB con una degradación de perplejidad de +0,2790 frente a BF16, y con decodificación especulativa alcanza 100,2 t/s (×2,31) en una RTX 4060 de 8 GB. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Spark2.5, según tags y claves del draft: `dflash.backbone = spark2_5`) |
| Parametros totales | 4.112.079.360 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible en la información proporcionada; las mediciones usan prefijos de 16.000 tokens (`-c 16384`) y el draft Lite se entrena sobre 32.768 tokens |
| Tipos de cuantizacion | GGUF Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc; referencias stock Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx; drafts en Paretrix-Balanced con KV q8_0 o q5_1 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 90,6 GB con múltiples niveles); el modelo base se distribuye también en safetensors vía transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 4,1 mil millones de parámetros perteneciente a la familia Spark2.5, según la etiqueta de backbone que llevan los drafts (`dflash.backbone = spark2_5`) y los tags del repo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; la model card disponible se centra exclusivamente en el proceso de cuantización y en los módulos de decodificación especulativa, no en el entrenamiento del modelo original.

La innovación técnica documentada está en la cadena de cuantización. Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure) y, para cada clase de tensor, la mueve de forma aislada a cada tipo candidato, midiendo la respuesta contra los logits en BF16. Con esas celdas, un knapsack exacto planifica cada nivel y un duelo en el régimen de veredicto (contexto 4.096, tres repeticiones) decide si el plan sustituye al campeón vigente. El conocimiento medido en un modelo se hereda al siguiente de la misma familia.

En el plano de la inferencia, DSpark añade decodificación especulativa con drafts entrenados. El draft Lite se construye podando capas del draft oficial, dotándolas de una readout propia sobre los 32.768 tokens más escritos por el modelo (`d2t`) y reentrenando; ocupa 209 MiB frente a los 415 MiB del oficial y, según el autor, mantiene la aceleración. Requiere una build de llama.cpp con soporte de Spark2.5 y DSpark (PR #31372 hasta su integración upstream).

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat aplicada en todas las pruebas del autor.
- Orientación a agentes: el tag `agent` y la integración con tooling de llama.cpp sugieren uso en flujos con llamadas a herramientas, aunque la model card no detalla el formato de function calling.
- Razonamiento multi-paso y tareas de agente de larga duración, por la etiqueta `agent` y el contexto de 16.000 tokens empleado en las mediciones.
- Decodificación especulativa con drafts DSpark: aceleración de ×1,72 a ×2,31 según el tipo de KV cache.
- Multilingüe limitado a inglés y chino.
- Compatibilidad con endpoints (`endpoints_compatible`) para despliegue como servicio.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente conversacional en local para equipos con GPU de consumo: el nivel Compact-33pc (2.648 MiB) más el draft Lite (209 MiB) cabe en una RTX 4060 de 8 GB y ofrece 100,2 t/s con KV q5_1, suficiente para chat interactivo multi-turno sin coste de API.
- Agente de automatización de tareas con herramientas: la orientación a agentes del modelo y la compatibilidad con llama-server permiten montar un bucle de razonamiento con llamadas a funciones sobre un servidor local, manteniendo los datos dentro de la infraestructura propia.
- Generación de texto en chino e inglés en productos bilingües: el soporte declarado de ambos idiomas cubre casos de atención al cliente o generación de contenidos para mercados anglófonos y sinófonos con un único modelo.
- Prototipado e investigación en cuantización: la release incluye ocho niveles con métricas de PPL, KLD, RMS Δp y top-p publicadas, lo que la convierte en un banco de pruebas para estudiar el compromiso tamaño-calidad en modelos de 4B.
- Evaluación de decodificación especulativa: los dos drafts y las instrucciones de llama-server con `--spec-type draft-dspark --spec-draft-n-max 5` permiten reproducir y comparar el speedup en hardware propio.
- Despliegue en entornos con memoria muy restringida: el nivel Femto-21pc (1.747 MiB) mantiene una PPL de 15,4887 (+0,7276) y un KLD de 0,3634, viable para clasificación ligera, resumen o generación asistida en GPUs de 4-6 GB.
- Servicio de inferencia por lotes en CPU/GPU mixto: al ser GGUF, puede servirse con llama.cpp en configuraciones sin GPU dedicada usando los niveles Mini-30pc o Nano-27pc como compromiso.

## Benchmarks y rendimiento

Métricas de cuantización publicadas por el autor (PPL frente a BF16, KLD, RMS Δp y top-p):

| Nivel | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 4172 | 14,9008 | +0,1397 | 0,0037 | 1,43% | 97,7% |
| Fidelity-48pc | 3770 | 14,8181 | +0,0570 | 0,0067 | 1,97% | 96,7% |
| Precision-42pc | 3320 | 14,9739 | +0,2128 | 0,0113 | 2,63% | 95,9% |
| Q6_K-imx (stock) | 3223 | 14,8588 | +0,0977 | 0,0147 | 3,07% | 95,2% |
| Quality-36pc | 2871 | 15,2463 | +0,4852 | 0,0263 | 4,05% | 93,2% |
| Q5_K_M-imx (stock) | 2840 | 15,9322 | +1,1711 | 0,0526 | 5,48% | 90,5% |
| Compact-33pc | 2648 | 15,0401 | +0,2790 | 0,0435 | 5,07% | 91,0% |
| Mini-30pc | 2425 | 14,9293 | +0,1682 | 0,0742 | 6,54% | 87,9% |
| IQ4_XS-imx (stock) | 2266 | 14,9546 | +0,1935 | 0,1194 | 8,15% | 85,2% |
| Nano-27pc | 2200 | 15,2016 | +0,4405 | 0,0995 | 7,60% | 86,0% |
| Pico-24pc | 1976 | 14,9354 | +0,1743 | 0,2012 | 11,02% | 80,2% |
| IQ3_M-imx (stock) | 1949 | 19,8151 | +5,0540 | 0,4533 | 16,82% | 72,3% |
| Femto-21pc | 1747 | 15,4887 | +0,7276 | 0,3634 | 14,64% | 74,3% |

Rendimiento de decodificación especulativa (Compact-33pc, RTX 4060 8 GB, prefijo de 16.000 tokens, `--spec-draft-n-max 5`, media de dos barridos):

| Draft | Módulo | KV q8_0 | KV q5_1 |
|---|---:|---:|---:|
| Oficial | 415 MiB | 97,6 t/s · ×1,74 | 100,2 t/s · ×2,31 |
| draft-lite32K | 209 MiB | 97,6 t/s · ×1,72 | 101,3 t/s · ×2,30 |

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1.747 MiB (Femto-21pc) y 4.172 MiB (Q8_0) para los pesos, más la KV cache; el nivel recomendado Compact-33pc ocupa 2.648 MiB.
- Draft DSpark: 415 MiB (oficial) o 209 MiB (Lite), adicionales al modelo objetivo.
- GPU de consumo: cabe holgadamente en RTX 4060 8 GB, que es la referencia de las mediciones del autor; también en GPUs de 6 GB con los niveles Mini-30pc o Nano-27pc, y en 4 GB con Femto-21pc.
- GPU de datacenter: A100 y H100 no son necesarias para este tamaño; su uso tendría sentido solo para servir muchas réplicas concurrentes.
- Despliegue: llama.cpp / llama-server, con build que incluya soporte Spark2.5 y DSpark (PR #31372 hasta su merge). Los GGUF son compatibles con el ecosistema llama.cpp (Ollama y otros frontends basados en él), aunque la decodificación especulativa DSpark requiere la build específica.
- Throughput medido: 97,6 t/s con KV q8_0 y 100,2-101,3 t/s con KV q5_1 en RTX 4060 8 GB usando draft; sin draft, la referencia es el objetivo solo a igual tipo de KV.
- Latencia: no disponible de forma absoluta; las cifras anteriores corresponden a un prefijo de 16.000 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización destacada | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Spark-X2.6-4B (Paretrix, este repo) | 4,11 B | no disponible (≥16K en pruebas) | Compact-33pc: 2.648 MiB, ΔPPL +0,2790; draft Lite 209 MiB | Apache 2.0 | GGUF en HF, 13.972 descargas |
| Spark-X2.6-4B-DSpark-GGUF (base del draft) | 4,11 B | no disponible | Drafts oficiales DSpark | Apache 2.0 (según modelo base) | GGUF en HF |
| Modelos de ~4B con cuantización uniforme (Q4_K_M típico) | ~4 B | variable | Sin planificación por tensor; sin drafts asociados en el repo | variable | amplia |

La comparación con alternativas de la misma categoría (Qwen3-4B, Llama-3.2-3B, Phi-4-mini) no puede establecerse con datos: la información proporcionada no incluye benchmarks de tarea del modelo base ni de sus competidores, por lo que la comparativa se limita a las cifras de compresión y velocidad publicadas por el autor.

## Limitaciones y advertencias

- No hay benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K) publicados; las métricas disponibles son de compresión (PPL, KLD) y no garantizan rendimiento en tareas concretas.
- El modelo solo declara inglés y chino; el rendimiento en castellano no está verificado y probablemente sea deficiente.
- La decodificación especulativa DSpark requiere una build de llama.cpp con soporte específico (PR #31372); en builds estándar los drafts no aportan aceleración o pueden fallar al cargar.
- El autor documenta un incidente previo: ficheros antiguos detenían el servidor por falta de `blk.0.attn_q_norm.weight`; es necesario usar los ficheros re-subidos desde 2026-12-01.
- Los niveles por debajo de Nano-27pc muestran degradaciones notables (Femto-21pc: ΔPPL +0,7276, KLD 0,3634, top-p 74,3%), con riesgo de respuestas incoherentes en producción.
- Riesgo de alucinación inherente a un modelo de 4B; no se documentan evaluaciones de fidelidad factual ni de seguridad.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse presumiblemente con datos web en inglés y chino, cabe esperar sesgos de esos corpus.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los drafts deben verificarse por separado; el repo declara la misma licencia para todo el conjunto.
- El repo ocupa 90,6 GB por acumular todos los niveles; conviene descargar solo el GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/Spark-X2.6-4B-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Draft oficial: https://huggingface.co/XHToken/Spark-X2.6-4B-DSpark-GGUF
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Pull request de soporte Spark2.5/DSpark: https://github.com/ggml-org/llama.cpp/pull/31372
