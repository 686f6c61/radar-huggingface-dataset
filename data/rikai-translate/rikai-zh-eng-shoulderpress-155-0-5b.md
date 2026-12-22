# rikai-translate/rikai-zh-eng-ShoulderPress-155-0.5B

## Resumen

rikai zh<->eng ShoulderPress 155 0.5B es un modelo de traduccion bidireccional chino-ingles de 507,6 millones de parametros, desarrollado por rikai-translate como un fine-tuning del modelo base NiuTrans/LMT-60-0.6B-Base. Su proposito es ofrecer traduccion de alta calidad en un tamano lo suficientemente pequeno para ejecutarse en dispositivos locales, incluyendo Apple Silicon mediante MLX y CPUs o GPUs modestas mediante GGUF/llama.cpp.

El modelo se distribuye en cuatro formatos: safetensors en fp16 (~1,0 GB), MLX 8-bit (539 MB), MLX 4-bit (286 MB) y GGUF en cuantizaciones Q8_0 (542 MB) y Q4_K_M (321 MB). Segun la evaluacion publicada por el autor, con un juez LLM (GPT-6 Sol) sobre 300 pasajes nuevos, obtiene una puntuacion media de 70,5 sobre 100, superando a modelos de hasta 2B parametros como Index-Translate-2B (69,3) o Hy-MT2-1.8B (68,6), y superando a PLaMo-3-Translate-0.8B (67,7) en todas las metricas reportadas.

La relevancia actual del modelo radica en su relacion calidad-tamano para traduccion zh<->en en entornos on-device, con soporte de cuantizacion agresiva (4-bit) sin perdida apreciable de calidad segun las metricas del autor (chrF++ de 53,4 en Q4_K_M frente a 53,1 en MLX 8-bit sobre una muestra de 40 items de FLORES).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basado en Qwen3, segun tags) |
| Parametros totales | 507.576.320 (~0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (safetensors), MLX 8-bit affine (group size 64), MLX 4-bit affine (group size 64), GGUF Q8_0 y Q4_K_M |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | rikai-community-license (license: other) |
| Formato de pesos | safetensors, MLX, GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de NiuTrans/LMT-60-0.6B-Base, un modelo de traduccion de 0,6B parametros. Los tags del repositorio indican arquitectura Qwen3, lo que implica un transformer decoder-only con atencion causal estandar. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset de fine-tuning ni si se aplicaron tecnicas de RLHF o DPO.

La model card indica que los datos de fine-tuning del modelo base LMT-60 incluyen NTREX-128 y los conjuntos de test WMT14-23, por lo que las evaluaciones del autor se realizan sobre conjuntos fuera de esos datos: FLORES-200 devtest, WMT24++, WMT25 y BOUQuET (5.486 items). El prompt de traduccion sigue el formato de Hy-MT en plantilla ChatML, con instrucciones en chino que especifican el idioma destino (`中文` o `英语`) y solicitan unicamente la traduccion sin explicaciones adicionales. El tokenizador GGUF usa el BPE de llama.cpp, que produce los mismos token ids que el tokenizador de Hugging Face.

## Capacidades

- Traduccion bidireccional chino-ingles (zh->en y en->zh) de pasajes completos.
- Generacion de texto conversacional (tag `conversational`, plantilla ChatML).
- Ejecucion on-device en Apple Silicon via MLX (8-bit y 4-bit) y en CPU/GPU via llama.cpp/GGUF.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion local en aplicaciones de escritorio: el modelo en formato MLX 4-bit (286 MB) puede integrarse en aplicaciones macOS para traducir texto seleccionado sin enviar datos a la nube, gracias a su tamano reducido y a la ausencia de dependencias de red.
- Traduccion de documentacion tecnica en pipelines de CI: con GGUF Q8_0 (542 MB) y llama.cpp, puede ejecutarse en runners sin GPU para traducir README, changelogs o mensajes de interfaz entre chino e ingles de forma determinista (decodificacion greedy).
- Subtitulado y localizacion de contenido: la ventana de contexto (no disponible) y la capacidad de traducir pasajes completos lo hacen adecuado para traducir guiones o subtitulos por bloques, con el prompt de ChatML que evita explicaciones adicionales.
- Atencion al cliente bilingue en dispositivos embebidos: el modelo puede traducir mensajes de usuarios entre zh y en en tiempo real en dispositivos con poca memoria, al caber en menos de 600 MB en cuantizacion 8-bit.
- Traduccion de correos y mensajes en clientes de correo: integrable via llama-cpp-python en plugins de escritorio para traducir hilos de conversacion zh<->en sin salir del cliente.
- Evaluacion comparativa de traduccion automatica: sirve como linea base ligera para investigadores que necesitan un traductor zh<->en de referencia en experimentos con restricciones de recursos, dado que supera a modelos de hasta 2B en el juez LLM del autor.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Metrica | rikai 0.5B | Haidass-143M | T5-en-ru-zh-base | SMaLL-100 | LMT-60-0.6B | PLaMo-3-0.8B | LMT-60-1.7B | Hy-MT2-1.8B | Index-Translate-2B |
|---|---|---|---|---|---|---|---|---|---|
| Juez LLM (GPT-6 Sol), 0-100 ↑ | **70,5** | 37,4 | 32,0 | 37,3 | 57,9 | 67,7 | 64,9 | 68,6 | 69,3 |
| 4 conjuntos de test, BLEU ↑ | **37,59** | 24,13 | 23,29 | 21,80 | 34,26 | 35,29 | 37,59 | 34,88 | 36,10 |
| 4 conjuntos de test, chrF++ ↑ | **38,31** | 30,90 | 27,42 | 26,77 | 36,32 | 37,23 | 39,04 | 36,75 | 37,57 |
| FLORES-200 devtest, BLEU ↑ | **37,36** | 27,47 | 25,15 | 23,55 | 35,47 | 35,81 | 38,73 | 33,69 | 35,62 |
| FLORES-200 devtest, chrF++ ↑ | **43,26** | 37,31 | 34,46 | 33,21 | 43,38 | 42,32 | 45,76 | 40,99 | 42,47 |
| 7 conjuntos de test, CometKiwi ↑ | **82,08** | 79,53 | 73,76 | 72,27 | 81,34 | 81,48 | 82,35 | 82,63 | 82,38 |
| FLORES-200 devtest, CometKiwi ↑ | **84,79** | 83,02 | 78,63 | 77,55 | 84,23 | 84,52 | 84,83 | 84,94 | 84,95 |
| FLORES-200 devtest, MetricX-24 error ↓ | **1,61** | 2,24 | 4,06 | 4,82 | 1,97 | 1,70 | 1,55 | 1,42 | 1,49 |

Notas metodologicas del autor: todos los modelos se decodifican en greedy a 8-bit (MLX) con su prompt recomendado; Haidass-Translate-2.0, T5-en-ru-zh y SMaLL-100 se ejecutan en PyTorch a precision completa por no tener build MLX, y los dos ultimos son modelos a nivel de frase. El juez LLM evalua 300 pasajes nuevos (150 zh->en, 150 en->zh) con doble juicio y promedio. La bateria principal son 12.538 items con referencias humanas en 7 conjuntos (8.191 en->zh y 4.347 zh->en). En una muestra de 40 items de FLORES, los GGUF obtienen chrF++ de 53,0 (Q8_0) y 53,4 (Q4_K_M) frente a 53,1 de MLX 8-bit.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,0 GB en fp16 (safetensors), ~542 MB en GGUF Q8_0, ~539 MB en MLX 8-bit, ~321 MB en GGUF Q4_K_M y ~286 MB en MLX 4-bit.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM (RTX 3050, RTX 4060, etc.) puede ejecutar el modelo en fp16; en cuantizacion 4-bit cabe en GPUs integradas y en Apple Silicon con 8 GB unificados.
- Cabe en consumer GPU: si, en practicamente cualquier GPU moderna, incluidas GTX 1650 o superiores, y en Apple Silicon via MLX.
- Opciones de despliegue: transformers (safetensors), mlx-lm (MLX 8-bit/4-bit), llama.cpp / llama-cpp-python (GGUF), text-generation-inference (endpoints compatibles).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Juez LLM (0-100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rikai zh<->eng ShoulderPress 155 0.5B | 0,5B | No disponible | 70,5 | rikai-community-license | HF (safetensors, MLX, GGUF) |
| PLaMo-3-Translate-0.8B | 0,8B | No disponible | 67,7 | No disponible | HF |
| Hy-MT2-1.8B | 1,8B | No disponible | 68,6 | No disponible | HF |
| Index-Translate-2B | 2B | No disponible | 69,3 | No disponible | HF |
| LMT-60-0.6B | 0,6B | No disponible | 57,9 | No disponible | HF |

El modelo de rikai obtiene la mejor puntuacion del juez LLM de la comparativa con el menor numero de parametros, y supera a PLaMo-3-Translate-0.8B en todas las metricas reportadas (BLEU, chrF++, CometKiwi y MetricX-24). Frente a modelos de 1,8B y 2B queda cerca en BLEU y chrF++, aunque ligeramente por debajo en CometKiwi y MetricX-24.

## Limitaciones y advertencias

- Solo soporta chino e ingles; no hay soporte multilingue fuera de ese par.
- La licencia rikai-community-license es de tipo "other"; deben revisarse sus terminos antes de uso comercial, ya que no se detallan en la informacion disponible.
- Riesgo de alucinacion en pasajes largos o ambiguos, comun en modelos de traduccion de 0,5B; la decodificacion greedy recomendada reduce la variabilidad pero no elimina errores de sentido.
- La longitud de contexto no esta documentada, por lo que conviene trocear documentos largos en pasajes.
- El modelo no dispone de capacidades de tool calling, agentes ni vision; es exclusivamente un traductor conversacional.
- Las metricas de calidad provienen del propio autor y del juez LLM elegido por el; no hay evaluaciones independientes publicadas.
- En MetricX-24 (error) queda por detras de Hy-MT2-1.8B, Index-Translate-2B y LMT-60-1.7B, lo que sugiere que modelos mas grandes pueden ser preferibles cuando la precision de sentido es critica.
- El prompt de traduccion esta en chino y sigue el formato de Hy-MT; desviarse de esa plantilla puede degradar la calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rikai-translate/rikai-zh-eng-ShoulderPress-155-0.5B
- Modelo base: https://huggingface.co/NiuTrans/LMT-60-0.6B-Base
- Paper referenciado (arXiv:2511.07003): https://arxiv.org/abs/2511.07003
- Subcarpeta MLX 8-bit: https://huggingface.co/rikai-translate/rikai-zh-eng-ShoulderPress-155-0.5B/tree/main/mlx-8bit
- Subcarpeta MLX 4-bit: https://huggingface.co/rikai-translate/rikai-zh-eng-ShoulderPress-155-0.5B/tree/main/mlx-4bit
- Subcarpeta GGUF: https://huggingface.co/rikai-translate/rikai-zh-eng-ShoulderPress-155-0.5B/tree/main/gguf
- Licencia: https://huggingface.co/rikai-translate/rikai-zh-eng-ShoulderPress-155-0.5B/blob/main/LICENSE
