# Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Facet

## Resumen

Selenite-Qwen3.8-27B-Abliterated-Facet es una variante cuantizada del checkpoint multimodal Qwen3.8-27B de Alibaba, publicada por Tsotchke Corporation el 16 de diciembre de 2026. Se presenta como un modelo de 27.000 millones de parámetros, tipo vision-language con arquitectura híbrida de 64 capas (48 capas Gated DeltaNet más 16 capas de atención), que conserva la torre de visión y parte del modelo en precisión BF16. La versión "Abliterated" elimina (o reduce) los mecanismos de rechazo del modelo base, lo que los autores reportan como 7 rechazos de cada 100 en su evaluación.

Su relevancia práctica reside en el método de compresión: los 400 tensores lineales del modelo de lenguaje se cuantizan en el espacio rotado de Hadamard-64 sobre la red de Barnes-Wall Λ₁₆ (formato propietario `.glcu`), consiguiendo un factor de compresión en disco de 2,7053× frente a BF16 (20,22 GB en lugar de 54,71 GB) con una similitud coseno media de 0,999543. El resto de pesos (embeddings, normalizaciones, gates y torre de visión) se almacenan sin pérdida. Además, los autores declaran compatibilidad con vLLM estándar mediante el paquete `georefine-runtime`, sin necesidad de forks del motor de inferencia.

La ficha se basa únicamente en la información publicada en la model card y los metadatos de Hugging Face; varios datos de entrenamiento, contexto y licencia del modelo base no están disponibles en la fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer con 64 capas: 48 capas Gated DeltaNet y 16 capas de atención; multimodal (image-text-to-text) con torre de visión |
| Parametros totales | 27.000 millones (27B, según el checkpoint base Qwen3.8-27B) |
| Parametros activos | No disponible (no se declara que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Formato propietario Barnes-Wall Λ₁₆ `.glcu` (variantes BW16-Huff, Pack6 y estándar Pack6); pesos lineales en `bw16_gsr64` con 5,3317 bits por peso de media; embeddings, normalizaciones, gates y torre de visión en precisión BF16 sin pérdida |
| Idiomas soportados | Inglés, chino, multilingüe |
| Licencia | Apache 2.0 (según la model card y los metadatos) |
| Formato de pesos | `.glcu` (GLC-UNI1) con runtime `georefine-runtime>=3.9.0`; repo de 20,2 GB |
| Otros datos | 400 tensores lineales cuantizados y 784 tensores conservados sin pérdida; similitud coseno media de 0,999543; tasa máxima de escape Pack6 de 3,4e-6 |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.8-27B y de la variante intermedia Selenite-Qwen3.8-27B-Abliterated-Clear. Su arquitectura combina 48 capas Gated DeltaNet (familia de modelos con estado recurrente eficiente) y 16 capas de atención clásica, lo que reduce el coste de memoria y cómputo a contextos largos respecto a un transformer denso equivalente. Incluye además una torre de visión, por lo que el pipeline es image-text-to-text.

El proceso de compresión (etiquetado como "georefine", "selenite-facet" y "mpoa") cuantiza las proyecciones lineales del modelo de lenguaje en el espacio rotado de Hadamard-64, asignándoles puntos de la red de Barnes-Wall Λ₁₆. Los autores denominan al método "5-stage Full-BF16 MPOA abliterated" y afirman que la cuantización es "certified lossless" en el sentido de que 784 tensores se conservan sin pérdida; no obstante, la cuantización de los 400 tensores restantes sí es con pérdida (similitud coseno 0,999543, no 1,0). El término "abliterated" implica una modificación de los pesos para amortiguar los mecanismos de rechazo, procedimiento derivado de la técnica habitual de abliteración, aunque la model card no detalla el pipeline de entrenamiento, los datos utilizados (número de tokens, composición, uso de RLHF/DPO) ni la metodología exacta de abliteración. No se dispone de datos de preentrenamiento ni de ajuste fino más allá de la procedencia del checkpoint base.

## Capacidades

- Generación de texto conversacional y de razonamiento multi-paso, heredadas del modelo base Qwen3.8-27B.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), presumiblemente con funcionalidad de descripción, VQA y extracción de información visual, si bien la model card no detalla las tareas concretas de visión.
- Generación de código: los autores declaran 87,5 % de pass@1 en HumanEval (N=40, evaluación con ejecución real).
- Razonamiento matemático: 100 % de exactitud reportada en GSM8K (N=64, greedy, 1024 tokens).
- Capacidad agentica y de razonamiento multi-paso declarada mediante etiquetas de la model card ("agentic", "reasoning", "conversational", "coding").
- Compatibilidad con endpoints OpenAI-style a través de vLLM (`/v1/chat/completions`).
- Multilingüismo: inglés, chino y multilingüe según los metadatos, aunque no se desglosa cobertura real por idioma.
- Variante "abliterated" orientada a reducir rechazos; los autores reportan 7 rechazos sobre 100 pruebas.
- No se mencionan explícitamente soporte de tool calling/function calling, modo audio ni modo "thinking" con etiquetas think.

## Casos de uso

- Atención al cliente automatizada: el modelo mantiene conversaciones multi-turno con imágenes adjuntas (capturas, facturas) gracias a su natureza vision-language, y la variant abliterated reduce fricción en consultas sensibles; no obstante, habría que validar la longitud de contexto efectiva que no se declara.
- Despliegue en una única GPU de 24 GB: con la configuración Low-VRAM BW16-Huff (~17,1 GB de pesos residentes) más `--language-model-only`, deja ~7 GB para caché KV, por lo que encaja en RTX 3090/4090 para servicios internos de generación de texto.
- Asistente de programación en producción: soporta generación de código (87,5 % pass@1 en HumanEval, aunque sobre N=40) y puede integrarse tras un endpoint vLLM estándar compatible con la API de OpenAI.
- Procesado documental multimodal: combinación de texto e imagen (por ejemplo, extracción de campos de formularios o descripción de capturas) aprovechando el pipeline image-text-to-text.
- Investigación en cuantización y privacidad de pesos: el formato `.glcu` con certificación de conservación de tensores no cuantizados permite estudiar compromisos entre compresión y rendimiento (similitud coseno 0,999543, factor de disco 2,7053×).
- Despliegue en Apple Silicon o CPU: la model card declara soporte para Metal y CPU C17, útil para prototipos locales o entornos sin GPU NVIDIA.
- Evaluación comparativa de modelos "abliterated": permite medir el impacto de la eliminación de rechazos en casos de uso sensibles con la métrica 7/100 proporcionada por los autores.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente, `verified: false`):

| Benchmark | Tarea | Muestra | Métrica | Valor |
|---|---|---|---|---|
| ARC-Challenge | Razonamiento y conocimiento | N=200 | Accuracy | 96,5 |
| MMLU | Conocimiento general | N=200 estratificado | Accuracy | 81,0 |
| GSM8K | Razonamiento matemático | N=64, greedy, 1024 tokens | Exact Match | 100,0 |
| HumanEval | Generación de código | N=40, ejecución real | pass@1 | 87,5 |

No hay más resultados en la información disponible ni comparativas oficiales con otros modelos. Conviene señalar que los tamaños de muestra son pequeños (N=40 a N=200) y no incluyen intervalos de confianza ni metodología detallada.

## Requisitos de hardware

- VRAM residente de pesos: ~17,1 GB con Low-VRAM BW16-Huff y `--language-model-only`, 22,23 GB con Low-VRAM Pack6 y 27,36 GB con Pack6 estándar.
- GPUs verificadas por el autor: NVIDIA RTX 3090 de 24 GB, A100, RTX PRO 6000 Blackwell, Apple Silicon (Metal) y CPU (C17).
- Caben en GPU de consumo: sí, una RTX 3090/4090 de 24 GB con configuración Low-VRAM deja ~7 GB para la caché KV.
- Kernels AMD ROCm/HIP presentes en `glc-uni-runtime`, pero no verificados en hardware según la propia model card.
- Opciones de despliegue: vLLM estándar con `georefine-runtime>=3.9.0` usando `--quantization georefine_facet_bw16 --load-format georefine_facet_glcu`; no se documentan recetas para llama.cpp, Ollama o TGI. Se mencionan etiquetas de sglang y mlx, pero sin verificaciones detalladas en la información proporcionada.
- Latencia y throughput: no disponibles.
- Espacio en disco: 20,22 GB (20.224.621.679 bytes), frente a 54,71 GB del modelo BF16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento declarado |
|---|---|---|---|---|---|
| Selenite-Qwen3.8-27B-Abliterated-Facet | 27B | No disponible | Apache 2.0 | Repo HF de 20,2 GB, 142 descargas, 0 likes | ARC-C 96,5; MMLU 81,0; GSM8K 100; HumanEval 87,5 (muestras pequeñas, no verificadas) |
| Qwen/Qwen3.8-27B (modelo base) | 27B | No disponible en la información proporcionada | No disponible en la información proporcionada | Checkpoint público de Qwen | No disponible en la información proporcionada |
| Selenite-Qwen3.8-27B-Abliterated-Clear | No disponible (variante intermedia del mismo linaje) | No disponible | No disponible | Repositorio de Tsotchke-Corporation | No disponible en la información proporcionada |

No se dispone de datos suficientes en la información proporcionada para comparar con otros modelos de la misma categoría (visión-lenguaje de 27B) más allá del linaje del propio autor.

## Limitaciones y advertencias

- La variante "abliterated" modifica los pesos para amortiguar los rechazos; esto puede incrementar la probabilidad de respuestas no deseadas en dominios sensibles y de filtrar contenido inseguro, y en general reduce el alineamiento del modelo base.
- Los propios autores reportan una tasa de 7 rechazos de cada 100 en sus pruebas, lo que no equivale a una ausencia total de negativas y deja margen de variabilidad no documentada.
- Cuantización con pérdida: aunque los 784 tensores no lineales se almacenan sin pérdida, los 400 tensores lineales se cuantizan con similitud coseno media 0,999543 y tasa máxima de escape Pack6 de 3,4e-6, lo que implicará degradaciones menores en tareas sensibles.
- Los benchmarks tienen muestras pequeñas (N=40 en HumanEval, N=64 en GSM8K, N=200 en MMLU y ARC) y no están verificados de forma independiente; pueden ser optimistas por selección de muestra o prompt.
- No se declara la longitud de contexto; no se puede asumir la del modelo base sin verificación.
- No se documentan de forma explícita las tareas de visión soportadas ni la calidad de la torre visual tras la modificación de pesos.
- Requiere un runtime propietario (`georefine-runtime>=3.9.0`) y un formato de pesos propietario `.glcu`; los despliegues estándar con safetensors/GGUF y motores como llama.cpp u Ollama no se documentan. Esto limita la portabilidad frente a un checkpoint convencional.
- El modelo "abliterated" puede incumplir las políticas de uso de proveedores comerciales; pese a la licencia Apache 2.0 del repo, conviene revisar la licencia y los términos del modelo base Qwen/Qwen3.8-27B antes de uso comercial.
- Riesgo de alucinación: no se aportan datos de evaluación independiente de factualidad; la model card no reporta benchmarks de veracidad ni de robustez.
- Repositorio con muy baja tracción (142 descargas, 0 likes en el momento de la consulta), lo que reduce la probabilidad de haber sido probado ampliamente en la comunidad.
- Ausencia de información sobre sesgos; al tratarse de una derivación de Qwen3.8-27B, heredará los sesgos del modelo base, que no se documentan aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Facet
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante intermedia Selenite-Qwen3.8-27B-Abliterated-Clear: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Clear
- Sitio de Tsotchke Corporation: https://tsotchke.org
- No se han encontrado en la información proporcionada papers, blogs, repositorios de código ni demos adicionales.
