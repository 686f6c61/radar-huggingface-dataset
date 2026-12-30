# Xylolabs/gemma-4-E2B-it-MLX-6bit

## Resumen

Gemma-4-E2B-it-MLX-6bit es una conversión cuantizada a 6 bits en el formato MLX (Apple Silicon) del modelo google/gemma-4-E2B-it, realizada por Xylolabs a partir del checkpoint `4adf15748de9`. Se trata de la variante instruction-tuned de la familia Gemma 4 de Google DeepMind, orientada a ejecución local en dispositivos Apple y con pipeline `image-text-to-text` (entrada de texto e imagen, salida de texto).

Gemma 4 es la cuarta generación de la familia de modelos abiertos de Google DeepMind. La variante E2B pertenece al segmento de modelos pequeños optimizados para ejecución en dispositivo (portátiles y móviles), con ventana de contexto de 128K tokens en las variantes pequeñas (las medianas alcanzan 256K) y soporte multilingüe en más de 140 idiomas. El modelo incorpora mecanismos híbridos de atención (sliding window local intercalada con atención global, con p-RoPE y claves/valores unificados en las capas globales), modo de razonamiento configurable, soporte nativo de system prompt y capacidades de function calling.

La relevancia de esta ficha concreta es práctica: Xylolabs publica mediciones de divergencia KL y acuerdo top-1 frente a la referencia BF16 para tres niveles de cuantización (4, 6 y 8 bits), lo que permite elegir el compromiso entre tamaño en disco y fidelidad numérica sin adivinar. El repositorio ocupa 3,9 GB y se distribuye con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención híbrida (sliding window local intercalada con atención global; p-RoPE y K/V unificadas en capas globales). El nombre comercial "E2B" sugiere variante eficiente, pero el número exacto de parámetros y si es densa o MoE no está confirmado en la información disponible |
| Parámetros totales | No disponible (el autor advierte de que el recuento de parámetros está sin verificar y no debe inferirse del tamaño de los pesos) |
| Parámetros activos | No disponible |
| Longitud de contexto | 128K tokens (según la documentación de la familia Gemma 4 para modelos pequeños) |
| Tipos de cuantización | 6 bits (este repositorio); la misma serie publica variantes de 4 y 8 bits |
| Idiomas soportados | Más de 140 idiomas según la documentación de la familia Gemma 4; la model card de esta conversión no lista idiomas específicos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, librería `mlx` (formato MLX para Apple Silicon) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E2B-it emplea un mecanismo de atención híbrido que intercala capas de atención local con ventana deslizante y capas de atención global completa, garantizando que la última capa sea siempre global. Esta combinación busca el bajo consumo de memoria y la velocidad de un modelo ligero sin renunciar a la capacidad de manejar tareas de contexto largo. Para optimizar memoria en contextos extensos, las capas globales usan claves y valores unificados y aplican Proportional RoPE (p-RoPE). La familia Gemma 4 incluye tanto arquitecturas densas como de mezcla de expertos (MoE), aunque la pertenencia concreta de E2B a una u otra no se detalla en la información disponible.

Gemma 4 se publica en variantes preentrenada e instruction-tuned, y esta ficha corresponde a la instruction-tuned. La familia incorpora modos de pensamiento configurables, soporte nativo del rol `system` y function calling nativo. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión de Xylolabs no reentrena el modelo: únicamente convierte y cuantiza los pesos del checkpoint original a 6 bits para MLX, con mediciones de fidelidad frente a BF16 en WikiText-2, un conjunto de chat y un conjunto held-out.

## Capacidades

- Generación de texto y conversación multi-turno con soporte nativo del rol `system`.
- Entrada multimodal de imagen con soporte de relación de aspecto y resolución variables (pipeline `image-text-to-text`); el modelo base E2B incluye además audio de forma nativa según la documentación de la familia.
- Razonamiento con modos de pensamiento configurables (la model card menciona etiquetas think).
- Codificación y tareas de razonamiento matemático, con mejoras declaradas en benchmarks de código por parte de Google DeepMind.
- Function calling nativo y capacidades agénticas para flujos autónomos de varios pasos.
- Soporte multilingüe en más de 140 idiomas según la documentación de la familia.
- Ejecución local en Apple Silicon mediante `mlx-lm`, con integración directa en agentes de codificación vía el prompt de inicio rápido publicado por el autor.

## Casos de uso

- Asistente local en Mac: ejecutar `mlx_lm.generate` o `mlx_lm.server` con los pesos de 3,89 GB permite tener un asistente conversacional en un portátil Apple Silicon sin conexión a servicios en la nube, aprovechando el soporte nativo de system prompt para fijar el comportamiento.
- Descripción y análisis de imágenes: el pipeline `image-text-to-text` permite tareas de alt-text automático, extracción de información de capturas de pantalla o clasificación descriptiva de imágenes dentro de una aplicación macOS o iOS.
- Agente de codificación en local: la model card incluye un inicio rápido pensado para agentes; el modelo puede integrarse como backend de un agente que edita ficheros y ejecuta herramientas mediante function calling.
- Automatización de flujos agénticos de varios pasos: con 128K tokens de contexto y function calling nativo, resulta adecuado para tareas que requieren mantener estado de conversación prolongado y encadenar llamadas a herramientas.
- Razonamiento asistido en documentos largos: analizar contratos o informes de decenas de miles de tokens aprovechando la atención híbrida con ventana local y capas globales, que reduce el coste de memoria frente a atención completa.
- Atención al cliente multilingüe autoalojada: el soporte de más de 140 idiomas del modelo base y el despliegue local permiten atender conversaciones en varios idiomas sin depender de APIs externas, controlando los datos en la propia infraestructura.
- Prototipado de investigación sobre cuantización: la publicación de métricas KL y top-1 frente a BF16 para 4, 6 y 8 bits convierte esta serie en una referencia útil para comparar técnicas de cuantización en Apple Silicon.

## Benchmarks y rendimiento

Xylolabs publica métricas de fidelidad de la cuantización frente a la referencia BF16 (divergencia KL y acuerdo top-1), no benchmarks de tareas estándar como MMLU o HumanEval:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit (esta ficha) | 3,89 GB | 0,015259 | 95,86 % | 0,013337 | 96,27 % | 0,014224 | 95,51 % |
| Xylolabs MLX 8-bit | 4,92 GB | 0,011198 | 96,35 % | 0,007131 | 97,20 % | 0,008520 | 96,82 % |
| Xylolabs MLX 4-bit | 3,16 GB | 0,074310 | 89,26 % | 0,062272 | 91,67 % | 0,071292 | 89,96 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Tamaño en disco de los pesos cuantizados a 6 bits: 3,89 GB (frente a 4,92 GB en 8 bits y 3,16 GB en 4 bits de la misma serie).
- VRAM/unified memory estimada para inferencia: no se proporciona una cifra oficial; además del tamaño de pesos, debe sumarse la caché KV correspondiente al contexto usado (hasta 128K tokens), no cuantificada en la información disponible.
- GPUs compatibles: esta conversión está en formato MLX y está pensada para Apple Silicon (series M de Apple, con memoria unificada). Para GPUs NVIDIA/AMD habría que usar el modelo base google/gemma-4-E2B-it en otro formato, no estos pesos.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon con al menos ~4-6 GB disponibles de memoria unificada para pesos más caché; no se especifican modelos concretos.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`, y el servidor de mlx-lm); no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Fidelidad / rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs MLX 6-bit (esta ficha) | No disponible | 128K (familia) | MLX safetensors, 3,89 GB | Apache 2.0 | WikiText-2 KL 0,0153; top-1 95,86 % | Hugging Face, 293 descargas |
| Xylolabs MLX 8-bit | No disponible | 128K (familia) | MLX safetensors, 4,92 GB | Apache 2.0 | WikiText-2 KL 0,0112; top-1 96,35 % | Hugging Face |
| Xylolabs MLX 4-bit | No disponible | 128K (familia) | MLX safetensors, 3,16 GB | Apache 2.0 | WikiText-2 KL 0,0743; top-1 89,26 % | Hugging Face |
| google/gemma-4-E2B-it (base BF16) | No disponible (aviso: recuento sin verificar) | 128K | safetensors BF16 | Apache 2.0 | Referencia de las métricas anteriores | Hugging Face (Google) |

Los dos primeros competidores son las otras cuantizaciones de la misma serie, no modelos de distinta familia; no hay datos en la información disponible para comparar con modelos de otros autores del mismo tamaño.

## Limitaciones y advertencias

- La model card del autor advierte de que el recuento de parámetros está sin verificar y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Los benchmarks publicados miden fidelidad frente a BF16 (KL y top-1), no calidad de tareas; un KL bajo no garantiza rendimiento equivalente en razonamiento o código.
- La cuantización a 6 bits reduce el acuerdo top-1 a alrededor del 95,5-96,3 %; errores acumulados pueden aparecer en tareas sensibles a precisión numérica.
- La información disponible no detalla sesgos conocidos ni riesgo de alucinación específico para este modelo; se recomienda validación en producción como con cualquier LLM.
- Formato MLX es específico de Apple Silicon; no es directamente usable en GPUs NVIDIA ni en servidores x86 con CUDA.
- La model card de la conversión no lista idiomas concretos; la cifra de más de 140 idiomas proviene de la documentación de la familia Gemma 4.
- La licencia Apache 2.0 permite uso comercial; deben cumplirse los términos del fichero LICENSE del repositorio.
- El repositorio tiene 0 likes y 293 descargas: es una conversión reciente (creada el 8 de diciembre de 2026) con poca validación comunitaria.

## Enlaces

- https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-6bit
- https://huggingface.co/google/gemma-4-E2B-it
- https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit
- https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-4bit
- https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-mlx-6bit/
- https://github.com/ml-explore/mlx-lm
- https://github.com/XylolabsInc/tensix-bfp-gptq
- https://huggingface.co/collections/google/gemma-4
- https://github.com/google-gemma
- https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- https://ai.google.dev/gemma/docs/core
- https://ai.google.dev/gemma/docs/gemma_4_license
- https://arxiv.org/abs/2607.02770
