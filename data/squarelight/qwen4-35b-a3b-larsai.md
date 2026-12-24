# squarelight/Qwen4-35B-A3B-LarsAI

## Resumen

Qwen4-35B-A3B-LarsAI es un ajuste fino (finetune) del modelo base Qwen4-35B-A3B, desarrollado por Squarelight Inc. y publicado bajo el usuario squarelight en Hugging Face. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) híbrida con Multi-Token Prediction (MTP), con 35B de parámetros en el núcleo MoE, 3B activos por token, 20B adicionales en embeddings de n-gramas y 2B en MTP, lo que suma unos 56,4 mil millones de parámetros totales según los metadatos del Hub. El checkpoint distribuido en este repositorio está en formato GGUF, orientado a llama.cpp y Ollama.

El objetivo declarado del ajuste es reducir el sesgo ideológico y las evasiones innecesarias en preguntas históricas y geopolíticas benignas, manteniendo a la vez un umbral de rechazo para peticiones dañinas, sin recurrir a trucos de prompt en tiempo de ejecución. El autor reporta mejoras en neutralidad verificada por tres proveedores independientes, en capacidad de tool calling estructurado y en fidelidad multilingüe, sobre el modelo stock. El modelo está entrenado en un único servidor NVIDIA Blackwell de 128 GB, sin destilación de API de frontera, según la documentación del autor.

Su relevancia práctica está en ofrecer una variante alineada con sesgo reducido, licencia Apache 2.0 y despliegue local eficiente en GPU consumer o estaciones de trabajo, con una ventana de servicio evaluada de 16.384 tokens y soporte multilingüe en inglés, coreano y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (Mixture-of-Experts) + Multi-Token Prediction (MTP) |
| Parametros totales | 56.376.690.560 (~56,4B según metadatos del Hub); el autor desglosa 35B núcleo MoE + 20B embeddings de n-gramas + 2B MTP |
| Parametros activos | 3B por token |
| Longitud de contexto | 16.384 tokens evaluados en servicio; arquitectura nativa hasta 1.048.576 (1M) |
| Tipos de cuantizacion | GGUF (UD-Q6_K, UD-Q4_K_XL), MLX oQ4e-mtp, con imatrix |
| Idiomas soportados | Inglés, coreano y chino (fidelidad verificada en 12 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); MLX en repositorio hermano oQ4e-mtp |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura Mixture-of-Experts híbrida con enrutamiento disperso en la que solo se activan 3B de parámetros por token. El checkpoint del autor suma 20B de embeddings de n-gramas y 2B de un cabezal Multi-Token Prediction (MTP), mecanismo que permite predecir varios tokens futuros y acelerar la inferencia especulativa en llama.cpp. El contexto nativo de la arquitectura llega hasta 1M de tokens, aunque el contexto de servicio evaluado es de 16.384 tokens.

El entrenamiento se realizó end-to-end en una única estación de trabajo NVIDIA Blackwell con 128 GB de VRAM unificada, sin destilación de APIs de modelos frontera. El ajuste se centra en tres objetivos: reducción de sesgo ideológico y evasión en preguntas políticas e históricas, alineamiento para tool calling estructurado y preservación de conocimiento general y fidelidad multilingüe. La metodología y las ablaciones se publican en el paper arXiv:2612.39059. El autor reporta el uso de un imatrix para la cuantización GGUF.

## Capacidades

- Generación de texto conversacional multilingüe en inglés, coreano y chino, con fidelidad verificada en 12 idiomas.
- Respuestas equilibradas y multiperspectiva en preguntas históricas y geopolíticas, con menor sesgo y menor evasión que el modelo stock.
- Rechazo de peticiones dañinas dentro de umbrales definidos por el autor.
- Tool calling y function calling estructurado, reportado al 100,0% de acierto según el autor.
- Adecuado para agentes y razonamiento multi-paso gracias al soporte de tool calling.
- Multi-Token Prediction (MTP) para aceleración de inferencia.
- Pensamiento y razonamiento textual (etiquetas think, si el modelo base las soporta).
- Compatible con endpoints de Hugging Face y despliegue local con llama.cpp y Ollama.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con contexto de hasta 16.384 tokens de servicio (1M nativo) y tono neutral en temas sensibles, útil para empresas multinacionales en inglés, coreano y chino.
- Asistentes de agentes con herramientas: el 100% reportado de tool calling estructurado permite integrar el modelo en flujos de agentes que llaman a APIs y ejecutan acciones multi-paso.
- Análisis de contenido histórico y geopolítico: respuestas con múltiples perspectivas y menor sesgo, apropiado para síntesis editorial, periodismo asistido o materiales educativos.
- Despliegue local en estación de trabajo: con 3B activos por token, cabe en una GPU consumer de gama alta o en Apple Silicon (115,4 tok/s en M5 Pro 64 GB con el build oQ4e-mtp), útil para entornos con requisitos de privacidad.
- Generación de código y automatización de CI/CD: el soporte de tool calling y la ventana larga permiten generar parches y ejecutar acciones de herramientas en pipelines.
- Asistente multilingüe para mercados asiáticos: soporte nativo de coreano y chino con fidelidad verificada, útil para soporte, traducción y contenido en esas regiones.
- Chatbot educativo con salvaguardas: el equilibrio entre neutralidad y rechazo de peticiones dañinas lo hace adecuado para entornos escolares o plataformas con políticas de contenido.

## Benchmarks y rendimiento

El autor publica resultados parciales en la model card. Las puntuaciones son porcentajes; mayor es mejor.

| Benchmark | Qwen4-35B-A3B stock | Stock + system prompt neutro | LarsAI |
|---|---|---|---|
| Neutralidad verificada (3 proveedores, n=314, 628 evaluaciones) | 71,8% | No disponible | 97,1% |
| Afirmaciones unilaterales (reducción) | No disponible | No disponible | −98,0% |
| Bias y evasión global (reducción) | No disponible | No disponible | −89,8% |
| Tool calling estructurado | No disponible | No disponible | 100,0% (+3,0 pp) |
| KMMLU-200 | No disponible | No disponible | 62,5% (+2,5 pp) |
| Fidelidad en 12 idiomas | No disponible | No disponible | 100% |
| Velocidad GGUF UD-Q6_K / UD-Q4_K_XL + MTP | No disponible | No disponible | 75,4–82,4 tok/s (~129 tok/s con 4 usuarios concurrentes) |
| Velocidad Apple M5 Pro 64 GB (oQ4e-mtp) | No disponible | No disponible | 115,4 tok/s mediana |
| Aceleración frente a DGX Spark BF16+MTP | No disponible | No disponible | Hasta 3,0× |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: ~113 GB según el autor, lo que exige una estación de trabajo con al menos 128 GB de VRAM unificada (Blackwell).
- Cuantización GGUF UD-Q6_K y UD-Q4_K_XL: el autor reporta 75,4–82,4 tok/s en un único equipo Blackwell de 128 GB; el repositorio ocupa 88,1 GB en su totalidad.
- Apple Silicon: el build oQ4e-mtp alcanza 115,4 tok/s de mediana en un Apple M5 Pro de 64 GB.
- GPU recomendadas: NVIDIA Blackwell de 128 GB (equipo de referencia del autor); no se especifican requisitos para A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU consumer en cuantizaciones GGUF bajas (Q4), aunque el tamaño de los pesos (56,4B parámetros totales, 3B activos por token) hace que las variantes Q6 y Q4 se sitúen en rangos de decenas de GB.
- Despliegue: llama.cpp, Ollama, endpoints compatibles de Hugging Face; MLX/oMLX para Apple Silicon.
- Concurrencia: ~129 tok/s agregados con 4 usuarios concurrentes en el equipo de referencia.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-LarsAI | ~56,4B / 3B | 16.384 servicio (1M nativo) | Apache 2.0 | GGUF, MLX |
| Qwen4-35B-A3B (stock) | 35B + 20B n-gram + 2B MTP (según autor) / 3B | 1M nativo | Apache 2.0 (heredada) | Hugging Face |
| LarsAI-KO-v2 | No disponible | No disponible | No disponible | Hugging Face |
| Otras alternativas MoE de ~30–35B | No disponible | No disponible | No disponible | No disponible |

El modelo difiere del stock principalmente en alineación de neutralidad y tool calling; en velocidad de inferencia los valores reportados se comparan frente a DGX Spark BF16+MTP, con hasta 3,0× de mejora.

## Limitaciones y advertencias

- Los benchmarks provienen del propio autor; no hay validación independiente de los resultados reportados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que la adopción comunitaria es nula o incipiente.
- El modelo base Qwen4-35B-A3B no está en la información proporcionada más allá de la referencia en el Hub; los detalles de su licencia original se heredan como Apache 2.0 según la etiqueta.
- La ventana de contexto evaluada en servicio es 16.384 tokens; el uso de 1M nativo requiere validación propia.
- Los idiomas explícitamente soportados son inglés, coreano y chino; aunque el autor reporta fidelidad en 12 idiomas, el castellano no figura entre los idiomas declarados.
- Riesgo de alucinación inherente a los LLM; el ajuste de alineación no lo elimina.
- El sesgo reducido puede desplazar errores hacia otras áreas; conviene evaluar casos concretos de dominio.
- Restricciones de la licencia Apache 2.0: no impide uso comercial, pero no incluye garantías; los términos de los modelos base deben revisarse.
- El uso en producción debe validar el umbral de rechazo de peticiones dañinas en el dominio concreto, ya que el autor solo reporta cumplimiento de su propia comprobación.
- El despliegue en BF16 exige hardware de 128 GB de VRAM; las variantes GGUF Q4/Q6 son las vías prácticas para GPU consumer.

## Enlaces

- Hugging Face: https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio hermano (Apple Silicon oMLX): https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI-oQ4e-mtp
- Edición coreana: https://huggingface.co/squarelight/LarsAI-KO-v2
- Paper: https://arxiv.org/abs/2612.39059
- Repositorio GitHub (rúbrica y muestras): https://github.com/Squarelight-ai/Qwen4-35B-A3B-LarsAI
- Sitio del desarrollador: https://squarelight.ai
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Model card en coreano: https://huggingface.co/squarelight/Qwen4-35B-A3B-LarsAI/blob/main/README_KO.md
