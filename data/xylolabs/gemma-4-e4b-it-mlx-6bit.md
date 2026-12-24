# Xylolabs/gemma-4-E4B-it-MLX-6bit

## Resumen

`Xylolabs/gemma-4-E4B-it-MLX-6bit` es una conversión cuantizada a 6 bits en formato MLX del modelo multimodal `google/gemma-4-E4B-it`, desarrollado por Google DeepMind y redistribuido por Xylolabs. El modelo original pertenece a la familia Gemma 4, que procesa texto, imagen, vídeo y audio (audio nativo en las variantes E2B, E4B y 12B) y genera texto, con soporte multilingüe en más de 140 idiomas. La versión E4B es la variante pequeña orientada a ejecución local en portátiles y dispositivos móviles, con una ventana de contexto de 128K tokens.

La relevancia de esta ficha concreta radica en que ofrece los pesos originales de 4,5B de parámetros efectivos (8B contando embeddings) comprimidos a 6,28 GB en safetensors para el runtime MLX de Apple Silicon. Según las mediciones del autor frente a la referencia BF16, la cuantización a 6 bits mantiene una divergencia KL de 0,012042 en WikiText-2 y una coincidencia top-1 del 95,60%, lo que la sitúa en un punto intermedio entre las variantes de 4 y 8 bits del mismo repositorio.

El modelo está publicado bajo licencia Apache 2.0 y su pipeline declarado es image-text-to-text, por lo que hereda del modelo base las capacidades conversacionales, de razonamiento configurable (etiquetas think), de codificación y de llamada a funciones nativa. El repositorio tiene 227 descargas y 6,3 GB de tamaño total, con actualización el 23 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención local de ventana deslizante intercalada con atención global (la última capa siempre global), claves y valores unificados en capas globales y Proportional RoPE (p-RoPE); multimodal (texto, imagen, vídeo y audio) |
| Parametros totales | 4,5B efectivos (8B incluyendo embeddings) en el modelo base E4B; el recuento de parámetros del repo MLX no está verificado |
| Parametros activos | no disponible (la variante E4B no es MoE; las variantes MoE de la familia son 26B A4B) |
| Longitud de contexto | 128K tokens (modelos pequeños de la familia; los medianos llegan a 256K) |
| Tipos de cuantizacion | 6 bits (MLX); el mismo autor publica variantes de 4 y 8 bits |
| Idiomas soportados | Más de 140 idiomas (según el modelo base); el repo no lista idiomas específicos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repo | 6,3 GB (pesos cuantizados de 6,28 GB) |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E4B-it` emplea un transformer híbrido que intercala capas de atención local con ventana deslizante y capas de atención global, garantizando que la última capa sea global. Para reducir el consumo de memoria en contextos largos, las capas globales unifican las claves y los valores y aplican Proportional RoPE (p-RoPE). La familia Gemma 4 incluye variantes densas y Mixture-of-Experts (26B A4B), y las variantes pequeñas (E2B, E4B) están diseñadas específicamente para ejecución en dispositivo. Gemma 4 añade soporte nativo del rol `system`, modos de razonamiento configurables (etiquetas think) y capacidades de llamada a funciones nativas.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. La conversión de Xylolabs consiste en cuantizar los pesos a 6 bits para MLX, manteniendo los safetensors por capa y sin modificar la arquitectura. El autor publica métricas comparativas frente al modelo BF16 de referencia, pero no documenta el proceso de calibración de la cuantización.

## Capacidades

- Generación de texto conversacional multi-turno para instrucciones.
- Razonamiento con modos de pensamiento configurables (etiquetas think).
- Comprensión multimodal: texto e imagen con soporte de relación de aspecto y resolución variables; además, vídeo y audio nativo en la variante E4B.
- Generación y edición de código, con mejoras notables en benchmarks de codificación respecto a generaciones anteriores de Gemma.
- Llamada a funciones nativa (tool calling) y soporte de flujos agénticos autónomos de varios pasos.
- Soporte nativo del rol `system` para conversaciones más estructuradas y controlables.
- Multilingüismo en más de 140 idiomas (heredado del modelo base).
- Diseño optimizado para ejecución local en portátiles y dispositivos Apple con MLX.

## Casos de uso

- Asistente conversacional local en portátil Apple Silicon: con 6,28 GB de pesos en el formato nativo de MLX, el modelo puede ejecutarse íntegramente en memoria unificada de un MacBook con 16-24 GB, gestionando conversaciones multi-turno con el rol `system` nativo y ventana de 128K tokens.
- Procesamiento de documentos escaneados y facturas: el pipeline image-text-to-text permite extraer campos de imágenes y PDF renderizados, combinando comprensión visual y generación estructurada en una sola inferencia, sin necesidad de servicios externos.
- Análisis de audio y transcripción estructurada: la variante E4B incorpora audio nativo, por lo que puede transcribir y resumir reuniones o notas de voz integrando después el resultado en flujos de texto.
- Agente de automatización de tareas con tool calling: el soporte nativo de llamada a funciones y el razonamiento multi-paso permiten construir agentes que consultan APIs o ejecutan scripts encadenados, con la ventaja de que el modelo completo cabe en disco y memoria de un equipo personal.
- Generación de código asistida en entornos sin conexión: al ser Apache 2.0 y ejecutarse localmente, puede integrarse en editores o scripts de refactorización para desarrolladores que trabajen en redes aisladas o con requisitos de privacidad estrictos.
- Chatbot multilingüe en atención al cliente de bajo tráfico: cubre más de 140 idiomas y puede desplegarse en un solo equipo, lo que reduce costes frente a API en la nube para volúmenes moderados.
- Clasificación y resumen de contenido mixto (vídeo, imagen, texto): el soporte de vídeo y audio permite aplicar el modelo a moderación de contenido o generación de resúmenes descriptivos a partir de clips cortos.

## Benchmarks y rendimiento

Las métricas publicadas por el autor comparan la cuantización con el modelo BF16 de referencia, no con benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que no hay números de esos benchmarks en la información disponible.

| Cuantización | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 6,28 GB | 0,012042 | 95,60% | 0,006540 | 96,78% | 0,009959 | 95,45% | 7/7 |
| Xylolabs MLX 8-bit | 7,93 GB | 0,007859 | 96,41% | 0,007557 | 97,24% | 0,006249 | 96,75% | no disponible |
| Xylolabs MLX 4-bit | 5,28 GB | 0,040110 | 91,70% | 0,029162 | 93,96% | 0,036326 | 91,98% | no disponible |

## Requisitos de hardware

- VRAM o memoria unificada: los 6,28 GB de pesos en 6 bits exigen aproximadamente 7 GB libres de memoria para carga del modelo, más el espacio para el contexto KV. Con 128K de contexto el consumo puede crecer de forma significativa, aunque la arquitectura híbrida con p-RoPE reduce la huella en contextos largos.
- GPU recomendadas: la inferencia con MLX está pensada para Apple Silicon (series M1, M2, M3 y M4, con especial énfasis en modelos M-Pro y M-Max de 16-128 GB de memoria unificada). No se documenta soporte oficial en GPUs NVIDIA, AMD o Intel dentro de esta conversión.
- ¿Cabe en GPU de consumo? En equipos Apple, sí: un Mac con 16 GB de memoria unificada puede cargar el modelo 6-bit con margen para contexto moderado; en GPU dedicadas no aplica, al ser un formato MLX.
- Opciones de despliegue: MLX y ml-explore/mlx-lm mediante `mlx_lm.generate --model Xylolabs/gemma-4-E4B-it-MLX-6bit --prompt "Hello"`. No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI en el repositorio.
- Latencia y throughput: no disponible. El autor no publica mediciones de velocidad ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX 6-bit (este) | 4,5B efectivos (8B con embeddings) | 128K | 6 bits MLX, 6,28 GB | Apache 2.0 | Hugging Face, 227 descargas |
| Xylolabs MLX 8-bit | 4,5B efectivos (8B con embeddings) | 128K | 8 bits MLX, 7,93 GB | Apache 2.0 | Hugging Face, mismo autor |
| Xylolabs MLX 4-bit | 4,5B efectivos (8B con embeddings) | 128K | 4 bits MLX, 5,28 GB | Apache 2.0 | Hugging Face, mismo autor |
| google/gemma-4-E4B-it (BF16) | 4,5B efectivos (8B con embeddings) | 128K | BF16 sin cuantizar | Apache 2.0 | Hugging Face |

La comparación respecto a modelos de la misma categoría fuera de la familia Gemma 4 no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 6 bits introduce una degradación mensurable frente a BF16 (KL de 0,012042 y top-1 del 95,60% en WikiText-2), lo que puede afectar a tareas sensibles a la precisión numérica.
- El formato MLX liga el modelo a Apple Silicon y al runtime mlx-lm; no es directamente portable a servidores con GPU NVIDIA o AMD.
- El recuento de parámetros del repo no está verificado; no debe usarse para estimar tamaños de pesos ni VRAM fuera de los tamaños de archivo explícitos (6,28 GB).
- El número de descargas (227) es reducido; el modelo es una conversión de terceros y está sin verificación de calidad comunitaria.
- Riesgo de alucinación y sesgos heredados del modelo base; no hay documentación específica sobre sesgos en la información disponible.
- La licencia Apache 2.0 exige mantener los avisos de copyright y la atribución; la variante E4B del autor redistribuye los pesos originales de Google DeepMind.
- El uso con audio, vídeo o imágenes requiere verificaciones adicionales de fidelidad, ya que el autor solo mide KL y top-1 sobre texto (WikiText-2, chat y held-out).
- La ventana de contexto de 128K no es infinita: en conversaciones largas o documentos extensos conviene truncar y controlar el contexto para evitar degradación de atención.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-8bit
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-E4B-it-MLX-4bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Documentación de Gemma: https://ai.google.dev/gemma/docs/core
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Repositorio GitHub de Gemma: https://github.com/google-gemma
- Informe técnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
