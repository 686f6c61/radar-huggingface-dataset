# OscarSantosMu/chess-qwen2.5-3b-legal-csft-8ep

## Resumen

chess-qwen2.5-3b-legal-csft-8ep es un adaptador LoRA de investigación publicado por el usuario OscarSantosMu sobre el modelo base Qwen/Qwen2.5-3B-Instruct. No se trata de un modelo completo, sino de pesos PEFT (aproximadamente 0,1 GB) que deben cargarse junto con el modelo base original de Qwen. Su propósito es la selección de jugadas de ajedrez a partir de posiciones, con especial énfasis en la legalidad de la jugada generada.

El adaptador se entrenó mediante un proceso de ajuste supervisado (CSFT, presumiblemente "chess supervised fine-tuning") sobre un dataset derivado de partidas de Lichess, con tres semillas distintas (42, 43 y 44) para evaluar estabilidad. La métrica principal es el exact match frente a la jugada de referencia, con una tasa de legalidad del 100 % en el conjunto held-out, lo que indica que el modelo rara vez genera jugadas ilegales.

Es relevante ahora como ejemplo de adaptación de un LLM pequeño (3B parámetros) a un dominio estructurado y verificable como el ajedrez, donde la legalidad es comprobable programáticamente. Su licencia qwen-research restringe el uso a investigación y evaluación no comercial, y su disponibilidad es muy limitada (4 descargas, 0 likes en el momento de la consulta).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parámetros totales | no disponible (adaptador de ~0,1 GB; el modelo base tiene 3B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantización | no disponible (el adaptador se distribuye en safetensors; el base admite cuantización estándar) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (uso no comercial; comercial requiere permiso) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA (Low-Rank Adaptation) aplicado sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3B parámetros. No se modifican los pesos base; el adaptador añade matrices de bajo rango entrenadas para la tarea de selección de jugadas. El repositorio incluye tres carpetas de semillas (`seeds/s43`, `seeds/s44` y la raíz como semilla por defecto 42), cada una con su `results.json` que registra evaluaciones y el SHA-256 de los pesos.

El entrenamiento se realizó sobre un dataset de selección de jugadas derivado de Lichess (enlazado en la model card como `chess-move-selection-lichess`). No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. La innovación técnica destacable es la evaluación dual: exact match frente a la jugada de referencia y verificación de legalidad, además de una métrica de calidad independiente con Stockfish 19 (búsqueda en raíz de 10.000 nodos) y la pérdida media en centipeones (CP loss).

## Capacidades

- Generación de jugadas de ajedrez en formato UCI a partir de una posición dada, con prompt y tokenizador específicos de la tarea.
- Alta tasa de legalidad: 100 % de jugadas legales en el conjunto held-out según la model card.
- Selección de jugada única (single-move) orientada a exact match con la jugada de referencia.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles (el adaptador está especializado en notación de ajedrez, no en lenguaje natural general).
- El modelo base Qwen2.5-3B-Instruct aporta generación de texto e instrucciones, pero el adaptador está orientado exclusivamente a la tarea de ajedrez.

## Casos de uso

- Investigación en selección de jugadas con LLM: el adaptador sirve como checkpoint de referencia para estudiar cómo un modelo de 3B se adapta a un dominio estructurado, comparando semillas y midiendo estabilidad (14,30 % ± 0,26 pp en dev; 12,85 % ± 0,13 pp en held-out).
- Evaluación de legalidad en generación de ajedrez: útil para pipelines que necesitan verificar que un LLM no produce jugadas ilegales, dado el 100 % de legalidad reportado en held-out.
- Benchmark de adaptadores LoRA en dominios verificables: permite comparar técnicas de ajuste supervisado frente a métricas objetivas (exact match, legalidad, CP loss con Stockfish).
- Generación de jugadas en entornos de análisis offline: integrable en scripts de análisis de posiciones donde se requiere una jugada candidata rápida sobre el modelo base de 3B.
- Estudio de reproducibilidad: las tres semillas con SHA-256 permiten replicar experimentos y analizar varianza entre ejecuciones.
- Prototipado de asistentes de ajedrez en investigación: como componente de un pipeline mayor que combine el LLM con un motor de ajedrez para validación y corrección.

## Benchmarks y rendimiento

| Experimento | Semilla | Dev exact match | Held-out exact match | Held-out legal | Held-out UCI | Stockfish quality_all | CP loss media |
|---|---:|---:|---:|---:|---:|---:|---:|
| e032 | 42 | 14,45 % | 13,00 % | 100,00 % | 100,00 % | 0,7335 (n=2000) | 369,8 (n=1847) |
| e032 | 43 | 14,45 % | 12,75 % | 100,00 % | 100,00 % | — | — |
| e032 | 44 | 14,00 % | 12,80 % | 100,00 % | 100,00 % | — | — |

Media ± desviación típica muestral en dev: 14,30 % ± 0,26 pp. En held-out: 12,85 % ± 0,13 pp. Las columnas de Stockfish son métricas independientes de búsqueda en raíz (Stockfish 19, 10.000 nodos), no recompensa de PV archivada ni fuerza de juego completa. Los valores ausentes indican que ese endpoint no fue evaluado con motor.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA añade un consumo mínimo; el modelo base Qwen2.5-3B-Instruct requiere aproximadamente 6-7 GB en FP16 y unos 2-3 GB en cuantización de 4 bits (estimación orientativa, no reportada en la model card).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 del base; RTX 3060/4060, RTX 4090, A100 o H100 para despliegues mayores.
- Cabe en GPU de consumo: sí, el modelo base de 3B es apto para GPUs de consumo con 8 GB o más en cuantización.
- Opciones de despliegue: carga mediante PEFT sobre el modelo base; el base es compatible con vLLM, llama.cpp, Ollama y TGI, aunque el adaptador requiere fusión o carga PEFT específica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chess-qwen2.5-3b-legal-csft-8ep | 3B (base) + LoRA | no disponible | Selección de jugadas de ajedrez | qwen-research (no comercial) | 4 descargas, 0 likes |
| Qwen/Qwen2.5-3B-Instruct | 3B | no disponible en la información | Instrucciones generales | qwen-research | Amplia |
| Motores de ajedrez clásicos (p. ej. Stockfish) | no aplica | no aplica | Búsqueda y evaluación | GPL | Muy amplia |

No se dispone de datos de benchmarks de otros adaptadores de ajedrez comparables en la información proporcionada.

## Limitaciones y advertencias

- Las métricas reportadas son evaluaciones descriptivas de checkpoint; la legalidad y optimalidad de las jugadas no están garantizadas pese al 100 % de legalidad en held-out.
- La calidad con Stockfish es un proxy limitado de búsqueda en raíz; no establece Elo ni fuerza de juego en partidas completas.
- Las estadísticas de centipeones condicionales excluyen predicciones ilegales y con mate.
- Licencia qwen-research: uso no comercial o de evaluación únicamente; el uso comercial requiere permiso separado.
- Los pesos son artefactos de investigación modificados, no una versión oficial de Qwen.
- No se documentan sesgos, idiomas soportados ni comportamiento fuera del dominio de ajedrez.
- El adaptador requiere el prompt y tokenizador originales de la tarea; su uso con otros prompts puede degradar el rendimiento.
- Disponibilidad muy limitada y sin validación comunitaria (0 likes, 4 descargas).

## Enlaces

- Hugging Face: https://huggingface.co/OscarSantosMu/chess-qwen2.5-3b-legal-csft-8ep
- Dataset: https://huggingface.co/datasets/OscarSantosMu/chess-move-selection-lichess
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
