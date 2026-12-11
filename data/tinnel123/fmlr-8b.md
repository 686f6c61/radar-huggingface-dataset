# tinnel123/FMLR-8B

## Resumen

FMLR-8B (Full) es un checkpoint multimodal de vision-lenguaje desarrollado por el usuario tinnel123, construido como un ajuste fino de Qwen/Qwen3-VL-8B-Instruct. Su propuesta central es sustituir las cadenas de razonamiento explícitas (los cientos de tokens de texto intermedios típicos de los modelos con modo thinking) por un razonamiento multi-paso realizado directamente en un espacio latente continuo que fusiona información visual y semántica. El modelo emite entre 1 y 8 pasos latentes (media de 2,33) y apenas 9,5 tokens de salida por consulta, frente a los 265 tokens de media del modelo base.

El modelo se entrena en dos etapas: una primera de alineamiento de latentes fusionados contra embeddings de Qwen3-VL-Embedding-8B, y una segunda de optimización con GRPO sobre un espacio de acciones híbrido (latente gaussiano, parada Bernoulli y respuesta categórica). Está publicado bajo licencia Apache 2.0, con pesos en safetensors y compatibilidad con la librería transformers.

Su relevancia actual radica en la eficiencia: mantiene o mejora el rendimiento del modelo base en benchmarks visuales (Macro de 73,86 frente a 67,79) reduciendo drásticamente el coste de decodificación, lo que lo hace atractivo para despliegues con restricciones de latencia o coste por token. El repo ocupa 17,6 GB y contiene 8.767.123.696 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal vision-lenguaje) con tokens de frontera de latente |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 750 tensores, bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3VLForConditionalGeneration, un transformer multimodal que procesa pares imagen-texto. Sobre esa base se añaden tres tokens especiales de frontera (latent_start, latent y latent_end) que delimitan los pasos de razonamiento latente. En lugar de generar texto intermedio, el modelo produce estados ocultos continuos que se alinean con embeddings fusionados de región recortada y rationale de paso, obtenidos de Qwen3-VL-Embedding-8B en 4.096 dimensiones.

El entrenamiento consta de dos etapas. La primera (Fused-Latent Alignment) aplica alineamiento autoregresivo on-policy de estados ocultos continuos con supervisión de parada binaria calibrada y consolidación de pesos por subespacio. La segunda (MSL-GRPO, Minimum-Sufficient Latent GRPO) aplica Group Relative Policy Optimization sobre un espacio de acciones híbrido que combina un latente gaussiano, una parada Bernoulli y una respuesta categórica, con sondeo de suficiencia de prefijo por umbral y anclaje de trayectorias positivas Best-of-G dentro del grupo. Los hiperparámetros publicados incluyen sigma de 0,35, beta de 0,04 y un sesgo continuo de 3,82 para pasos menores que 3.

## Capacidades

- Razonamiento multimodal en espacio latente: resuelve consultas visuales con entre 1 y 8 pasos latentes adaptativos antes de emitir la respuesta final entre etiquetas answer.
- Generación de texto e image-text-to-text: pipeline oficial image-text-to-text, con entrada de imagen y texto y salida textual.
- Razonamiento visual multi-paso: soporta tareas de percepción fina, conteo, puzzles visuales y comprensión de documentos de alta resolución.
- Procesamiento de alta resolución: el preset de evaluación main_highres admite rangos de píxeles de 2.408.448 a 16.777.216.
- Eficiencia de decodificación: genera una media de 9,5 tokens de salida por consulta, lo que reduce el coste frente a cadenas de razonamiento explícitas.
- Parada adaptativa: el modelo decide cuándo detener el razonamiento latente mediante supervisión Bernoulli calibrada.
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso ni audio en la información disponible.

## Casos de uso

- Análisis de documentos de alta resolución: el modelo procesa imágenes de hasta 16,7 millones de píxeles, adecuado para digitalización de facturas, informes o planos donde el detalle importa y el coste por consulta debe mantenerse bajo.
- Respuesta visual a preguntas en producción: con una media de 9,5 tokens de salida, encaja en sistemas de atención al cliente o asistentes que reciben capturas de pantalla y necesitan respuestas concisas con latencia reducida.
- Verificación de contenido gráfico: tareas de MMVP y HR-4K/HR-8K donde el modelo supera al base, útil para moderación o control de calidad de imágenes generadas.
- Extracción de información de gráficos y tablas: los benchmarks AI2D y MME-RW muestran buen rendimiento en diagramas científicos y conocimiento del mundo real, aplicable a pipelines de análisis documental.
- Razonamiento sobre puzzles y tareas de lógica visual: VisPuz y V* evalúan este tipo de capacidades, relevante en herramientas educativas o de evaluación cognitiva.
- Investigación en razonamiento latente: al publicar código, dataset y paper, sirve como base reproducible para experimentar con razonamiento en espacio continuo en lugar de cadenas de texto.
- Despliegue con restricciones de coste: la reducción de tokens de salida frente a modelos thinking lo hace adecuado para entornos con presupuesto de inferencia ajustado.

## Benchmarks y rendimiento

Resultados sobre 13.266 preguntas en 8 benchmarks (protocolo main_highres, extracción canónica y soft-accuracy oficial):

| Modelo | MMVP | HR-4K | HR-8K | AI2D | MME-RW | V* | TextVQA | VisPuz | Macro | Tok |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen3-VL-8B-Instruct | 78,67 | 76,75 | 69,50 | 82,25 | 49,19 | 82,72 | 83,53 | 19,69 | 67,79 | 265,0 |
| Qwen3-VL-8B-Thinking (8K) | 79,33 | 69,25 | 66,50 | 84,20 | 46,74 | 81,68 | 78,63 | 36,90 | 67,90 | 1.165,3 |
| Refine CoT SFT + ZebraCoT GRPO | 77,33 | 77,38 | 69,00 | 84,42 | 51,17 | 82,20 | 86,74 | 40,41 | 71,08 | 373,5 |
| LVR-8B (controlado) | 78,33 | 75,00 | 70,75 | 84,75 | 51,22 | 82,20 | 80,78 | 34,42 | 69,68 | 15,7 |
| Monet-8B (controlado) | 78,33 | 74,62 | 70,25 | 84,75 | 52,21 | 81,15 | 80,21 | 33,90 | 69,43 | 15,6 |
| FMLR-8B (Full) | 85,33 | 79,12 | 75,75 | 86,59 | 58,21 | 85,34 | 83,69 | 36,82 | 73,86 | 9,5 |

El modelo alcanza un Macro de 73,86 con 2,33 pasos latentes de media, superando al base en 6,07 puntos y a las variantes con CoT explícito en más de 2,7 puntos, con un orden de magnitud menos de tokens generados.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 17,5 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contexto corto y 40-80 GB para imágenes de alta resolución.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para el preset main_highres con imágenes grandes; RTX 4090 (24 GB) puede alojar los pesos en bfloat16 pero con margen ajustado para imágenes de alta resolución.
- Cabe en GPU de consumo: sí en RTX 4090 o RTX 3090 con cuantización o con imágenes de resolución moderada; no se documentan cuantizaciones oficiales, por lo que habría que generarlas.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible y su compatibilidad con la arquitectura de latentes no está verificada.
- Latencia y throughput: no disponibles; la reducción a 9,5 tokens de salida por consulta sugiere menor coste de decodificación que modelos thinking, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro (8 benchmarks) | Tok salida | Licencia |
|---|---|---|---|---|---|
| FMLR-8B | 8,77 B | no disponible | 73,86 | 9,5 | Apache 2.0 |
| Qwen3-VL-8B-Instruct | ~8 B | no disponible | 67,79 | 265,0 | Apache 2.0 |
| Qwen3-VL-8B-Thinking | ~8 B | no disponible | 67,90 | 1.165,3 | Apache 2.0 |
| LVR-8B | ~8 B | no disponible | 69,68 | 15,7 | no disponible |
| Monet-8B | ~8 B | no disponible | 69,43 | 15,6 | no disponible |

FMLR-8B lidera la comparativa en Macro con el menor número de tokens de salida, aunque su contexto máximo y compatibilidad con ecosistemas de despliegue no están documentados.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo; al derivar de Qwen3-VL-8B-Instruct hereda los sesgos del modelo base, no evaluados en la model card.
- Alucinación: no se publican métricas de veracidad ni de calibración fuera de los benchmarks visuales; el razonamiento latente es menos interpretable que una cadena de texto, lo que dificulta auditar el proceso.
- Contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles; la evaluación se centra en benchmarks en inglés.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-VL-8B-Instruct y del dataset FMLR-Dataset.
- Producción: la arquitectura con tokens de latente requiere soporte específico en el runtime; no se confirma compatibilidad con vLLM, llama.cpp u Ollama, lo que puede limitar el despliegue estándar.
- Madurez: 71 descargas y 0 likes en el momento de la consulta; es un checkpoint de investigación reciente, sin validación comunitaria extensa.
- Interpretabilidad: la sustitución de cadenas de texto por latentes continuos complica la depuración y el cumplimiento de requisitos de explicabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinnel123/FMLR-8B
- Paper: https://arxiv.org/abs/2612.07173
- Repositorio de código: https://github.com/tinnel123666888/FMLR
- Dataset: https://huggingface.co/datasets/tinnel123/FMLR-Dataset
- Licencia del repositorio: https://github.com/tinnel123666888/FMLR/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
