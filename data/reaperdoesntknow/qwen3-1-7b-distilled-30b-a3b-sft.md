# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT

## Resumen

Qwen3-1.7B-Distilled-30B-A3B-SFT es un modelo de lenguaje denso de 2.031.739.904 parametros (aproximadamente 2B) desarrollado por el usuario reaperdoesntknow bajo la marca Convergent Intelligence LLC. Se construye en dos etapas sobre la base Qwen3-1.7B: primero una destilacion de conocimiento desde el profesor MoE Qwen3-30B-A3B-Instruct-2507 sobre 6.122 muestras de chain-of-thought de dominios STEM, y despues un ajuste supervisado (SFT) sobre datos de instrucciones legales del dataset Alignment-Lab-AI/Lawyer-Instruct.

La tesis del autor es que ensenar primero *como razonar* (destilacion) y despues *sobre que razonar* (SFT) produce mejores resultados que el SFT directo sobre un modelo base, ya que este ultimo tiende al pattern matching mientras que el modelo destilado aplica estructuras de razonamiento aprendidas a dominios nuevos. El resultado es un modelo compacto orientado a edge computing que combina un backbone de razonamiento STEM con capacidad de seguir instrucciones en el ambito legal.

El modelo esta publicado bajo licencia Apache 2.0, solo soporta ingles, y su relevancia radica en la tecnica de entrenamiento: la funcion de perdida con ponderacion de la derivacion (proof-weighted cross-entropy al 55%) combinada con divergencia KL de destilacion (45%) a temperatura 2.0, un enfoque poco habitual en modelos de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (modelo denso; el profesor MoE tenia ~3B activos de 30B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 2B parametros que hereda la arquitectura de Qwen3-1.7B. El entrenamiento se divide en dos etapas. La primera es una destilacion de conocimiento desde Qwen3-30B-A3B-Instruct-2507 (MoE con 30B totales y ~3B activos por token) sobre 6.122 muestras STEM de chain-of-thought agregadas de 12 subconjuntos (Physics 2.254, Linear Algebra 667, Differential Equations 636, Electromagnetism 580, Mathematics 576, Engineering 574, Classical Mechanics 343, Theoretical Mechanics 307, Advanced Calculus 268, Modern Physics 177, Physiology 114, Molecular Biology 71). El split es 95/5 (5.815 train, 307 eval) con semilla 42.

La innovacion tecnica principal es la funcion de perdida combinada: `L = 0.55 * CE_weighted + 0.45 * KD_kl`. La cross-entropy pondera los tokens dentro de la region de derivacion (`Proof:` a `Final Answer:`) con un peso que decae linealmente de 2.5x a 1.5x, forzando al estudiante a aprender la cadena de razonamiento en lugar del formato de respuesta. La divergencia KL se calcula a temperatura T=2.0 escalada por T al cuadrado, transfiriendo la estructura de incertidumbre del profesor. Hiperparametros: 1 epoca, batch efectivo 8 (1x8 acumulacion), AdamW con weight decay 0.01, learning rate 1.5e-5 a 1e-6 con cosine y 30 pasos de warmup, gradient clipping 1.0, precision bf16. La segunda etapa aplica SFT con TRL SFTTrainer sobre Alignment-Lab-AI/Lawyer-Instruct (split 95/5, 1 epoca, batch efectivo 8 con 2x4 acumulacion).

## Capacidades

- Generacion de texto y razonamiento estructurado paso a paso en dominios STEM (fisica, matematicas, algebra lineal, ecuaciones diferenciales, electromagnetismo, mecanica, biologia molecular).
- Produccion de derivaciones rigurosas con formato explicito de problema, prueba y respuesta final.
- Razonamiento legal y analisis de casos tras la etapa de SFT: interpretacion estatutaria, identificacion de premisas y encadenamiento logico.
- Seguimiento de instrucciones en formato `### Instruction:` / `### Response:`.
- Inferencia ligera apta para entornos edge por su tamano de ~2B parametros.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el backbone de CoT podria habilitarlo pero no se declara.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (vision, audio, thinking mode explicito): no disponibles.

## Casos de uso

- Tutoria STEM automatizada: el modelo puede generar derivaciones paso a paso de problemas de fisica o matematicas, util para plataformas educativas que necesitan explicar el procedimiento y no solo la respuesta, gracias al entrenamiento proof-weighted.
- Analisis legal asistido: tras el SFT sobre Lawyer-Instruct, puede redactar analisis de casos, interpretar clausulas y estructurar argumentaciones para herramientas de apoyo a profesionales juridicos (con supervision humana).
- Despliegue en dispositivos edge: con ~2B parametros y 4.1 GB de repo en safetensors, es viable en hardware de gama consumer o industrial embebido para asistentes locales sin conexion.
- Generacion de documentacion tecnica con razonamiento: puede producir explicaciones derivadas de principios fisicos o matematicos para manuales de ingenieria.
- Prototipado rapido de pipelines de razonamiento: sirve como modelo de bajo coste para validar arquitecturas de agentes que requieran CoT antes de escalar a modelos mayores.
- Investigacion en destilacion: util como caso de estudio reproducible de la tecnica proof-weighted CE + KL para experimentos academicos sobre transferencia de razonamiento desde profesores MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4-5 GB para los pesos (2.03B parametros a 2 bytes) mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion 8-bit: ~2-3 GB; en 4-bit: ~1.5-2 GB (estimacion, no hay cuantizaciones publicadas).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) para bf16; A100/H100 no necesarias por el tamano.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6-8 GB de VRAM.
- Opciones de despliegue: transformers (nativo, pesos safetensors), llama.cpp y Ollama requeririan conversion a GGUF (no publicada), vLLM y TGI son viables con los pesos safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B-SFT | 2.03B | no disponible | Apache 2.0 | Destilado STEM + SFT legal, solo ingles |
| Qwen3-1.7B (base) | 1.7B | no disponible | Apache 2.0 | Modelo original sin destilacion ni SFT |
| Qwen3-30B-A3B-Instruct-2507 (profesor) | 30B totales / ~3B activos | no disponible | Apache 2.0 | MoE profesor; mucho mayor coste de inferencia |
| reaperdoesntknow/Qwen3-1.7B-STEM-Proof-Distilled | ~1.7B | no disponible | Apache 2.0 | Etapa 1 del pipeline, sin SFT legal |

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta validado y probablemente sea deficiente.
- El SFT legal se realizo sobre un unico dataset (Lawyer-Instruct) con 1 epoca, lo que puede producir sobreajuste a ese estilo y escasa generalizacion a otras tareas de instrucciones.
- Riesgo de alucinacion en derivaciones STEM y en afirmaciones legales; el modelo no tiene mecanismos de verificacion y puede generar cadenas plausibles pero incorrectas.
- La longitud de contexto no esta documentada; no se debe asumir la ventana nativa de Qwen3-1.7B sin verificacion.
- Solo 6.122 muestras de destilacion y 1 epoca implican un entrenamiento ligero; el backbone de razonamiento puede ser fragil fuera de los dominios cubiertos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni evaluaciones de seguridad; el uso en produccion legal requeriria auditoria y supervision humana.
- No hay cuantizaciones oficiales publicadas, lo que limita el despliegue inmediato en llama.cpp/Ollama sin conversion manual.
- El modelo tiene 0 likes y 636 descargas, sin validacion comunitaria significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Modelo base (etapa intermedia): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Salida de la etapa 1: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-STEM-Proof-Distilled
- Profesor MoE: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset SFT legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Autor de datasets STEM: https://huggingface.co/0xZee
- Documentacion TRL SFTTrainer: https://huggingface.co/docs/trl/en/sft_trainer
