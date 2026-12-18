# wrldsuksgo2mars/GLM-5.3-Flash-FITQp-K3.25-MC

## Resumen

GLM-5.3-Flash-FITQp-K3.25-MC es una cuantización de precisión mixta (multi-core, MC) del modelo zai-org/GLM-5.3-Flash-BF16, publicada por el usuario wrldsuksgo2mars. Se trata de una arquitectura Mixture-of-Experts (MoE) en la que las matrices de expertos enrutados se almacenan en formato FITQ (format 2) con dos anchuras, 3 y 4 bits, manteniendo una media exacta de 3,25 bits en cada capa enrutada: 27.216 matrices a 3 bits y 9.936 a 4 bits de un total de 37.152.

El paquete ofrece tres vistas (`original`, `k8-compact` y `k6-compact`) que comparten los expertos enrutados, routers, embeddings, torre de visión, normas, hyper-connections, tensores recurrentes de las capas KDA, el indexador de atención dispersa y la up-projection de clave/valor, diferenciándose en el núcleo (proyecciones de atención, MLPs densos y compartidos, y cabeza de vocabulario). El repositorio ocupa 176,1 GB y la licencia es MIT.

La relevancia de esta ficha radica en que documenta una técnica de cuantización agresiva (3,25 bits de media) sobre un MoE de gran tamaño con métricas de calidad publicadas (divergencia KL frente al modelo original), algo poco habitual en cuantizaciones comunitarias. No obstante, se trata de una publicación con 0 descargas y 0 likes, sin resultados de benchmarks de tareas, por lo que debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con capas KDA (recurrentes), atención dispersa con indexador y capa MTP; base GLM-5.3-Flash |
| Parametros totales | no disponible (recuento de parámetros sin verificar; no se infiere del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ format 2 con precisión mixta: expertos enrutados a 3 y 4 bits (media 3,25 bits/capa); núcleo en BF16, K8 o K6 según vista; expertos MTP a 4 bits en vistas compactas |
| Idiomas soportados | no disponible (la model card menciona textos multilingües en la evaluación, sin listado de idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `cuteafd`) |
| Modelo base | zai-org/GLM-5.3-Flash-BF16 (commit a5b45eb41df6402735dedc900be14a42e8d5e538) |
| Tamano del repositorio | 176,1 GB |
| Vistas y tamano de payload | `original`: 147,28 GiB (núcleo BF16); `k8-compact`: 129,79 GiB (núcleo K8); `k6-compact`: 127,94 GiB (núcleo K6) |
| Dataset de calibracion | wrldsuksgo2mars/agentic-quant-panel-v3 (commit e3ac6ee6126f469e37ddf879a6cb2dccc10c6c99) |
| Fecha de creacion | 2026-12-18 |

## Arquitectura y entrenamiento

El modelo subyacente es GLM-5.3-Flash en configuración MoE, con 45 capas numeradas (las capas enrutadas van de la 3 a la 44). Cada capa enrutada contiene 864 matrices de expertos (gate, up y down de 288 expertos). Esta publicación no reentrena el modelo: es una cuantización post-entrenamiento que conserva todo lo demás tal como está en el modelo fuente.

La cuantización se realizó con un fork de GPTQModel (commit `72183fd1a6`) mediante una única codificación que generó todas las matrices cuantizadas. La rotación de entrada se aplicó con anchuras de 4.096, 512 en la up-projection de query comprimida (`q_b_proj`) y 128 en entradas que un layout de tensor-parallel divide (`down_proj`, `o_proj`). Los signos de rotación son aleatorios con semilla 787. La búsqueda usó sigma_reg 0,025 y beam keep 1.024 tanto para expertos como para el núcleo K6. Los hessianos se calcularon en FP32 sobre como máximo 128 filas, con suma externa en FP64 y almacenamiento en FP32. Las escalas por fila se reajustaron tras la búsqueda, conservando una nueva escala solo si reduce el error.

La asignación de anchuras es adaptativa por capa: a partir de los hessianos de calibración propios de cada capa, el codificador predice el error que deja cada matriz por uso enrutado de su experto, y las 216 matrices con mayor error predicho reciben 4 bits mientras las 648 restantes quedan a 3 bits. Gate y up de un mismo experto comparten anchura; down tiene la suya. Los códigos empleados son `fitq_q3k3` (conjunto de valores Q3) a 3 bits, `fitq_t4` (código dividido con 2 bits finos sobre Q3) a 4 bits, `fitq_q4k6` para el núcleo K6 y `fitq_plain8` para el núcleo K8. El layout es MC, FITQ format 2, con marcador `fitq`, una escala FP16 por fila (`fitq_srow`) y anchuras de rotación registradas por matriz; el lado de entrada usa solo signos, sin escalas. La calibración empleó activaciones del propio modelo fuente sobre 1.842.467 tokens: 1.426 prompts agénticos (1.097.737 tokens), 250 filas estándar (512.000 tokens) y 12 documentos largos procesados completos (232.730 tokens).

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base GLM-5.3-Flash.
- Uso de herramientas (tool calling / function calling): la evaluación incluye 48 respuestas de prompts de xLAM function calling.
- Seguimiento de instrucciones en chat, con modo de razonamiento (la model card delimita el razonamiento hasta la etiqueta think de cierre).
- Generación de código: evaluación sobre 12 muestras de HumanEval y 30 ficheros de código fuente.
- Razonamiento matemático: evaluación sobre 12 muestras de GSM8K.
- Capacidades multilingües: evaluación sobre 12 muestras de Aya (idiomas concretos no disponibles).
- Capacidades de visión: el paquete incluye y comparte la torre de visión del modelo base, aunque no se detallan tareas de visión evaluadas.
- Capa MTP (multi-token prediction) presente en el modelo base, con sus expertos cuantizados a 4 bits en las vistas compactas.
- No se documentan capacidades de audio, agentes multi-paso ni decodificación especulativa en la información disponible.

## Casos de uso

- Despliegue de un MoE grande en infraestructura con VRAM limitada: las vistas compactas reducen el payload a 127,94-129,79 GiB frente a 147,28 GiB de la vista original, permitiendo servir el modelo en nodos con menos memoria a cambio de cuantizar el núcleo a K6 o K8.
- Evaluación de técnicas de cuantización: el paquete publica divergencia KL por tipo de contenido frente al modelo BF16 y frente a una variante K4 y a un hermano de 3+3,5 bits, lo que lo convierte en un caso de estudio reproducible para investigar precisión mixta en MoE.
- Asistencia de código en pipelines internos: con 2,12% de tokens con top-1 distinto en código y KL de 0,0092 en la tarea de código, es adecuado para autocompletado y generación de código donde se tolera una pequeña deriva respecto al modelo original.
- Agentes con llamada a funciones: el KL de 0,0049 en uso de herramientas y 1,41% de top-1 distinto lo hacen apto para flujos de function calling, siempre que se valide el comportamiento en producción.
- Chat con razonamiento: la evaluación de instrucciones con razonamiento muestra KL de 0,0237 (3,81% de top-1 distinto), aceptable para asistentes conversacionales con verificación humana.
- Procesamiento de documentos largos: la calibración incluyó 12 documentos completos de hasta 232.730 tokens en total, aunque la longitud de contexto soportada no está documentada; úsese solo tras verificar el contexto real del modelo base.
- Investigación sobre asignación adaptativa de bits: el criterio de selección de matrices a 4 bits por error predicho por uso es reproducible y útil para estudiar el equilibrio precisión/memoria en MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta divergencia KL frente al modelo fuente, medida en PyTorch con aritmética de capas en FP32, expertos decodificados del paquete y núcleo K6 en todos los brazos cuantizados. No es una medición de motor de inferencia y no hay cifras de velocidad.

| Contenido | Textos | Tokens puntuados | KL, K4 | KL, este paquete | KL, 3 + 3,5 bits | Top-1 distinto, este paquete |
|---|---:|---:|---:|---:|---:|---:|
| Uso de herramientas | 48 | 6.825 | 0,0032 | 0,0049 | 0,0049 | 1,41% |
| Instrucciones (chat), razonamiento | 35 | 9.112 | 0,0120 | 0,0237 | 0,0213 | no disponible |
| Instrucciones (chat), respuesta | 35 | 8.470 | 0,0088 | 0,0177 | 0,0159 | no disponible |
| Instrucciones (chat), total | 35 | 17.582 | 0,0105 | 0,0208 | 0,0187 | 3,81% |
| Código | 12 | 6.144 | 0,0061 | 0,0092 | 0,0102 | 2,12% |
| Multilingüe | 12 | 5.301 | 0,0132 | 0,0277 | 0,0262 | 3,66% |
| Razonamiento | 12 | 2.796 | 0,0039 | 0,0061 | 0,0055 | 1,39% |
| Artículos | 30 | 33.344 | 0,0239 | 0,0583 | 0,0536 | 7,65% |
| Ficheros de código | 30 | 24.373 | 0,0322 | 0,0512 | 0,0529 | 4,34% |
| Media de los siete tipos | 179 | 96.365 | 0,0133 | 0,0255 | 0,0246 | 3,48% |

Frente a K4, la KL de este paquete es 1,79 veces mayor (intervalo del 95%: 1,72 a 1,86; media geométrica de las razones por tipo, 10.000 extracciones emparejadas de textos). El hermano de 3 + 3,5 bits es 1,74 veces (1,66 a 1,81). Entre las dos versiones de 3,25 bits no se muestra diferencia media: 0,97 (0,94 a 1,00) del hermano sobre este paquete; por tipo, 3 + 3,5 bits va por delante en chat (0,90) y artículos (0,92), y este paquete en código (1,11, no significativo). Ningún texto se rompió en ningún brazo. El top-1 de K4 difiere en el 2,49% de tokens (media de tipos) y el del hermano en el 3,41%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. Como referencia, el payload indexado de pesos es de 147,28 GiB (vista `original`), 129,79 GiB (`k8-compact`) y 127,94 GiB (`k6-compact`); a ello hay que sumar caché KV, activaciones y buffers de runtime, por lo que la VRAM real será superior a esas cifras.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del payload, no cabe en GPUs de consumo (RTX 4090 de 24 GB ni similares) y requiere nodos multi-GPU de clase centro de datos (A100/H100 u equivalentes) o agregación de memoria; la asignación concreta de GPUs no está documentada.
- Cabe en GPU de consumo: no, según el tamaño del payload (más de 127 GiB).
- Opciones de despliegue: no se documentan motores compatibles. La librería declarada es `cuteafd` y el formato es FITQ format 2 con layout MC, específico de este ecosistema; no hay evidencia de soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; la model card indica explícitamente que no hay cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Formato / precision | Payload de pesos | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este paquete (FITQp-K3.25-MC) | FITQ, media 3,25 bits en expertos; núcleo BF16/K8/K6 | 147,28 / 129,79 / 127,94 GiB | MIT | Hugging Face, 0 descargas | KL media 0,0255 frente al BF16 |
| GLM-5.3-Flash-FITQp-K4-MC | FITQ, 4 bits | no disponible | MIT (según enlace) | Hugging Face | KL media 0,0133; 1,79 veces menor que este paquete |
| Hermano no publicado de 3 + 3,5 bits | FITQ, media 3,25 bits | no disponible | no disponible | no disponible | KL media 0,0246; sin diferencia significativa con este paquete |
| GLM-5.3-Flash-EXL3-K3.25-MC | EXL3 MCG, misma distribución 3/4 bits | no disponible | MIT (según enlace) | Hugging Face | Mismo layout (27.216 matrices a 3 bits, 9.936 a 4 bits); sin métricas comparativas en la información disponible |
| zai-org/GLM-5.3-Flash-BF16 | BF16 | no disponible | no disponible | Hugging Face | Modelo fuente de referencia |

No se dispone de comparativas con modelos de otras familias o de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Cuantización comunitaria con 0 descargas y 0 likes y creada el mismo día de su publicación: no hay evidencia de uso en producción ni validación independiente.
- La evaluación de calidad se limita a divergencia KL en PyTorch con el núcleo K6; no hay benchmarks de tareas ni mediciones de motor, por lo que el impacto real en precisión de tareas concretas es desconocido.
- La KL en artículos (0,0583) y ficheros de código (0,0512) es notablemente mayor que en uso de herramientas o razonamiento, con un 7,65% y un 4,34% de tokens con top-1 distinto respectivamente; la generación de texto largo y código extenso es el punto más débil.
- El formato FITQ format 2 con layout MC y la librería `cuteafd` son específicos y no está documentado su soporte en motores estándar, lo que dificulta el despliegue.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño de pesos; los requisitos de VRAM reales no están publicados.
- Longitud de contexto, parámetros activos e idiomas soportados no están disponibles; no deben asumirse a partir del modelo base sin verificarlos.
- Licencia MIT declarada, pero el modelo base zai-org/GLM-5.3-Flash-BF16 no tiene licencia indicada en la información disponible; conviene verificar los términos del modelo fuente antes de uso comercial.
- La asignación de bits a 4 bits se basa en predicciones de error de los hessianos de calibración sobre un panel concreto (1,84 millones de tokens); el comportamiento puede degradarse fuera de esa distribución.
- Los expertos de la capa MTP están en BF16 en la vista `original`, lo que aumenta el tamaño de esa vista.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wrldsuksgo2mars/GLM-5.3-Flash-FITQp-K3.25-MC
- Variante EXL3 con el mismo layout: https://huggingface.co/wrldsuksgo2mars/GLM-5.3-Flash-EXL3-K3.25-MC
- Variante K4 de referencia: https://huggingface.co/wrldsuksgo2mars/GLM-5.3-Flash-FITQp-K4-MC
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash-BF16
- Dataset de calibración: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v3
