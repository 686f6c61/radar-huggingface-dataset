# Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit

## Resumen

Qwen3-VL-4B-Instruct-MLX-3bit es una version cuantizada a 3 bits en formato MLX del modelo multimodal Qwen3-VL-4B-Instruct, desarrollado originalmente por el equipo Qwen (Alibaba) y convertida por Xylolabs para su ejecucion en Apple Silicon mediante la libreria mlx-lm. El modelo base es un vision-language model denso de 4.000 millones de parametros que acepta entrada de texto e imagen y genera texto (pipeline image-text-to-text), pensado para tareas de comprension visual, OCR, razonamiento multimodal y agentes visuales.

La relevancia de esta variante concreta es su huella reducida: el repositorio ocupa 2,1 GB y los pesos cuantizados a 3 bits pesan 2,06 GB, lo que permite ejecutar un modelo multimodal de 4B en portatiles con memoria unificada limitada (Mac con Apple Silicon). La contrapartida es una perdida de fidelidad respecto a la referencia BF16, cuantificada por el autor mediante divergencia KL y acuerdo top-1.

El modelo base Qwen3-VL-4B-Instruct incorpora contexto nativo de 256K tokens ampliable a 1M, soporte de video de larga duracion, OCR en 32 idiomas y capacidades de agente visual (interaccion con GUIs de escritorio y movil), segun la model card heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (ViT + LLM denso), con Interleaved-MRoPE, DeepStack y alineacion texto-timestamp |
| Parametros totales | 4B (según denominacion del modelo base; recuento no verificado en el repo) |
| Parametros activos | no disponible (arquitectura densa, no MoE) |
| Longitud de contexto | 256K nativo, ampliable a 1M (segun model card del modelo base) |
| Tipos de cuantizacion | 3-bit (esta variante); el autor publica tambien 4-bit, 6-bit y 8-bit en MLX |
| Idiomas soportados | no disponibles (OCR del modelo base en 32 idiomas segun su model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct es un vision-language model denso de la familia Qwen3-VL. Segun la model card del modelo original, introduce tres innovaciones arquitectonicas: Interleaved-MRoPE (asignacion de frecuencia completa sobre tiempo, anchura y altura para embeddings posicionales robustos en video de largo horizonte), DeepStack (fusion de caracteristicas ViT multinivel para alinear imagen y texto con detalle fino) y alineacion texto-timestamp para localizacion temporal precisa de eventos en video. El modelo se distribuye en variantes Instruct y Thinking, y la familia cubre arquitecturas densas y MoE.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Esta variante concreta no ha sido reentrenada: Xylolabs ha convertido y cuantizado los pesos de Qwen/Qwen3-VL-4B-Instruct (revision `ebb281ec70b0`) a 3 bits en formato MLX. El autor reporta metricas de fidelidad frente a la referencia BF16: WikiText-2 KL de 0,102170 con 87,72% de acuerdo top-1, Chat KL de 0,095687 con 88,61% top-1, y Held-out KL de 0,080917 con 86,22% top-1, mas una comprobacion de respuestas de 6/7. El propio autor advierte que esta cuantizacion queda por debajo de 4,5 bits por peso y la recomienda para uso con memoria limitada.

## Capacidades

- Generacion de texto e imagen-a-texto (pipeline image-text-to-text).
- Comprension visual y razonamiento multimodal: percepcion espacial avanzada, juicio de posiciones, puntos de vista y oclusiones; grounding 2D y 3D segun la model card del modelo base.
- OCR ampliado a 32 idiomas (frente a 19 en la generacion anterior), robusto en baja luz, desenfoque y rotacion, con mejor manejo de caracteres raros y jerga.
- Comprension de video de larga duracion con indexacion a nivel de segundo y contexto nativo de 256K ampliable a 1M.
- Agente visual: reconocimiento de elementos en GUIs de PC y movil, comprension de funciones e invocacion de herramientas.
- Generacion de codigo visual: Draw.io, HTML, CSS y JavaScript a partir de imagenes o videos.
- Razonamiento STEM y matematico con respuestas basadas en evidencia, segun la model card.
- Soporte multilingue: la model card menciona OCR en 32 idiomas; los idiomas de generacion de texto no se detallan (no disponibles).
- Variante Instruct (no Thinking) en este repositorio; la model card del modelo base menciona etiquetas think para la edicion Thinking, no para esta.

## Casos de uso

- Atencion al cliente con soporte de imagenes: el modelo puede recibir capturas de pantalla o fotos del usuario y responder en conversaciones multiturno, aprovechando la ventana de contexto del modelo base (256K) para mantener historial largo.
- Extraccion de datos de documentos escaneados: OCR multilingue en 32 idiomas permite digitalizar facturas, formularios y documentos historicos con caracteres raros o jerga tecnica.
- Automatizacion de agentes sobre interfaces graficas: reconocimiento de elementos de GUI y comprension de funciones para pilotar aplicaciones de escritorio o movil en flujos automatizados.
- Generacion de codigo a partir de mockups: conversion de imagenes o videos en diagramas Draw.io, HTML, CSS o JavaScript para prototipado rapido de interfaces.
- Analisis de video de vigilancia o industrial: indexacion temporal a nivel de segundo y contexto largo para localizar eventos concretos en grabaciones de horas.
- Asistencia en educacion STEM: resolucion de problemas matematicos y cientificos con explicaciones basadas en evidencia visual (diagramas, graficas, pizarras).
- Prototipado en portatiles Apple Silicon: la cuantizacion a 3 bits (2,06 GB) permite probar un VLM de 4B en Mac con memoria unificada limitada, por ejemplo para demos offline o desarrollo local.
- Analisis de accesibilidad y grounding espacial: grounding 2D/3D para describir posiciones y relaciones de objetos en imagenes, util en robotica o vision por computador asistida.

## Benchmarks y rendimiento

La model card de esta variante publica metricas de fidelidad frente a la referencia BF16, no benchmarks estandar de tareas. Se reproducen tal cual:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (esta) | 2,06 GB | 0,102170 | 87,72% | 0,095687 | 88,61% | 0,080917 | 86,22% | 6/7 |
| Xylolabs MLX 8-bit | 4,27 GB | 0,002275 | 98,22% | 0,001722 | 98,20% | 0,003709 | 97,69% | - |
| Xylolabs MLX 6-bit | 3,44 GB | 0,003875 | 97,84% | 0,002506 | 97,84% | 0,002732 | 97,43% | - |
| Xylolabs MLX 4-bit | 2,32 GB | 0,056242 | 88,06% | 0,054782 | 89,84% | 0,057289 | 88,00% | - |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) cuantificados en la informacion disponible; la model card del modelo base incluye graficas de rendimiento multimodal y de texto puro sin valores numericos transcritos. No inventamos cifras.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 2,06 GB en 3 bits; el repo completo mide 2,1 GB. Con cache KV y overhead de MLX, el consumo real sera mayor, pero el margen sobre memoria unificada pequena es amplio.
- GPU recomendadas: Apple Silicon exclusivamente, dado que la libreria es mlx y no existe soporte MLX para CUDA. No es utilizable en A100, H100 ni RTX sin reconversion a otro formato (por ejemplo GGUF o safetensors de transformers), lo que requeriria pesos distintos.
- Cabe en consumer GPU: no aplica; cabe en Mac con Apple Silicon con memoria unificada modesta gracias a los 2,06 GB de pesos. No hay datos de VRAM para GPU NVIDIA en esta ficha.
- Opciones de despliegue: mlx-lm (`mlx_lm.generate --model Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit --prompt "Hello"`), segun el quickstart del autor. No se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit | 4B | 256K (1M ampliable) | MLX, 3-bit, 2,06 GB | apache-2.0 | HF, requiere Apple Silicon |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit | 4B | 256K (1M) | MLX, 4-bit, 2,32 GB | apache-2.0 | HF |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit | 4B | 256K (1M) | MLX, 6-bit, 3,44 GB | apache-2.0 | HF |
| Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit | 4B | 256K (1M) | MLX, 8-bit, 4,27 GB | apache-2.0 | HF |
| Qwen/Qwen3-VL-4B-Instruct (base) | 4B | 256K (1M) | safetensors BF16 | apache-2.0 | HF |

La 3-bit es la variante de menor huella y menor fidelidad del conjunto (KL de 0,102 frente a 0,002 en 8-bit o 0,056 en 4-bit). No se dispone de datos de modelos comparables de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva por debajo de 4,5 bits por peso (recomendacion explicita del autor solo para uso con memoria limitada): degradacion medible con acuerdo top-1 entre el 86% y el 89% frente a la referencia BF16.
- Solo ejecutable con MLX: sin soporte para CUDA, ROCm ni otras pilas de inferencia; no sirve en infraestructura cloud con GPU NVIDIA sin reconversion.
- Riesgo de alucinacion inherente a modelos de 4B y acentuado por la cuantizacion a 3 bits.
- Idiomas de generacion no documentados (no disponibles); la model card hereda solo el dato de OCR en 32 idiomas.
- Numero de tokens de entrenamiento, composicion del dataset y si hubo RLHF/DPO no disponibles en la model card.
- Licencia apache-2.0 permite uso comercial con las obligaciones habituales (atribucion, aviso de cambios).
- En produccion, validar fidelidad con un conjunto propio antes de desplegar la 3-bit; el propio autor publica la 6-bit y la 8-bit como alternativas mas fieles.
- El modelo base es Instruct, no Thinking; no dispone de modo de razonamiento extendido en esta variante.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- Guia del autor para la cuantizacion: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-mlx-3bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwenlm.ai/
- BENCHMARKS.md (relativo en el repo): ./BENCHMARKS.md
- Papers referenciados en tags: arxiv:2505.09388, arxiv:2502.13923, arxiv:2409.12191, arxiv:2308.12966
