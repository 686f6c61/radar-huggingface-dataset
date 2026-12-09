# rahul05ranjan/hydra-nano-git

## Resumen

Hydra Nano es un modelo de lenguaje de 752 millones de parámetros desarrollado por rahul05ranjan, obtenido mediante fine-tuning de Qwen/Qwen3.5-0.8B. Su propósito es muy específico: actuar como el motor de decisión de Hydra, una herramienta de línea de comandos que un agente de programación de frontera (Claude Code, Codex y similares) invoca para delegar trabajo rutinario y de solo lectura sobre un repositorio. En lugar de que el agente grande ejecute comandos ruidosos como suites de tests o builds completos, Hydra pide al modelo que elija entre un menú fijo de sondas de solo lectura y ejecute únicamente la seleccionada.

El modelo no es un asistente generalista: es un planificador especializado en cinco tareas (Git, búsqueda de ficheros, lectura por tramos, digestión de logs de test/build e inspección del sistema operativo), cada una con su propia "cabeza" de evaluación. Esta especialización le permite obtener tasas de acierto muy altas en esas tareas concretas pese a su tamaño reducido, a costa de un rendimiento modesto en benchmarks de conocimiento general.

Es relevante ahora porque demuestra una vía práctica para reducir coste y latencia en pipelines de agentes: un modelo de menos de 1B de parámetros, con licencia Apache 2.0 y pesos disponibles en safetensors y GGUF, que puede ejecutarse en local y descargar de trabajo a modelos de frontera mucho más caros. El contexto máximo no está especificado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5; familia qwen3_5_text) |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (disponible en el repo); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5, y se distribuye como fine-tuning sobre esa base. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO. La arquitectura interna concreta (número de capas, dimensiones de atención, tipo de atención) tampoco se especifica más allá de su pertenencia a la familia qwen3_5_text.

La innovación destacable no es arquitectónica sino de diseño de tarea: el modelo se entrena y evalúa contra cinco "cabezas" funcionales diferenciadas (Git, Files, Read, Test y OS), cada una con su propio conjunto de evaluación de 1.000 tareas. El modelo selecciona entre un menú fijo de sondas de solo lectura y produce la planificación y la evidencia necesarias para que el CLI de Hydra ejecute la acción elegida. No se han publicado detalles sobre decodificación especulativa ni otras optimizaciones de inferencia.

## Capacidades

- Planificación de sondas Git de solo lectura y selección de evidencia (96,3 % de acierto declarado en git1).
- Planificación de términos de búsqueda de código en el repositorio (cabeza Files, 98,0 % declarado).
- Selección de tramos de fichero para lectura (cabeza Read, 98,2 % declarado).
- Digestión de logs de tests y builds (cabeza Test, 97,5 % declarado).
- Planificación de inspección del sistema operativo de solo lectura (cabeza OS, 100 % declarado sobre salidas sintéticas).
- Soporte de tool calling / function calling, evaluado con BFCL v4 (AST no-live 73,77; AST live 65,51).
- Capacidad conversacional básica y generación de texto, heredada de la base Qwen3.5-0.8B.
- Multilingüe limitado: la model card declara únicamente inglés.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Delegación de trabajo de repositorio desde un agente de frontera: el agente grande invoca Hydra Nano para decidir qué sonda de solo lectura lanzar (por ejemplo, un `git log` acotado o una búsqueda de ficheros) en lugar de ejecutar comandos ruidosos por sí mismo, reduciendo coste y latencia.
- Triaje de logs de tests y builds: el modelo digiere la salida de una suite y selecciona los tramos relevantes para que el agente de frontera reciba solo la evidencia necesaria, con una tasa declarada del 97,5 % en la cabeza Test.
- Búsqueda de código guiada: dado un objetivo, el modelo planifica los términos de búsqueda y los ficheros candidatos, adecuado para repositorios grandes donde el agente no puede leerlo todo.
- Inspección de entorno local: planificación de comandos de solo lectura sobre el sistema operativo (versiones, rutas, configuración) antes de que el agente decida acciones de escritura.
- Ejecución local y offline en estaciones de desarrollo: al caber en CPU y GPU de consumo y distribuirse en GGUF, puede correr con llama.cpp sin enviar código del repositorio a un servicio externo.
- Componente de un pipeline de CI/CD: integrado como paso de análisis previo que decide qué comprobaciones de solo lectura ejecutar y resume sus resultados para el resto del pipeline.
- Prototipado de agentes con presupuesto ajustado: sirve como planificador barato en arquitecturas multi-agente donde un modelo pequeño filtra y un modelo grande decide.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Planificación Git de solo lectura | git1 (sellado, 1.000 tareas) | Solved | 96,3 |
| Planificación Git de solo lectura | git1 | Solved, ponderado por uso | 96,17 |
| Búsqueda de código (cabeza Files) | Files holdout (1.000) | Solved | 98,0 |
| Tramos de fichero (cabeza Read) | Read holdout (1.000) | Solved | 98,2 |
| Digestión de logs (cabeza Test) | Test holdout 2 (1.000) | Solved | 97,5 |
| Inspección de OS (cabeza OS) | OS holdout (1.000, salidas sintéticas) | Solved | 100,0 |
| Todas las cabezas, enunciados nuevos | Holdout 3 (10.000, 2.000 por cabeza) | Solved, todas | 97,87 |
| Holdout 3, desglose | Holdout 3 | Git / Files / Read / Test / OS | 97,2 / 98,1 / 97,55 / 97,5 / 99,0 |
| Function calling BFCL v4 no-live | BFCL v4 | AST accuracy | 73,77 |
| Function calling BFCL v4 no-live | BFCL v4 | Irrelevance detection | 42,5 |
| Function calling BFCL v4 live | BFCL v4 | AST accuracy | 65,51 |
| Function calling BFCL v4 live | BFCL v4 | Irrelevance / Relevance detection | 27,49 / 93,75 |
| Function calling BFCL v4 multi-turn | BFCL v4 | Multi-turn accuracy | 3,0 |
| Conocimiento (MMLU, 0-shot) | cais/mmlu | Accuracy | 49,23 |
| Razonamiento científico (ARC-Challenge, 0-shot) | ai2_arc | acc_norm | 38,31 |
| Sentido común (HellaSwag, 0-shot) | Rowan/hellaswag | acc_norm | 49,89 |
| Matemáticas de primaria (GSM8K, 5-shot) | openai/gsm8k | Exact match flexible / estricto | 44,12 / 43,9 |
| Seguimiento de instrucciones (IFEval) | google/IFEval | Prompt-level / Instruction-level strict | 54,16 / 63,91 |

El patrón es claro: rendimiento muy alto en las tareas especializadas para las que fue entrenado y rendimiento bajo en conocimiento general y razonamiento, coherente con su tamaño de 0,75B. El dato de multi-turn de BFCL (3,0) indica una limitación severa en conversaciones de función con varios turnos.

## Requisitos de hardware

- VRAM estimada: en FP16, aproximadamente 1,5 GB de pesos; en cuantización de 8 bits, en torno a 0,8 GB; en 4 bits, alrededor de 0,4-0,5 GB (estimaciones a partir de los 752 millones de parámetros; no publicadas por el autor).
- GPU recomendadas: cualquier GPU de consumo moderna sirve; una RTX 3060, RTX 4060 o RTX 4090 ejecutan el modelo sin problema. Para lotes grandes o despliegue con vLLM, una A10 o L4 es suficiente; A100/H100 no son necesarias.
- Cabe en GPU de consumo: sí, en todas las GPU con 4 GB o más de VRAM, e incluso en CPU.
- Opciones de despliegue: llama.cpp y Ollama mediante los pesos GGUF del repo; transformers para safetensors; vLLM y TGI son viables aunque no se documentan explícitamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hydra Nano (rahul05ranjan) | 752 M | No disponible | Planificador de solo lectura para agentes de código | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3.5-0.8B (modelo base) | ~0,8 B | No disponible | Modelo generalista | No disponible en la información | Hugging Face |
| Qwen2.5-Coder-0.5B / 1.5B | 0,5-1,5 B | 32 K (versiones Qwen2.5) | Generación y asistencia de código | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables entre estos modelos en la información proporcionada; la comparación se limita a tamaño, licencia y enfoque.

## Limitaciones y advertencias

- Conocimiento general limitado: MMLU 49,23, ARC-Challenge 38,31 y GSM8K 44,12 indican que no es adecuado como asistente generalista ni para razonamiento matemático o científico.
- Multi-turn muy débil: 3,0 de acierto en BFCL v4 multi-turn hace desaconsejable su uso en conversaciones de función con varios turnos.
- Detección de irrelevancia baja: 42,5 en no-live y 27,49 en live, lo que implica riesgo de invocar herramientas cuando no procede.
- Solo inglés: la model card declara únicamente `en`; el rendimiento en castellano no está evaluado.
- Resultados no verificados: todas las métricas son declaradas por el autor (`verified: false`) y los conjuntos de evaluación son propios (hydra/*), no benchmarks estándar en la mayoría de casos.
- La cabeza OS alcanza el 100 % sobre salidas sintéticas, lo que no garantiza el mismo rendimiento sobre entornos reales.
- Riesgo de alucinación en la planificación de comandos: aunque el diseño es de solo lectura, una selección errónea de sonda puede producir evidencia irrelevante o diagnósticos equivocados.
- Licencia Apache 2.0 permite uso comercial, pero no se ofrece garantía alguna por parte del autor.
- El contexto máximo no está documentado, lo que dificulta dimensionar su uso con repositorios o logs muy grandes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rahul05ranjan/hydra-nano-git
- Repositorio Hydra: https://github.com/rahul05ranjan/hydra
- Benchmarks públicos de Hydra: https://github.com/rahul05ranjan/hydra/tree/main/evals/public
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Berkeley Function Calling Leaderboard: https://gorilla.cs.berkeley.edu/leaderboard.html
