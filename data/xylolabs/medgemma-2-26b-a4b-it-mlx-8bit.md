# Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit

## Resumen

MedGemma 2 26B-A4B-it es un modelo multimodal de Google, construido sobre la arquitectura Gemma 4, orientado a comprensión de texto e imagen en el ámbito médico. Se distribuye como un Mixture-of-Experts (MoE) de 25.805.936.206 parámetros totales con aproximadamente 4B parámetros activos por token, pensado para despliegues en servidores hospitalarios y nubes privadas con una ventana de contexto de hasta 256K tokens. Esta ficha describe la cuantización de 8 bits en formato MLX publicada por Xylolabs, un derivado del checkpoint original de Google.

La relevancia del modelo reside en su orientación explícita a flujos clínicos reales: no se limita a responder preguntas multimodales, sino que incorpora capacidades de razonamiento. La variante cuantizada que aquí se documenta mantiene el codificador visual SigLIP en BF16 sin cuantizar y aplica una cuantización afín de 8 bits sobre el LM de texto, con el objetivo de ejecutar el modelo en hardware Apple Silicon mediante MLX.

El artefacto de Xylolabs ocupa 27,957 GB en safetensors y emplea una calibración basada en Optimal Brain Surgeon (OBS) con Hessian completo en dos pasadas y refinamiento Gauss-Seidel de escala y sesgo, lo que permite preservar la precisión frente al checkpoint BF16 original con una sobrecarga de ejecución nula.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4) con MoE: 30 capas, 128 expertos enrutados top-8 más MLP denso; codificador visual SigLIP |
| Parametros totales | 25.805.936.206 |
| Parametros activos | Aproximadamente 4B por token |
| Longitud de contexto | Hasta 256K tokens (modelo base) |
| Tipos de cuantizacion | 8 bits afín (MLX), visión en BF16; existen variantes 3, 4 y 6 bits del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | Safetensors (MLX, formato `mlx`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Gemma 4 sin modificaciones estructurales respecto a la arquitectura original. La variante de 26B emplea un diseño Mixture-of-Experts con 30 capas, 128 expertos enrutados con activación top-8 y un MLP denso adicional, lo que da lugar a unos 4B parámetros activos por token. El componente multimodal se apoya en un codificador visual SigLIP. Google indica que MedGemma 2 fue entrenado con retroalimentación de desarrolladores e investigadores clínicos para pasar de la respuesta pasiva a capacidades de razonamiento, aunque la model card disponible no detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset.

La versión de Xylolabs introduce una innovación relevante en el proceso de cuantización: preserva los codificadores visuales en BF16 sin cuantizar y aplica sobre el LM de texto una cuantización afín de 8 bits calibrada mediante OBS con Hessian completo en dos pasadas, usando 128 x 2048 tokens de un corpus multilingüe, de código y técnico disjunto de las particiones de evaluación. El proceso incluye ordenación de saliencia por grupo, ordenación de activaciones intra-grupo y un refinamiento acoplado de escala y sesgo con cuatro barridos Gauss-Seidel, con una guarda monotónica por fila frente a la cuantización RTN estándar.

## Capacidades

- Generación de texto y razonamiento multimodal sobre texto e imágenes médicas.
- Comprensión de imagen médica: el pipeline es image-text-to-text y el codificador SigLIP se mantiene en BF16.
- Razonamiento clínico y respuesta a preguntas médicas en modo instrucción.
- Capacidades de razonamiento multi-paso orientadas a flujos clínicos, según la model card del modelo base.
- Soporte de conversación multi-turno con contexto de hasta 256K tokens en el modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de audio: la model card de Xylolabs menciona preservar codificadores de audio en BF16, aunque no se detalla su alcance funcional.

## Casos de uso

- Resumen de hallazgos de imagen médica: el modelo puede recibir una imagen (por ejemplo, una radiografía) y generar un resumen de hallazgos clave, como ilustra el ejemplo de uso de la model card con una consulta sobre neumonía.
- Asistencia a la documentación clínica: generación de informes estructurados a partir de texto e imágenes en un entorno hospitalario con contexto largo, aprovechando la ventana de hasta 256K tokens del modelo base.
- Despliegue en servidores on-premises: al ser un MoE con unos 4B parámetros activos, permite servir el modelo en infraestructura privada de hospital con menor coste computacional por token que un modelo denso de tamaño equivalente.
- Ejecución local en Apple Silicon: la cuantización MLX de 8 bits está pensada para ejecutarse con `mlx-vlm` en hardware Apple, lo que facilita prototipado y pruebas en estaciones de trabajo Mac.
- Investigación clínica asistida: análisis de casos y preguntas de razonamiento médico en entornos de investigación, con la cautela de validación humana obligatoria.
- Aplicaciones de triaje y apoyo a la decisión: el modelo puede procesar texto e imagen para orientar la priorización de casos, siempre como herramienta de apoyo y no como sustituto del criterio clínico.

## Benchmarks y rendimiento

La model card de Xylolabs publica métricas de fidelidad de cuantización (KL y top-1) frente al checkpoint BF16 exacto en PyTorch, evaluadas sobre 80 fragmentos de WikiText-2, 39 de chat y 40 de held-out con contexto de 512. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Build | Tamano | WikiText-2 KL (Top-1) | Chat KL (Top-1) | Held-out KL (Top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 8bit | 27.957 GB | 0.113084 (87.44%) | 0.071283 (92.26%) | 0.097301 (89.24%) |
| Xylolabs MLX 3-bit | 12.953 GB | 0.262191 (79.31%) | 0.318644 (82.16%) | 0.223417 (82.44%) |
| Xylolabs MLX 4-bit | 15.346 GB | 0.239316 (80.50%) | 0.286998 (83.30%) | 0.212312 (83.40%) |
| Xylolabs MLX 6-bit | 21.651 GB | 0.133846 (86.24%) | 0.101730 (90.50%) | 0.110569 (88.30%) |

Frente a la cuantización RTN `nativ-community/medgemma-2-26B-A4B-it-8bit` (27.957 GB), la KL en WikiText-2 es 0.113084 frente a 0.109541 (+3.2%) y la KL en held-out es 0.097301 frente a 0.103028 (-5.6%).

## Requisitos de hardware

- VRAM/unificada estimada: el payload de safetensors es de 27,957 GB (27.956.683.900 bytes), por lo que se necesita al menos esa cantidad de memoria más overhead de ejecución.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente (MLX). No está pensado para GPUs CUDA en este formato.
- GPU recomendadas: no aplica directamente por el formato MLX; para el modelo base en BF16 serían necesarias GPUs de clase A100/H100 con memoria amplia.
- Cabe en consumer GPU: no en el formato MLX; las variantes de 3 y 4 bits (12.953 GB y 15.346 GB) son más adecuadas para equipos con memoria limitada.
- Opciones de despliegue: `mlx-vlm` / `mlx-lm` (comando `python -m mlx_vlm.generate`). Para el modelo base, vLLM, TGI u otras pilas compatibles con safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-26B-A4B-it-MLX-8bit | 25,8B totales / ~4B activos | 256K (base) | HAI-DEF | Safetensors MLX 8-bit | Cuantización OBS calibrada |
| nativ-community medgemma-2-26B-A4B-it-8bit | 25,8B totales / ~4B activos | 256K (base) | HAI-DEF | 8-bit RTN | KL WikiText-2 0.109541; held-out 0.103028 |
| Xylolabs medgemma-2-26B-A4B-it-MLX-4bit | 25,8B totales / ~4B activos | 256K (base) | HAI-DEF | Safetensors MLX 4-bit | 15.346 GB; held-out KL 0.212312 |
| Xylolabs medgemma-2-26B-A4B-it-MLX-6bit | 25,8B totales / ~4B activos | 256K (base) | HAI-DEF | Safetensors MLX 6-bit | 21.651 GB; held-out KL 0.110569 |

## Limitaciones y advertencias

- Modelo de uso médico: no debe emplearse como sustituto del criterio clínico ni para decisiones diagnósticas sin validación humana.
- Licencia HAI-DEF: el uso comercial y sanitario está sujeto a los términos de Health AI Developer Foundations de Google; es necesario revisarlos antes de producción.
- Riesgo de alucinación: como todo modelo generativo, puede producir afirmaciones incorrectas, especialmente en dominios clínicos de alta especialización.
- Idiomas soportados no documentados en la información disponible.
- La cuantización de 8 bits introduce una degradación medible frente al BF16 (KL de 0,113 en WikiText-2), aceptable pero no nula.
- Formato MLX: no es portable a pilas CUDA sin conversión; limita el despliegue a hardware Apple.
- La ventana de 256K corresponde al modelo base; no se confirma que la cuantización MLX la preserve íntegramente.
- Sesgos conocidos: no documentados en la información proporcionada.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Variante 3-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- Cuantización RTN de referencia: https://huggingface.co/nativ-community/medgemma-2-26B-A4B-it-8bit
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentación MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- Repositorio GitHub: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Gemma 4: https://gemma.ai/models/gemma-4/
- Papers citados en la model card: arXiv:2604.05081, arXiv:2405.03162, arXiv:2601.13918, arXiv:2308.16458, arXiv:2410.21591, arXiv:2605.20176, arXiv:2506.04405, arXiv:2505.11733, arXiv:2412.19260, arXiv:2203.14371, arXiv:2009.13081, arXiv:2603.09018, arXiv:1909.06146, arXiv:2511.15718, arXiv:2510.01179, arXiv:2411.15640, arXiv:1605.01397, arXiv:2404.05590, arXiv:2102.09542
