# OscarSantosMu/chess-qwen2.5-3b-experiments

## Resumen

chess-qwen2.5-3b-experiments es una coleccion de adaptadores LoRA de investigacion entrenados sobre el modelo base Qwen/Qwen2.5-3B-Instruct para la tarea de seleccion de jugadas de ajedrez. Lo desarrolla OscarSantosMu y se publica como artefacto de investigacion reproducible: el repositorio no contiene los pesos base, solo los adaptadores PEFT (formato safetensors) organizados en carpetas por experimento y semilla (por ejemplo `experiments/e014/s42`).

El modelo aborda un problema concreto: dado un estado de partida, generar una jugada legal y, en la medida de lo posible, de calidad. Cada adaptador se evalua con exact match sobre conjuntos de desarrollo y held-out, con verificacion de legalidad y de formato UCI, y en algunos casos con metricas de calidad basadas en Stockfish 19 (busqueda de raiz de 10.000 nodos). El mejor checkpoint en desarrollo es e014 (15,65% exact match), mientras que e011 es el unico con evaluacion held-out completa (11,85% exact match, 100% legalidad y 100% UCI).

Es relevante ahora como ejemplo de evaluacion rigurosa y honesta en fine-tuning de dominio: separa desarrollo y held-out, publica hashes SHA-256 de pesos, documenta denominadores y advierte explicitamente de que las metricas son descriptivas y no establecen fuerza de juego ni Elo. La licencia es qwen-research y el uso comercial requiere permiso separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-3B-Instruct) con adaptadores LoRA/PEFT |
| Parametros totales | 3B en el modelo base; tamano de adaptadores no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible (adaptadores publicados en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponibles |
| Licencia | qwen-research (uso no comercial o de evaluacion; uso comercial requiere permiso separado) |
| Formato de pesos | safetensors (adaptadores PEFT; pesos base no incluidos) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. Sobre el se aplica fine-tuning con PEFT/LoRA para la tarea de seleccion de jugadas de ajedrez, con adaptadores independientes por experimento y semilla. El repositorio incluye ocho experimentos (e003, e005, e011, e014, e015, e036, e039, e044), todos con semilla 42 y el mismo base model, lo que sugiere una busqueda controlada de configuraciones de entrenamiento.

El dataset de entrenamiento no se detalla en la model card, pero se enlaza un dataset publicado en Hugging Face (`OscarSantosMu/chess-move-selection-lichess`), lo que apunta a partidas de Lichess como fuente. No se documentan el numero de tokens, la composicion exacta del dataset ni si hubo RLHF/DPO. La evaluacion se realiza con exact match de la jugada, verificacion de legalidad, formato UCI y, en el caso de e011, una metrica de calidad con Stockfish 19 (10.000 nodos, busqueda de raiz de una sola jugada). Cada carpeta de adaptador incluye `results.json` con los registros de evaluacion y el SHA-256 de los pesos.

## Capacidades

- Generacion de jugadas de ajedrez en formato UCI a partir de un estado de partida, con alta tasa de legalidad en los checkpoints evaluados (100% en e003, e011, e014, e015, e039 y e044; 96,70% en e036).
- Exact match de jugada en desarrollo entre 8,80% y 15,65% segun el experimento.
- Evaluacion held-out completa solo para e011 (11,85% exact match, 100% legalidad, 100% UCI).
- Capacidades generales de lenguaje y razonamiento heredadas del base Qwen2.5-3B-Instruct (no evaluadas de forma especifica en esta publicacion).
- Soporte de tool calling, agentes y multilingueismo: no documentado para estos adaptadores; depende del base y no se ha validado en la model card.
- No se documentan modos especiales (thinking, vision, audio) en esta publicacion.

## Casos de uso

- Investigacion en fine-tuning de dominio: usar los adaptadores como referencia reproducible para estudiar como distintas configuraciones de LoRA afectan al exact match en una tarea estructurada como la seleccion de jugadas.
- Generacion de jugadas candidatas en herramientas de analisis: integrar un adaptador en un pipeline que proponga jugadas y las valide con un motor como Stockfish antes de mostrarlas al usuario.
- Benchmark de legalidad y formato: emplear los checkpoints como caso de prueba para medir la tasa de salidas legales y en formato UCI de un LLM pequeno en una tarea con restricciones duras.
- Educacion y divulgacion: demostrar de forma practica las diferencias entre metricas de desarrollo y held-out, y por que el exact match no equivale a fuerza de juego.
- Prototipado de asistentes de ajedrez: combinar el adaptador con un validador de reglas para generar explicaciones o lineas alternativas en entornos de investigacion.
- Estudio de calibracion con motores: replicar la evaluacion con Stockfish 19 a 10.000 nodos para comparar la calidad de las jugadas generadas frente a la perdida media en centipeones (390,9 en e011, n=1.836).

## Benchmarks y rendimiento

| Experimento | Exact match desarrollo | Exact match held-out | Legalidad held-out | UCI held-out | Calidad Stockfish (quality_all) | Perdida media CP |
|---|---:|---:|---:|---:|---:|---:|
| e003 | 10,50% | 9,90% | 100,00% | 100,00% | — | — |
| e005 | 0,85% | no evaluado | no evaluado | no evaluado | — | — |
| e011 | 13,75% | 11,85% | 100,00% | 100,00% | 0,7237 (n=2000) | 390,9 (n=1836) |
| e014 | 15,65% | no evaluado | no evaluado | no evaluado | — | — |
| e015 | 14,05% | no evaluado | no evaluado | no evaluado | — | — |
| e036 | 9,50% | no evaluado | no evaluado | no evaluado | — | — |
| e039 | 8,80% | no evaluado | no evaluado | no evaluado | — | — |
| e044 | 11,70% | no evaluado | no evaluado | no evaluado | — | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las metricas de Stockfish son proxies de busqueda de raiz de una sola jugada y no establecen Elo ni fuerza de juego en partida completa.

## Requisitos de hardware

- VRAM estimada para inferencia: el base Qwen2.5-3B-Instruct en FP16 requiere aproximadamente 6-7 GB; en cuantizacion de 4 bits, alrededor de 2-3 GB. Los adaptadores LoRA anaden una sobrecarga pequena (el repositorio completo ocupa 0,2 GB).
- GPU recomendadas: A100 o H100 para evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia interactiva.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas con 4-6 GB usando cuantizacion del base.
- Opciones de despliegue: PEFT sobre transformers para cargar los adaptadores; vLLM y TGI para servir el base con adaptadores; llama.cpp u Ollama si se exporta el base cuantizado (los adaptadores LoRA deben fusionarse o cargarse como adaptadores compatibles).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chess-qwen2.5-3b-experiments | 3B (base) + LoRA | no disponible | Seleccion de jugadas de ajedrez | qwen-research (no comercial) | Adaptadores en HF |
| Qwen2.5-3B-Instruct | 3B | no disponible en esta ficha | LLM generalista | qwen-research | Pesos completos en HF |
| Alternativas de ajedrez con LLM | no disponible | no disponible | Seleccion de jugadas | no disponible | no disponible |

No se dispone de datos de benchmarks comparables con otros modelos de ajedrez en la informacion proporcionada; la comparacion cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Las metricas son evaluaciones descriptivas de checkpoints; no garantizan legalidad ni optimalidad de las jugadas.
- La calidad con Stockfish es un proxy limitado de busqueda de raiz y no establece Elo ni fuerza de juego en partida completa.
- Solo e011 cuenta con evaluacion held-out completa; el resto de experimentos no se evaluaron en held-out.
- Las estadisticas condicionales de centipeones excluyen predicciones ilegales y de mate.
- El repositorio no incluye los pesos base; es necesario descargar Qwen/Qwen2.5-3B-Instruct y cargar los adaptadores con PEFT.
- Licencia qwen-research: uso no comercial o de evaluacion unicamente; el uso comercial requiere permiso separado.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos de estos adaptadores; al ser un fine-tuning de dominio, el riesgo de salidas invalidas fuera del formato UCI debe gestionarse con validacion externa.
- Los adaptadores son artefactos de investigacion modificados y no una release oficial de Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OscarSantosMu/chess-qwen2.5-3b-experiments
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset: https://huggingface.co/datasets/OscarSantosMu/chess-move-selection-lichess
- Licencia: LICENSE y carpeta licenses/ del repositorio
