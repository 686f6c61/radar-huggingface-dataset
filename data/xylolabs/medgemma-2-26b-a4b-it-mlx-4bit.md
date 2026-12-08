# Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit

## Resumen

MedGemma 2 26B-A4B-it es un modelo multimodal de Google, construido sobre la arquitectura Gemma 4 sin modificaciones estructurales de la base, y afinado para comprensión de texto e imagen de ámbito médico. Se distribuye como un Mixture-of-Experts (MoE) de 26B parametros totales con aproximadamente 4B parametros activos por token, orientado a despliegues en servidores on-premise hospitalarios y nubes privadas, con una ventana de contexto de hasta 256K tokens. El checkpoint aqui descrito es una cuantizacion de 4 bits en formato MLX, publicada por Xylolabs, que preserva el codificador visual SigLIP y el codificador de audio en BF16 sin cuantizar.

Esta ficha cubre especificamente la version cuantizada `Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit`, un artefacto de 15,346 GB que aplica cuantizacion afín de 4 bits calibrada con Optimal Brain Surgeon (OBS) de Hessiano completo en dos pasadas y refit Gauss-Seidel de `(scale, bias)`. El objetivo es ofrecer una inferencia eficiente en Apple Silicon mediante `mlx-vlm` y `mlx-lm`, manteniendo una fidelidad alta frente al checkpoint BF16 original en PyTorch.

La relevancia de esta build radica en su relacion calidad-tamano: segun la model card, reduce la KL de WikiText-2 un 56,3% y la KL en held-out un 50,7% frente a una cuantizacion RTN de referencia del mismo tamano (15,346 GB), lo que la convierte en una opcion atractiva para quienes necesitan ejecutar un modelo medico multimodal grande en hardware local con memoria unificada limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Gemma 4) con MoE en el LM de texto; vision SigLIP + codificador de audio (BF16) |
| Parametros totales | 25.805.936.206 (≈25,8B) |
| Parametros activos | Aproximadamente 4B por token (128 expertos enrutados, top-8, mas MLP denso; 30 capas) |
| Longitud de contexto | Hasta 256K tokens (segun model card del modelo base) |
| Tipos de cuantizacion | Afín de 4 bits (MLX), vision y audio en BF16; existen builds de 3, 6 y 8 bits del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | safetensors (MLX, `format="mlx"`), 15.345.869.604 bytes |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Gemma 4 sin modificaciones: un transformer decoder-only con un LM de texto Mixture-of-Experts de 30 capas que combina 128 expertos enrutados con activacion top-8 y una MLP densa, mas un codificador visual SigLIP y un codificador de audio. El checkpoint original es instruction-tuned y esta disenado para razonamiento multimodal en flujos clinicos, pasando de la respuesta pasiva a capacidades de razonamiento multi-paso. La model card del modelo base no detalla el volumen de tokens de entrenamiento ni la composicion exacta del dataset en la informacion disponible.

La build cuantizada aplica una metodologia de calibracion especifica: preservacion de los codificadores visual y de audio en BF16, cuantizacion afín de 4 bits con Hessianos de activacion por prefijo de capa (128 x 2048 tokens de un corpus multilingue/codigo/tecnico disjunto de las splits de evaluacion), ordenacion de saliencia por grupo y por activacion intra-grupo, y un refit acoplado de `(scale, bias)` mediante Gauss-Seidel de 4 barridos con guarda monotona por fila frente a RTN estandar. El resultado es un artefacto con cero sobrecoste en tiempo de ejecucion respecto al formato MLX estandar.

## Capacidades

- Generacion de texto y razonamiento multimodal en el dominio medico.
- Comprension de imagen medica (radiologia, hallazgos de imagen) mediante el codificador SigLIP.
- Procesamiento de audio (codificador de audio preservado en BF16).
- Razonamiento multi-paso orientado a flujos clinicos (segun la model card del modelo base).
- Generacion de texto conversacional e instrucciones (variante `-it`).
- Capacidades multilingues: no disponible en detalle.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Resumen de hallazgos de imagen: el modelo puede recibir una radiografia o estudio de imagen y generar un resumen estructurado de hallazgos clave (por ejemplo, neumonia), aprovechando el codificador SigLIP y el contexto largo para incorporar historial clinico.
- Asistencia a la documentacion clinica: generacion de notas y resumenes a partir de texto e imagenes en una misma conversacion, con contexto de hasta 256K tokens para historiales extensos.
- Triaje y soporte a la decision: razonamiento multi-paso sobre casos que combinan imagen y texto para priorizar revisiones, siempre como herramienta de apoyo y no sustitutiva del criterio clinico.
- Despliegue on-premise hospitalario: al ser un MoE de ~4B activos y 15,3 GB en 4 bits, encaja en servidores privados y nubes privadas con requisitos de soberania de datos.
- Investigacion medica multimodal: analisis de cohortes de imagenes y texto en entornos de investigacion con hardware Apple Silicon, gracias a la integracion con `mlx-vlm`.
- Prototipado en estaciones de trabajo: desarrollo y evaluacion de pipelines de image-text-to-text en Mac con memoria unificada, usando la CLI de `mlx_vlm.generate` para iterar rapidamente.
- Procesamiento de audio clinico: transcripcion y analisis de audio preservado en BF16, integrable en flujos de consulta.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion (KL y top-1 frente al checkpoint BF16 exacto en PyTorch FP32 log-softmax), no benchmarks de tareas clinicas estandar:

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 4bit | 15,346 GB | 0,239316 (80,50%) | 0,286998 (83,30%) | 0,212312 (83,40%) |
| Xylolabs MLX 3-bit | 12,953 GB | 0,262191 (79,31%) | 0,318644 (82,16%) | 0,223417 (82,44%) |
| Xylolabs MLX 6-bit | 21,651 GB | 0,133846 (86,24%) | 0,101730 (90,50%) | 0,110569 (88,30%) |
| Xylolabs MLX 8-bit | 27,957 GB | 0,113084 (87,44%) | 0,071283 (92,26%) | 0,097301 (89,24%) |

Frente a la build RTN de referencia (`nativ-community/medgemma-2-26B-A4B-it-4bit`, 15,346 GB), la 4-bit de Xylolabs reduce la KL de WikiText-2 un 56,3% (0,239316 frente a 0,547502) y la KL en held-out un 50,7% (0,212312 frente a 0,430959). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 15,3 GB para los pesos en 4 bits; con overhead de contexto y KV cache, prever un margen adicional (mas cuanto mayor sea la ventana de contexto, que llega a 256K tokens).
- GPU recomendadas: el artefacto esta en formato MLX, por lo que el objetivo nativo es Apple Silicon (M-series) con memoria unificada; no es un checkpoint para CUDA.
- Cabe en consumer GPU: no directamente, al ser MLX; en Apple Silicon requiere al menos ~16 GB de memoria unificada para los pesos y mas para contexto largo.
- Opciones de despliegue: `mlx-vlm` / `mlx-lm` (comando `python -m mlx_vlm.generate`); no se indica soporte para vLLM, llama.cpp, Ollama o TGI en esta build.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano 4-bit | Licencia | Notas |
|---|---|---:|---:|---|---|
| Xylolabs medgemma-2-26B-A4B-it MLX 4bit | ~25,8B totales / ~4B activos | 256K | 15,346 GB | HAI-DEF | OBS + Gauss-Seidel, mejor KL que RTN |
| nativ-community medgemma-2-26B-A4B-it-4bit | ~25,8B totales / ~4B activos | 256K (base) | 15,346 GB | HAI-DEF | Cuantizacion RTN, KL mas alta |
| Xylolabs medgemma-2-26B-A4B-it MLX 3bit | ~25,8B totales / ~4B activos | 256K | 12,953 GB | HAI-DEF | Menor tamano, mayor perdida de fidelidad |
| Xylolabs medgemma-2-26B-A4B-it MLX 8bit | ~25,8B totales / ~4B activos | 256K | 27,957 GB | HAI-DEF | Mayor fidelidad, mas memoria |

## Limitaciones y advertencias

- Licencia HAI-DEF: el uso esta sujeto a los terminos de Health AI Developer Foundations de Google; revisar condiciones de uso comercial y clinico antes de desplegar.
- Modelo de dominio medico: no debe usarse como sustituto del criterio clinico; requiere validacion y supervision profesional.
- Riesgo de alucinacion inherente a los LLM, agravado en contextos clinicos donde un error puede tener consecuencias.
- La cuantizacion de 4 bits introduce perdida de fidelidad frente a BF16 (KL de 0,21-0,29 y top-1 de 80-83%); para tareas sensibles puede ser preferible la build de 6 u 8 bits.
- Idiomas soportados no documentados en la informacion disponible; verificar cobertura linguistica antes de usar en castellano.
- Formato MLX: no es portable a CUDA de forma directa; limita el despliegue a Apple Silicon.
- No hay datos publicados de benchmarks de tareas clinicas ni de tool calling/agentes en la informacion disponible.
- Repositorio con pocas descargas (110) y 0 likes en el momento de la consulta; considerar la madurez y el soporte de la build.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Build 3-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Build 6-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- Build 8-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Coleccion MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub de Google Health: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentacion HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Terminos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Gemma 4: https://gemma.ai/models/gemma-4/
