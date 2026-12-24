# Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit

## Resumen

Qwen3-VL-4B-Instruct-MLX-6bit es una version cuantizada a 6 bits del modelo multimodal Qwen3-VL-4B-Instruct, desarrollado por Alibaba (Qwen) y reconvertida al formato MLX por Xylolabs. Se trata de un modelo de vision-lenguaje (image-text-to-text) de arquitectura densa con 4.000 millones de parametros, orientado a tareas de comprension y generacion de texto a partir de imagenes y video, con soporte de contexto nativo de 256.000 tokens ampliable a 1 millon.

La relevancia de esta release concreta es su formato: los pesos cuantizados a 6 bits en MLX ocupan 3,44 GB y estan pensados para ejecutarse en Apple Silicon mediante `mlx_lm`, lo que permite desplegar un modelo de vision-lenguaje de 4B en un Mac sin GPU dedicada. Segun la model card, la fidelidad frente a la referencia BF16 es alta: KL divergence de 0,0027-0,0039 y 97,4-97,8% de top-1 agreement, muy por encima del corte de 4 bits (88%).

La ficha cubre tanto las capacidades heredadas del modelo base Qwen3-VL-4B-Instruct (OCR multilingue, grounding espacial, agentes visuales) como las peculiaridades de la cuantizacion MLX especifica de Xylolabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (Qwen3-VL: ViT + LLM con Interleaved-MRoPE y DeepStack) |
| Parametros totales | 4B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 256.000 tokens nativos, ampliable a 1 millon |
| Tipos de cuantizacion | 6 bits (esta release); 4 bits y 8 bits de Xylolabs disponibles como releases separadas |
| Idiomas soportados | No disponible en metadatos; OCR documentado para 32 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, libreria mlx |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-4B-Instruct combina un encoder de vision (ViT) con un decoder de lenguaje tipo transformer denso. Qwen introduce tres innovaciones arquitectonicas en esta generacion: Interleaved-MRoPE, que asigna frecuencias posicionales sobre tiempo, ancho y altura para mejorar el razonamiento de video de largo horizonte; DeepStack, que fusiona caracteristicas de multiples niveles del ViT para afinar la alineacion imagen-texto; y Text-Timestamp Alignment, que sustituye a T-RoPE para localizacion temporal precisa de eventos en video.

El modelo se distribuye en ediciones Instruct y Thinking (razonamiento reforzado), con soporte de tool calling y agentes visuales capaces de operar interfaces graficas de PC y movil. No hay datos publicados en la informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La cuantizacion a 6 bits y conversion a MLX la ha realizado Xylolabs; la model card reporta una evaluacion de fidelidad mediante KL divergence frente a BF16 sobre WikiText-2, un conjunto de chat y un conjunto held-out.

## Capacidades

- Generacion y comprension de texto con calidad comparable a un LLM puro, segun la model card.
- Comprension de imagenes y video: descripcion, analisis y respuesta a preguntas visuales.
- OCR en 32 idiomas, robusto frente a baja iluminacion, desenfoque e inclinacion, con soporte mejorado de caracteres raros y jerga.
- Reconocimiento visual amplio: celebridades, anime, productos, monumentos, flora y fauna.
- Grounding espacial 2D y 3D: posicion de objetos, puntos de vista y oclusiones.
- Agentes visuales: reconocimiento de elementos de interfaz grafica e invocacion de herramientas.
- Generacion de codigo visual: Draw.io, HTML, CSS, JavaScript a partir de imagenes o video.
- Razonamiento STEM y matematico con analisis causal en el modelo base.
- Soporte de contexto largo (256K nativo, 1M ampliable) para libros y videos de varias horas con indexacion a nivel de segundo.
- Capacidades multilingues: no especificadas en metadatos; OCR documentado en 32 idiomas.
- Edicion Instruct (esta release); el modelo base dispone tambien de variante Thinking con modo de razonamiento.

## Casos de uso

- Atencion al cliente multimodal: el modelo procesa capturas de pantalla o fotos enviadas por el usuario y responde en texto con contexto de hasta 256K tokens, adecuado para conversaciones multi-turno con historial visual extenso.
- Automatizacion de agentes de interfaz grafica: reconocimiento de elementos de UI y ejecucion de tareas en escritorio o movil, gracias al grounding espacial y al soporte de tool calling del modelo base.
- Extraccion de datos de documentos: digitalizacion de facturas, formularios y contratos con OCR en 32 idiomas y parseo de estructura de documentos largos.
- Analisis de video de vigilancia o deportivo: localizacion temporal de eventos con alineacion timestamp-texto, util para indexar grabaciones de varias horas.
- Generacion de prototipos web a partir de mockups: conversion de imagenes o videos en HTML/CSS/JS o diagramas Draw.io.
- Despliegue local en Mac para desarrollo y pruebas: el formato MLX 6-bit (3,44 GB) permite ejecutar el modelo en Apple Silicon sin GPU dedicada, apto para entornos de investigacion sin acceso a cloud.
- Analisis de imagenes medicas o cientificas asistido: razonamiento STEM y grounding espacial para describir y localizar hallazgos en imagenes, siempre con supervision humana.
- Clasificacion e indexado de catalogo visual: reconocimiento de productos, monumentos y especies para etiquetado automatico de imagenes a escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card de Alibaba incluye graficas de rendimiento multimodal y de texto puro para Qwen3-VL-4B y 8B, pero sin cifras en la informacion proporcionada. La model card de Xylolabs reporta fidelidad de la cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 3,44 GB | 0,003875 | 97,84% | 0,002506 | 97,84% | 0,002732 | 97,43% | 6/7 |
| Xylolabs MLX 8-bit | 4,27 GB | 0,002275 | 98,22% | 0,001722 | 98,20% | 0,003709 | 97,69% | no disponible |
| Xylolabs MLX 4-bit | 2,32 GB | 0,056242 | 88,06% | 0,054782 | 89,84% | 0,057289 | 88,00% | no disponible |

## Requisitos de hardware

- VRAM estimada: el repo pesa 3,44 GB en disco; en MLX el consumo de memoria unificada se aproxima a ese tamano mas overhead de KV cache. Con contexto de 256K tokens el KV cache crece notablemente y puede superar los 10 GB adicionales segun la configuracion.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 en versiones Pro, Max o Ultra) con al menos 8 GB de memoria unificada para contexto corto; 16-32 GB para contexto medio; 64 GB o mas para contexto largo.
- Cabe en consumer GPU: si, en Macs consumer; la version MLX no esta pensada para GPUs NVIDIA o AMD.
- Opciones de despliegue: `mlx_lm` (libreria oficial de MLX), integracion en aplicaciones macOS con el framework MLX; no aplica vLLM, llama.cpp, Ollama o TGI para este formato MLX especifico.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-MLX-6bit (este) | 4B | 256K (1M ampliable) | MLX 6-bit, 3,44 GB | Apache 2.0 | Cuantizado por Xylolabs; fidelidad 97,4-97,8% top-1 vs BF16 |
| Qwen3-VL-4B-Instruct-MLX-8bit | 4B | 256K (1M ampliable) | MLX 8-bit, 4,27 GB | Apache 2.0 | Mas fiel (98,2% top-1) a mayor coste de memoria |
| Qwen3-VL-4B-Instruct-MLX-4bit | 4B | 256K (1M ampliable) | MLX 4-bit, 2,32 GB | Apache 2.0 | Menor consumo (2,32 GB) pero caida a 88% top-1 |
| Qwen/Qwen3-VL-4B-Instruct (BF16) | 4B | 256K (1M ampliable) | safetensors BF16 | Apache 2.0 | Referencia original; requiere entorno transformers y mas memoria |

## Limitaciones y advertencias

- Licencia Apache 2.0 permite uso comercial con atribucion; no obstante, la cuantizacion es una modificacion de terceros y conviene revisar las condiciones del repositorio y las del modelo base.
- La cuantizacion a 6 bits introduce degradacion medible frente a BF16 (KL 0,0027-0,0039 sobre los conjuntos evaluados); para tareas sensibles a precision (razonamiento matematico fino, OCR de caracteres raros) puede ser preferible 8 bits.
- La evaluacion "Answer check" reporta 6 de 7 casos correctos; indica un margen de error no nulo incluso en pruebas simples.
- El formato MLX especifico no es portable a GPUs NVIDIA o AMD sin reconversion.
- El contexto de 256K-1M infla el consumo de KV cache de forma significativa; en equipos Apple de 8-16 GB la ventana practica sera mucho menor.
- Se desconocen los sesgos del modelo base mas alla de las advertencias generales de Qwen; la model card no documenta evaluaciones de sesgo.
- Riesgo de alucinacion inherente a modelos de 4B; no incluye en esta release el modo Thinking documentado en el modelo base, lo que reduce el rendimiento en tareas de razonamiento complejo.
- La lista de idiomas soportados no aparece en los metadatos; las capacidades multilingues documentadas se limitan al OCR (32 idiomas), por lo que la calidad multilingue en tareas de texto no esta verificada.
- El modelo puede generar codigo o instrucciones a partir de imagenes; requiere revision humana antes de integrarlo en pipelines de produccion, especialmente en automatizacion de UI.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-4b-instruct-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensor-bfp-gptq de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Chat Qwen: https://chat.qwenlm.ai/
- Articulos referenciados en los tags: arxiv:2505.09388, arxiv:2502.13923, arxiv:2409.12191, arxiv:2308.12966
