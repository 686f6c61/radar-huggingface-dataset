# yakkshit/vega-unified-0.5b

## Resumen

VEGA (Visual-Encoder Graph-Augmented Framework) es un framework multimodal presentado por Venkata Sai Yakkshit Reddy Asodi (usuario `yakkshit`) que se distribuye en Hugging Face bajo el identificador `yakkshit/vega-unified-0.5b`. A pesar del sufijo "0.5b" en el nombre, los pesos en safetensors suman 2.445.171.973 parametros, lo que sugiere que el modelo base real es Qwen2-VL-2B-Instruct, tal y como declara la propia model card. El proyecto se presenta como una arquitectura "desde cero" para razonamiento multimodal con anclaje a datos de sensores en el borde (edge AI), orientada a robotica e IoT.

La propuesta tecnica central es un pipeline de tres etapas: tokenizacion unificada de texto, vision y telemetria; una cabeza neuronal personalizada llamada `LatentGraphPlanningHead` que proyecta los estados ocultos en un grafo estructural de 16 nodos latentes; y una decodificacion restringida por grafo mediante un `LogitsProcessor` que asigna probabilidad cero a tokens considerados alucinados. El objetivo declarado es resolver el "trilema latencia-alucinacion-computo" en dispositivos de borde.

El modelo es relevante como experimento de investigacion reproducible (entrenamiento en Google Colab T4, exportacion a GGUF Q8_0 de 1,53 GB) mas que como modelo de produccion: los propios benchmarks reportados por el autor son muy limitados (3 de 4 en precision de texto anclado y 2 de 4 en anclaje de grafo tras el entrenamiento), y no hay evidencia de evaluaciones estandarizadas tipo MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen2-VL (base Qwen2-VL-2B-Instruct) + cabeza `LatentGraphPlanningHead` (16 nodos latentes) + `GraphConstrainedLogitsProcessor` |
| Parametros totales | 2.445.171.973 (segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 (validacion en T4), GGUF Q8_0 (despliegue en borde) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

VEGA parte de Qwen2-VL-2B-Instruct como modelo base y le anade dos componentes propios: una cabeza de planificacion latente (`LatentGraphPlanningHead`, implementada en PyTorch) que mapea los estados ocultos contextuales a un grafo estructural de 16 nodos antes de la generacion, y un `LogitsProcessor` personalizado (`GraphConstrainedLogitsProcessor`) que prohibe matematicamente los tokens que contradicen los datos de sensores, asignandoles probabilidad cero. El pipeline de tokenizacion unifica texto, vision y telemetria en una unica secuencia. Ademas, se incluye un preprocesador en Rust/WASM para el filtrado previo de payloads de telemetria.

El entrenamiento se realizo mediante LoRA conjunto con la cabeza de grafo en una GPU T4 de Google Colab, con exportacion posterior a safetensors y a GGUF Q8_0 (1,53 GB). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Los unicos datos de rendimiento reportados son la mejora en precision de texto anclado (de 0/4 a 3/4) y de anclaje de grafo (de 0/4 a 2/4) tras el entrenamiento, ademas de una reduccion de latencia de inferencia de 2544,4 ms a 1293,9 ms.

## Capacidades

- Generacion de texto multimodal con entrada de imagen y texto (heredada de Qwen2-VL-2B-Instruct).
- Procesamiento de telemetria de sensores como secuencia unificada junto con texto e imagen.
- Razonamiento anclado a datos de sensores mediante decodificacion restringida por grafo (prohibicion de tokens inconsistentes).
- Planificacion latente mediante grafo estructural de 16 nodos previa a la generacion.
- Preprocesamiento de payloads de telemetria en Rust/WASM con latencias sub-milisegundo (0,0149 ms de media, 0,0379 ms p99 en 632 payloads de prueba).
- Despliegue en dispositivos de borde via GGUF Q8_0 y Ollama.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: modo de planificacion grafica y decodificacion restringida; no se mencionan modos de pensamiento, audio ni otras modalidades.

## Casos de uso

- Robotica autonoma con anclaje a sensores: el modelo puede recibir telemetria (bateria, velocidad, temperatura de motor) junto con imagenes y generar respuestas que no contradigan los datos de sensores, gracias al `GraphConstrainedLogitsProcessor` que prohibe tokens inconsistentes. Adecuado para drones y robots moviles donde una alucinacion implica riesgo fisico.
- Monitorizacion de flotas de drones (tipo DJI): el gate Rust/WASM preprocesa payloads de telemetria en menos de 0,04 ms p99, permitiendo filtrado en tiempo real en el propio dispositivo antes de invocar al modelo.
- Asistencia en mantenimiento industrial: dado un log de telemetria y una imagen del equipo, el modelo puede generar diagnosticos anclados a las lecturas reales, evitando recomendaciones incompatibles con los valores medidos.
- Despliegue en IoT con recursos limitados: con GGUF Q8_0 de 1,53 GB y ~1,58 GB de VRAM en 4-bit, cabe en dispositivos de borde y en GPUs de consumo modestas, permitiendo inferencia local sin conexion a la nube.
- Prototipado de investigacion en decodificacion restringida: el codigo del `LogitsProcessor` y de la cabeza de grafo (repositorio github.com/yakkshit/VEGA) sirve como base para experimentar con tecnicas de grounding y decodificacion constrainada en otros modelos.
- Educacion y demostraciones de arquitecturas multimodales: al ser un proyecto reproducible en Colab T4 con licencia Apache 2.0, es util para ensenar pipelines de tokenizacion unificada, LoRA y exportacion a GGUF.
- Validacion rapida en local con Ollama: el Modelfile incluido permite construir y probar el modelo en un portatil para evaluar su comportamiento antes de integrarlo en un sistema mayor.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Rust/WASM edge gate (632 payloads DJI + OOD) | 0,0149 ms media; 0,0073 ms p50; 0,0379 ms p99 | Preprocesamiento de telemetria |
| Grounded text accuracy (antes/despues de entrenamiento) | 0/4 → 3/4 | Entrenamiento conjunto LoRA + graph head en T4 |
| Graph anchor accuracy (antes/despues) | 0/4 → 2/4 | Idem |
| Latencia de inferencia (antes/despues) | 2544,4 ms → 1293,9 ms | Idem |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores son mediciones internas del autor sobre conjuntos de prueba muy pequenos (4 ejemplos para precision), por lo que no deben interpretarse como evidencia de rendimiento general.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,58 GB en 4-bit NF4; ~2,5 GB en Q8_0 GGUF (1,53 GB de pesos mas overhead); ~5 GB en FP16.
- GPU recomendadas: NVIDIA T4 (validada por el autor), RTX 3060/4060 o superiores para cuantizaciones 4-bit; A100/H100 no son necesarias dado el tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, etc.).
- Opciones de despliegue: Ollama (con Modelfile incluido), llama.cpp (GGUF Q8_0), transformers con `Qwen2VLForConditionalGeneration` y `device_map="auto"`. vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: latencia de inferencia reportada de 1293,9 ms tras el entrenamiento (sin especificar hardware ni longitud de salida); el gate Rust/WASM opera en decimas de milisegundo. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VEGA (yakkshit/vega-unified-0.5b) | 2.445 M | no disponible | Texto + vision + telemetria | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen2-VL-2B-Instruct | ~2.200 M | 32.768 tokens (segun documentacion de Qwen) | Texto + vision | Apache 2.0 | Hugging Face, ampliamente desplegado |
| SmolVLM-500M-Instruct | ~500 M | 8.192 tokens (segun documentacion de Hugging Face) | Texto + vision | Apache 2.0 | Hugging Face, GGUF, transformers |
| PaliGemma-3B | ~3.000 M | 8.192 tokens (segun documentacion de Google) | Texto + vision | Gemma license | Hugging Face, Kaggle |

VEGA se diferencia de los anteriores por su capa de decodificacion restringida por grafo y su enfoque en telemetria de sensores, pero carece de evaluaciones publicas comparables y su ecosistema es mucho mas reducido (286 descargas, 1 like en el momento de la consulta).

## Limitaciones y advertencias

- El nombre "0.5b" no coincide con los parametros reales (2.445 M); conviene verificar el modelo base efectivo antes de integrarlo.
- Los benchmarks reportados son internos, con conjuntos de prueba de solo 4 ejemplos y sin evaluaciones estandarizadas; la evidencia de calidad es muy debil.
- Solo se declara soporte de ingles; no hay garantias de comportamiento en castellano u otros idiomas.
- La longitud de contexto no esta documentada; no se puede asumir la ventana de 32K de Qwen2-VL sin verificacion.
- Riesgo de alucinacion: aunque el diseno busca reducirla mediante decodificacion restringida, el mecanismo solo cubre los tokens prohibidos por el grafo; el resto de la generacion sigue siendo autoregresiva estandar.
- La cabeza de grafo y el `LogitsProcessor` no estan incluidos en el repositorio de Hugging Face; requieren el repositorio companion de GitHub, lo que anade complejidad de integracion.
- El proyecto parece ser un trabajo individual temprano (1 like, 286 descargas, creado en diciembre de 2026); no hay evidencia de mantenimiento, soporte ni uso en produccion.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen2-VL conviene revisar las condiciones de la licencia original del modelo base.
- La model card incluye contenido promocional de busqueda de empleo y afirmaciones de marketing ("hallucination-free", "architectural elegance") que no estan respaldadas por evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/yakkshit/vega-unified-0.5b
- Repositorio del proyecto: https://github.com/yakkshit/VEGA
- Perfil del autor en GitHub: https://github.com/yakkshit
- Sitio web del autor: https://yakkshit.com
- Cita declarada (arXiv preprint, 2024): "VEGA: Fast Grounded Robotics Reasoning via Latent Graph Planning and Constrained Decoding", Asodi, Venkata Sai Yakkshit Reddy (no se proporciona URL directa del paper)
