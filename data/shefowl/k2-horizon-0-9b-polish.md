# shefowl/K2-Horizon-0.9B-Polish

## Resumen

K2-Horizon-0.9B Polish es una adaptación al polaco del modelo compacto de razonamiento IFM/K2-Horizon-0.9B, desarrollada por el usuario independiente shefowl. El modelo base, entrenado originalmente en inglés y chino, se ha sometido a un proceso de extensión de vocabulario (8.000 tokens polacos), preentrenamiento continuado con 100 millones de tokens y dos fases de ajuste supervisado (SFT). No es un modelo oficial de IFM ni está afiliado a la organización.

La relevancia de esta ficha radica en que documenta un caso práctico de adaptación lingüística de un modelo pequeño (1.102 millones de parámetros reales según safetensors) a un idioma no cubierto originalmente. El autor reporta que el texto polaco consume un 44% menos de tokens tras la extensión del tokenizador (FLORES-200: 229,6 → 128,1 tokens por pasaje), lo que se traduce en generación más rápida y mayor aprovechamiento de la ventana de contexto.

El modelo se distribuye con licencia Apache 2.0, soporta polaco e inglés, y está pensado para experimentación e investigación más que para producción exigente, dado su tamaño reducido y las limitaciones documentadas por el propio autor (bucles de generación en aproximadamente un tercio de las respuestas con decodificación greedy, errores gramaticales y baja fidelidad factual).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (k2_horizon, código remoto del modelo base); no se detalla si es denso o MoE |
| Parametros totales | 1.102.861.824 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q8_0 a Q4_K_M, con importance matrix polaca); bfloat16 en transformers |
| Idiomas soportados | Polaco (pl), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de IFM/K2-Horizon-0.9B, un modelo de razonamiento compacto entrenado en inglés y chino, y utiliza su código remoto (requiere `trust_remote_code=True`). La adaptación al polaco se articula en tres fases: primero, una extensión del vocabulario BPE con 8.000 merges continuados sobre texto polaco (tokens por palabra en FLORES polaco: 3,27 → 1,82); los nuevos embeddings de entrada se inicializaron alineando estados ocultos con la tokenización antigua, y las nuevas filas de salida se precalentaron con el cuerpo congelado antes del preentrenamiento continuado. Segundo, un preentrenamiento continuado con 100 millones de tokens (FineWeb-2 Polish + FineWeb-Edu English), con LR 2e-5 para el modelo y 1e-4 para las filas nuevas, 65.000 tokens por paso. Tercero, SFT de 2 épocas con LR 1e-5 sobre datos sintéticos juzgados y pares de corrección, seguido de una ronda adicional de SFT (1 época, LR 5e-6) sobre 2.972 respuestas propias corregidas con ediciones mínimas por Mistral Large más 1.500 filas de replay.

El autor documenta que, a igualdad de cómputo, la extensión de vocabulario igualó a una ejecución de control con el tokenizador original en FLORES polaco: la ganancia es de longitud (menos tokens), no de calidad. El SFT redujo los bucles del 66% al 28% y elevó las puntuaciones de tarea de 2,15 a 3,19 en respuestas sin bucles. La autocorrección aportó menos de lo esperado en este tamaño: −0,24 errores por 100 palabras (intervalo del 95%: −0,53 a +0,04) en las 280 peticiones donde ambas versiones respondieron sin bucles.

## Capacidades

- Generación de texto conversacional en polaco e inglés, con modo de razonamiento configurable (`reasoning_effort="low"` en entrenamiento y evaluación).
- Escritura cotidiana: mensajes, correos y textos breves, evaluados sobre 454 peticiones de escritura diaria.
- Razonamiento de un solo paso con presupuesto bajo; el modelo base es de tipo razonamiento, pero esta adaptación se ha ajustado con esfuerzo de razonamiento bajo.
- Comprensión y generación en polaco con tokenizador optimizado (menos tokens por palabra).
- Capacidad limitada como corrector de texto: corrige el 25% de errores de carácter en erratas sintéticas, pero empeora ligeramente los errores reales de modelo (−6,5%) y copia la mitad de las entradas sin cambios.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Generación de textos cotidianos en polaco: el modelo está ajustado sobre 454 peticiones de escritura diaria y puede redactar mensajes, notas y correos breves; su ventana de contexto aprovecha mejor el espacio gracias a la reducción del 44% en tokens por pasaje.
- Experimentación académica en adaptación lingüística: sirve como caso reproducible de extensión de vocabulario y preentrenamiento continuado sobre un modelo de 1.1B, útil para investigar transferencia entre idiomas con presupuesto reducido.
- Prototipado rápido en local: al caber en GPU de consumo en cuantización GGUF Q4_K_M, permite iterar en entornos sin infraestructura dedicada.
- Evaluación comparativa de modelos pequeños en polaco: el autor publica el conjunto polish-writing-eval y resultados frente a Ministral 3B, Aion-1.0-Instruct-2.3B-Polish y Dory1.0-4B-Polish, lo que facilita replicar comparaciones.
- Generación de datos sintéticos en polaco para otros pipelines: puede producir borradores que después se filtran o corrigen con un modelo mayor, como hizo el propio autor con Mistral Large.
- Docencia y demostraciones de fine-tuning: el recipe documentado (CPT + SFT + autocorrección) es un ejemplo didáctico de un pipeline completo de adaptación de idioma.
- Asistente conversacional de baja latencia en polaco: la reducción de tokens por palabra y el tamaño de 1.1B permiten respuestas rápidas en hardware modesto, aceptando las limitaciones de calidad documentadas.

## Benchmarks y rendimiento

Resultados en polish-writing-eval (454 peticiones de escritura cotidiana, decodificación greedy, juez Mistral Large, diciembre de 2026). Menos errores es mejor; los errores se dan sobre todas las respuestas y sobre las respuestas sin bucles.

| Modelo | Errores / 100 palabras (todas) | Errores / 100 palabras (sin bucles) | Fluidez 1–5 | Tarea 1–5 | Bucles |
|:--|--:|--:|--:|--:|--:|
| Ministral 3B | 1,26 | 1,25 | 3,85 | 4,02 | 5% |
| Aion-1.0-Instruct-2.3B-Polish | 1,18 | 1,47 | 3,65 | 3,24 | 29% |
| Dory1.0-4B-Polish | 1,63 | 1,90 | 3,70 | 3,72 | 18% |
| **Este modelo (0,9B)** | **1,18** | **1,98** | 3,16 | 2,83 | 31% |
| K2-Horizon-0.9B original | 2,10 | 4,53 | 1,84 | 1,38 | 57% |

FLORES-200 devtest, nats por pasaje (menos es mejor): polaco 588 → 421, inglés 289 → 300, alemán 394 → 464, checo 611 → 866.

Progresión del recipe (errores / 100 palabras sin bucles, bucles):

| Paso | Errores / 100 palabras (sin bucles) | Bucles |
|:--|--:|--:|
| Original | 4,53 | 57% |
| +8k tokens polacos, CPT 100M tokens | 2,27 | 66% |
| SFT | 2,38 | 28% |
| + SFT sobre respuestas propias corregidas | 1,98 | 31% |

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 1.102 millones de parámetros ocupan aproximadamente 2,2 GB de pesos, más overhead de activaciones y caché KV; en GGUF Q4_K_M, alrededor de 0,7–0,8 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bfloat16; para cuantizaciones GGUF basta con GPU integrada o CPU.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU mediante llama.cpp.
- Opciones de despliegue: transformers (probado con transformers 5.23; con 5.25 el código remoto produce basura en la caché KV, aunque `use_cache=False` funciona con lentitud), llama.cpp mainline con los GGUF publicados, y presumiblemente Ollama o vLLM a partir de los GGUF, aunque no se confirma en la información.
- Latencia y throughput estimados: no disponibles; el autor solo indica que la reducción de tokens hace la generación más rápida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Errores / 100 palabras (todas) | Tarea 1–5 | Licencia | Disponibilidad |
|:--|:--|:--|--:|--:|:--|:--|
| K2-Horizon-0.9B Polish | 1,1B | no disponible | 1,18 | 2,83 | Apache 2.0 | Hugging Face |
| Ministral 3B | 3B | no disponible | 1,26 | 4,02 | no disponible | Hugging Face |
| Aion-1.0-Instruct-2.3B-Polish | 2,3B | no disponible | 1,18 | 3,24 | no disponible | Hugging Face |
| Dory1.0-4B-Polish | 4B | no disponible | 1,63 | 3,72 | no disponible | Hugging Face |

El modelo destaca en tasa de errores por palabra pese a ser el más pequeño de la comparativa, pero queda por detrás en fluidez, seguimiento de instrucciones y tasa de bucles frente a alternativas de mayor tamaño.

## Limitaciones y advertencias

- Bucles en aproximadamente una de cada tres respuestas con decodificación greedy; se recomienda mantener `max_new_tokens` moderado.
- Errores gramaticales en torno a una palabra de cada 50 en respuestas sin bucles.
- Sigue instrucciones peor que modelos mayores (puntuación de tarea 2,83 sobre 5).
- Degrada otros idiomas: el alemán empeora y el checo especialmente, porque los nuevos tokens polacos también se activan sobre texto checo (nats por pasaje en checo: 611 → 866).
- Los hechos son débiles, como es esperable en este tamaño; riesgo alto de alucinación factual.
- Solo se ha entrenado y evaluado con esfuerzo de razonamiento bajo; otros ajustes no están validados.
- No funciona como corrector de texto: copia la mitad de las entradas sin cambios y empeora los errores reales de modelo.
- Incompatibilidad conocida con transformers 5.25 en la caché KV del código remoto; usar 5.23 o `use_cache=False`.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el código remoto deben verificarse por separado; el autor declara que es una adaptación no oficial y no afiliada a IFM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shefowl/K2-Horizon-0.9B-Polish
- GGUF: https://huggingface.co/shefowl/K2-Horizon-0.9B-Polish-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-0.9B
- Dataset polish-sft-synthetic: https://huggingface.co/datasets/shefowl/polish-sft-synthetic
- Dataset polish-writing-eval: https://huggingface.co/datasets/shefowl/polish-writing-eval
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Modelo comparativo Aion-1.0-Instruct-2.3B-Polish: https://huggingface.co/shefowl/Aion-1.0-Instruct-2.3B-Polish
- Modelo comparativo Dory1.0-4B-Polish: https://huggingface.co/shefowl/Dory1.0-4B-Polish
