# OscarSantosMu/chess-qwen2.5-3b-legal-grpo-binary

## Resumen

chess-qwen2.5-3b-legal-grpo-binary es un adaptador PEFT LoRA de investigación publicado por OscarSantosMu sobre el modelo base Qwen/Qwen2.5-3B-Instruct. El adaptador está especializado en una tarea muy concreta: la selección de jugadas legales de ajedrez a partir de una posición dada, formulada como una tarea de generación de texto condicionada por el prompt original de la tarea. No se distribuyen los pesos base; el repositorio contiene únicamente los artefactos del adaptador (aproximadamente 0,1 GB).

El entrenamiento combina un ajuste fino supervisado con una etapa de optimización por política (GRPO, según el nombre del modelo) orientada a la legalidad binaria de la jugada producida. El autor reporta tres semillas (42, 43 y 44) con métricas de coincidencia exacta en desarrollo y en un conjunto retenido, además de evaluaciones independientes con Stockfish. La relevancia es acotada: se trata de un artefacto de investigación reproducible, no de un modelo de ajedrez de propósito general ni de un motor de juego.

La licencia es qwen-research, con uso restringido a investigación y evaluación no comercial, requiriendo permiso separado para uso comercial. El modelo no declara idiomas soportados ni una longitud de contexto propia más allá de la del base Qwen2.5-3B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre transformer decoder-only (Qwen2.5-3B-Instruct) |
| Parametros totales | No disponible (el adaptador LoRA no declara recuento; el base tiene 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (other); solo investigación/evaluación no comercial |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se carga con PEFT sobre Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 3B parámetros. El adaptador no incluye los pesos base: el repositorio contiene únicamente los tensores del adaptador y ficheros de resultados (`results.json`) con registros de evaluación y el SHA-256 de los pesos. El autor indica que se debe usar el prompt y el tokenizer originales de la tarea, y que la carpeta raíz del adaptador corresponde a la semilla por defecto configurada.

El entrenamiento se enmarca en el experimento e013, con tres semillas (42, 43, 44). El nombre del modelo sugiere una etapa de GRPO con recompensa binaria de legalidad, aunque la model card no detalla la composición del dataset, el número de tokens de entrenamiento ni la configuración exacta de RLHF/GRPO. El dataset asociado se referencia como `chess-move-selection-lichess` (publicado condicionalmente). Las métricas de desarrollo se presentan como selección de modelo bajo un protocolo congelado, y las de held-out como comprobación final.

## Capacidades

- Selección de jugadas de ajedrez: genera una jugada a partir de una posición, con una tasa de legalidad reportada del 100,00% en held-out para las tres semillas.
- Formato UCI: la métrica held-out UCI alcanza el 100,00% en las tres semillas, lo que indica que las jugadas producidas se emiten en notación UCI.
- Generación de texto conversacional: heredada del base Qwen2.5-3B-Instruct (pipeline text-generation, tag conversational).
- Razonamiento de ajedrez limitado: la coincidencia exacta con la jugada de referencia es baja (14,80%-15,70% en held-out), por lo que la capacidad de elegir la jugada óptima es limitada.
- Tool calling / function calling: no disponible en la informacion proporcionada para el adaptador.
- Soporte de agentes y multi-step reasoning: no disponible; el adaptador está orientado a una única predicción de jugada.
- Capacidades multilingües: no disponibles; no se declaran idiomas.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación reproducible en selección de jugadas: el adaptador sirve como punto de partida para estudiar cómo el ajuste fino con recompensa de legalidad afecta a la tasa de jugadas legales en un LLM pequeño, usando las tres semillas y sus métricas reportadas.
- Evaluación de legalidad en pipelines de ajedrez: se puede integrar como generador de candidatos cuya legalidad se verifica después con una librería como python-chess, aprovechando el 100% de legalidad reportado en held-out.
- Generación de candidatos para búsqueda: las jugadas legales generadas pueden alimentar un motor de búsqueda (por ejemplo, Stockfish) como generador de movimientos candidatos, aunque la calidad medida con Stockfish es limitada (quality_all 0,7583, pérdida media de 307,2 centipeones).
- Estudio de GRPO con recompensas binarias: el artefacto permite analizar la varianza entre semillas (desviación de 0,52 pp en held-out) en un escenario de recompensa binaria simple.
- Docencia y experimentación con PEFT: sirve como ejemplo práctico de carga de adaptadores LoRA con PEFT sobre un base de 3B en hardware modesto.
- Comparación de protocolos de evaluación: útil para contrastar métricas de desarrollo frente a held-out y métricas de motor independientes en tareas de ajedrez.

## Benchmarks y rendimiento

| Experimento | Semilla | Exact match desarrollo | Exact match held-out | Legal held-out | UCI held-out | Stockfish quality_all | Pérdida media CP (legal finito) |
|---|---:|---:|---:|---:|---:|---:|---:|
| e013 | 42 | 16,45% | 14,80% | 100,00% | 100,00% | 0,7583 (n=2000) | 307,2 (n=1831) |
| e013 | 43 | 16,55% | 14,80% | 100,00% | 100,00% | — | — |
| e013 | 44 | 16,65% | 15,70% | 100,00% | 100,00% | — | — |

Media ± desviación típica muestral en desarrollo (3 semillas): 16,55% ± 0,10 pp. Media ± desviación típica muestral en held-out (3 semillas): 15,10% ± 0,52 pp. Las métricas de Stockfish son búsquedas de raíz de un solo movimiento (Stockfish 19, 10.000 nodos), no fuerza de juego completa ni Elo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del base Qwen2.5-3B-Instruct y de la cuantización elegida. Como referencia, un modelo de 3B en fp16 requiere del orden de 6-7 GB de VRAM para pesos, más overhead de contexto.
- GPU recomendadas: no disponible en la informacion proporcionada. El tamaño del base (3B) permite su uso en GPUs de consumo con suficiente VRAM.
- ¿Cabe en GPU de consumo? No disponible en la informacion proporcionada; el base de 3B es compatible con GPUs de consumo de gama media-alta en cuantizaciones reducidas, pero el adaptador no declara configuraciones probadas.
- Opciones de despliegue: carga con PEFT sobre el base (según indica la model card); no se declaran opciones como vLLM, llama.cpp, Ollama o TGI para el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chess-qwen2.5-3b-legal-grpo-binary | Adaptador sobre 3B | No disponible | Selección de jugada legal | qwen-research (no comercial) | Hugging Face (adaptador) |
| Qwen/Qwen2.5-3B-Instruct | 3B | No disponible en esta ficha | Generación de texto general | qwen-research | Hugging Face (base) |
| Motores de ajedrez clásicos (p. ej. Stockfish) | No aplica | No aplica | Búsqueda y evaluación de jugadas | GPL (Stockfish) | Distribución estándar |

No se dispone de comparativas con otros adaptadores de ajedrez en la información proporcionada.

## Limitaciones y advertencias

- La coincidencia exacta con la jugada de referencia es baja (14,80%-15,70% en held-out), por lo que la calidad de la jugada elegida no está garantizada.
- La legalidad reportada es del 100% en held-out, pero la model card advierte que la legalidad y la optimalidad no están garantizadas en general.
- La métrica de Stockfish (quality_all 0,7583; pérdida media de 307,2 centipeones) es un proxy de búsqueda de raíz de un solo movimiento y no establece Elo ni fuerza de juego completa.
- Las estadísticas condicionales de centipeones excluyen predicciones ilegales y de mate.
- No se declaran idiomas soportados ni sesgos conocidos; el adaptador está orientado a una tarea específica de ajedrez.
- Licencia qwen-research: uso no comercial únicamente; el uso comercial requiere permiso separado. Los pesos del adaptador son artefactos de investigación modificados, no una versión oficial upstream.
- El repositorio no incluye los pesos base; es necesario descargar Qwen/Qwen2.5-3B-Instruct por separado y respetar su licencia.
- Riesgo de alucinación en la generación de jugadas fuera de la distribución de entrenamiento; se recomienda validación con una librería de reglas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OscarSantosMu/chess-qwen2.5-3b-legal-grpo-binary
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset referenciado: https://huggingface.co/datasets/OscarSantosMu/chess-move-selection-lichess
- Licencia: LICENSE y licenses/ en el repositorio del modelo
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada
