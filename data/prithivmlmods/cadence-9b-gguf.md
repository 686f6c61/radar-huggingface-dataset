# prithivMLmods/cadence-9b-GGUF

## Resumen

Cadence-9b-GGUF es la distribucion en formato GGUF del modelo Cadence-9B, un checkpoint de generacion de texto de 9.197.093.888 parametros desarrollado por Abhishek Eswaran (New Measure) y publicado originalmente el 7 de diciembre de 2026. El modelo parte de Qwen/Qwen3.5-9B y se ha afinado especificamente para producir prosa natural, con estilo humano, evitando las formulas repetitivas y el tono caracteristico de los modelos generativos (lo que el autor denomina "AI slop"). Esta version GGUF ha sido cuantizada por prithivMLmods mediante llama.cpp y esta pensada para inferencia local eficiente.

La relevancia del modelo radica en su enfoque: no busca maximizar benchmarks de razonamiento, sino la naturalidad estilistica. El autor reporta que reduce a la mitad la puntuacion SlopBench respecto al modelo base (10.79 frente a 23.06 con temperatura 0.9) y que supera a un baseline de 27B en detectores externos retenidos (29/30 clasificados como humanos en Pangram 4 y 28/30 en GPTZero con temperatura 1.0, frente a 0/30 del modelo base). Se distribuye con licencia Apache 2.0, aunque la model card original del checkpoint base no especifica una etiqueta de licencia explicita.

La version GGUF incluye soporte de Multi-Token Prediction (MTP) para decodificacion especulativa integrada en los propios pesos, lo que acelera la inferencia local sin necesidad de un modelo borrador separado. El repositorio ocupa 116.2 GB y esta etiquetado como compatible con endpoints y orientado a conversacion, con soporte exclusivo del idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B); soporte de Multi-Token Prediction (MTP) en los GGUF |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizado con llama.cpp); el autor menciona tambien BF16 merged y MLX 4-bit en el ecosistema, pero no se detallan los niveles GGUF concretos |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo); BF16 safetensors en el checkpoint base; MLX 4-bit en conversion de la comunidad |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer de Qwen/Qwen3.5-9B y se ha afinado en dos etapas con el modo de razonamiento (thinking) desactivado. La primera etapa consiste en un LoRA SFT con rango 64 sobre 22.944 textos humanos depurados anteriores a noviembre de 2022 (procedentes de OpenWebText, EnronSent y SHP), emparejados con borradores sinteticos deliberadamente descuidados, briefs y cabeceras de persona. La segunda etapa aplica DPO contrastivo on-policy con rango 32 sobre 7.940 pares, prefiriendo la escritura humana anterior a 2022 frente a las salidas del Qwen3.5-9B base, manteniendo los detectores de IA estrictamente fuera del entrenamiento para evitar sobreajuste a ellos.

La innovacion tecnica destacable en esta distribucion GGUF es la integracion de Multi-Token Prediction (MTP), que incorpora cabeceras de salida adicionales en la arquitectura principal para predecir varios tokens futuros en una sola pasada. Esto habilita decodificacion especulativa sin modelo borrador separado, acelerando la inferencia local. El autor recomienda desplegar con vLLM (>= 0.17) o Transformers (>= 5.x) usando `enable_thinking=False` y `min_p=0.05`.

## Capacidades

- Generacion de texto en ingles con estilo natural y humano, orientada a prosa y reescritura.
- Reduccion de formulas repetitivas y tono generico caracteristico de LLM (menor "AI slop").
- Modo conversacional (etiqueta `conversational` en el repo).
- Reescritura de textos manteniendo registro humano.
- Inferencia acelerada mediante decodificacion especulativa MTP integrada en los GGUF.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Reescritura editorial: el modelo puede reformular borradores o textos genericos para que suenen a escritura humana, aprovechando su entrenamiento DPO contra salidas tipicas de LLM; adecuado para equipos de contenido que necesitan pulir texto sin reescribir manualmente.
- Generacion de prosa para blogs y newsletters: su objetivo de estilo natural lo hace util para producir articulos en ingles con tono menos artificial, reduciendo la percepcion de texto generado por IA.
- Humanizacion de contenido generado: dado su rendimiento reportado frente a detectores (Pangram 4, GPTZero), puede emplearse en flujos donde se busca un registro mas organico, siempre con supervision editorial.
- Prototipado conversacional en local: al distribuirse en GGUF y soportar llama.cpp, permite montar chatbots experimentales en ingles sobre hardware de consumo sin infraestructura cloud.
- Evaluacion de estilo y deteccion: util como contrapunto en investigacion sobre detectores de IA y calidad estilistica, comparando sus salidas con las del modelo base.
- Despliegue en servidores con vLLM: para servicios de generacion de texto en ingles donde se prioriza velocidad mediante MTP y decodificacion especulativa, con `enable_thinking=False`.

## Benchmarks y rendimiento

| Metrica | Cadence-9B | Qwen3.5-9B base | Baseline 27B |
|---|---|---|---|
| SlopBench (temperatura 0.9) | 10.79 | 23.06 | no disponible |
| Pangram 4 (temperatura 1.0, clasificados como humanos) | 29/30 | 0/30 | igual o mejor que el baseline |
| GPTZero (temperatura 1.0, clasificados como humanos) | 28/30 | 0/30 | igual o mejor que el baseline |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; para un modelo de 9.197 millones de parametros en GGUF, el consumo depende del nivel de cuantizacion elegido (los niveles de cuantizacion concretos del repo no se detallan).
- GPU recomendadas: no especificadas en la informacion disponible.
- Cabe en GPU de consumo: previsiblemente si en cuantizaciones bajas (por el tamano de 9B en GGUF), aunque no se confirman niveles ni requisitos exactos.
- Opciones de despliegue: llama.cpp (cuantizacion realizada con esta herramienta), vLLM (>= 0.17) y Transformers (>= 5.x) segun el autor; tambien existe conversion MLX 4-bit de la comunidad.
- Latencia y throughput: no disponibles; el autor indica que MTP acelera la inferencia local mediante decodificacion especulativa, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cadence-9B (este) | 9.197 M | no disponible | Prosa natural / anti-slop, ingles | apache-2.0 | GGUF, BF16, MLX 4-bit |
| Qwen3.5-9B (base) | ~9B | no disponible | Generacion general | no disponible en la informacion | Transformers |
| Baseline 27B (sin identificar) | ~27B | no disponible | Generacion general | no disponible | no disponible |

La informacion disponible solo permite comparar con el modelo base Qwen3.5-9B y con un baseline de 27B no identificado; no se aportan datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan capacidades multilingues.
- No se especifica la longitud de contexto, lo que dificulta planificar cargas con ventanas largas.
- Riesgo de alucinacion inherente a los modelos generativos; el foco en estilo no garantiza veracidad factual.
- El entrenamiento excluye deliberadamente detectores de IA, pero el rendimiento frente a detectores puede degradarse con el tiempo a medida que estos evolucionan.
- La model card original del checkpoint base no incluye una etiqueta de licencia explicita; esta distribucion GGUF declara apache-2.0, conviene verificar la cadena de licencias antes de uso comercial.
- No se documentan capacidades de tool calling, agentes o vision; no debe asumirse su disponibilidad.
- Los niveles de cuantizacion GGUF incluidos no se detallan, por lo que el equilibrio calidad/VRAM debe validarse empiricamente.
- El modo thinking debe permanecer desactivado (`enable_thinking=False`) segun las recomendaciones del autor; su activacion no esta soportada por el entrenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/cadence-9b-GGUF
- Modelo base del checkpoint: https://huggingface.co/abhisheke203/cadence-9b
- Conversion GGUF de la comunidad: https://huggingface.co/bartowski/abhisheke203_cadence-9b-GGUF
- Conversion MLX 4-bit: https://huggingface.co/cgenco/cadence-9b-mlx-4bit
- llama.cpp: https://github.com/ggml-org/llama.cpp
