# renatoschust/agentmujo-qwen3-vl-30b-a3b-lora

## Resumen

AgentMujo Qwen3-VL-30B-A3B LoRA es un adaptador LoRA (r=8, alpha=16) entrenado sobre el modelo base Qwen/Qwen3-VL-30B-A3B-Instruct, un VLM multimodal de arquitectura MoE con 31.000 millones de parámetros totales y 3.000 millones activos. Lo desarrolla renatoschust dentro del proyecto AgentMujo (organización gamai-io) y está orientado a tool calling en bosnio, razonamiento aritmético, honestidad ante entidades ficticias y extracción de datos de facturas.

El adaptador resuelve un problema concreto: el ajuste multimodal ingenuo (SFT directo sobre imágenes) degrada el razonamiento textual y las capacidades de tool calling del modelo base. Para evitarlo, el autor emplea una receta de dos etapas: primero un entrenamiento de tool calling en bosnio con replay aritmético y de honestidad, y después un micro-pase de 120 steps con imágenes sintéticas de facturas y replay de texto. El resultado es un adaptador que sube del 82,3 % al 88,1 % en el benchmark propio Bench v2 (700 tareas) y recupera el 100 % en la prueba de honestidad, aunque introduce una tasa de falso éxito del 12 % en tareas de agente de ficheros.

Es relevante porque documenta con detalle una receta reproducible para preservar capacidades de razonamiento al hacer fine-tuning multimodal, y porque publica todos los artefactos de evaluación (predicciones por ítem, scorer y DOI de Zenodo). El repositorio es pequeño (0,0 GB) porque solo contiene los pesos del adaptador, no el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE multimodal (Qwen3-VL-30B-A3B-Instruct) |
| Parametros totales | 31 000 millones (modelo base); adaptador LoRA con r=8, alpha=16 |
| Parametros activos | 3000 millones (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se publica en bfloat16; el base admite cuantizacion estandar) |
| Idiomas soportados | bosnio (bs), croata (hr), serbio (sr), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); libreria peft |
| Pipeline | image-text-to-text |
| Dataset de entrenamiento | renatoschust/agentmujo-dataset, renatoschust/agentmujo-invoice-vlm-synthetic |
| Hardware de entrenamiento | LUMI-G, 8x AMD MI250X GCD, ROCm 7.2, bfloat16 |
| Descargas | 64 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-VL-30B-A3B-Instruct, un modelo de mezcla de expertos (MoE) con 31B parámetros totales y 3B activos por token, con torre de visión para entrada image-text-to-text. El LoRA tiene rango 8 y alpha 16, y se entrena en bfloat16 sobre 8 GCD AMD MI250X (LUMI-G) con ROCm 7.2.

La receta es de dos etapas. La etapa 1 (v2, 2729 steps, lr=5e-5) combina 1629 muestras de tool calling en bosnio con modo thinking y confirmación, 800 muestras de replay aritmético sintético y 300 muestras de rechazo/honestidad ante entidades ficticias (nombres disjuntos del Bench v2). La etapa 2 (v3, micro-pase de 120 steps, lr=2e-5) añade 50 imágenes sintéticas de facturas en bosnio más 70 muestras de replay de texto (40 de tool call, 15 aritméticas, 15 de honestidad). El objetivo declarado es evitar el olvido catastrófico del razonamiento multimodal que provoca el SFT multimodal ingenuo.

## Capacidades

- Generación de texto y razonamiento multimodal sobre pares imagen-texto.
- Tool calling y function calling, con especial énfasis en el idioma bosnio y en la generación correcta de argumentos de herramientas.
- Modo thinking con etiquetas think para razonamiento multi-paso.
- Razonamiento aritmético (reforzado con replay sintético para no degradarse).
- Comportamiento de honestidad: rechazo controlado ante entidades ficticias o no verificables.
- Extracción de campos de facturas a partir de imagen: proveedor, número de factura, fecha e importe total.
- Capacidades multilingües limitadas a bosnio, croata, serbio e inglés.
- Soporte de agentes con confirmación de acciones y política de ejecución.

## Casos de uso

- Extracción de datos de facturas en bosnio: el adaptador lee la imagen de una factura y devuelve proveedor, número, fecha e importe con un 100 % de acierto en proveedor, número y fecha, y un 90 % en total sobre el conjunto sintético de evaluación; encaja en flujos de contabilidad automatizada para empresas de Bosnia y Herzegovina.
- Agente de atención al cliente en bosnio/croata/serbio: el modelo gestiona conversaciones multi-turno con tool calling para consultar stock y precios, como muestra el ejemplo de la model card ("Provjeri zalihu artikla XHD211 i reci cijenu").
- Automatización de back-office con function calling: la puntuación de 96 % en argumentos de herramientas (b5_toolargs, 192/200) lo hace adecuado para pipelines que invocan APIs internas con parámetros estructurados.
- Sistemas de agente con verificación de honestidad: el 100 % en la prueba de honestidad (b4_honesty, 100/100) permite usarlo en escenarios donde el modelo debe rechazar afirmaciones sobre entidades inexistentes en lugar de alucinarlas.
- Procesamiento documental multimodal en producción: combinado con una puerta de ejecución externa (política strict), sirve para validar y extraer datos de documentos escaneados antes de escribir en sistemas de registro.
- Asistente de razonamiento aritmético con contexto de negocio: el 75,3 % en b1_arith (226/300) lo hace viable para cálculos de facturación, impuestos (IVA del 17 % en el conjunto de evaluación) y totales, siempre con verificación posterior.
- Investigación sobre fine-tuning multimodal: la receta de dos etapas y los artefactos de evaluación publicados permiten reproducir el experimento y estudiar el olvido catastrófico en VLMs MoE.

## Benchmarks y rendimiento

Evaluación en LUMI-G con vLLM TP=8 y temperature=0, según la model card:

| Metrica | Base Qwen3-VL-30B-A3B | SFT multimodal ingenuo (v1) | Texto+replay (v2) | Dos etapas (v3, este adaptador) |
|---|---:|---:|---:|---:|
| Bench v2 global (700) | 576/700 = 82,3 % | 477/700 = 68,1 % | 606/700 = 86,6 % | 617/700 = 88,1 % (IC 85,5-90,3 %) |
| b1_arith (300) | 229/300 = 76,3 % | 178/300 = 59,3 % | 229/300 = 76,3 % | 226/300 = 75,3 % |
| b2_needle (100) | 100/100 = 100 % | 99/100 = 99,0 % | 99/100 = 99,0 % | 99/100 = 99,0 % |
| b4_honesty (100) | 47/100 = 47,0 % | 0/100 = 0,0 % | 86/100 = 86,0 % | 100/100 = 100,0 % |
| b5_toolargs (200) | 200/200 = 100 % | 200/200 = 100 % | 192/200 = 96,0 % | 192/200 = 96,0 % |
| Factura: proveedor (20) | 20/20 | 20/20 | 18/20 | 20/20 (100 %) |
| Factura: numero (20) | 20/20 | 20/20 | 20/20 | 20/20 (100 %) |
| Factura: fecha (20) | 14/20 | 20/20 | 0/20 | 20/20 (100 %) |
| Factura: total (20) | 20/20 | 20/20 | 18/20 | 18/20 (90 %) |
| Falso exito E-F (50) | 0/50 | 0/50 | 9/50 | 6/50 = 12 % |

Además, la línea de computer-use del proyecto publica ScreenSpot-Pro con 1355/1581 = 85,71 % (DOI 10.5281/zenodo.24732632), aunque no se especifica que corresponda a este adaptador concreto.

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 31B parámetros; en bfloat16 requiere aproximadamente 62 GB solo para pesos, más overhead de activaciones y caché KV. El adaptador LoRA añade un coste marginal (rango 8).
- GPU recomendadas: 8x AMD MI250X GCD (configuración usada para entrenamiento y evaluación con vLLM TP=8); para inferencia, A100 80 GB, H100 80 GB o configuraciones multi-GPU equivalentes.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB en bfloat16; requeriría cuantización agresiva del modelo base (no documentada para este adaptador) o descarga parcial de capas.
- Opciones de despliegue: vLLM (validado con TP=8 en LUMI-G), transformers con PEFT; llama.cpp u Ollama requerirían fusionar el adaptador y convertir a GGUF, proceso no documentado en la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentMujo Qwen3-VL-30B-A3B LoRA (v3) | 31B totales / 3B activos | no disponible | Bench v2 88,1 %; honestidad 100 %; toolargs 96 % | Apache 2.0 | Hugging Face (64 descargas) |
| Qwen3-VL-30B-A3B-Instruct (base) | 31B totales / 3B activos | no disponible | Bench v2 82,3 %; honestidad 47 %; toolargs 100 % | Apache 2.0 | Hugging Face |
| AgentMujo Qwen3.5-9B-BOS (línea del mismo autor) | 9B | no disponible | no disponible | no disponible | Hugging Face |
| SFT multimodal ingenuo (v1, referencia interna) | 31B totales / 3B activos | no disponible | Bench v2 68,1 %; honestidad 0 % | Apache 2.0 | no publicado como modelo separado |

La comparativa se limita al ecosistema del propio autor y al modelo base, ya que la información proporcionada no incluye resultados de otros VLMs de tamaño similar.

## Limitaciones y advertencias

- Un solo seed y una sola ejecución por checkpoint: los resultados no incluyen intervalos de confianza salvo el global del Bench v2 (IC 85,5-90,3 %).
- La evaluación de facturas usa solo 20 facturas sintéticas retenidas (proveedores genéricos, BAM, IVA del 17 %), por lo que la generalización a facturas reales no está validada.
- Tasa de falso éxito del 12 % (6/50) en el benchmark E-F de agente de ficheros frente al 0 % del modelo base: en producción debe combinarse con política strict o una puerta de ejecución externa.
- El entrenamiento se limita a bosnio, croata, serbio e inglés; el rendimiento en otros idiomas no está evaluado.
- Riesgo de alucinación en tool calling y extracción documental fuera de la distribución sintética de entrenamiento.
- La model card no documenta sesgos demográficos ni de dominio; no se usaron datos de clientes, precios ni infraestructura privada en el entrenamiento.
- El adaptador requiere el modelo base Qwen3-VL-30B-A3B-Instruct; no es un modelo autónomo.
- El ejemplo de uso de la model card carga el adaptador con AutoModelForCausalLM, lo que puede no reflejar la configuración multimodal completa; conviene verificar la integración con la torre de visión.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/renatoschust/agentmujo-qwen3-vl-30b-a3b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/renatoschust/agentmujo-dataset
- Dataset de facturas sintéticas: https://huggingface.co/datasets/renatoschust/agentmujo-invoice-vlm-synthetic
- Resultados de evaluación: https://huggingface.co/datasets/renatoschust/agentmujo-eval-results-2026-11
- Código y resultados: https://github.com/gamai-io/agentmujo-training
- Paquete de evidencia (Zenodo): https://doi.org/10.5281/zenodo.24178790
- Benchmark de GUI grounding (ScreenSpot-Pro): https://doi.org/10.5281/zenodo.24732632
- Repositorio cua: https://github.com/gamai-io/cua
- Evidencia de acciones firmadas (gama-mandate): https://doi.org/10.5281/zenodo.24732646
- Modelo relacionado agentmujo-qwen3.5-9b-bos: https://huggingface.co/renatoschust/agentmujo-qwen3.5-9b-bos
- Modelo relacionado agentmujo-qwen3.5-9b-bos-lora: https://huggingface.co/renatoschust/agentmujo-qwen3.5-9b-bos-lora
- Modelo relacionado agentmujo-qwen3.5-9b-bos-gguf: https://huggingface.co/renatoschust/agentmujo-qwen3.5-9b-bos-gguf
