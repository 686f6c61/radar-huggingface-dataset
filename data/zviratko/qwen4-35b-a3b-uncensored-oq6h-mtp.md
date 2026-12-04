# zviratko/Qwen4-35B-A3B-Uncensored-oQ6h-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ6h-mtp es una cuantización mixta del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario zviratko. El modelo base parte de la familia Qwen4 de Alibaba, en su variante MoE (mixture of experts) con 35.000 millones de parámetros totales y 3.000 millones activos por token, según se deduce de la nomenclatura A3B. La versión "Uncensored" indica que el modelo base ha sido sometido a un proceso de desalineación o fine-tuning sin restricciones de contenido por parte de OpenUncensored.

Esta ficha concreta es una cuantización realizada con oQ (oMLX v0.8.5), una herramienta de cuantización de precisión mixta orientada al ecosistema MLX de Apple. El checkpoint resultante ocupa 48,7 GB en el repositorio y presenta un peso efectivo medio de 12,399 bits por peso para el conjunto completo, o 22,536 bits por peso si se excluye la tabla de embeddings N-gram. La inclusión de una cabeza MTP (multi-token prediction) y de un módulo de visión de 0,447B de parámetros sugiere que el modelo base es multimodal y soporta decodificación especulativa.

La relevancia de esta publicación es limitada pero concreta: ofrece una vía para ejecutar un modelo MoE de gran tamaño en hardware Apple Silicon mediante MLX, con una distribución de bits cuidadosamente documentada que preserva capas críticas en BF16 y U32 mientras comprime agresivamente los embeddings N-gram. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, y la licencia no está especificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP y módulo de visión |
| Parametros totales | 31.389.186.707 (31,389B) |
| Parametros activos | 3B (según nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ mixed-precision: affine 6-bit group 64, affine 8-bit group 128, affine 8-bit group 64, BF16, U32, I64, N-gram affine 6-bit group 32 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts con 31,389B parámetros totales, del cual se activan aproximadamente 3B por token según la nomenclatura A3B. La arquitectura incluye componentes diferenciados: un language model de 9,604B parámetros lógicos, una tabla de embeddings N-gram de 20,480B parámetros (que representa el 65,247% del total), un módulo de visión de 0,447B y una cabeza MTP (multi-token prediction) de 0,859B. La presencia de la cabeza MTP es relevante porque habilita decodificación especulativa, una técnica que predice varios tokens por paso para acelerar la inferencia.

La cuantización oQ aplicada por zviratko es de precisión mixta y asigna distintos niveles de bits según la sensibilidad de cada componente. La tabla de embeddings N-gram se comprime a 6 bits con grupo 32 (7,00 bits/peso efectivos), mientras que el language model conserva capas en BF16 (16 bits) y U32 (32 bits) para preservar precisión en los pesos más críticos. El módulo de visión y la cabeza MTP también se cuantizan selectivamente. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens procesados ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento: el language model de 9,604B parámetros lógicos soporta tareas generativas y de razonamiento multi-paso.
- Procesamiento de visión: el módulo de visión de 0,447B parámetros indica capacidad multimodal de entrada de imágenes, aunque no se detalla la resolución ni el tipo de tareas visuales soportadas.
- Decodificación especulativa: la cabeza MTP de 0,859B parámetros permite multi-token prediction, lo que acelera la generación en inferencia.
- Modelo "uncensored": el fine-tuning del modelo base elimina o reduce los filtros de contenido, lo que permite generar respuestas sin las restricciones habituales de alineación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente, aunque la arquitectura MoE y la cabeza MTP son compatibles con flujos agénticos.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantización mixta permiten ejecutar un MoE de 31B en equipos con memoria unificada de 64 GB o superior, usando el ecosistema oMLX. Es el caso de uso principal de esta publicación.
- Investigación sobre cuantización mixta: la distribución detallada de bits por componente (6, 8, 16 y 32 bits) sirve como referencia para estudiar el impacto de la precisión selectiva en modelos MoE con tablas de embeddings de gran tamaño.
- Generación de texto sin restricciones de contenido: el carácter "uncensored" del modelo base lo hace adecuado para entornos de investigación donde se necesita estudiar el comportamiento del modelo sin filtros de alineación, siempre con las cautelas legales correspondientes.
- Experimentación con decodificación especulativa: la cabeza MTP incluida permite medir el speedup de multi-token prediction en hardware Apple frente a decodificación autoregresiva estándar.
- Prototipado multimodal: el módulo de visión permite probar pipelines de imagen-texto en local, aunque sin datos confirmados sobre resolución o benchmarks.
- Evaluación de robustez de modelos desalineados: útil para investigadores que estudian sesgos, toxicidad y comportamientos emergentes en modelos sin RLHF restrictivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint completo ocupa 45,309 GiB (48,650 GB), por lo que se necesita al menos 48 GB de memoria unificada para cargarlo en memoria. Con overhead de inferencia, se recomienda 64 GB o más.
- Hardware recomendado: equipos Apple Silicon con memoria unificada de 64 GB o superior (M2 Ultra, M3 Max con 64 GB, M4 Max con 64 GB o más). El formato MLX no es compatible con GPU NVIDIA de forma nativa.
- GPU consumer: no cabe en GPUs consumer de 24 GB (RTX 4090) ni en configuraciones de 32 GB. Requiere hardware Apple de gama alta o GPUs profesionales con 48 GB o más si se convierte el formato.
- Opciones de despliegue: oMLX (herramienta de cuantización y runtime MLX), mlx-lm para inferencia en Apple Silicon. No se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. La cabeza MTP debería reducir la latencia frente a decodificación estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ6h-mtp (este) | 31,389B | no disponible | no disponible | safetensors MLX | Hugging Face, 0 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 35B (según nombre) | no disponible | no disponible | no disponible | Hugging Face |
| Modelos Qwen MoE oficiales de Alibaba | variable | no disponible | no disponible | safetensors, GGUF | Hugging Face, amplia distribución |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros y formato.

## Limitaciones y advertencias

- Licencia no especificada: al no indicarse licencia, no se puede garantizar el uso comercial. Es imprescindible contactar con el autor o consultar el modelo base antes de cualquier despliegue en producción.
- Modelo "uncensored": la eliminación de filtros de alineación implica un riesgo elevado de generar contenido tóxico, ilegal o dañino. No apto para aplicaciones de cara al público sin moderación adicional.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; los modelos desalineados suelen presentar tasas de alucinación no medidas.
- Contexto e idiomas desconocidos: no se especifica la longitud de contexto ni los idiomas soportados, lo que impide garantizar su comportamiento en castellano o en conversaciones de contexto largo.
- Cuantización agresiva en embeddings: la tabla N-gram se comprime a 6 bits con grupo 32; aunque representa el 65% de los parámetros, su impacto en calidad no está evaluado en la model card.
- Cero adopción: 0 descargas y 0 likes indican que el modelo no ha sido validado por la comunidad; no hay evidencia independiente de su calidad o estabilidad.
- Compatibilidad limitada: el formato MLX restringe su uso a hardware Apple Silicon; no hay conversiones a GGUF ni a otros formatos en la información disponible.
- Fecha de creación futura: el modelo figura creado el 2026-12-04, lo que puede indicar un error de metadatos o una publicación programada; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/zviratko/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
