# Tdamre/LoopForge-1B

## Resumen

LoopForge-1B es una familia de checkpoints de modelos de lenguaje de tipo transformer entrenados desde cero por el desarrollador independiente Tdamre (usuario `adybag14-cyber` en GitHub), publicados bajo licencia Apache 2.0. El repositorio incluye tanto un modelo denso de 1.005B parámetros como variantes "looped" (depth-recurrent) de 203,2M y 329M parámetros únicos que reutilizan el mismo bloque de capas varias veces, una técnica que busca aumentar la profundidad efectiva sin incrementar el número de parámetros.

La relevancia del proyecto no reside en su rendimiento absoluto, sino en su metodología de entrenamiento: todos los checkpoints se entrenaron íntegramente en una única NVIDIA RTX 4090 de 24 GB, empleando un optimizador Split-FP32 (Kahan) sobre Muon y AdamW que permite mantener pesos y gradientes en bfloat16 sin perder precisión en las actualizaciones de baja magnitud. El checkpoint principal, `champion-v2-dense-1b`, se entrenó sobre 413,4M tokens de datos abiertos (FineWeb-Edu, Cosmopedia-v2 y FineMath) en unas 8 horas.

El modelo está orientado exclusivamente a inglés, con una arquitectura de 20 capas densas (variante flagship) y soporte únicamente para generación de texto. No se han publicado datos sobre longitud de contexto, tool calling ni capacidades multimodales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con bloque `ChronoBlock` (variante flagship: 20 capas densas × 1); variantes looped: `5 core × 5 loops` (25L) y `10 core × 3 loops` (30L) |
| Parámetros totales | 1.005B (flagship denso); 203,2M únicos / 706,6M efectivos (200M×5); 329,0M únicos / 832,5M efectivos (330M×3) |
| Parámetros activos | No aplica (no es MoE; el cómputo efectivo en variantes looped equivale al de la profundidad total tras el bucle) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (solo se publican pesos en bfloat16 Safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (bfloat16) |
| Tamaño del repo | 5,5 GB |
| Dataset de entrenamiento | FineWeb-Edu, Cosmopedia-v2, FineMath |
| Optimizador | Muon + AdamW con Split-FP32 (Kahan) |

## Arquitectura y entrenamiento

El modelo flagship es un transformer denso de 20 capas (`ChronoBlock`) con 1.005B parámetros. Las variantes looped aplican recurrencia en profundidad: un núcleo de 5 o 10 capas se ejecuta 5 o 3 veces respectivamente, alcanzando 25 o 30 capas efectivas con un número mucho menor de parámetros únicos. Esta técnica (depth-recurrent / looped transformer) permite desacoplar la profundidad computacional del recuento de parámetros.

El entrenamiento se realizó en una sola RTX 4090 (24 GB) con un currículo de tres etapas sobre 413,4M tokens sin repetición: una fase estable WSD (288,9M tokens, mezcla 71% FineWeb-Edu / 20% Cosmopedia-v2 / 9% FineMath-3plus), una fase de mid-training STEM/textbook (81,9M tokens, 23% FineWeb-Edu score ≥4.0 / 50% Cosmopedia-v2 / 27% FineMath) y un cooldown coseno final (42,6M tokens, mezcla 70/20/10). La innovación técnica central es el optimizador Split-FP32 (Kahan): mantiene pesos y gradientes en bfloat16 nativo (alcanzando 15.600–16.400 tok/s en 17,49 GB de VRAM sin activation checkpointing) pero almacena un buffer residual de 16 bits dentro de Muon y AdamW para que las actualizaciones pequeñas del tail coseno (2e-5) conserven precisión de mantisa de 15 bits en lugar de desvanecerse a cero. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en inglés: continuación de prompts, redacción de prosa expositiva y textos de estilo enciclopédico o educativo.
- Razonamiento básico de sentido común y conocimiento factual de nivel medio, medido en HellaSwag, ARC y OpenBookQA.
- Razonamiento matemático elemental, favorecido por la inclusión de FineMath en el currículo.
- Comprensión lectora de pasajes cortos (OpenBookQA, ARC).
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- Sin capacidades multimodales (visión, audio) ni modo "thinking" explícito.
- Multilingüismo: únicamente inglés.

## Casos de uso

- Generación de texto educativo de dominio público: el modelo se entrenó mayoritariamente con FineWeb-Edu y Cosmopedia-v2, por lo que es adecuado para redactar explicaciones divulgativas, resúmenes de conceptos científicos y material de estudio en inglés.
- Prototipado e investigación en arquitecturas looped: las variantes `200M×5` y `330M×3` permiten estudiar el efecto de la recurrencia en profundidad y el escalado en tiempo de test (test-time loop scaling) sin necesidad de hardware de gama alta.
- Experimentos de entrenamiento en hardware de consumo: el proyecto sirve como referencia reproducible para entrenar modelos de ~1B en una única RTX 4090, con código, trainer y recetas publicados.
- Generación de problemas y soluciones matemáticas básicas: la presencia de FineMath en las tres etapas del currículo lo hace útil para tareas de aritmética y álgebra elemental en inglés.
- Fine-tuning ligero sobre dominio específico: al ser un modelo de 1B con licencia Apache 2.0 y pesos en bfloat16, se puede ajustar en una GPU de 24 GB para tareas concretas de clasificación o generación.
- Evaluación comparativa de optimizadores de bajo rango: el Split-FP32 Kahan y el uso de Muon lo convierten en un banco de pruebas para investigar estabilidad numérica en entrenamiento bf16.
- Generación de texto en pipelines de CI para pruebas: su tamaño reducido (2,01 GB en bf16) permite incluirlo en tests automáticos de pipelines de generación sin coste elevado.

## Benchmarks y rendimiento

Datos publicados por el autor para el checkpoint flagship `champion-v2-dense-1b` (v2.0.0):

| Benchmark | Resultado |
|---|---|
| FineWeb-Edu Val PPL | 27,07 (26,53 en subconjunto de 131K) |
| WikiText-103 Test PPL | 48,22 |
| HellaSwag (200 / 500 norm) | 41,5% / 39,0% |
| ARC-Easy (200 / 500 raw) | 55,5% / 55,0% (42,6% norm) |
| ARC-Challenge | 28,4% |
| OpenBookQA | 30,6% |

Comparativa interna entre checkpoints del mismo repositorio:

| Checkpoint | Tokens | FineWeb Val PPL | WikiText-103 PPL | HellaSwag (200) |
|---|---|---|---|---|
| `champion-v2-dense-1b` | 413,4M | 27,07 | 48,22 | 41,5% |
| `champion-1b-chrono-200m-x5` | 28,2M | 66,58 | 156,17 | 34,0% |
| `arena-chrono-200m-x5` | 7,7M | 136,96 | 704,46 | 30,0% |
| `arena-chrono-330m-x3` | 6,6M | 156,78 | 824,56 | 28,5% |
| `arena-dense-1b` | 5,1M | 180,09 | 951,30 | 29,0% |

No se han publicado comparaciones con modelos externos de la misma categoría en la información disponible.

## Requisitos de hardware

- VRAM para inferencia del flagship (1.005B en bfloat16): aproximadamente 2,0 GB de pesos más overhead de activaciones y KV cache; holgadamente por debajo de 8 GB en la práctica.
- VRAM para entrenamiento del flagship: 17,49 GB sin activation checkpointing, según el autor, en una RTX 4090 de 24 GB.
- GPU recomendadas: RTX 4090 (entrenamiento y inferencia), cualquier GPU consumer con ≥8 GB para inferencia (RTX 3060, 3070, 4060, etc.), A100/H100 para inferencia a gran escala.
- Cabe en GPU consumer: sí, todas las variantes (flagship 2,01 GB, looped 406,3 MB y 658,0 MB en bf16).
- Opciones de despliegue: el autor proporciona una app de escritorio nativa en C (`LoopForge1B.exe`) y una librería Python propia (`loopforge`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput de entrenamiento reportado: 15.600–16.400 tok/s en RTX 4090 con Split-FP32. No se publica latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LoopForge-1B (flagship) | 1.005B denso | No disponible | Apache 2.0 | Hugging Face + GitHub | Entrenado en 1× RTX 4090, 413,4M tokens |
| LoopForge-1B (200M×5) | 203,2M únicos / 706,6M efectivos | No disponible | Apache 2.0 | Hugging Face | Variante looped compacta |
| Modelos comparables de ~1B | No disponible | No disponible | No disponible | No disponible | No se han identificado alternativas comparables en la información proporcionada |

No se dispone de datos de benchmarks de modelos externos en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Volumen de entrenamiento muy reducido (413,4M tokens) en comparación con modelos de 1B de referencia, lo que limita el conocimiento factual y aumenta el riesgo de alucinación.
- Resultados de benchmarks modestos: HellaSwag 41,5%, ARC-Challenge 28,4% y OpenBookQA 30,6%, propios de un modelo de escala pequeña y cómputo limitado.
- Longitud de contexto no documentada; no se debe asumir soporte para ventanas largas.
- Sin soporte documentado de tool calling, agentes ni modos de razonamiento extendido.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación externa.
- El autor publica los resultados de benchmarks sin comparación con líneas base externas; conviene tratarlos con cautela.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y la calidad limitada del modelo desaconsejan su uso en producción sin evaluación previa.
- El soporte de despliegue se limita a la librería propia y a una app de escritorio en C; no hay integración con ecosistemas estándar como vLLM u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/Tdamre/LoopForge-1B
- Repositorio GitHub (código, trainer y GUI): https://github.com/adybag14-cyber/loopforge-1b
- Informe de benchmarks (`benchmarks/results.json`): incluido en el repositorio de Hugging Face
- Checksums (`SHA256SUMS`): incluido en el repositorio de Hugging Face
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset SmolLM Corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
