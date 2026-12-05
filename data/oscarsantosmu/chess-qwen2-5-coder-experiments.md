# OscarSantosMu/chess-qwen2.5-coder-experiments

## Resumen

chess-qwen2.5-coder-experiments es un repositorio de adaptadores LoRA (PEFT) de caracter investigador, desarrollado por OscarSantosMu, que ajusta el modelo base Qwen/Qwen2.5-Coder-7B-Instruct para la tarea de seleccion de jugadas de ajedrez. No se trata de un modelo completo: el repositorio contiene unicamente los pesos de los adaptadores, no los pesos base, y esta pensado como material de experimentacion academica sobre fine-tuning de modelos de codigo aplicados a un dominio estructurado como el ajedrez.

El repositorio agrupa dos experimentos (e008 y e010), ambos con semilla 42 y sobre el mismo modelo base. Cada carpeta de experimento incluye un archivo `results.json` con los registros de evaluacion y el SHA-256 de los pesos. La metrica principal reportada es el exact match en desarrollo (12,05% para e008 y 1,70% para e010) junto con la tasa de legalidad de las jugadas generadas (100,00% y 29,40% respectivamente). No se han publicado resultados en el conjunto held-out.

La relevancia de este repositorio es limitada y acotada al ambito de investigacion: no hay evaluacion final, no se reportan benchmarks estandar y no se garantiza la calidad de las jugadas. Su interes radica en documentar un protocolo de evaluacion de adaptadores LoRA sobre una tarea de dominio especifico con metricas descriptivas y verificacion de integridad de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-7B-Instruct |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores PEFT) |

## Arquitectura y entrenamiento

El repositorio contiene adaptadores LoRA entrenados mediante PEFT sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros especializado en codigo. No se detalla en la model card la configuracion del adaptador (rango, alpha, modulos objetivo), el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque se enlaza un dataset de seleccion de jugadas de Lichess (OscarSantosMu/chess-move-selection-lichess) que, segun la model card, se publica de forma condicional.

Se documentan dos experimentos con la misma semilla (42): e008 y e010. Cada carpeta incluye `results.json` con los registros de evaluacion y el hash SHA-256 de los pesos, lo que permite verificar la integridad de los artefactos. La evaluacion se separa explicitamente entre desarrollo y held-out, aunque los resultados held-out figuran como "not evaluated" en todos los casos. Las metricas de calidad con Stockfish se describen como busqueda de raiz de un solo movimiento (Stockfish 19, 10.000 nodos), no como fuerza de juego completa ni como Elo.

## Capacidades

- Generacion de jugadas de ajedrez en formato UCI a partir de un prompt de tarea especifico (se debe usar el prompt y el tokenizer originales).
- Seleccion de movimientos legales: el experimento e008 alcanza un 100,00% de legalidad en desarrollo, aunque el exact match es solo del 12,05%.
- Razonamiento sobre posiciones de ajedrez dentro de un dominio estructurado y verificable.
- Capacidades heredadas del modelo base Qwen2.5-Coder-7B-Instruct: generacion de codigo, matematicas y comprension multilingue (no evaluadas en este adaptador).
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking especifico para este adaptador.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Investigacion sobre fine-tuning de dominio: utilizar los adaptadores como punto de partida para estudiar como un modelo de codigo se adapta a una tarea de seleccion de movimientos con metricas verificables (legalidad, exact match).
- Reproducibilidad de experimentos: cargar las carpetas `experiments/e008/s42` o `experiments/e010/s42` con PEFT contra el modelo base y verificar los resultados mediante los hashes SHA-256 incluidos en `results.json`.
- Generacion de candidatos de jugadas para pipelines de analisis: usar el adaptador e008 como generador de movimientos legales en un sistema que filtre o reordene candidatos con un motor externo, dado su 100% de legalidad en desarrollo.
- Benchmarking de adaptadores LoRA: comparar el comportamiento de e008 y e010 como linea base para estudiar el efecto de cambios en el entrenamiento sobre la legalidad y el exact match.
- Docencia y formacion: emplear el repositorio como ejemplo practico de evaluacion de adaptadores PEFT con separacion entre desarrollo y held-out y verificacion de integridad de pesos.
- Estudio de metricas de ajedrez: analizar la diferencia entre legalidad de jugadas y optimalidad (exact match) usando las estadisticas de perdida en centipeones (CP loss) cuando esten disponibles.

## Benchmarks y rendimiento

| Experimento | Semilla | Exact match (desarrollo) | Legalidad (desarrollo) | Exact match (held-out) | Legalidad (held-out) | UCI (held-out) | Calidad Stockfish (quality_all) | Perdida media CP |
|---|---:|---:|---:|---|---|---|---:|---:|
| e008 | 42 | 12,05% | 100,00% | no evaluado | no evaluado | no evaluado | — | — |
| e010 | 42 | 1,70% | 29,40% | no evaluado | no evaluado | no evaluado | — | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas de Stockfish son busquedas de raiz de un solo movimiento con Stockfish 19 a 10.000 nodos y no establecen Elo ni fuerza de juego completa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia, el modelo base Qwen2.5-Coder-7B-Instruct requiere aproximadamente 14-16 GB en FP16/BF16 y en torno a 5-6 GB en cuantizacion de 4 bits, pero estos valores no se documentan para este adaptador.
- GPU recomendadas: no disponible. Para el modelo base de 7B se suelen emplear A100, H100, L40S o RTX 4090.
- Compatibilidad con GPU de consumo: no documentada; depende de la cuantizacion del modelo base, no del adaptador.
- Opciones de despliegue: la model card solo indica carga mediante PEFT contra el modelo base. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chess-qwen2.5-coder-experiments (e008/e010) | adaptador LoRA sobre 7B | no disponible | Seleccion de jugadas de ajedrez | apache-2.0 | Hugging Face (adaptadores) |
| Qwen/Qwen2.5-Coder-7B-Instruct | 7B | no disponible en esta ficha | Codigo y proposito general | apache-2.0 | Hugging Face |
| Adaptadores de ajedrez de la comunidad | no disponible | no disponible | Ajedrez | variable | no disponible |

No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos base no estan incluidos; es necesario descargar Qwen/Qwen2.5-Coder-7B-Instruct por separado.
- Los resultados held-out no han sido evaluados ("not evaluated"); las metricas reportadas son solo de desarrollo y descriptivas.
- La legalidad y la optimalidad de las jugadas no estan garantizadas; e010 muestra solo un 29,40% de legalidad en desarrollo.
- Las metricas de Stockfish son un proxy limitado de busqueda de raiz y no establecen Elo ni fuerza de juego completa.
- Las estadisticas de centipeones condicionales excluyen predicciones ilegales y con valor de mate.
- `quality_all` no se interpreta en la model card.
- Es un artefacto de investigacion, no una version oficial del modelo upstream; no se recomienda su uso en produccion sin validacion adicional.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de idioma.
- La licencia apache-2.0 se aplica a los adaptadores; deben revisarse los terminos upstream en LICENSE y licenses/.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OscarSantosMu/chess-qwen2.5-coder-experiments
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset (cuando se publique): https://huggingface.co/datasets/OscarSantosMu/chess-move-selection-lichess
