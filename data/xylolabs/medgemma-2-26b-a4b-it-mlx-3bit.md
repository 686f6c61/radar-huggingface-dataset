# Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit

## Resumen

MedGemma 2 26B-A4B-it es un modelo multimodal de Google especializado en texto e imagen médica, construido sobre la arquitectura Gemma 4 sin modificaciones estructurales de la base. Se distribuye como checkpoint instruction-tuned con un diseño Mixture-of-Experts de 26B parámetros totales y aproximadamente 4B activos por token, orientado a despliegues en servidores on-premise hospitalarios y nube privada, con una ventana de contexto de hasta 256K tokens.

La versión aquí descrita es una cuantización afín de 3 bits en formato MLX realizada por Xylolabs, pensada para ejecución en hardware Apple Silicon mediante las librerías mlx-lm y mlx-vlm. Emplea una calibración con Optimal Brain Surgeon (OBS) de Hessiano completo en dos pasadas y refinado Gauss-Seidel de los parámetros de escala y sesgo, preservando el codificador visual SigLIP en BF16 sin cuantizar.

El interés de esta ficha radica en que permite ejecutar un modelo médico multimodal de 26B parámetros en un espacio de 12,95 GB, con una degradación medida frente al BF16 original de aproximadamente 0,22 de KL en el conjunto held-out y un 82,44 % de coincidencia top-1. Es una opción relevante para prototipado e investigación clínica en estaciones de trabajo locales, no para producción hospitalaria sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), MoE con 128 expertos enrutados top-8 más MLP denso, 30 capas; codificador visual SigLIP |
| Parametros totales | 25.805.936.206 (25,8B) |
| Parametros activos | Aproximadamente 4B por token (variante A4B) |
| Longitud de contexto | Hasta 256K tokens (modelo base) |
| Tipos de cuantizacion | 3 bits afín por grupos (MLX), codificador visual en BF16; existen variantes 4-bit, 6-bit y 8-bit del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | safetensors en formato MLX (`format="mlx"`), 12,953 GB de payload |

## Arquitectura y entrenamiento

El modelo base sigue el diseño Gemma 4 26B Mixture-of-Experts: un transformer decoder-only de 30 capas con 128 expertos enrutados, selección top-8 por token y un MLP denso adicional, lo que resulta en unos 4B parámetros activos sobre 25,8B totales. El componente visual es un codificador SigLIP que, en esta cuantización, se mantiene íntegro en BF16. Google no detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del corpus médico, aunque la model card upstream indica que MedGemma 2 está entrenado para comprensión de texto e imagen médica y pasa de respuesta pasiva a razonamiento clínico.

La innovación técnica de esta ficha concreta es el proceso de cuantización: Hessianos de activación por prefijo cuantizado calculados capa a capa sobre 128 x 2048 tokens de un corpus multilingüe, de código y técnico disjunto de las evaluaciones; ordenación de saliencia por grupo e intra-grupo; y refinado acoplado de escala y sesgo mediante Gauss-Seidel con cuatro barridos y una guarda monótona por fila frente a la cuantización RTN estándar. El resultado se empaqueta en el formato MLX nativo sin sobrecarga en tiempo de ejecución.

## Capacidades

- Generación de texto y razonamiento clínico sobre contenido médico.
- Comprensión de imagen médica: interpretación de hallazgos en radiología y otras modalidades, con respuesta en texto.
- Respuesta a preguntas multimodal (image-text-to-text) en contexto conversacional multi-turno.
- Razonamiento multi-paso orientado a flujos de trabajo clínicos, según la model card upstream.
- Ventana de contexto extensa (hasta 256K tokens en el modelo base) para historiales y documentación larga.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de audio: la model card menciona codificadores de audio preservados en BF16, pero no se detalla su función en esta variante.

## Casos de uso

- Investigación clínica en estación de trabajo local: cargar el modelo con mlx-vlm en un Mac con Apple Silicon para explorar interpretación de imágenes médicas sin enviar datos a la nube, gracias a los 12,95 GB de payload.
- Prototipado de asistentes de radiología: generar resúmenes de hallazgos de imagen (por ejemplo, neumonía) en entornos de desarrollo antes de validar con un modelo sin cuantizar.
- Evaluación comparativa de cuantizaciones: usar las métricas KL y top-1 publicadas para decidir entre las variantes 3-bit, 4-bit, 6-bit y 8-bit según la tolerancia a degradación y la memoria disponible.
- Docencia y formación médica: construir demos interactivas de preguntas y respuestas sobre casos con imagen en portátiles de gama alta con memoria unificada suficiente.
- Procesamiento de documentación clínica extensa: aprovechar la ventana de contexto del modelo base para resumir historiales o informes largos en pruebas de concepto.
- Benchmarking de pipelines MLX: servir como referencia de calidad para validar herramientas de cuantización OBS frente a RTN en modelos médicos multimodales.

## Benchmarks y rendimiento

Datos de fidelidad de la cuantización frente al checkpoint BF16 exacto en PyTorch FP32 log-softmax, sobre 80 fragmentos de WikiText-2, 39 de chat y 40 held-out a contexto 512:

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) |
|---|---:|---:|---:|---:|
| Xylolabs 3-bit | 12,953 GB | 0,262191 (79,31 %) | 0,318644 (82,16 %) | 0,223417 (82,44 %) |
| Xylolabs 4-bit | 15,346 GB | 0,239316 (80,50 %) | 0,286998 (83,30 %) | 0,212312 (83,40 %) |
| Xylolabs 6-bit | 21,651 GB | 0,133846 (86,24 %) | 0,101730 (90,50 %) | 0,110569 (88,30 %) |
| Xylolabs 8-bit | 27,957 GB | 0,113084 (87,44 %) | 0,071283 (92,26 %) | 0,097301 (89,24 %) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 13 GB solo para pesos; con overhead de ejecución conviene disponer de 16 GB o más.
- Hardware objetivo: Apple Silicon con memoria unificada (M-series), dado que el formato es MLX y no es portable a CUDA sin conversión.
- GPU recomendadas: no aplica en su formato nativo; para CUDA habría que reconvertir a otro formato y usar el checkpoint base o las variantes del autor en otros backends.
- Cabe en equipos de consumo Apple con 16-18 GB de memoria unificada en el límite; 24 GB o más es recomendable para contexto largo.
- Despliegue: `mlx-vlm` y `mlx-lm`; no es compatible directamente con vLLM, llama.cpp, Ollama o TGI sin conversión de formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 26B-A4B-it (BF16, Google) | 25,8B (4B activos) | 256K | safetensors PyTorch | HAI-DEF | Hugging Face, Model Garden |
| Xylolabs MLX 3-bit (esta ficha) | 25,8B (4B activos) | 256K (heredado) | MLX safetensors | HAI-DEF | Hugging Face |
| Xylolabs MLX 8-bit | 25,8B (4B activos) | 256K (heredado) | MLX safetensors | HAI-DEF | Hugging Face |
| MedGemma 2 4B (E4B) | 4B efectivos | 128K | safetensors | HAI-DEF | Hugging Face, Model Garden |

La comparativa de rendimiento entre estas variantes se limita a las métricas de fidelidad de cuantización de la tabla anterior; no hay datos de benchmarks de tareas para comparar con modelos de otros autores.

## Limitaciones y advertencias

- La cuantización a 3 bits introduce degradación medible: 82,44 % de coincidencia top-1 en held-out frente al BF16, con KL de 0,22; no es adecuada para uso clínico directo sin validación.
- Licencia HAI-DEF con términos específicos de Google para salud; revisar restricciones de uso comercial y clínico antes de desplegar.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado en dominio médico donde los errores tienen consecuencias graves.
- Idiomas soportados no documentados en la información disponible; el rendimiento fuera del inglés puede degradarse.
- Solo ejecutable en ecosistema MLX (Apple Silicon); requiere conversión para otros backends.
- El modelo base es de Google y esta ficha es una cuantización de terceros (Xylolabs); la responsabilidad de validación recae en el usuario.
- No hay datos publicados de benchmarks de tareas médicas para esta variante cuantizada.
- La fecha de creación del repositorio (diciembre de 2026) y el reducido número de descargas (98) sugieren poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Variante 4-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-MLX-8bit
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentación MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- Repositorio GitHub: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Model card de Gemma 4: https://gemma.ai/models/gemma-4/model-card/
