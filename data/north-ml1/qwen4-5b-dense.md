# North-ML1/Qwen4-5B-Dense

## Resumen

Qwen4-5B-Dense es un derivado no oficial de Qwen/Qwen4-35B-A3B, publicado por el usuario North-ML1 en Hugging Face bajo licencia Apache-2.0. No lo ha desarrollado el equipo de Qwen ni cuenta con su respaldo: se trata de una conversión estructural de un modelo MoE de 56,8B parámetros almacenados en un modelo denso de 5,07B parámetros, mediante poda de expertos y eliminación del enrutamiento disperso, sin entrenamiento adicional más allá de un ajuste fino de reparación de 1,9M tokens.

El proceso parte de un transformer híbrido de 40 capas (30 Gated-DeltaNet y 10 de atención indexada, con hyper-connections de 4 flujos) que contiene 256 expertos enrutados por capa, de los cuales se conservan los 16 de mayor masa de enrutamiento. La tabla de embeddings de n-gramas hasheada se reduce de 20,5B a 0,25B parámetros, y se eliminan la torre de visión y la cabeza MTP. El resultado es un modelo solo de texto, en bf16, con 4,82B parámetros computados por token más 0,25B de tabla de búsqueda.

Es relevante ahora como caso de estudio de compresión extrema de MoE, no como modelo de producción: el propio autor lo describe como "weak model". El ajuste de reparación consigue que respete el formato de chat, pero el modelo falla en hechos simples y aritmética, y su perplejidad en dominio web es 3,6 veces peor que la del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (30 capas Gated-DeltaNet + 10 de atención indexada, hyper-connections de 4 flujos), convertido de MoE a denso |
| Parámetros totales | 5.064.914.083 (4,82B computados por token + 0,25B tabla de n-gramas) |
| Parámetros activos | No aplica (modelo denso tras la conversión; el base tenía ~3B activos de 56,8B almacenados) |
| Longitud de contexto | No disponible en la información proporcionada (el fine-tune usó secuencias de 2048 tokens) |
| Tipos de cuantización | No disponible (pesos publicados en bf16; compatible con cuantización estándar vía transformers) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers, arquitectura nativa `qwen4_moe` en transformers >= 5.26) |

## Arquitectura y entrenamiento

La arquitectura de partida es un MoE híbrido de 40 capas con 256 expertos enrutados por capa (8 activos) más un experto compartido, una tabla de embeddings de n-gramas hasheada con inyección en la capa 2 (PLE), una cabeza MTP y una torre de visión. La conversión consta de cuatro pasos: calibración con 48 secuencias de 1024 tokens (mezcla de web, chat, razonamiento y código) registrando la masa de enrutamiento por experto; poda conservando los 16 expertos de mayor masa por capa (que en el original solo acumulan el 20-28% de la masa de enrutamiento, principal fuente de pérdida de calidad); conversión a denso con `num_experts_per_tok = num_experts = 16`, de modo que todos los expertos conservados se ejecutan en cada token con un gate softmax; y reducción de la tabla de n-gramas de 10M a 120k buckets por cabeza hash, rellenando cada bucket nuevo con la fila del n-grama más frecuente que cae en él (calculado sobre 6M tokens separados de calibración y evaluación). Se eliminan la torre de visión y la cabeza MTP.

El ajuste de reparación entrena 4,05B parámetros (todo excepto embeddings y LM head) durante 29 pasos, 1,9M tokens, unos 20 minutos en una H100, con pesos maestros en fp32, autocast bf16, AdamW de 8 bits, learning rate 5e-5, warmup de 10 pasos y decaimiento lineal en el último 30% del tiempo. La mezcla de datos es 35% ultrachat_200k, 35% OpenThoughts-114k, 20% fineweb-edu y 10% CodeAlpaca, con pérdida de next-token estándar. No hay RLHF ni DPO.

## Capacidades

- Generación de texto conversacional: responde en el formato de chat correcto tras el ajuste de reparación (antes de él no seguía la plantilla en absoluto).
- Razonamiento y código: cobertura superficial de plantillas de razonamiento y código aprendidas del dataset de reparación, sin capacidad real demostrada.
- Multilingüe: no disponible; no se documentan idiomas soportados.
- Tool calling / function calling: no disponible; no se menciona soporte.
- Agentes y razonamiento multi-paso: no disponible; sin evidencia de capacidad agéntica.
- Capacidades especiales: ninguna documentada. Es un modelo solo de texto (se eliminaron visión y MTP). No se confirma modo thinking pese a que las muestras del autor incluyen etiquetas think.

## Casos de uso

- Estudio de técnicas de poda de MoE: sirve como referencia reproducible de un pipeline de calibración, poda de expertos y conversión a denso, con los scripts y artefactos descritos en la model card.
- Investigación sobre colapso de conocimiento en compresión extrema: permite medir cuánta capacidad se pierde al conservar solo 16 de 256 expertos por capa (perplejidad web de 33,3 frente a 9,2 del original).
- Experimentos de reducción de tablas de embeddings hasheadas: el método de relleno de buckets por n-grama más frecuente (PPL 39,0 frente a 43,2 del promedio ponderado) es replicable en otros modelos con PLE.
- Docencia y divulgación: ejemplo didáctico de por qué un fine-tune corto de formato no restaura conocimiento, útil para explicar la diferencia entre ajuste de plantilla y capacidad real.
- Pruebas de infraestructura de inferencia: modelo pequeño (5B) y denso que cabe en GPUs de consumo, útil para validar pipelines de transformers >= 5.26 con arquitectura `qwen4_moe` nativa.
- Baseline negativo en evaluaciones: referencia de un modelo que responde con formato correcto pero contenido incorrecto, para calibrar detectores de alucinación y de calidad factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor proporciona únicamente perplejidad en un conjunto held-out de 24 secuencias de 1024 tokens, sin entrenamiento:

| Variante | Parámetros | PPL | Web | Chat | Razonamiento | Código |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 56,8B almacenados, ~3B activos | 8,72 | 9,19 | 5,83 | 3,63 | 29,79 |
| 16 expertos + tabla completa 20,5B | 25,3B | 30,48 | 95,56 | 29,50 | 12,25 | 24,98 |
| Este modelo (16 expertos + tabla 0,25B) | 5,07B | 39,00 | 157,95 | 41,00 | 13,07 | 27,32 |
| 16 expertos, sin tabla de n-gramas | 4,82B | 138,2 | 514,6 | 199,6 | 40,2 | 88,5 |
| 32 expertos + tabla completa (no publicado) | 27,3B | 16,46 | 48,02 | 13,27 | 7,73 | 14,89 |

Tras la reparación, la tabla de perplejidad del autor es: overall 7,52, web 33,27, chat 7,50, razonamiento 3,17, código 4,03. El propio autor advierte que las columnas de chat, razonamiento y código proceden de los mismos datasets y formatos que los datos de reparación, por lo que reflejan ajuste de formato, no capacidad. La columna web es la más fiable: 33,3 frente a 9,2 del original (3,6 veces peor).

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, unos 10-11 GB para los pesos (5,07B parámetros) más overhead de activaciones y caché KV; en cuantización de 8 bits, unos 5-6 GB; en 4 bits, unos 3-4 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 12 GB de VRAM para bf16 (RTX 3060 12GB, RTX 4070, RTX 4080, RTX 4090, A10, L4); A100 o H100 para despliegue de mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12GB o superiores en bf16, y en GPUs de 6-8 GB con cuantización de 4 bits.
- Opciones de despliegue: transformers >= 5.26 con arquitectura `qwen4_moe` nativa (sin código remoto). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; al ser una arquitectura híbrida con Gated-DeltaNet y tabla de n-gramas, el soporte en esos motores no está garantizado.
- Latencia y throughput: no disponibles. El autor solo reporta el coste del fine-tune (29 pasos, ~20 minutos en una H100).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | PPL web (held-out) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-5B-Dense (este) | 5,07B (denso) | no disponible | 33,27 | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 56,8B almacenados, ~3B activos | no disponible | 9,19 | Apache-2.0 | Hugging Face |
| Variante 16 expertos + tabla completa | 25,3B | no disponible | 95,56 | Apache-2.0 | No publicada |
| Variante 32 expertos + tabla completa | 27,3B | no disponible | 48,02 | Apache-2.0 | No publicada |

No se dispone de datos de benchmarks estándar ni de otros modelos de la misma categoría (modelos densos de ~5B) en la información proporcionada, por lo que la comparación se limita a las variantes del propio linaje.

## Limitaciones y advertencias

- Modelo débil por diseño: el autor lo califica explícitamente como "weak model"; falla en hechos simples y aritmética (responde que Francia es la capital de Francia y que 3 + 5 = 10).
- Pérdida masiva de conocimiento: los 240 expertos eliminados por capa contenían la mayor parte del conocimiento del modelo base; los 16 conservados solo acumulaban el 20-28% de la masa de enrutamiento.
- Métricas engañosas: las perplejidades de chat, razonamiento y código reflejan ajuste de plantilla, no capacidad; solo la columna web es indicativa del rendimiento real.
- No apto para producción: sin benchmarks estándar, sin evaluación de sesgos, sin pruebas de seguridad y con muestras cualitativas incorrectas.
- Riesgo elevado de alucinación: el formato de chat correcto puede enmascarar contenido factual erróneo.
- Solo texto: se eliminaron la torre de visión y la cabeza MTP del modelo base.
- Idiomas no documentados: no se especifica cobertura multilingüe.
- Dependencia de versión: requiere transformers >= 5.26; el soporte en motores de inferencia alternativos (vLLM, llama.cpp, TGI) no está documentado.
- Licencia Apache-2.0: permite uso comercial, pero al ser un derivado no oficial sin evaluación de calidad, su uso comercial no está recomendado.
- Tokenizador de compatibilidad: usa el tokenizador Jinja de compatibilidad del modelo base, no el tokenizador tiktoken original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/North-ML1/Qwen4-5B-Dense
- Rama sin reparar: https://huggingface.co/North-ML1/Qwen4-5B-Dense/tree/unhealed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- IDs de expertos conservados: `unmoe_kept_experts.json` (incluido en el repositorio del modelo)
