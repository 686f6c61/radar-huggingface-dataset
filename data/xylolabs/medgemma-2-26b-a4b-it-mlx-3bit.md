# Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit

## Resumen
MedGemma 2 26B-A4B-it es un modelo multimodal de Google especializado en texto e imagen médica, construido sobre la arquitectura Gemma 4 en su variante Mixture-of-Experts (26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token). Esta ficha corresponde a la cuantización MLX de 3 bits publicada por Xylolabs, pensada para ejecución en Apple Silicon mediante `mlx-lm` y `mlx-vlm`.

El modelo aborda la comprensión de texto clínico e imagen médica (radiografía, histología, dermatología, etc.) con capacidad de razonamiento y ventana de contexto de hasta 256.000 tokens, lo que lo orienta a despliegues en servidores hospitalarios on-premise y nubes privadas. Su relevancia actual radica en ser una alternativa abierta con licencia de uso restringido específica para salud (HAI-DEF), con pesos cuantizados que reducen el requisito de memoria a unos 13 GB.

La versión aquí descrita conserva el codificador de visión en BF16 sin cuantizar y aplica cuantización OBS de dos pasadas con reajuste de escalas y sesgos, manteniendo el formato de pesos safetensors compatible con MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Mixture-of-Experts (Gemma 4 26B-A4B) con codificador de visión multimodal |
| Parametros totales | 26B (según model card upstream) |
| Parametros activos | ~4B por token (MoE A4B) |
| Longitud de contexto | Hasta 256K tokens (modelo base) |
| Tipos de cuantizacion | 3-bit (esta build); existen builds 4-bit, 6-bit y 8-bit de Xylolabs |
| Idiomas soportados | no disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | safetensors (MLX), repo de 13,0 GB; build 3-bit de 12,953 GB |

## Arquitectura y entrenamiento
El modelo base sigue la arquitectura Gemma 4 sin modificaciones estructurales: transformer decoder-only con Mixture-of-Experts en la variante 26B-A4B, aproximadamente 4B parámetros activos por token. El post-entrenamiento de MedGemma 2 parte de Gemma 4 y utiliza datos médicos desidentificados y con licencia, incluyendo texto médico, pares de pregunta-respuesta clínicos y datos en formato FHIR. La model card upstream menciona el paso de "question answering multimodal pasivo" a modelos con capacidad de razonamiento para flujos clínicos reales.

La cuantización de Xylolabs aplica un método OBS (Optimal Brain Surgeon) de dos pasadas con reajuste de escalas y sesgos, y preserva el codificador de visión en BF16 sin cuantizar para mantener calidad en la entrada de imagen. No se detallan el número de tokens de entrenamiento ni la composición exacta del dataset en la información disponible.

## Capacidades
- Generación de texto y razonamiento clínico sobre contenido médico.
- Comprensión de imagen médica (pipeline `image-text-to-text`): interpretación de hallazgos en imágenes.
- Capacidad de razonamiento multi-paso orientada a flujos clínicos.
- Conversación multi-turno con contexto de hasta 256K tokens en el modelo base.
- Soporte multimodal texto+imagen con codificador de visión en BF16.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modo thinking con etiquetas think.

## Casos de uso
- Resumen de hallazgos radiológicos: el modelo puede recibir una radiografía junto con un prompt clínico y generar un resumen estructurado de hallazgos, aprovechando el codificador de visión en BF16 para preservar detalle de imagen.
- Asistente clínico en servidor hospitalario on-premise: con 26B totales y ~4B activos, cabe en un servidor con GPU de 24-48 GB y ofrece contexto de 256K para historiales largos.
- Triaje documental con FHIR: procesamiento de registros clínicos extensos en una única ventana de contexto para extraer entidades y resúmenes.
- Soporte a codificación clínica: generación de borradores de informes a partir de notas e imágenes, con revisión humana posterior.
- Investigación médica asistida: análisis de literatura y datos clínicos desidentificados en entornos privados.
- Despliegue en Apple Silicon para prototipado: la build MLX 3-bit de ~13 GB permite ejecutar el modelo en Macs con memoria unificada de 16-32 GB usando `mlx-vlm`.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card de esta build indica que se eliminaron las puntuaciones KL el 2026-12-28 por haberse medido sobre textos de prueba incorrectos.

## Requisitos de hardware
- VRAM/memoria estimada: ~13 GB para los pesos 3-bit (12,953 GB según la model card); añadir overhead de contexto KV, que crece con la ventana usada.
- GPU recomendadas: orientado a Apple Silicon (MLX); el modelo base 26B-A4B está pensado para servidores on-premise con GPUs de 24-48 GB (A100, H100, L40S) en su formato original.
- Consumer GPU: la build 3-bit de ~13 GB puede caber en GPUs con 16-24 GB de VRAM si se dispone de backend compatible; en Mac, memoria unificada de 16-32 GB.
- Opciones de despliegue: `mlx-vlm` y `mlx-lm` para Apple Silicon; el modelo base puede servirse con vLLM, TGI u otras pilas compatibles con Gemma 4 (no verificado en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedGemma 2 26B-A4B-it (MLX 3-bit, esta ficha) | 26B totales / ~4B activos | 256K | HAI-DEF | Hugging Face, MLX |
| MedGemma 2 26B-A4B-it (original, Google) | 26B totales / ~4B activos | 256K | HAI-DEF | Hugging Face, Model Garden |
| MedGemma 2 4B (E4B) | ~4B efectivos | 128K | HAI-DEF | Hugging Face, Model Garden |
| MedGemma 1.5 | no disponible en la información | no disponible | HAI-DEF | Hugging Face |

## Limitaciones y advertencias
- Licencia HAI-DEF con restricciones de uso en la Sección 3.2 y Política de Usos Prohibidos: no es uso comercial libre; revisar términos antes de producción.
- Modelo de asistencia clínica: no sustituye el juicio de un profesional sanitario; requiere supervisión humana.
- Riesgo de alucinación en contenido médico, especialmente en cuantización de 3 bits, que puede degradar precisión respecto a BF16.
- Idiomas soportados no documentados en esta build.
- La cuantización de 3 bits es agresiva; el codificador de visión se mantiene en BF16, pero el LLM puede perder calidad en tareas de razonamiento fino.
- Build específica para MLX/Apple Silicon; no es directamente portable a otros backends sin reconversión.
- Datos de benchmarks retirados por el autor; no hay métricas verificadas de esta cuantización.

## Enlaces
- Hugging Face (esta build): https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Builds alternativas: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit , https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit , https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Guía de ejecución: https://modelzoo.xylolabs.com/m/medgemma-2-26b-a4b-it-mlx-3bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentación MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- GitHub MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Research Blog: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Colección Hugging Face: https://huggingface.co/collections/google/medgemma-2
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Gemma 4 model card: https://gemma.ai/models/gemma-4/model-card/
