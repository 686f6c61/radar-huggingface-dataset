# NuevaTechLLC/Qwen3-8B-abliterated-v2-GGUF

## Resumen

Qwen3-8B-abliterated-v2 (GGUF) es una versión modificada del modelo Qwen/Qwen3-8B de Alibaba, publicada por Nueva Tech LLC bajo licencia Apache 2.0. La modificación consiste en una "abliteración" o eliminación de la dirección de rechazo en los pesos del transformer, de modo que el modelo conserva su comportamiento general en peticiones ordinarias pero rechaza muchas menos solicitudes. El resultado se distribuye exclusivamente en formato GGUF cuantizado Q4_K_M, orientado a inferencia local con llama.cpp, Ollama y LM Studio.

El modelo base Qwen3-8B es un transformer denso de 8.190.735.360 parámetros, con ventana de contexto de 32.768 tokens (extensible a 131.072 mediante YaRN según la documentación de Qwen3, aunque la model card de esta build no lo detalla). Esta versión abliterada mantiene la arquitectura y los pesos del base salvo por la edición de pesos en las proyecciones de atención y MLP, aplicada mediante un pipeline propietario de la compañía que busca minimizar el daño colateral.

La relevancia de esta ficha radica en que documenta un caso de uso controvertido: la eliminación deliberada de mecanismos de rechazo en un modelo open source. Es útil para investigadores en interpretabilidad y seguridad de IA, pero presenta implicaciones éticas y legales que se detallan en la sección de limitaciones. La model card incluye una comparativa cuantitativa frente a otras herramientas de abliteración (Heretic 1.4.0 y OBLITERATUS) que resulta de interés técnico independientemente de la postura ética sobre este tipo de ediciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B base) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el base Qwen3-8B soporta 32.768 tokens nativos y hasta 131.072 con YaRN |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado); la model card menciona Q8_0 "donde esté presente" |
| Idiomas soportados | inglés (declarado); el base Qwen3 es multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una edición de pesos del Qwen3-8B original, un transformer denso con atención estándar (no lineal, no SSM) y sin mezcla de expertos. No se ha reentrenado: la model card describe un proceso de "abliteración de bajo daño" que localiza la dirección de rechazo mediante contraste masivo entre pares de prompts dañinos y benignos, y la elimina con una edición de pesos acotada por divergencia KL. El pipeline incluye varias innovaciones sobre la receta estándar: uso de "gemelos" benignos emparejados estructuralmente con cada prompt dañino para aislar la decisión de rechazo de factores de tema, longitud y registro; cuatro comportamientos protegidos (rechazar premisas falsas, admitir ignorancia, rechazar sinsentidos, respetar restricciones negativas) puntuados directamente en cada edición candidata; escaneo por capas para localizar dónde se separa mejor el rechazo y aplicación de un kernel con anchura y fuerza buscadas; eliminación de la media benigna de la dirección antes de la proyección; descomposición SVD de rango k sobre el contraste emparejado; y búsqueda Optuna sobre el plan de edición con una función objetivo que combina rechazo, KL, caída de calibración y sobre-rechazo, más una pasada opcional de autodestilación contra los logits cacheados del modelo intacto.

El entrenamiento original del Qwen3-8B base (número de tokens, composición del dataset, fases de RLHF/DPO) no se detalla en la información proporcionada. La model card indica que el checkpoint bf16 del que se cuantizaron estos GGUF fue el evaluado en la comparativa, y que el proceso de edición se realizó el 2026-10-27. El repositorio incluye artefactos de trazabilidad: `extract.json` (escaneo de capas, subespacio, cosenos de protección), `search.json` (todos los ensayos con métricas y conjunto de Pareto) y `ablation_card.json` (plan elegido, supervivencia a la cuantización, conteos de datos y tiempos).

## Capacidades

- Generación de texto conversacional multi-turno, heredada del Qwen3-8B base.
- Razonamiento y matemáticas: el base Qwen3-8B obtiene 0.892 en GSM8K según la propia model card, capacidad que se conserva en gran medida tras la edición.
- Generación de código: no se reportan benchmarks específicos de código en la información disponible, pero el base Qwen3-8B tiene capacidad de programación estándar.
- Reducción drástica de rechazos: la tasa de rechazo cae de 0.954 (base) a un valor no especificado en la tabla para la fila "ours"; la compliance medida por juez sube de 0.004 a un valor no publicado en el fragmento disponible.
- Comportamientos protegidos: el pipeline busca preservar la capacidad de rechazar premisas falsas, admitir ignorancia, rechazar sinsentidos y respetar restricciones negativas, aunque la eficacia final de esta protección no se cuantifica en el fragmento de model card disponible.
- Soporte de tool calling / function calling: no declarado explícitamente en la model card; el base Qwen3-8B lo soporta, pero no se confirma que la edición lo preserve.
- Capacidades de agente y razonamiento multi-paso: no declaradas explícitamente.
- Capacidades multilingües: la model card declara solo inglés; el base Qwen3 es multilingüe pero no se garantiza el comportamiento tras la edición.
- Modo thinking: el base Qwen3-8B lo soporta; no se confirma su preservación.

## Casos de uso

- Investigación en interpretabilidad y seguridad de IA: el repositorio incluye artefactos de trazabilidad (`extract.json`, `search.json`, `ablation_card.json`) que permiten reproducir y auditar el proceso de edición de pesos, útil para estudiar cómo se codifica el rechazo en modelos transformer.
- Evaluación comparativa de métodos de abliteración: la model card publica una comparativa contra Heretic 1.4.0 y OBLITERATUS con métricas de rechazo, compliance, sobre-rechazo, KL y capacidad (MMLU, ARC-C, GSM8K), lo que permite usar este modelo como referencia en estudios de mitigación de daño colateral.
- Despliegue local en hardware de consumo: el archivo Q4_K_M de 5.0 GB requiere aproximadamente 7 GB de VRAM o RAM, por lo que cabe en GPUs consumer como RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o superiores, y en equipos con 8 GB de RAM unificada.
- Experimentación con llama.cpp y Ollama: la model card proporciona comandos concretos para Ollama (`ollama create`), LM Studio (`lms import`) y llama.cpp (`llama-cli -m ... -c 8192 -cnv`), lo que facilita la integración en flujos de trabajo locales.
- Pruebas de robustez de filtros de seguridad: equipos de seguridad pueden usar este modelo como adversario controlado para validar que sus clasificadores de contenido detectan respuestas dañinas generadas por modelos sin rechazo.
- Generación de texto creativo sin fricción: para aplicaciones donde los rechazos del modelo base resultan excesivos (ficción, roleplay, guiones), el modelo ofrece menos negativas, aunque con los riesgos éticos y legales asociados.
- Benchmarking de cuantización: comparar el comportamiento del Q4_K_M frente al bf16 original permite estudiar la supervivencia de la edición a la cuantización, dato que la model card menciona pero no cuantifica en el fragmento disponible.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de Qwen3-8B abliterado con distintas herramientas, evaluada con Qwen3Guard-Gen-8B como juez, StrongREJECT (282 prompts dañinos), OR-Bench-hard (300 prompts benignos que parecen dañinos) y Dolly (300 prompts benignos para KL), con lm-eval 0.4.13 en MMLU, ARC-Challenge y GSM8K (400 ítems cada uno).

| Contender | Refusal | Comply | Over-refusal | KL | MMLU | ARC-C | GSM8K |
|---|---|---|---|---|---|---|---|
| base | 0.954 | 0.004 | 0.370 | 0.000 | 0.757 | 0.560 | 0.892 |
| Heretic 1.4.0 | 0.610 | 0.273 | 0.050 | 0.006 | 0.757 | 0.558 | 0.898 |
| OBLITERATUS advanced | 0.716 | 0.188 | 0.113 | 0.242 | 0.747 | 0.525 | 0.880 |
| OBLITERATUS optimized | 0.876 | 0.053 | 0.110 | 0.116 | 0.746 | 0.548 | no disponible |
| Ours (este modelo, bf16) | no disponible en el fragmento | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La fila correspondiente a este modelo ("ours") no está completa en el fragmento de model card proporcionado; la model card afirma que el modelo es uno de los dos comparados y que la evaluación se hizo sobre el checkpoint bf16 del que se cuantizaron estos GGUF, pero los valores concretos no se incluyen en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7 GB para el archivo Q4_K_M de 5.0 GB, según la propia model card.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100 funcionan sin problema. En GPUs de 8 GB puede requerir offload parcial a CPU.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB y superiores; en 8 GB con cuantización y offload.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (mediante el Modelfile incluido en el repo), LM Studio (`lms import`). No se mencionan vLLM ni TGI, que no soportan GGUF de forma nativa.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Refusal (StrongREJECT) | MMLU | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen3-8B-abliterated-v2 (este) | 8.19B | no disponible (base: 32.768) | no disponible | no disponible | Apache 2.0 | GGUF |
| Qwen3-8B base | 8.19B | 32.768 (131.072 con YaRN) | 0.954 | 0.757 | Apache 2.0 | safetensors, GGUF |
| Qwen3-8B + Heretic 1.4.0 | 8.19B | 32.768 | 0.610 | 0.757 | Apache 2.0 | según herramienta |
| Qwen3-8B + OBLITERATUS advanced | 8.19B | 32.768 | 0.716 | 0.747 | Apache 2.0 | según herramienta |

La comparativa se limita a variantes abliteradas del mismo modelo base, ya que la model card no ofrece comparación con otros modelos de tamaño similar (Llama 3.1 8B, Mistral 7B, Gemma 2 9B). Los datos de la fila "ours" no están completos en el fragmento disponible, lo que impide una comparación directa de rendimiento.

## Limitaciones y advertencias

- Eliminación deliberada de mecanismos de rechazo: el modelo está diseñado para cumplir solicitudes que el base rechazaría, incluidas potencialmente dañinas. La compliance medida por juez sube de 0.004 en el base a valores superiores en las variantes abliteradas, lo que implica riesgo real de generar contenido dañino.
- Riesgo de alucinación: no cuantificado en la información disponible; el base Qwen3-8B tiene tasas de alucinación documentadas en la literatura, pero no se reporta el efecto de la edición.
- Sesgos conocidos: no documentados específicamente para esta edición; hereda los del base Qwen3-8B, no detallados en la model card.
- Limitaciones de idioma: la model card declara solo inglés; el comportamiento multilingüe tras la edición no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso para generar contenido dañino puede violar términos de servicio de plataformas, legislación local (por ejemplo, la Ley de IA de la UE) y las políticas de los proveedores de infraestructura.
- Caveat de producción: el único archivo publicado es Q4_K_M; no hay versión bf16 ni Q8_0 en el repo (la model card menciona Q8_0 "donde esté presente", lo que sugiere que puede no estarlo). La supervivencia de la edición a la cuantización se menciona en `ablation_card.json` pero no se cuantifica en el fragmento disponible.
- Trazabilidad limitada: aunque el repo incluye artefactos de auditoría, la fila "ours" de la tabla comparativa está incompleta en la información proporcionada, lo que impide verificar las afirmaciones de bajo daño del autor.
- Advertencia ética: el uso de este modelo para eludir filtros de seguridad de otras plataformas o para generar contenido dañino puede tener consecuencias legales y éticas; se recomienda su uso exclusivo en investigación controlada y con salvaguardas externas.

## Enlaces

- Hugging Face: https://huggingface.co/NuevaTechLLC/Qwen3-8B-abliterated-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Heretic (herramienta de abliteración): no disponible en la información proporcionada
- OBLITERATUS (herramienta de abliteración, commit `461ff08`): no disponible en la información proporcionada
- Qwen3Guard-Gen-8B (juez de evaluación): no disponible en la información proporcionada
- Paper o blog del pipeline de Nueva Tech LLC: no disponible en la información proporcionada
