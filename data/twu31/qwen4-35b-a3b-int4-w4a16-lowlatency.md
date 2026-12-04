# Twu31/Qwen4-35B-A3B-INT4-W4A16-LowLatency

## Resumen

Qwen4-35B-A3B-INT4-W4A16-LowLatency es una cuantizacion GPTQ de 4 bits (W4A16) del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por Alibaba Qwen. La version cuantizada la publica el usuario Twu31 y esta orientada a un caso de uso muy concreto: chat interactivo de un solo usuario y la etapa de modelo de lenguaje en agentes de voz, donde la latencia por turno es el factor critico. Frente a otras cuantizaciones que solo comprimen los expertos enrutados, esta version tambien cuantiza el experto compartido, las proyecciones de Gated DeltaNet y las de atencion dispersa, manteniendo en BF16 la cabeza de salida y los pesos de prediccion multi-token.

El checkpoint ocupa 43,28 GB en safetensors (frente a 113,65 GB del BF16 oficial), lo que permite servirlo en una unica GPU de 48 GB junto a la tabla FP8 de n-gramas de 19,07 GiB. El autor reporta mejoras de hasta un 32,5% en velocidad de decodificacion de un solo flujo y un 18,9% menos de tiempo por turno frente a una cuantizacion alternativa que solo toca los expertos.

Es relevante ahora porque demuestra que cuantizar mas alla de los expertos enrutados en arquitecturas MoE hibridas con atencion lineal produce ganancias medibles de latencia sin degradar de forma significativa la calidad en respuestas cortas, un equilibrio clave para despliegues de voz en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida (Qwen4) con Gated DeltaNet y atencion dispersa |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible (el autor evalua hasta 4K tokens) |
| Tipos de cuantizacion | GPTQ INT4 W4A16, grupo 128; tabla PLE en FP8; cabeza de salida y MTP en BF16 |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (63 shards), compatible con SGLang y Marlin |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token, que combina capas de atencion dispersa con Gated DeltaNet (una variante de atencion lineal con estado recurrente) y prediccion multi-token. Esta cuantizacion conserva esa topologia y solo altera la precision de los pesos: los expertos enrutados (30.720 matrices), el experto compartido (120 proyecciones), Gated DeltaNet (90 proyecciones QKV/Z/output) y la atencion dispersa (40 proyecciones Q/K/V/O) pasan a INT4 GPTQ con grupo 128. Los indexadores de atencion y las compuertas de enrutamiento mantienen su precision original, y las capas INT4 operan con activaciones BF16.

La calibracion se realizo con 256 conversaciones autorales en chino e ingles, con un total de 32.402 tokens. El repositorio incluye la receta completa (datos, ajustes y comandos de reconstruccion) y trazabilidad de procedencia de pesos. La tabla de embeddings n-gram (PLE) se toma directamente de la version FP8 oficial de Qwen (20,48 GB), no se recuantiza.

## Capacidades

- Generacion de texto conversacional en chino e ingles, optimizada para respuestas cortas de un solo turno.
- Razonamiento y decodificacion con prediccion multi-token nativa (pesos MTP conservados en BF16).
- Modo thinking desactivable; el lanzador publicado usa decodificacion greedy con thinking off.
- Integracion con SGLang y kernel Marlin para inferencia de baja latencia.
- Apto como etapa de modelo de lenguaje en pipelines de agentes de voz (tag voice-agent).
- Soporte de contexto medio (evaluado hasta 4K tokens en las mediciones publicadas).
- No se documenta soporte de tool calling, vision ni audio en la informacion disponible.

## Casos de uso

- Agentes de voz en tiempo real: el modelo esta disenado para minimizar el tiempo por turno (218 ms en un turno de 1.575 tokens de prompt mas 16 de salida), lo que encaja en la etapa de generacion de texto de un asistente telefonico o de altavoz inteligente.
- Chat interactivo de un solo usuario: con 133,4 tokens/s en decodificacion sostenida sobre una RTX 6000 Ada, ofrece respuestas fluidas en conversaciones individuales sin necesidad de batching.
- Asistente conversacional en chino e ingles: la calibracion bilingue y el soporte nativo de ambos idiomas lo hacen adecuado para productos con audiencia en esos mercados.
- Despliegue en una unica GPU de 48 GB: al ocupar 43,28 GB e incluir la tabla PLE FP8 residente, permite montar un servicio completo en una sola tarjeta profesional sin infraestructura multi-GPU.
- Prototipado de baja latencia: la receta de reconstruccion publicada permite reproducir y adaptar la cuantizacion a otros dominios o idiomas con conversaciones propias de calibracion.
- Respuestas cortas verificables: el autor reporta 21/32 aciertos exactos en prompts estrictos de respuesta corta, util para tareas de clasificacion conversacional o extraccion breve donde la latencia prima sobre la profundidad.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia reproducible para medir el impacto de cuantizar experto compartido y proyecciones de atencion en modelos MoE hibridos.

## Benchmarks y rendimiento

Mediciones del autor sobre una RTX 6000 Ada de 48 GB, batch size 1, SGLang con FlashAttention 2 y Marlin, comparando con la cuantizacion INT4 de Tech2wild (solo expertos):

| Carga de salida fija | LowLatency | Tech2wild INT4 | Mejora en mediana |
|---|---:|---:|---:|
| Prompt 1.575 tokens, 16 tokens forzados, turno completo | 218,23 ms | 268,97 ms | 18,9% |
| Mismo replay, tiempo hasta el primer token | 112,98 ms | 129,53 ms | 12,8% |
| Prompt 4.095 tokens, 2 tokens forzados, turno completo | 316,52 ms | 351,67 ms | 10,0% |
| Contexto 4K, paso de decodificacion cacheado | 9,56 ms | 11,68 ms | 18,1% |

| Metrica de streaming | LowLatency | Tech2wild INT4 |
|---|---:|---:|
| Ritmo en los primeros 14 intervalos | 133,4 tokens/s | 100,7 tokens/s |
| Ritmo contando los 15 intervalos | 142,53 tokens/s | 107,57 tokens/s |
| Aciertos exactos en 32 prompts estrictos | 21/32 | 17/32 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 43,28 GB de pesos mas la tabla PLE FP8 de 19,07 GiB residente en GPU; el perfil medido se ajusto a una tarjeta de 48 GB.
- GPU recomendadas: RTX 6000 Ada 48 GB (configuracion medida por el autor); tarjetas profesionales de 48 GB o mas.
- No cabe en GPUs de consumo de 24 GB o menos en esta configuracion sin reducir la tabla PLE o aplicar cuantizacion adicional no documentada.
- Despliegue: SGLang con FlashAttention 2 y kernel Marlin (entorno fijado en la guia de runtime del repositorio); el autor advierte que otros motores y GPUs requieren sus propias mediciones.
- Latencia medida: 112,98 ms hasta el primer token y 218,23 ms por turno completo en el caso de 1.575 tokens; 9,56 ms por paso de decodificacion en contexto 4K.
- Throughput de un solo flujo: 133,4 tokens/s en los primeros 14 intervalos entre tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| Twu31 LowLatency INT4 | 56,8B totales, 3B activos | no disponible (evaluado a 4K) | 43,28 GB | Apache 2.0 | Cuantiza expertos, compartido, DeltaNet y atencion dispersa |
| Tech2wild Qwen4 INT4 W4A16 FP8PLE | 56,8B totales, 3B activos | no disponible | 45,72 GB | Apache 2.0 | Solo cuantiza expertos enrutados; mas lento en el replay medido |
| Qwen4-35B-A3B FP8 oficial | 56,8B totales, 3B activos | no disponible | 60,17 GB | Apache 2.0 | Referencia de precision de Qwen |
| Qwen4-35B-A3B BF16 oficial | 56,8B totales, 3B activos | no disponible | 113,65 GB | Apache 2.0 | Maxima fidelidad, requiere mas VRAM |

## Limitaciones y advertencias

- La cuantizacion INT4 introduce perdida de fidelidad: el autor reconoce que la build de solo expertos seguia mas de cerca el BF16 en el conjunto de validacion ampliado, por lo que LowLatency prioriza latencia sobre fidelidad absoluta.
- Solo soporta chino e ingles de forma declarada; el rendimiento en otros idiomas no esta documentado.
- El contexto maximo no se especifica; las mediciones publicadas llegan a 4K tokens, por lo que no hay garantias mas alla de esa longitud.
- El perfil de memoria y contexto esta validado unicamente en una RTX 6000 Ada de 48 GB con SGLang; otros motores o GPUs requieren mediciones propias.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion; la calibracion con solo 32.402 tokens puede no representar dominios especializados.
- No se documentan capacidades de tool calling, vision ni audio pese a la etiqueta voice-agent, que se refiere al uso como etapa de texto en un pipeline de voz.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 y de la tabla PLE FP8 reutilizada.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay validacion independiente de las cifras reportadas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/Twu31/Qwen4-35B-A3B-INT4-W4A16-LowLatency
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Qwen4-35B-A3B FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/tree/4d35041fcd017a5608bd83bb65388757919d029c
- Qwen4-35B-A3B BF16 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Checkpoint de referencia Tech2wild: https://huggingface.co/Tech2wild/Qwen4-35B-A3B-W4A16-FP8PLE/tree/85b7335c4cafaec7bdf5a5c56f86fc90219ca013
- Mediciones de decodificacion: evaluation/lowlatency-comparison.json (en el repositorio)
- Comparacion en conjunto de validacion: evaluation/f-v-tech-heldout.json (en el repositorio)
- Receta de reconstruccion: recipe/README.md (en el repositorio)
- Procedencia de pesos: SOURCE_PROVENANCE.md (en el repositorio)
- Guia de instalacion y ajustes de GPU: inference/README.md (en el repositorio)
