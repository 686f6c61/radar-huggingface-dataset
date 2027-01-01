# Xylolabs/gemma-4-E4B-it-Uncensored-MLX-4bit

## Resumen

`Xylolabs/gemma-4-E4B-it-Uncensored-MLX-4bit` es una cuantización en 4 bits para Apple MLX de la variante "Uncensored" (abliterated) del modelo `google/gemma-4-E4B-it` de Google. Lo publica el usuario Xylolabs en Hugging Face el 18 de diciembre de 2026 y se distribuye en formato safetensors para el stack `mlx-vlm`, con pipeline declarado `any-to-any`, lo que indica que el modelo base maneja múltiples modalidades de entrada y salida.

El modelo se apoya en la arquitectura Gemma 4 y en su tamaño "E4B", con el sufijo `-it` indicando versión instruida (instruction-tuned). El proceso "abliterated" aplica edición de pesos para reducir los mecanismos de rechazo del modelo original, de ahí la etiqueta "Uncensored". No se proporcionan en la información disponible datos sobre número de parámetros, contexto, dataset de entrenamiento ni resultados de benchmarks.

Es relevante para desarrolladores en hardware Apple que necesitan ejecutar un VLM multimodal de forma local con requisitos de memoria reducidos (4 bits, repo de 6,3 GB), asumiendo las salvaguardas del modelo original y el acceso restringido del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Gemma 4; pipeline declarado any-to-any, librería mlx-vlm) |
| Parámetros totales | no disponible (etiqueta E4B, recuento sin verificar y no inferible a partir del tamaño del repo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit (MLX), etiquetas `quantized`, `4-bit` |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La información disponible únicamente identifica el modelo base (`google/gemma-4-E4B-it`), el stack de ejecución (`mlx-vlm`) y que se trata de una derivación abliterated del modelo instruido. No se detallan en la ficha el tipo de red (transformer, MoE o híbrida), el número de capas, la dimensión de los estados ocultos, la longitud de contexto nativa ni la composición del dataset de entrenamiento.

Tampoco se describe el proceso de alineación del modelo original (RLHF, DPO u otro) ni los métodos específicos empleados en la edición de pesos para producir la variante "uncensored". Cualquier afirmación sobre innovaciones técnicas (atención lineal, decodificación especulativa, mezcla de expertos) sería especulativa y no se recoge aquí.

## Capacidades

- Generación de texto y respuesta instruida, heredada del modelo `-it` de Gemma 4.
- Capacidades multimodales "any-to-any" según la etiqueta del pipeline, ejecutadas a través de `mlx-vlm`.
- Soporte multilingüe limitado a los idiomas declarados en la modelo card: inglés (`en`) y coreano (`ko`).
- Comportamiento "abliterated" orientado a reducir rechazos en la generación.
- Sigue siendo un modelo cuantizado a 4 bits, por lo que la precisión numérica es inferior a la de la versión full-precision del modelo base.
- No se documentan en la información disponible capacidades de tool calling, function calling, razonamiento multi-paso ni modos de pensamiento con etiquetas think.

## Casos de uso

- Asistentes conversacionales locales en macOS: el formato MLX y la cuantización a 4 bits permiten ejecutar inferencia en Apple Silicon sin GPU dedicada, integrándose en aplicaciones nativas mediante la librería `mlx`.
- Generación de texto en entornos con restricciones de memoria: el repositorio ocupa 6,3 GB en disco, un tamaño adecuado para portátiles con 16 GB de memoria unificada.
- Prototipado multimodal: el pipeline `any-to-any` y `mlx-vlm` permiten experimentar con entradas y salidas multimodales en un entorno de investigación local antes de escalar a infraestructura cloud.
- Evaluación comparativa de modelos abliterated: útil para estudiar el efecto de la edición de pesos sobre la tasa de rechazos y la calidad de las respuestas frente al modelo `gemma-4-E4B-it` original.
- Aplicaciones bilingües inglés-coreano: los idiomas declarados permiten su uso en herramientas que requieran esos dos idiomas, siempre que el resto de idiomas no sean críticos.
- Investigación sobre cuantización a 4 bits en MLX: este repositorio sirve como referencia práctica para medir la degradación de calidad frente al modelo base en tareas de generación y respuesta instruida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible. El repositorio ocupa 6,3 GB, por lo que se necesita al menos esa cantidad en disco; la memoria en ejecución dependerá de la longitud de contexto, que no se ha especificado.
- GPU recomendadas: no disponible. El formato MLX está orientado a Apple Silicon (series M1, M2, M3, M4); no se documenta soporte para GPU NVIDIA ni AMD.
- Ejecución en consumer GPU: no está soportado de forma nativa por MLX; para GPU NVIDIA habría que recurrir a otras cuantizaciones (por ejemplo, GGUF), no disponibles en este repositorio.
- Opciones de despliegue: MLX y `mlx-vlm` son los únicos soportados de forma explícita. No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni servidores HTTP.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-Uncensored-MLX-4bit | no disponible (E4B) | no disponible | apache-2.0 | safetensors (MLX 4-bit) | gated |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible | no disponible | no disponible (referencia) |
| Otros modelos 4-bit abliterated | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación defendible con los datos disponibles es con su modelo base `google/gemma-4-E4B-it`, del que este repositorio difiere en cuantización (4 bits MLX) y edición (uncensored). No se dispone de información sobre otros modelos comparables.

## Limitaciones y advertencias

- Repositorio de acceso restringido (gated): requiere aceptar las condiciones en Hugging Face antes de descargar.
- Modelo "uncensored"/abliterated: la edición de pesos puede aumentar la probabilidad de generar contenido inapropiado y no se ha documentado una evaluación de seguridad; en producción habrá que añadir filtros externos.
- Sesgos: no hay información disponible sobre sesgos de género, raza, idioma o culturales; debe asumirse el mismo sesgo potencial que el modelo base Gemma 4.
- Riesgo de alucinación: presente, como en cualquier modelo de lenguaje; agravado por la cuantización a 4 bits que introduce pérdida de precisión.
- Soporte de idiomas limitado a inglés y coreano; no se garantiza el rendimiento en castellano ni en otros idiomas.
- No se documentan los parámetros exactos, la longitud de contexto ni los datos de entrenamiento; no es posible verificar capacidades técnicas concretas.
- Licencia declarada Apache 2.0, pero el modelo base Gemma de Google puede tener términos adicionales que conviene revisar antes de uso comercial.
- El recuento de parámetros está sin verificar y no debe utilizarse para estimar el tamaño de los pesos ni la VRAM.
- Idoneidad limitada a entornos Apple MLX; el formato safetensors específico de MLX no es directamente consumible por otras herramientas.
- Repositorio reciente (última actualización 29 de diciembre de 2026) y con cero "likes" y 294 descargas: madurez y soporte de la comunidad muy limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Referencia arXiv asociada a la etiqueta `arxiv:2607.02770`: https://arxiv.org/abs/2607.02770
- Librería MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
