# Xylolabs/gemma-4-31B-MLX-6bit

## Resumen

Gemma 4 31B MLX 6-bit es una versión cuantizada en 6 bits del modelo multimodal `google/gemma-4-31B` de Google DeepMind, convertida y publicada por Xylolabs para su uso con la librería MLX (`mlx-lm`) de Apple. El modelo base pertenece a la familia Gemma 4, presentada por Google DeepMind con variantes densas y MoE en cinco tamaños (E2B, E4B, 12B, 26B A4B y 31B), y esta variante concreta procesa entrada de texto e imagen para generar texto (pipeline `image-text-to-text`).

La relevancia de esta ficha radica en que ofrece una alternativa de precisión reducida (25,88 GB en disco frente a pesos BF16) orientada a ejecución local en hardware Apple Silicon mediante MLX, con datos de degradación medidos frente a BF16 en WikiText-2, chat y texto reservado. El modelo base incorpora ventana de contexto de hasta 256K tokens, soporte multilingüe en más de 140 idiomas, modos de razonamiento configurables, soporte nativo de `system` role y function calling.

El repositorio tiene 255 descargas y 0 likes en el momento de la consulta, con una licencia declarada Apache 2.0 heredada del modelo base. El tamaño del repo es de 25,9 GB y los pesos se distribuyen en formato safetensors para MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención híbrida (sliding window local + atención global; última capa global, según la model card del modelo base) |
| Parametros totales | No disponible de forma verificada (el nombre indica 31B; el recuento de parámetros de la etiqueta no está verificado y no debe inferirse de él) |
| Parametros activos | No disponible (no se indica si esta variante es densa o MoE) |
| Longitud de contexto | Hasta 256K tokens (modelo base Gemma 4; los modelos pequeños soportan 128K) |
| Tipos de cuantizacion | 6-bit (esta variante); el autor publica también 8-bit, 4-bit y 3-bit en MLX |
| Idiomas soportados | No disponible en esta model card; el modelo base Gemma 4 soporta más de 140 idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, librería `mlx-lm`) |
| Tamano del repo | 25,9 GB |
| Modelo base | google/gemma-4-31B (commit 5bbc2fb1c1b2) |
| Pipeline | image-text-to-text |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo base Gemma 4 31B utiliza un mecanismo de atención híbrido que intercala atención local con ventana deslizante y atención global completa, garantizando que la última capa sea siempre global. Este diseño busca reducir el coste de memoria y aumentar la velocidad de procesamiento sin perder el alcance de contexto necesario para tareas complejas. La familia Gemma 4 incluye tanto arquitecturas densas como Mixture-of-Experts, con variantes para despliegue en móvil, portátil, GPU de consumo y servidores. El modelo base es multimodal: procesa texto e imagen con soporte de relación de aspecto y resolución variables (todos los tamaños), vídeo y audio de forma nativa en las variantes E2B, E4B y 12B.

Esta variante concreta no reentrena el modelo: es una conversión y cuantización a 6 bits de los pesos de `google/gemma-4-31B` realizada por Xylolabs mediante su herramienta de cuantización (`tensix-bfp-gptq`). No se proporcionan en la información disponible datos sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni detalles del proceso de cuantización salvo los resultados de precisión medidos frente a BF16 en H200 con `mlx-lm` sobre WikiText-2 (KL 0,004053, top-1 97,15%), chat (KL 0,002018, top-1 98,24%) y texto reservado (KL 0,003243, top-1 97,22%).

## Capacidades

- Generación de texto e inferencia multimodal texto-imagen (pipeline `image-text-to-text`).
- Razonamiento con modos de *thinking* configurables (el modelo base usa etiquetas think para delimitar el razonamiento).
- Capacidades de código y agentes con soporte nativo de function calling.
- Soporte multilingüe del modelo base en más de 140 idiomas.
- Soporte nativo del rol `system` para conversaciones más estructuradas y controlables.
- Procesamiento de imágenes con relación de aspecto y resolución variables (modelo base).
- Vídeo como entrada en el modelo base (la model card indica soporte ampliado de multimodalidad en la familia; audio solo en E2B, E4B y 12B).
- Contexto extendido de hasta 256K tokens en el modelo base para tareas de largo alcance.

## Casos de uso

- Atención al cliente multimodal: el modelo puede recibir capturas de pantalla o fotos junto con texto y mantener conversaciones multi-turno con contexto largo (hasta 256K tokens), útil para soporte técnico con tickets extensos.
- Análisis documental con imágenes: extracción de información de facturas, formularios o documentos escaneados combinando OCR visual y razonamiento textual en una sola pasada.
- Generación y revisión de código en entornos locales: su soporte de function calling y razonamiento configurable permite integrarlo en asistentes de programación que ejecutan herramientas (búsqueda, tests, linters) en estaciones de trabajo Apple Silicon.
- Agentes autónomos multi-paso: la combinación de contexto largo, modo de razonamiento y llamada a funciones lo hace apto para flujos de planificación y ejecución con herramientas externas.
- Análisis de vídeo y contenido visual: con entrada de vídeo e imagen en el modelo base, puede resumir o describir secuencias visuales para moderación o catalogación de contenido.
- Asistentes personales locales en Mac: al ejecutarse con MLX en Apple Silicon, permite desplegar un asistente privado sin enviar datos a la nube, con la cuantización 6-bit como equilibrio entre huella de memoria y fidelidad.
- Evaluación comparativa de cuantizaciones: el autor proporciona métricas KL y top-1 frente a BF16, lo que permite decidir entre las variantes 8/6/4/3-bit según presupuesto de memoria y tolerancia a degradación.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí publica métricas de fidelidad de la cuantización frente a BF16 medidas en NVIDIA H200 con `mlx-lm`:

| Cuantizacion | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 25,88 GB | 0,004053 | 97,15% | 0,002018 | 98,24% | 0,003243 | 97,22% |
| Xylolabs MLX 8-bit | 32,60 GB | 0,002090 | 97,67% | 0,001199 | 98,45% | 0,001777 | 97,94% |
| Xylolabs MLX 4-bit | 17,73 GB | 0,031661 | 93,23% | 0,021049 | 94,20% | 0,032489 | 92,84% |
| Xylolabs MLX 3-bit | 15,194 GB | 0,104080 | 87,33% | 0,056169 | 90,75% | 0,114637 | 87,53% |

La variante 6-bit se sitúa entre la 8-bit (mejor fidelidad, +6,7 GB) y la 4-bit (peor fidelidad, −8,2 GB), con una caída de top-1 de aproximadamente 0,5 puntos porcentuales respecto a la 8-bit en los tres conjuntos.

## Requisitos de hardware

- Tamaño de pesos en disco: 25,9 GB. La VRAM/AUM necesaria para inferencia debe estimarse a partir de los pesos más el espacio de activaciones y KV cache (que crece con la longitud de contexto); la información disponible no incluye cifras de VRAM total medida. De forma orientativa, los pesos en formato 6-bit ocupan ~26 GB, por lo que la memoria unificada o VRAM disponible debería superar cómodamente esa cifra, especialmente con contexto largo.
- Hardware objetivo: la librería `mlx` está diseñada para Apple Silicon (memoria unificada en Mac), lo que permite ejecutar modelos de esta escala en Macs con memoria unificada alta. Las métricas de cuantización se midieron en NVIDIA H200, pero el despliegue con `mlx-lm` es para hardware Apple.
- GPU de consumo: no se dispone de datos específicos de ejecución en RTX 4090 u otras GPUs NVIDIA; no es el entorno previsto para MLX.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), según la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tamaño en disco | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-MLX-6bit (esta ficha) | 31B (no verificado) | 25,88 GB | Hasta 256K (base) | Texto+imagen | apache-2.0 | Hugging Face, MLX |
| Xylolabs/gemma-4-31B-MLX-8bit | 31B (no verificado) | 32,60 GB | Hasta 256K (base) | Texto+imagen | apache-2.0 | Hugging Face, MLX |
| Xylolabs/gemma-4-31B-MLX-4bit | 31B (no verificado) | 17,73 GB | Hasta 256K (base) | Texto+imagen | apache-2.0 | Hugging Face, MLX |
| Xylolabs/gemma-4-31B-MLX-3bit | 31B (no verificado) | 15,19 GB | Hasta 256K (base) | Texto+imagen | apache-2.0 | Hugging Face, MLX |

No se dispone en la información proporcionada de comparativas frente a modelos de otras familias (p. ej., Llama, Qwen, Mistral) en cuanto a benchmarks de rendimiento.

## Limitaciones y advertencias

- La cuantización 6-bit introduce una degradación mensurable frente a BF16 (top-1 de 97,15% en WikiText-2, 98,24% en chat y 97,22% en held-out). En tareas sensibles a la precisión (código complejo, matemáticas, razonamiento largo) la degradación puede afectar la fiabilidad.
- El recuento de parámetros de la etiqueta no está verificado; el tamaño "31B" proviene del nombre del modelo base y no de una verificación del repo.
- No se proporcionan datos sobre sesgos, idiomas efectivamente soportados en esta cuantización ni sobre tasas de alucinación.
- El modelo base tiene soporte de audio solo en E2B, E4B y 12B; esta variante (31B) no declara audio.
- La licencia declarada es Apache 2.0, heredada del modelo base; conviene verificar los términos originales de Google/Gemma 4 por si el modelo base tiene condiciones adicionales de uso (la model card enlaza a la licencia Apache 2.0 de Gemma 4).
- El despliegue está orientado a MLX/Apple Silicon; no hay garantía de funcionamiento directo con backends estándar (vLLM, TGI, llama.cpp) sin conversión adicional.
- No se indican requisitos de VRAM ni latencias medidas; cualquier planificación de producción debe validarse en el hardware objetivo real.
- La model card es una tarjeta de cuantización generada por Xylolabs; para detalles sobre el entrenamiento, datos o limitaciones del modelo base debe consultarse la documentación de Google DeepMind.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Benchmark completo: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-6bit/blob/main/BENCHMARKS.md
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/gemma-4-31b-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Herramienta de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub Gemma: https://github.com/google-gemma
- Blog de lanzamiento Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación Gemma: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de autor Google DeepMind Gemma: https://deepmind.google/models/gemma/
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-31B-MLX-3bit
