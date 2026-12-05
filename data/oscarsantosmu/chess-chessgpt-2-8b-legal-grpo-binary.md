# OscarSantosMu/chess-chessgpt-2.8b-legal-grpo-binary

## Resumen

`chess-chessgpt-2.8b-legal-grpo-binary` es un conjunto de adaptadores LoRA de investigación publicados por OscarSantosMu sobre el modelo base `Waterhorse/chessgpt-chat-v1`, un transformer de aproximadamente 2.800 millones de parámetros especializado en ajedrez. El adaptador no incluye los pesos base: se distribuye como artefacto PEFT (formato safetensors) que debe cargarse contra el modelo original, y su propósito es el ajuste fino para la selección de jugadas legales en ajedrez a partir de posiciones dadas.

El modelo aborda un problema acotado y medible: predecir una jugada legal y, cuando es posible, óptima, en notación de ajedrez, con un protocolo de evaluación congelado que separa resultados de desarrollo y de held-out. Según la model card, el adaptador alcanza un exact match de held-out en torno al 25,3 % de media entre tres semillas, con una tasa de legalidad superior al 99,2 % y una tasa de UCI válida del 100 %. Estas cifras son descriptivas de los checkpoints evaluados y no constituyen una estimación de fuerza de juego ni de Elo.

Es relevante ahora por su enfoque metodológico: entrenamiento con GRPO (Group Relative Policy Optimization) y recompensa binaria de legalidad, evaluación multi-semilla con desviación estándar reportada, y verificación independiente con Stockfish 19 a 10.000 nodos por jugada. Es un artefacto de investigación pequeño (0,1 GB de repo), con licencia Apache 2.0 y solo 4 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del base `Waterhorse/chessgpt-chat-v1`); adaptador PEFT LoRA |
| Parametros totales | Aproximadamente 2.800 millones (modelo base); el adaptador LoRA añade un subconjunto no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | No disponible (dominio específico de ajedrez; notación de jugadas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores PEFT/LoRA); pesos base no incluidos |

## Arquitectura y entrenamiento

El adaptador se monta sobre un transformer decoder-only de unos 2.800 millones de parámetros, especializado en ajedrez mediante el modelo base `Waterhorse/chessgpt-chat-v1`. La contribución del autor es un ajuste fino con PEFT/LoRA y GRPO con recompensa binaria de legalidad, orientado a que el modelo emita jugadas legales en formato UCI. El repositorio publica tres semillas (42, 43 y 44) con carpetas independientes (`seeds/s43`, `seeds/s44` y la raíz como semilla por defecto), cada una con su `results.json` que incluye los registros de evaluación y el SHA-256 de los pesos.

El protocolo de evaluación separa explícitamente desarrollo y held-out: los resultados de desarrollo pueden usarse para análisis y selección de modelo solo cuando el protocolo congelado lo permite, y los de held-out son comprobaciones finales de endpoint. Se reportan métricas de exact match, legalidad, validez UCI, calidad independiente con Stockfish 19 (búsqueda de raíz a 10.000 nodos) y pérdida media en centipeones condicionada a predicciones legales finitas. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO más allá del GRPO citado.

## Capacidades

- Generación de texto orientada a notación de ajedrez: produce jugadas en formato UCI a partir de una posición.
- Selección de jugada legal: tasa de legalidad de held-out entre el 99,25 % y el 99,40 % según semilla.
- Validez UCI: 100 % de held-out UCI en las tres semillas reportadas.
- Exact match de jugada: 25,35 %, 24,95 % y 25,65 % en held-out para las semillas 42, 43 y 44 respectivamente.
- Razonamiento de un solo movimiento: las métricas de Stockfish son de búsqueda de raíz de un movimiento, no de partida completa.
- No se documentan capacidades de tool calling, function calling, agentes, multilingüismo general, visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Investigación en RL para ajedrez: el adaptador sirve como checkpoint de referencia para comparar variantes de GRPO con recompensa binaria de legalidad, gracias a la separación entre desarrollo y held-out y al reporte multi-semilla con desviación estándar.
- Evaluación reproducible de selección de jugada: al incluir SHA-256 de pesos y `results.json` por semilla, permite replicar experimentos y auditar la correspondencia entre pesos y métricas.
- Generación de candidatos de jugada en pipelines de análisis: con una legalidad superior al 99 %, puede usarse como generador de primer movimiento que luego se filtra o reordena con un motor como Stockfish.
- Estudio de calibración de modelos pequeños en dominios cerrados: el base de 2,8B y el adaptador LoRA permiten analizar hasta qué punto un modelo de este tamaño aprende reglas duras (legalidad) frente a optimalidad (exact match del 25 %).
- Benchmark de pérdida en centipeones: la métrica de pérdida media condicionada a jugadas legales finitas (190,3 cp, n=1834, semilla 42) sirve para comparar la calidad posicional de distintos adaptadores sobre el mismo base.
- Docencia y demostraciones: el tamaño reducido del adaptador (0,1 GB) facilita su distribución en entornos académicos para ilustrar ajuste fino con PEFT sobre un dominio especializado.

## Benchmarks y rendimiento

| Experimento | Semilla | Exact match desarrollo | Exact match held-out | Legalidad held-out | UCI held-out | Calidad Stockfish (quality_all) | Pérdida media (cp, legales finitas) |
|---|---:|---:|---:|---:|---:|---:|---:|
| e024 | 42 | 25,90 % | 25,35 % | 99,25 % | 100,00 % | 0,8331 (n=2000) | 190,3 (n=1834) |
| e024 | 43 | 25,60 % | 24,95 % | 99,35 % | 100,00 % | No evaluado | No evaluado |
| e024 | 44 | 25,30 % | 25,65 % | 99,40 % | 100,00 % | No evaluado | No evaluado |

Medias reportadas: exact match de desarrollo 25,60 % ± 0,30 pp (3 semillas); exact match de held-out 25,32 % ± 0,35 pp (3 semillas). Las columnas de Stockfish son métricas independientes de búsqueda de raíz de un movimiento (Stockfish 19, 10.000 nodos), no recompensa de PV archivada ni fuerza de partida completa. Los valores ausentes indican que el endpoint no fue evaluado con motor. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base de 2,8B; en FP16 se sitúa en torno a 5-6 GB solo para pesos, más overhead de contexto y activaciones; el adaptador LoRA añade una cantidad marginal. No hay cifras oficiales en la información disponible.
- GPU recomendadas: para el base en FP16, GPUs con 8-16 GB como RTX 3080/4080/4090 son suficientes; para serving con mayor concurrencia, A100 o H100. No hay datos de latencia ni throughput publicados.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 de 12 GB o superiores con cuantización del base; el adaptador en sí es de 0,1 GB.
- Opciones de despliegue: carga con PEFT contra el base `Waterhorse/chessgpt-chat-v1`; para serving, vLLM o TGI con soporte de adaptadores LoRA; llama.cpp/Ollama requerirían fusionar el adaptador con el base antes de cuantizar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chess-chessgpt-2.8b-legal-grpo-binary (este) | ~2,8B (base) + LoRA | No disponible | Ajedrez, GRPO con recompensa binaria de legalidad | Apache 2.0 | Hugging Face, 4 descargas |
| Waterhorse/chessgpt-chat-v1 | ~2,8B | No disponible | Ajedrez, chat y generación | Apache 2.0 (declarada) | Hugging Face (modelo base) |
| Modelos de ajedrez tipo Leela Chess Zero | Órdenes de magnitud mayores | No aplica | Búsqueda con MCTS y red neuronal | GPL y otras | Proyecto LCZero |
| Motores clásicos (Stockfish) | No aplica (no neuronal) | No aplica | Búsqueda alfa-beta | GPLv3 | Estándar de facto |

La comparación directa con motores de ajedrez no es homogénea: este adaptador es un generador de jugadas de un solo movimiento evaluado con exact match y legalidad, no un motor de búsqueda. No se dispone de comparativas publicadas frente a otros adaptadores LoRA de ajedrez en la información proporcionada.

## Limitaciones y advertencias

- Métricas descriptivas, no garantías: la model card indica explícitamente que legalidad y optimalidad no están garantizadas.
- La calidad de motor es un proxy limitado de búsqueda de raíz; no establece Elo ni fuerza de partida completa.
- El exact match de held-out ronda el 25 %, por lo que tres de cada cuatro jugadas no coinciden con la referencia, aunque sean legales.
- Las estadísticas de centipeones condicionales excluyen predicciones ilegales y con valor de mate, lo que sesga la muestra analizada.
- Sesgos conocidos: no documentados; el dominio es cerrado (ajedrez) y no se reportan análisis de sesgo.
- Riesgo de alucinación: relevante en la generación de jugadas ilegales o notación malformada, mitigado parcialmente por la tasa de legalidad del 99 % pero no eliminado.
- Limitaciones de contexto e idioma: no disponibles; el modelo está orientado a notación de ajedrez y no a lenguaje natural general.
- Licencia: Apache 2.0 permite uso comercial, pero el adaptador es un artefacto de investigación modificado, no una release oficial del upstream; el autor señala que no había fichero LICENSE ni NOTICE standalone accesible en la revisión auditada del base.
- Para producción: requiere cargar el base por separado, fijar la semilla y el prompt/tokenizer originales, y validar la legalidad de las salidas con un filtro externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OscarSantosMu/chess-chessgpt-2.8b-legal-grpo-binary
- Modelo base: https://huggingface.co/Waterhorse/chessgpt-chat-v1
- Dataset asociado (si se publica): https://huggingface.co/datasets/OscarSantosMu/chess-move-selection-lichess
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
