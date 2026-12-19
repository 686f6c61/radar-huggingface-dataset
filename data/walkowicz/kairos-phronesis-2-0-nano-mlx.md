# Walkowicz/kairos-phronesis-2.0-nano-mlx

## Resumen

Kairos Phronesis 2.0 Nano (MLX) es una distribucion nativa para Apple Silicon del modelo Kairos Phronesis 2.0 Nano, un modelo de 1.080 millones de parametros (1.08B) afinado a partir del checkpoint base IFM/K2-Horizon-0.9B. Lo publica el usuario Walkowicz en Hugging Face bajo licencia Apache 2.0, con el objetivo de ofrecer un modelo pequeno orientado a la toma de decisiones ("decision model") y a un patron de razonamiento rapido de tipo "system one", con capacidad de abstencion activa y calibracion de confianza.

El modelo esta pensado para entornos de inferencia local en equipos con chip de Apple mediante la libreria MLX (mlx-lm), y se distribuye en tres variantes de precision: bf16, 8 bits y 5 bits, con cuantizacion afina de grupo g=64 y paridad de dequantizacion verificada (coseno 0.9996 en 8 bits y 0.9985 en 5 bits). Es bilingue ingles y portugues de Brasil, con un reparto declarado de 50% EN / 50% PT-BR en el entrenamiento sin destilacion.

Su relevancia actual radica en que combina un tamano muy reducido (apto para portatiles y mini-PC con memoria unificada) con tecnicas de ajuste fino contrastivo, GRPO con recompensas verificables (RLVR) y calibracion explicita, lo que lo hace interesante para evaluar modelos de decision pequenos frente a LLM generalistas de mayor tamano en tareas de clasificacion, abstencion y respuestas estructuradas en JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se especifica variante concreta en la informacion disponible) |
| Parametros totales | 1.08B (checkpoint base IFM/K2-Horizon-0.9B, ~0.9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16, 8 bits y 5 bits con cuantizacion afina de grupo g=64 (MLX) |
| Idiomas soportados | Ingles (en) y portugues de Brasil (pt/pt-br) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (libreria mlx); existe edicion GGUF/Ollama en el repo hermano Walkowicz/kairos-phronesis-2.0-nano |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo parte del checkpoint base IFM/K2-Horizon-0.9B y se ha afinado mediante un proceso de SFT contrastivo seguido de GRPO (Group Relative Policy Optimization) con recompensas verificables (RLVR), junto con un paso de calibracion. La model card menciona explicitamente "Contrastive SFT + GRPO RLVR + Calibrated" y un reparto de datos 50% EN / 50% PT-BR "zero-distillation", es decir, sin destilacion de un modelo mayor. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas adicionales de DPO o RLHF clasico.

La innovacion tecnica destacable es el enfoque en "decision index" y "system-one": el modelo esta optimizado para emitir decisiones rapidas y calibradas, con capacidad de abstencion activa (el modelo puede declarar que no sabe) y salida estructurada en JSON en una proporcion alta de casos (88% segun la propia auditoria de 80 casos). La distribucion MLX anade cuantizacion afina con grupo g=64 y verificacion de paridad de dequantizacion frente al modelo en bf16, con valores de similitud coseno de 0.9996 (8 bits) y 0.9985 (5 bits).

## Capacidades

- Generacion de texto en ingles y portugues de Brasil, con entrenamiento equilibrado 50/50 entre ambos idiomas.
- Razonamiento orientado a decision: el modelo esta disenado para tareas de decision rapida ("system one") y evaluacion con un indice de decision propio (Decision Index, DI).
- Abstencion activa: puede declarar explicitamente que no dispone de informacion suficiente para responder, en lugar de forzar una respuesta.
- Calibracion de confianza: la model card reporta metricas de calibracion (ECE 0.1117, NLL 1.4431 en Hanno DecisionBench).
- Salida estructurada en JSON: la auditoria interna reporta un 88% de respuestas en JSON valido sobre 80 casos.
- Capacidad bilingue EN/PT-BR sin destilacion.
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion proporcionada.
- No se documenta soporte explicito de modo "thinking" ni etiquetas think en la informacion disponible.

## Casos de uso

- Clasificacion y enrutamiento de decisiones en local: el modelo puede usarse como clasificador rapido de tickets, correos o consultas en ingles o portugues, aprovechando su tamano reducido para ejecutarse en un portatil con Apple Silicon sin depender de la nube.
- Sistemas de abstencion en produccion: en flujos donde una respuesta incorrecta es costosa (por ejemplo, triaje de soporte o validacion de formularios), la capacidad de abstencion activa permite derivar los casos dudosos a un modelo mayor o a un operador humano.
- Extraccion de decisiones estructuradas en JSON: con un 88% de salida JSON valida en la auditoria interna, encaja en pipelines que necesitan un campo de decision y una justificacion breve por cada entrada.
- Asistentes bilingues EN/PT-BR de bajo coste: para aplicaciones dirigidas a usuarios de Brasil y de habla inglesa, el reparto 50/50 de entrenamiento evita el sesgo hacia un solo idioma.
- Evaluacion de calibracion y confianza: util como banco de pruebas para investigar tecnicas de calibracion (ECE, NLL) y abstencion en modelos pequenos, dado que la model card publica estas metricas.
- Prototipado en Apple Silicon: gracias a la distribucion MLX con variantes bf16, 8 bits y 5 bits, se puede integrar en flujos de desarrollo en macOS con mlx-lm sin necesidad de GPU dedicada.
- Investigacion sobre RLVR y GRPO en modelos pequenos: el modelo sirve como referencia reproducible de un pipeline SFT contrastivo + GRPO RLVR + calibracion sobre un checkpoint base de ~0.9B.

## Benchmarks y rendimiento

Los datos disponibles provienen de la propia model card del autor (auditoria interna, no de benchmarks academicos estandar). No se han publicado resultados en benchmarks como MMLU, HumanEval o GSM8K en la informacion disponible.

| Benchmark | Resultado | Notas |
|---|---|---|
| 14-Task DI Public Probe | 48.19 (+23.62) | Mejora respecto a la linea base; 5-Task 39.53; Unseen 34.20 |
| Hanno DecisionBench | 58.84% | ECE 0.1117, NLL 1.4431 |
| Gauntlet 2.0 (80 casos) | 60.00% | 88% JSON valido; Twins 5/7; Abstain 6/14 |
| Paridad MLX (g=64) | 0.9996 / 0.9985 | Coseno de dequantizacion en 8 bits y 5 bits |

Advertencia: estas cifras proceden de la evaluacion del propio autor y no de una evaluacion independiente; deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 1.08B parametros, en bf16 ocupa aproximadamente 2,2 GB de pesos; en 8 bits, en torno a 1,1-1,2 GB; en 5 bits, aproximadamente 0,7-0,8 GB (estimacion basada en el tamano de parametros, no en mediciones publicadas).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No se documenta soporte para GPU NVIDIA en esta distribucion MLX concreta; para CUDA habria que usar la edicion GGUF/Ollama del repo hermano.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon con al menos 8 GB de memoria unificada para las variantes 8 bits y 5 bits; bf16 requiere algo mas de margen.
- Opciones de despliegue: mlx-lm (libreria declarada en la model card). Para la edicion GGUF/Ollama, llama.cpp, Ollama y otros runners compatibles con GGUF.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa rigurosa con modelos de la misma categoria; la informacion proporcionada no incluye resultados de terceros ni referencias a modelos comparables. La unica referencia interna es el checkpoint base IFM/K2-Horizon-0.9B, sobre el que el modelo reporta una mejora de +23.62 en el 14-Task DI Public Probe.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kairos Phronesis 2.0 Nano (MLX) | 1.08B | no disponible | Apache 2.0 | Modelo de decision bilingue EN/PT-BR, MLX |
| IFM/K2-Horizon-0.9B (base) | ~0.9B | no disponible | no disponible | Checkpoint base del que parte el finetune |
| Alternativas de ~1B | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo bilingue EN/PT-BR, es previsible un sesgo hacia esos dos idiomas y un rendimiento degradado en otros.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; el modelo esta orientado a la abstencion activa, pero no hay garantia de que no alucine en dominios fuera de su entrenamiento.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; el soporte se limita a ingles y portugues de Brasil.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales en la informacion disponible.
- Caveats para produccion: los benchmarks publicados son internos del autor y no han sido verificados de forma independiente; el modelo esta empaquetado para MLX (Apple Silicon) y no para CUDA en esta distribucion; el tamano del repo (4.0 GB) incluye las tres variantes de precision, no solo una; el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Al ser un modelo de 1.08B, su capacidad de razonamiento complejo y de conocimiento general es limitada en comparacion con modelos de mayor tamano; esta disenado para decisiones acotadas, no para tareas abiertas de proposito general.

## Enlaces

- Hugging Face (distribucion MLX): https://huggingface.co/Walkowicz/kairos-phronesis-2.0-nano-mlx
- Edicion GGUF / Ollama: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-nano
- Auditoria de benchmarks (BENCHMARK.md): https://huggingface.co/Walkowicz/kairos-phronesis-2.0-nano-mlx/blob/main/BENCHMARK.md
- Ficha del dataset (DATASET_CARD.md): https://huggingface.co/Walkowicz/kairos-phronesis-2.0-nano-mlx/blob/main/DATASET_CARD.md
- Modelo base: https://huggingface.co/IFM/K2-Horizon-0.9B
- Libreria MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
