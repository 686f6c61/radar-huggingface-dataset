# OscarSantosMu/chess-chessgpt-2.8b-legal-grpo-graded

## Resumen

chess-chessgpt-2.8b-legal-grpo-graded es un conjunto de adaptadores LoRA de investigación publicados por el usuario OscarSantosMu sobre el modelo base Waterhorse/chessgpt-chat-v1, un transformer de aproximadamente 2.800 millones de parámetros especializado en ajedrez. El adaptador no contiene los pesos base: es un artefacto PEFT que debe cargarse contra el modelo original. Su propósito es el ajuste fino orientado a la selección de jugadas legales en ajedrez, empleando un procedimiento de optimización tipo GRPO (Group Relative Policy Optimization) sobre datos derivados de Lichess.

El repositorio incluye tres semillas independientes (42, 43, 44) del mismo experimento (e025), cada una con su propio `results.json`, y reporta métricas de coincidencia exacta tanto en desarrollo como en un conjunto held-out reservado. Los resultados son modestos pero consistentes: la coincidencia exacta held-out media es del 25,07 % con una desviación típica muestral de 0,32 puntos porcentuales, mientras que la legalidad de las jugadas predichas se mantiene por encima del 99 %. Esto lo sitúa como un artefacto de investigación descriptivo, no como un motor de ajedrez de juego fuerte.

Es relevante ahora porque documenta de forma transparente un protocolo de evaluación con separación estricta entre desarrollo y held-out, incluye hashes SHA-256 de los pesos y publica estadísticas de calidad con Stockfish como proxy limitado. Resulta útil para investigadores interesados en RL aplicado a dominios de acción discreta con restricciones de legalidad, más que para despliegues de producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Waterhorse/chessgpt-chat-v1); adaptador LoRA sobre atención y proyecciones |
| Parametros totales | ~2.800 millones en el modelo base; el adaptador LoRA añade un número no especificado de parámetros (repo de 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del despliegue del modelo base) |
| Idiomas soportados | no disponible (el modelo está orientado a notación de ajedrez, no a lenguaje natural general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT LoRA); requiere el modelo base por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Waterhorse/chessgpt-chat-v1, un modelo de ~2,8B parámetros de tipo transformer decoder-only orientado a conversación y notación de ajedrez. El ajuste se realiza mediante PEFT LoRA, es decir, se congelan los pesos base y se entrenan matrices de bajo rango insertadas en las capas del transformer. El procedimiento de optimización se etiqueta como GRPO en el nombre del modelo, un esquema de optimización por política relativa a grupos habitualmente usado en RL con recompensas verificables.

Los datos de entrenamiento provienen, según la model card, del dataset `OscarSantosMu/chess-move-selection-lichess` (publicado por el mismo autor), orientado a selección de jugadas a partir de partidas de Lichess. No se especifica el número de tokens, la composición exacta del dataset ni detalles del bucle de RL (tamaño de grupo, función de recompensa, número de pasos). La innovación destacable es metodológica: se reportan tres semillas con métricas separadas de desarrollo y held-out, hashes SHA-256 de los pesos y evaluación independiente con Stockfish 19 a 10.000 nodos por jugada como proxy de calidad de búsqueda raíz, no como medida de fuerza de juego completa.

## Capacidades

- Generación de texto especializada en notación de ajedrez y selección de jugadas.
- Predicción de movimientos en formato UCI (la métrica held-out UCI alcanza el 100,00 % en la semilla 42 y el 99,95 % en la semilla 44, lo que indica que la práctica totalidad de las salidas se parsean correctamente como jugadas UCI).
- Mantenimiento de legalidad de jugadas por encima del 99 % en held-out (99,25 %, 99,30 % y 99,00 % según semilla).
- Coincidencia exacta con la jugada de referencia en torno al 25 % en held-out, lo que refleja capacidad limitada de selección óptima.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe ni modo thinking, visión o audio.
- El modelo base es de tipo chat, por lo que puede mantener formato conversacional, pero el adaptador está orientado a la tarea de selección de jugadas.

## Casos de uso

- Investigación en RL para dominios discretos: el adaptador sirve como checkpoint de referencia para reproducir y comparar experimentos de GRPO con restricciones de legalidad, gracias a sus tres semillas y métricas separadas de desarrollo y held-out.
- Análisis de legalidad de movimientos: puede integrarse en pipelines que verifiquen si una jugada propuesta es legal en una posición dada, aprovechando la tasa de legalidad superior al 99 % en held-out.
- Generación de candidatos de jugada para post-procesado: dado que la coincidencia exacta es del ~25 %, el adaptador puede emplearse como generador de propuestas que luego se filtran con un motor de ajedrez (Stockfish) para seleccionar la mejor.
- Evaluación comparativa de adaptadores LoRA: el repositorio incluye `results.json` por semilla y hashes de pesos, lo que facilita la auditoría y la comparación entre checkpoints en un entorno de investigación.
- Estudio de estabilidad entre semillas: la desviación típica de 0,32 puntos porcentuales en held-out permite analizar la varianza del entrenamiento RL en tareas de acción discreta.
- Docencia y divulgación: como ejemplo reproducible de un pipeline PEFT + GRPO con protocolo de evaluación congelado, útil en cursos de aprendizaje por refuerzo aplicado.
- No se recomienda su uso como motor de juego en producción ni para atención al cliente u otras tareas de lenguaje natural, dado que su especialización y métricas no lo respaldan.

## Benchmarks y rendimiento

| Experimento | Semilla | Exact match desarrollo | Exact match held-out | Legalidad held-out | UCI held-out | Calidad Stockfish (quality_all) | Pérdida media en centipeones (legal finita) |
|---|---:|---:|---:|---:|---:|---:|---:|
| e025 | 42 | 25,65 % | 25,20 % | 99,25 % | 100,00 % | 0,8386 (n=2000) | 184,5 (n=1831) |
| e025 | 43 | 24,65 % | 24,70 % | 99,30 % | 100,00 % | no disponible | no disponible |
| e025 | 44 | 25,55 % | 25,30 % | 99,00 % | 99,95 % | no disponible | no disponible |

Medias reportadas por el autor: exact match en desarrollo 25,28 % ± 0,55 pp; exact match en held-out 25,07 % ± 0,32 pp. Las columnas de Stockfish son métricas independientes de búsqueda raíz de una sola jugada (Stockfish 19, 10.000 nodos), no recompensa de PV archivada ni fuerza de juego completa. Los valores ausentes indican que el endpoint no fue evaluado con motor.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa ~0,1 GB; el modelo base de ~2,8B parámetros requiere aproximadamente 5,6 GB en FP16, ~3 GB en cuantización de 4 bits y ~2 GB en 3 bits (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para el modelo base en FP16; una RTX 3060 (12 GB) o RTX 4070 (12 GB) basta para cuantizaciones de 4 bits. Para entrenamiento LoRA se recomienda al menos 16-24 GB.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más usando cuantización de 4 bits del base.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador; llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF; vLLM o TGI para servir el base fusionado en producción.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chess-chessgpt-2.8b-legal-grpo-graded (este) | ~2,8B base + LoRA | no disponible | Selección de jugadas con GRPO | Apache 2.0 | Hugging Face (adaptador) |
| Waterhorse/chessgpt-chat-v1 | ~2,8B | no disponible | Chat y ajedrez | Apache 2.0 | Hugging Face (base) |
| Stockfish 19 | no aplica (motor clásico) | no aplica | Motor de ajedrez de búsqueda | GPL | Uso local |
| Leela Chess Zero | redes neuronales variables | no aplica | Motor neuronal con MCTS | GPL | Uso local |

La comparación con motores como Stockfish o Leela no es directa: este adaptador es un modelo de lenguaje que predice jugadas sin búsqueda, mientras que los motores integran búsqueda explícita. Frente a su modelo base, el adaptador añade especialización en legalidad y selección, pero no se dispone de métricas del base sin adaptador en la información proporcionada.

## Limitaciones y advertencias

- Las métricas reportadas son evaluaciones descriptivas de checkpoint; no garantizan legalidad ni optimalidad de las jugadas en todos los casos.
- La calidad medida con Stockfish es un proxy limitado de búsqueda raíz y no establece Elo ni fuerza de juego en partidas completas.
- Las estadísticas condicionales de centipeones excluyen predicciones ilegales y con valor de mate, lo que puede sesgar la interpretación.
- La coincidencia exacta del ~25 % indica que tres de cada cuatro jugadas no coinciden con la referencia; no es adecuado como motor de juego autónomo.
- No se documentan sesgos, pero al entrenarse sobre partidas de Lichess puede heredar sesgos de estilo y nivel de esa población de jugadores.
- Riesgo de alucinación en notación: aunque la tasa de legalidad es alta, existe un ~1 % de jugadas ilegales en held-out.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor advierte que los pesos del adaptador son artefactos de investigación modificados y no una release oficial del upstream; además, no se localizó un archivo LICENSE o NOTICE independiente del modelo base en la revisión auditada.
- El adaptador no incluye los pesos base; su uso requiere descargar y cargar Waterhorse/chessgpt-chat-v1, con los requisitos de hardware asociados.
- No hay información sobre longitud de contexto, idiomas ni cuantizaciones soportadas, lo que limita la planificación de despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OscarSantosMu/chess-chessgpt-2.8b-legal-grpo-graded
- Modelo base: https://huggingface.co/Waterhorse/chessgpt-chat-v1
- Dataset (cuando se publique): https://huggingface.co/datasets/OscarSantosMu/chess-move-selection-lichess
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios o demos adicionales.
