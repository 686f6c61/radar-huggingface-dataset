# OscarSantosMu/chess-qwen2.5-1.5b-legal-grpo-binary

## Resumen

El modelo `chess-qwen2.5-1.5b-legal-grpo-binary` es un adaptador LoRA de investigación publicado por OscarSantosMu sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Está especializado en la selección de movimientos de ajedrez a partir de posiciones en notación FEN, con el objetivo de producir movimientos legales y razonablemente óptimos. No se trata de un modelo completo, sino de pesos de adaptador PEFT que deben cargarse junto al modelo base original; el repositorio no incluye los pesos base.

El interés del artefacto reside en su enfoque metodológico: el autor reporta resultados separados de desarrollo y de validación retenida (held-out) sobre tres semillas, con métricas de coincidencia exacta (exact match), legalidad de movimientos y calidad evaluada de forma independiente con Stockfish 19 a 10.000 nodos. La coincidencia exacta en held-out promedia 9,65% ± 0,43 pp, mientras que la legalidad y la validez UCI alcanzan el 100% en todas las semillas reportadas. Es, por tanto, un checkpoint de investigación con métricas descriptivas, no un motor de ajedrez competitivo.

La relevancia es acotada: se trata de un experimento de ajuste fino con GRPO (según el nombre del repositorio) orientado a forzar la legalidad de las salidas, con pocas descargas y sin datos de benchmarks generales de lenguaje. Resulta útil como referencia para quienes investigan el ajuste de modelos pequeños en dominios estructurados con verificación formal de restricciones, pero no está pensado para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-1.5B-Instruct |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 1.500 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA que se aplica sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros. El repositorio contiene tres carpetas de adaptadores correspondientes a las semillas 42, 43 y 44 del experimento e061, además de un adaptador raíz que actúa como semilla por defecto. Cada carpeta incluye un fichero `results.json` con los registros de evaluación y el SHA-256 de los pesos.

El nombre del repositorio indica el uso de GRPO (Group Relative Policy Optimization) con una formulación binaria, presumiblemente orientada a recompensar la legalidad del movimiento generado. El autor no documenta en la model card el número de tokens de entrenamiento, la composición del dataset ni los detalles del proceso de RL; únicamente enlaza un dataset de selección de movimientos de Lichess (`chess-move-selection-lichess`). Los resultados se reportan de forma separada para desarrollo y validación retenida, con una media de coincidencia exacta en desarrollo de 10,63% ± 0,30 pp y en held-out de 9,65% ± 0,43 pp. La evaluación de calidad se realizó con Stockfish 19 a 10.000 nodos como búsqueda de raíz de un solo movimiento, con una pérdida media en centipeones de 399,8 sobre 1.823 predicciones legales finitas para la semilla 42.

## Capacidades

- Generación de movimientos de ajedrez en formato UCI a partir de posiciones descritas en FEN, con legalidad del 100% en los conjuntos evaluados.
- Coincidencia exacta con el movimiento de referencia en torno al 9-11% según conjunto y semilla.
- Generación de texto conversacional heredada del modelo base Qwen2.5-1.5B-Instruct (no evaluada específicamente en este adaptador).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingües específicas del adaptador.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en ajuste fino con RL: el adaptador sirve como referencia reproducible para estudiar cómo GRPO con recompensa binaria de legalidad afecta a la tasa de movimientos válidos en un modelo pequeño, comparando las tres semillas publicadas.
- Generación de movimientos legales en pipelines de anotación: dado que la legalidad reportada es del 100% en los conjuntos evaluados, puede usarse como generador de candidatos legales en herramientas de análisis o etiquetado, siempre con verificación posterior por un motor.
- Estudio de calibración y varianza entre semillas: las métricas por semilla (10,95%, 10,35%, 10,60% en desarrollo) permiten analizar la estabilidad del entrenamiento con RL en modelos de 1.500 millones de parámetros.
- Benchmark de evaluación con Stockfish: el protocolo de evaluación con búsqueda de raíz a 10.000 nodos puede replicarse para comparar adaptadores de ajedrez de forma controlada.
- Docencia y divulgación: ejemplo práctico de PEFT y GRPO aplicado a un dominio con restricciones verificables, útil en cursos de ajuste fino.
- Base para experimentos posteriores: punto de partida para aplicar DPO, SFT adicional o decodificación restringida sobre el mismo modelo base en tareas de ajedrez.

## Benchmarks y rendimiento

| Experimento | Semilla | Exact match desarrollo | Exact match held-out | Legalidad held-out | UCI held-out | Calidad Stockfish (quality_all) | Pérdida media en cp |
|---|---:|---:|---:|---:|---:|---:|---:|
| e061 | 42 | 10,95% | 9,20% | 100,00% | 100,00% | 0,7081 (n=2000) | 399,8 (n=1823) |
| e061 | 43 | 10,35% | 9,70% | 100,00% | 100,00% | no disponible | no disponible |
| e061 | 44 | 10,60% | 10,05% | 100,00% | 100,00% | no disponible | no disponible |

Media ± desviación típica muestral en desarrollo: 10,63% ± 0,30 pp. Media ± desviación típica muestral en held-out: 9,65% ± 0,43 pp. No se han publicado resultados de benchmarks generales de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el modelo base Qwen2.5-1.5B-Instruct debe descargarse por separado.
- VRAM estimada para inferencia en FP16: en torno a 3-4 GB para el modelo base de 1.500 millones de parámetros, más overhead del adaptador y del contexto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 2 GB; en 4 bits, en torno a 1-1,5 GB (estimaciones para el modelo base, no verificadas en la model card).
- Cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores; también en GPUs de datacenter (A100, H100) sin necesidad de ellas.
- Despliegue posible con PEFT + Transformers, vLLM con soporte LoRA, llama.cpp (requiere conversión del adaptador) u Ollama (con conversión previa).
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chess-qwen2.5-1.5b-legal-grpo-binary | 1.500 M (base) + LoRA | no disponible | Movimientos de ajedrez legales | Apache 2.0 | Hugging Face, 4 descargas |
| Qwen/Qwen2.5-1.5B-Instruct | 1.500 M | no disponible en la información | Instrucciones generales | Apache 2.0 | Hugging Face |
| Motores de ajedrez clásicos (Stockfish) | no aplica (motor determinista) | no aplica | Juego de ajedrez | GPLv3 (Stockfish) | Amplia |

La comparación con motores de ajedrez tradicionales no es directa: el adaptador es un modelo generativo con una tasa de coincidencia exacta baja (en torno al 10%) y una calidad de raíz limitada, mientras que Stockfish se usa en este trabajo precisamente como referencia de evaluación. No se dispone de comparaciones con otros adaptadores de ajedrez publicados en la información proporcionada.

## Limitaciones y advertencias

- Las métricas son descriptivas de checkpoints de investigación; la legalidad y la optimalidad de los movimientos no están garantizadas fuera de los conjuntos evaluados.
- La calidad medida con Stockfish es un proxy limitado de búsqueda de raíz de un solo movimiento; no establece Elo ni fuerza de juego en partida completa.
- Las estadísticas de centipeones condicionales excluyen predicciones ilegales y con valor de mate, lo que puede sesgar la interpretación.
- El adaptador no incluye los pesos base; es necesario descargar Qwen2.5-1.5B-Instruct y cargarlo con PEFT.
- No se documentan sesgos, comportamiento multilingüe ni riesgos de alucinación específicos del adaptador.
- Licencia Apache 2.0 para el adaptador, con términos upstream en el directorio `licenses/`; conviene revisarlos antes de uso comercial.
- El modelo base puede heredar sesgos y limitaciones de Qwen2.5-1.5B-Instruct, no evaluados en esta ficha.
- Repositorio con muy poca tracción (4 descargas, 0 likes) y sin revisión comunitaria; tratar como artefacto experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OscarSantosMu/chess-qwen2.5-1.5b-legal-grpo-binary
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset enlazado: https://huggingface.co/datasets/OscarSantosMu/chess-move-selection-lichess
