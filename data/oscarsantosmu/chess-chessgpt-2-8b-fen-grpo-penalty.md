# OscarSantosMu/chess-chessgpt-2.8b-fen-grpo-penalty

## Resumen

El modelo `chess-chessgpt-2.8b-fen-grpo-penalty` es un adaptador LoRA de investigación (PEFT) publicado por OscarSantosMu sobre el modelo base `Waterhorse/chessgpt-chat-v1`, un transformer de aproximadamente 2.800 millones de parámetros especializado en ajedrez. El adaptador no incluye los pesos base: se distribuye únicamente como artefacto de adaptación que debe cargarse contra el modelo original. Su propósito es la selección de jugadas en notación FEN mediante un ajuste fino con GRPO (Group Relative Policy Optimization) y una penalización asociada, orientado a experimentación reproducible más que a uso en producción.

El resultado reportado en la model card es modesto pero medido con rigor: un 20,60% de exact match en el conjunto held-out y un 94,15% de jugadas legales, con un 100% de notación UCI válida. La relevancia del artefacto reside en su protocolo de evaluación: separa desarrollo de held-out, documenta semillas, incluye hashes SHA-256 de los pesos e incorpora métricas independientes con Stockfish 19 a 10.000 nodos. Es, por tanto, un ejemplo de ficha de investigación con trazabilidad, no un modelo listo para integración comercial.

El adaptador se publica bajo licencia Apache 2.0 heredada del modelo base, con atribución al upstream. El repositorio tiene un tamaño declarado de 0,0 GB (solo adaptadores), 4 descargas y ningún "me gusta" en el momento de la consulta, lo que refleja su carácter incipiente y experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base ChessGPT); adaptador LoRA/PEFT |
| Parámetros totales | ~2.800 millones (modelo base; el adaptador añade un conjunto reducido de parámetros LoRA, no cuantificado en la información disponible) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los adaptadores se distribuyen en safetensors; la cuantización dependerá del modelo base) |
| Idiomas soportados | no disponible (dominio específico: notación de ajedrez FEN/UCI) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA); los pesos base no se incluyen |

## Arquitectura y entrenamiento

El adaptador se monta sobre `Waterhorse/chessgpt-chat-v1`, un transformer decoder-only de unos 2,8B parámetros orientado a conversación y análisis de ajedrez. La contribución del repositorio es un ajuste fino con PEFT/LoRA combinado con GRPO y un término de penalización (de ahí el sufijo `grpo-penalty`), aplicado a la tarea de selección de jugada a partir de una posición en FEN. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni los hiperparámetros del RL, por lo que esos datos deben considerarse no disponibles.

El protocolo experimental documentado es el elemento técnico más destacable: se reporta una única configuración (experimento `e030`, semilla 42) con métricas separadas de desarrollo (21,25% exact match) y held-out (20,60% exact match, 94,15% legalidad, 100% UCI válido). El dataset de entrenamiento referenciado es `OscarSantosMu/chess-move-selection-lichess`, aunque su publicación se indica como condicional. La evaluación con Stockfish 19 a 10.000 nodos se presenta como proxy independiente de búsqueda de raíz, no como medida de fuerza de juego completa.

## Capacidades

- Generación de jugadas de ajedrez en notación UCI a partir de posiciones descritas en FEN.
- Selección de movimientos legales con una tasa reportada del 94,15% en held-out.
- Formato de salida UCI consistente (100% de validez en held-out).
- Ajuste específico de dominio mediante LoRA sobre un modelo conversacional de ajedrez.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la selección de una jugada.
- Capacidades multilingües: no disponibles; el dominio es notación de ajedrez.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Investigación en RL aplicado a ajedrez: el adaptador sirve como punto de partida reproducible (semilla y hashes documentados) para comparar variantes de GRPO con penalización en selección de jugadas.
- Evaluación de pipelines de ajedrez: puede integrarse en un banco de pruebas que reciba FEN y valide la legalidad y el formato UCI de la respuesta antes de pasarla a un motor.
- Generación de datasets sintéticos de jugadas: útil para producir candidatos de movimiento que luego se filtran con Stockfish y se usan como datos de entrenamiento.
- Análisis de posiciones en herramientas educativas: como componente de sugerencia de jugadas en un visor de partidas, siempre con validación de legalidad posterior.
- Comparación de estrategias de ajuste fino: permite contrastar el efecto de la penalización GRPO frente a otros adaptadores sobre el mismo modelo base.
- Reproducción de experimentos académicos: el repositorio incluye `results.json` con registros de evaluación y SHA-256 de pesos, adecuado para auditorías de reproducibilidad.

## Benchmarks y rendimiento

| Métrica | Desarrollo | Held-out |
|---|---:|---:|
| Exact match | 21,25% | 20,60% |
| Legalidad de jugadas | no disponible | 94,15% |
| Validez UCI | no disponible | 100,00% |
| Calidad Stockfish `quality_all` (n=2000) | no disponible | 0,7786 |
| Pérdida media en centipeones (n=1758) | no disponible | 207,7 |

Las métricas de Stockfish corresponden a búsqueda de raíz independiente con Stockfish 19 a 10.000 nodos y no establecen Elo ni fuerza de juego en partida completa. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- El adaptador es ligero (repo de 0,0 GB); el requisito real lo marca el modelo base de ~2,8B parámetros.
- VRAM estimada para el modelo base: aproximadamente 6 GB en FP16, unos 3-4 GB en cuantización de 4 bits, más el overhead del adaptador (muy reducido).
- GPU recomendadas: RTX 3090/4090 (24 GB) para FP16 sin problemas; A100/H100 para evaluación por lotes a mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantización; en FP16 se recomienda 12 GB o más.
- Opciones de despliegue: carga con PEFT sobre el modelo base; el modelo base puede servirse con vLLM, TGI o llama.cpp si se convierte a GGUF, aunque la combinación con adaptadores LoRA requiere verificar compatibilidad en cada runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chess-chessgpt-2.8b-fen-grpo-penalty | ~2,8B (base) | no disponible | LoRA GRPO para selección de jugada | Apache 2.0 | Hugging Face |
| Waterhorse/chessgpt-chat-v1 | ~2,8B | no disponible | Modelo base conversacional de ajedrez | Apache 2.0 | Hugging Face |
| Alternativas de ajedrez de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros adaptadores o modelos de ajedrez en la información proporcionada.

## Limitaciones y advertencias

- Los pesos base no se incluyen; el adaptador solo funciona cargado contra `Waterhorse/chessgpt-chat-v1`.
- Las métricas son evaluaciones descriptivas de un checkpoint; no garantizan legalidad ni optimalidad de las jugadas.
- La calidad medida con Stockfish es un proxy de búsqueda de raíz y no establece Elo ni fuerza en partida completa.
- Las estadísticas condicionales de centipeones excluyen predicciones ilegales y con mate, lo que puede sesgar la interpretación.
- No se documentan sesgos, pero al entrenarse sobre datos de Lichess puede heredar sesgos de nivel de juego y estilo de esa plataforma.
- Riesgo de alucinación de jugadas ilegales en un porcentaje no despreciable (aproximadamente 5,85% en held-out).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se trata de artefactos de investigación modificados, no de una release oficial del upstream; conviene revisar `LICENSE` y `licenses/`.
- El repositorio tiene un tamaño declarado de 0,0 GB y muy poca adopción (4 descargas), lo que sugiere falta de validación comunitaria.
- No hay información sobre contexto máximo, idiomas ni cuantizaciones soportadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OscarSantosMu/chess-chessgpt-2.8b-fen-grpo-penalty
- Modelo base: https://huggingface.co/Waterhorse/chessgpt-chat-v1
- Dataset referenciado: https://huggingface.co/datasets/OscarSantosMu/chess-move-selection-lichess
