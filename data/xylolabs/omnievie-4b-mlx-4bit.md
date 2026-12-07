# Xylolabs/OmniEVIE-4B-MLX-4bit

## Resumen

OmniEVIE-4B es un modelo de recuperación multimodal y multi-vector desarrollado por Tencent IMA Product Center y Tencent Youtu Lab. Se trata de un encoder unificado que proyecta consultas y documentos (texto, imagen, vídeo) a un espacio común de embeddings de interacción tardía (late interaction), lo que permite búsqueda semántica precisa sobre corpus heterogéneos. El modelo base declara 4.500 millones de parámetros y está construido sobre la arquitectura Qwen3.5 con capas de atención bidireccional completa.

La versión recogida en esta ficha es la cuantización a 4 bits en formato MLX realizada por Xylolabs, pensada para ejecución en Apple Silicon. El repositorio contiene 5.180.209.664 parámetros almacenados (3,4 GB) y excluye la entrada de vídeo respecto al modelo original, conservando texto, imagen y documentos. Emplea proyección Prefix-MRL, clustering espacio-temporal Ward (ST-HAC) y una compuerta aprendida de saliencia de consulta.

Su relevancia radica en el rendimiento declarado: primer puesto en el MMEB-Leaderboard (excluyendo audio) en 190 tareas, con 60,68 en modo completo (2048 dimensiones) y 60,06 en modo comprimido (hasta 128 vectores de 64 dimensiones en int8, 9.472 bytes por registro). La cuantización MLX 4-bit conserva un nDCG@10 de 79,89 en ViDoRe V3 CS frente a 80,10 del 8-bit, lo que la hace atractiva para despliegue local en Macs de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con capas de atención bidireccional completa; encoder multi-vector de interacción tardía (late interaction) |
| Parametros totales | 5.180.209.664 (según safetensors del repo cuantizado); el modelo base declara 4,5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (contexto recomendado para 16 GB de memoria unificada); longitud máxima nativa no disponible |
| Tipos de cuantizacion | 4-bit (esta versión); existe versión 8-bit del mismo autor; el modelo base en fp32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con NOTICE de Tencent) |
| Formato de pesos | safetensors en formato MLX; dimensión de embedding 2048 (completo) o Matryoshka truncable a 64–1024 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer derivada de Qwen3.5 con atención bidireccional completa, orientada a producir representaciones multi-vector en lugar de un único vector por documento. Cada documento se representa como un conjunto de tokens (hasta 128 en modo comprimido) de 64 dimensiones en int8, y la similitud se calcula mediante MaxSim, el mecanismo clásico de interacción tardía tipo ColBERT. Incorpora tres innovaciones destacables: proyección Prefix-MRL para vectores Matryoshka truncables, clustering espacio-temporal Ward (ST-HAC) para la compresión de tokens, y una compuerta aprendida de saliencia de consulta (`query_gate.safetensors`) que pondera los tokens de la query.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El modelo base está publicado por Tencent con informe técnico en arXiv:2611.32203. La versión de Xylolabs es una conversión de pesos a MLX con cuantización 4-bit, sin reentrenamiento; la model card indica que se conserva una similitud coseno de 0,9356 en tokens de consulta y 0,8860 en tokens de página respecto al fp32 original de Tencent.

## Capacidades

- Recuperación multimodal texto-a-imagen, imagen-a-texto, texto-a-documento y documento-a-documento mediante embeddings de interacción tardía.
- Recuperación sobre documentos visuales densos (páginas escaneadas, tablas, figuras) con trazabilidad del hit hasta la región de página.
- Generación de vectores Matryoshka truncables a 64, 128, 256, 512 o 1024 dimensiones mediante `truncate_dim`.
- Modo comprimido con hasta 128 vectores de 64 dimensiones en int8 por registro (≤ 9.472 bytes), apto para índices a escala de millones de registros.
- Compuerta de saliencia de consulta (`QueryGate`) para ponderar tokens de la query.
- Extracción de características (pipeline `feature-extraction`), no generación de texto.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (es un modelo de retrieval, no un LLM generativo).
- Capacidades multilingües: no disponible.
- Capacidad de vídeo: excluida en esta conversión MLX (el modelo base sí la soporta).

## Casos de uso

- Búsqueda semántica sobre documentación técnica: indexar páginas de manuales y localizar la celda o cláusula concreta que responde a una consulta, gracias a la representación multi-vector y a la trazabilidad por región de página.
- Recuperación aumentada (RAG) sobre corpus visuales: usar los embeddings comprimidos (9.472 bytes por registro) para construir un índice de millones de páginas en 8,82 GiB y recuperar candidatos en milisegundos antes de pasarlos a un LLM generador.
- Atención al cliente con base de conocimiento multimodal: combinar capturas, PDFs y texto de producto en un único índice y responder consultas con evidencia citada.
- Búsqueda en catálogos de imagen: recuperación texto-a-imagen con hit@1 de 80,6 en MSCOCO t2i, adecuada para motores de búsqueda visual en comercio electrónico.
- Moderación y auditoría documental: localizar cláusulas enterradas en contratos de varias páginas mediante consultas en lenguaje natural, aprovechando el contexto de 8K tokens.
- Prototipado local en Mac: desarrollar y validar pipelines de retrieval en un portátil con 16 GB de memoria unificada antes de desplegar la versión fp32 o 8-bit en servidor.
- Evaluación comparativa de sistemas de recuperación: usar el modelo como referencia de calidad (primer puesto en MMEB excluyendo audio) para calibrar otros retrievers.

## Benchmarks y rendimiento

Datos publicados en la model card (MaxSim completo a 2048 dimensiones):

| Formato | Tamano | ViDoRe V3 CS nDCG@10 | MSCOCO t2i hit@1 | Wiki-SS-NQ hit@1 | Coseno query vs fp32 Tencent | Coseno pagina vs fp32 Tencent |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 3,36 GB | 79,89 | 80,6 | 85,4 | 0,9356 | 0,8860 |
| Xylolabs MLX 8-bit | 5,15 GB | 80,10 | 80,2 | 85,6 | 0,9948 | 0,9526 |

Datos del modelo base declarados por Tencent: 60,68 en modo completo (2048D) y 60,06 en modo comprimido sobre el agregado MMEB; 84,70 en Visual Doc, 52,97 en Text y 54,14 en Agent. Barrido de un millón de registros en 54,2 ms en un solo hilo de CPU en modo comprimido. No se han publicado en la información disponible resultados desglosados por tarea (MMLU, HumanEval, GSM8K) al no ser un modelo generativo.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 3,36 GB para la versión 4-bit; 5,15 GB para la 8-bit.
- Cabe en cualquier Mac con 16 GB de memoria unificada a contexto de 8K tokens, según la model card.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con al menos 16 GB de memoria unificada. Para CUDA sería necesario convertir los pesos, ya que el formato es MLX.
- Despliegue: librería `mlx-vlm` y el paquete `omnievie-mlx` (GitHub XylolabsInc/omnievie-mlx, versión v0.1.2). No compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversión.
- Latencia y throughput: 54,2 ms para barrido de un millón de registros en modo comprimido sobre un hilo de CPU (dato del modelo base). Latencia de codificación por documento no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmniEVIE-4B (esta versión MLX 4-bit) | 5,18B almacenados (4,5B declarados) | 8K recomendado | 2048 / Matryoshka 64–1024 | Apache 2.0 | Hugging Face, MLX |
| OmniEVIE-4B MLX 8-bit (Xylolabs) | 5,18B | 8K recomendado | 2048 / Matryoshka | Apache 2.0 | Hugging Face, MLX |
| OmniEVIE-4B original (Tencent) | 4,5B | no disponible | 2048 / Matryoshka | Apache 2.0 | Hugging Face, fp32 |
| ColPali / ColQwen (referencia de retrievers multi-vector visuales) | ~2–3B | 4K–8K típico | multi-vector | MIT / Apache según variante | Hugging Face |

Los datos de ColPali/ColQwen se incluyen como referencia de categoría; no se dispone en la información proporcionada de una comparación numérica directa con OmniEVIE-4B.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, razonamiento ni código; solo embeddings de recuperación.
- Esta conversión MLX excluye la entrada de vídeo, por lo que no cubre el caso de uso de recuperación de clips del modelo base.
- La cuantización 4-bit degrada ligeramente la fidelidad respecto al fp32 (coseno 0,8860 en tokens de página), lo que puede afectar a recuperaciones de alta precisión; para producción crítica se recomienda la versión 8-bit o el modelo original.
- Solo ejecutable en Apple Silicon mediante MLX; no hay soporte nativo CUDA en este repo.
- Idiomas soportados no documentados; el rendimiento multilingüe es incierto.
- Riesgo de sesgo y alucinación en las representaciones no evaluado en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el NOTICE de Tencent.
- El contexto recomendado de 8K limita la indexación de documentos muy largos en una sola pasada.

## Enlaces

- Hugging Face (esta versión): https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-4bit
- Hugging Face (versión 8-bit): https://huggingface.co/Xylolabs/OmniEVIE-4B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/OmniEVIE-4B
- Repositorio de código Tencent: https://github.com/Tencent/OmniEVIE
- Repositorio MLX de Xylolabs: https://github.com/XylolabsInc/omnievie-mlx
- Informe técnico: https://arxiv.org/abs/2611.32203
- MMEB-Leaderboard: https://huggingface.co/spaces/TIGER-Lab/MMEB-Leaderboard
- MLX: https://github.com/ml-explore/mlx
