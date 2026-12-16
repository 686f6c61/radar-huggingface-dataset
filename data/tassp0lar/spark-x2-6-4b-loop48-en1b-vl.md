# TassP0lar/Spark-X2.6-4B-Loop48-En1B-VL

## Resumen

Spark-X2.6-4B-Loop48-En1B-VL es un modelo de vision-lenguaje de pesos abiertos desarrollado por TassP0lar, que adapta el backbone textual Spark-X2.6-4B (36 capas, contexto nativo de 1M tokens con RoPE) a un sistema multimodal de razonamiento de 6,0477B parametros totales, incluyendo memoria condicional dispersa fijada en CPU. Se distribuye bajo licencia Apache 2.0 y soporta los idiomas ingles y chino con pipeline image-text-to-text.

El modelo combina cuatro subsistemas sobre el backbone: un bucle de 48 capas virtuales (Loop48) con conexiones residuales restringidas a variedades doubly-stochastic, una memoria condicional MoE-Engram en ocho profundidades ancla con 16 expertos y top_k=4, un codificador visual nvidia/C-RADIOv4-H de 32 capas ViT-H/16, y un proyector FP32 RadioMultiLayerGELUProjector con tokens de salto de fila 2D. La release corresponde al hito Stage-13, con 188.756 muestras supervisadas (~114,2M tokens estimados) acumuladas en 100,11 horas de reloj lineal de entrenamiento.

Su relevancia radica en que documenta de forma exhaustiva el proceso de entrenamiento y evaluacion en un entorno de estacion de trabajo con dos GPU (RTX PRO 4000 Blackwell SFF de 24 GB e Intel Arc Pro B50 de 16 GB), con verificacion independiente en A100-SXM4-80GB, y publica artefactos de verificacion generados por maquina junto con informes tecnicos IEEE en ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con bucle de 48 capas virtuales (Loop48 Dual-mHC), MoE-Engram condicional disperso, ViT-H/16 (C-RADIOv4-H) y proyector GELU multicapa |
| Parametros totales | 6.047.708.552 (6,0477B), incluyendo 578.813.952 en buffers frios fijados en CPU |
| Parametros activos | No es MoE puro; el subsistema En1B usa 16 expertos con top_k=4 en 8 profundidades ancla (998,82M parametros totales entre Tier-1A y Tier-1B) |
| Longitud de contexto | 1M tokens nativos (RoPE); sliding_window=512 en 27 de 36 capas, atencion global cada cuarta capa |
| Tipos de cuantizacion | BF16 (12,69 GB) y FP8 E4M3 channelwise + INT4 q4g128 con residual sub-LSB (10,69 GB) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorios bf16/ y fp8/) |

## Arquitectura y entrenamiento

El backbone Spark-X2.6-4B tiene 36 capas y 4.112.079.360 parametros (67,99% del total). Sobre el se anaden: 48 capas virtuales mediante dos pasadas recurrentes en las capas medias [12, 24) con adaptadores de pasada de rango 16; memoria En1B en profundidades [3, 7, 11, 15, 19, 23, 27, 31] dividida en Tier-1A (420.004.136 parametros en GPU) y Tier-1B (578.813.952 parametros en RAM fijada de CPU); codificador visual nvidia/C-RADIOv4-H de 32 capas ViT-H/16 (651.645.440 parametros) destilado de SigLIP 2, DINOv3 y SAM3; tres bloques GatedVisualCrossAttention (196.723.206 parametros); y el proyector RadioMultiLayerGELUProjector (65.558.018 parametros) que combina caracteristicas de las capas 24 y 32 con pixel-shuffle 2x2, RMSNorm a 10240, proyeccion lineal a 4096, GELU y proyeccion al espacio oculto.

Las entradas de imagen se limitan a un maximo de 1.600 parches (<= 400 tokens fusionados tras pixel-shuffle 2x2), de modo que el 100% del prefijo visual permanece visible dentro de la ventana deslizante de 512 tokens en las 48 capas virtuales. El entrenamiento incluye inicializacion GELU activa (tau_init = 0,035), embeddings de salto de fila nativos, regularizacion de techo RMS visual unilateral (lambda_rms = 5,0) y primitivas espaciales 3D estructuradas (point, box, dash, circle) junto con propuestas de animacion biomecanica SyncCraft. El hito Stage-13 acumula 188.756 muestras supervisadas (~114,2M tokens) en 100,11 horas, de las cuales 95.864 muestras (~35,8M tokens, 25,80 h) corresponden a la arquitectura del proyector introducida en Stage-12. El entrenamiento emplea optimizadores APOLLO+COAT en CUDA y Muon8bit en las 8 capas superiores del codificador visual en XPU.

## Capacidades

- Generacion de texto multimodal (image-text-to-text) con razonamiento sobre imagenes.
- Razonamiento visual contrafactual: la model card reporta la resolucion del desacoplamiento de modalidad observado en pruebas con imagen real, gris en blanco e imagen barajada.
- Grounding espacial 3D estructurado con cuatro primitivas: etiquetas point (con atributo z de near, mid o far), box, dash y circle.
- Propuestas de animacion biomecanica mediante SyncCraft Block-DSL (Gate D).
- Memoria condicional dispersa MoE-Engram con enrutamiento top_k=4 entre 16 expertos en 8 profundidades.
- Capacidades multilingues en ingles y chino.
- Soporte de contexto largo nativo de 1M tokens con atencion deslizante hibrida.
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Anotacion de imagenes con grounding espacial: el modelo puede generar etiquetas point, box, dash y circle con profundidad z sobre objetos detectados, util para construir datasets de deteccion y segmentacion con supervision debil.
- Analisis de documentos con contexto largo: gracias a la ventana nativa de 1M tokens y a la atencion deslizante de 512 tokens, permite procesar colecciones extensas de imagenes y texto en una sola pasada sin truncado agresivo.
- Generacion de propuestas de animacion: mediante SyncCraft Block-DSL (Gate D) puede producir propuestas de animacion biomecanica estructuradas, aplicables en pipelines de previsualizacion de personajes o prototipado de movimiento.
- Investigacion en arquitecturas recurrentes: el diseno Loop48 con dos pasadas en capas medias y conexiones doubly-stochastic sirve como banco de pruebas reproducible para estudiar el efecto del ancho efectivo frente a la profundidad en modelos multimodales.
- Evaluacion de cuantizacion mixta FP8+INT4: la release incluye pesos FP8 E4M3 channelwise con residual INT4 q4g128 que la model card declara sin perdida frente a BF16 en la suite de 8 benchmarks, lo que permite validar pipelines de inferencia de bajo consumo.
- Despliegue en entornos con memoria heterogenea: la division entre Tier-1A en GPU y Tier-1B en RAM fijada de CPU permite ejecutar un modelo de ~6B parametros en equipos con VRAM limitada (24 GB o menos) descargando parte de los expertos a memoria del host.
- Clasificacion y verificacion de causalidad visual: las pruebas contrafactuales con imagen real, gris y barajada permiten usar el modelo como componente de auditoria en sistemas que requieren confirmar que la salida depende realmente del contenido visual.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a una suite interna de 8 benchmarks multimodales con `scale=0.6` y `n=1.056`, sin solapamiento entre conjuntos:

| Metrica | Stage-12 BF16 | Stage-12 FP8 | Stage-13 BF16 | Stage-13 FP8+q4g128 |
|---|---:|---:|---:|---:|
| Media macro (8 benchmarks multimodales) | 37,75% | 37,68% | 44,15% | 44,83% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MMMU, etc.) en la informacion disponible. Los logs JSON crudos de evaluacion, entrenamiento y causalidad visual de las etapas 10.5 a 13 estan en el directorio `benchmarks/` del repositorio.

## Requisitos de hardware

- VRAM estimada: 12,69 GB en BF16 y 10,69 GB en FP8+q4g128 para los pesos en GPU; a esto se suman 578.813.952 parametros (aproximadamente 1,16 GB en BF16) en RAM fijada de CPU para Tier-1B, mas activaciones y cache KV.
- GPU recomendadas: NVIDIA A100-SXM4-80GB (verificacion clean-room del checkpoint Stage-13A), NVIDIA RTX PRO 4000 Blackwell SFF de 24 GB e Intel Arc Pro B50 de 16 GB (entorno de desarrollo original).
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o superiores (por ejemplo RTX 4090 o RTX 3090) usando la variante FP8+q4g128 y descargando Tier-1B a RAM del host; en 16 GB es ajustado y depende de la longitud de contexto y del batch.
- Opciones de despliegue: la model card no documenta integracion con vLLM, llama.cpp, Ollama ni TGI; el repositorio incluye directorios `runtime/` y `reload-assets/` propios para cargar los pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoria en la informacion disponible. La unica referencia interna es el checkpoint Stage-12 del propio linaje, frente al cual Stage-13 mejora la media macro de 37,75% a 44,15% en BF16 y de 37,68% a 44,83% en FP8+q4g128.

| Modelo | Parametros | Contexto | Media macro (8 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-Loop48-En1B-VL (Stage-13) | 6,0477B | 1M | 44,15% BF16 / 44,83% FP8+q4g128 | Apache 2.0 | Hugging Face |
| Spark-X2.6-4B-Loop48-En1B-VL (Stage-12) | no disponible | 1M | 37,75% BF16 / 37,68% FP8 | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- Modelo de investigacion: la model card lo describe explicitamente como "open-weight research vision-language model", sin garantias de robustez para produccion.
- Cobertura idiomatica limitada a ingles y chino; no se declara soporte para castellano ni otros idiomas.
- Riesgo de alucinacion no cuantificado: no se publican tasas de alucinacion ni evaluaciones de fidelidad factual en la informacion disponible.
- Sesgos conocidos: no se documentan analisis de sesgo en la model card.
- Dependencia de memoria heterogenea: el subsistema Tier-1B (578.813.952 parametros) reside en RAM fijada de CPU, lo que introduce requisitos de memoria del host y puede afectar la latencia en funcion del ancho de banda PCIe.
- Complejidad de despliegue: el repositorio no documenta servidores de inferencia estandar (vLLM, TGI, llama.cpp, Ollama); la carga depende de los directorios `runtime/` y `reload-assets/` propios, lo que incrementa el coste de integracion.
- Nota de rollback: la model card menciona una nota de rollback de la fase 13C respecto al export `post_stage13b`, cuyo detalle no se incluye en la informacion proporcionada.
- Trazabilidad de evaluacion: los benchmarks publicados son internos (suite de 8 tareas con scale=0.6 y n=1.056), no comparables directamente con suites estandar.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y con aviso de investigacion; conviene revisar las licencias de los componentes derivados (C-RADIOv4-H, SigLIP 2, DINOv3, SAM3) antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/TassP0lar/Spark-X2.6-4B-Loop48-En1B-VL
- Dataset: https://huggingface.co/datasets/TassP0lar/PRISM-Omni-Dataset-v1
- Informe tecnico IEEE en ingles: `docs/Spark-X2.6-VL_Technical_Report_EN_IEEE.md` (dentro del repositorio)
- Informe tecnico IEEE en chino: `docs/Spark-X2.6-VL_Technical_Report_ZH_IEEE.md` (dentro del repositorio)
- Artefactos de verificacion: `benchmarks/` (dentro del repositorio)
- Codificador visual: https://huggingface.co/nvidia/C-RADIOv4-H
