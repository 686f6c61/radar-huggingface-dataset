# thestashthai/Broot-65B-A6B-GGUF

## Resumen

Broot-65B-A6B-GGUF es una familia de cuantizaciones GGUF de tres niveles (Fast, Mid-Line y Flagship) publicada por el usuario thestashthai sobre el modelo base GrootTeam/Groot-65B-A6B-261023, un modelo de mezcla de expertos (MoE) descrito en la model card como hermano podado de 256 expertos de Qwen3.8-Flash-Next. El repositorio combina el modelo base con un adaptador de bucle de profundidad recurrente ("loop adapter", T=2) portado de alesha-pro/Looped-Qwen3.8-Flash-Next, de modo que las capas centrales (L16-L31) se ejecutan dos veces por token para mejorar el razonamiento a costa de velocidad.

La relevancia de esta ficha no está en el modelo en sí, sino en la técnica de cuantización: el autor introduce "Loop-Aware Dynamic Quantization" (LoopUD), que asigna precisión más alta al núcleo recurrente (donde el error de cuantización se compone dos veces por token) y mantiene en Q8_0 bit-exacto las capas densas, de atención, compartidas y el drafter MTP, comprimiendo agresivamente solo las capas tempranas no recurrentes (L00-L13). El resultado son ficheros de 54,92 a 62,00 GiB que, según el autor, caben en equipos de 32-64 GB de RAM y se ejecutan en una GPU de 16 GB.

Conviene advertir de entrada que la model card incluye una sección de "benchmarks" satírica y explícitamente ficticia (Fable 11, GPT-Astra 15, GPQA al 104,7%), por lo que los datos de rendimiento deben tratarse con cautela y verificarse de forma independiente. El modelo base se distribuye bajo licencia qwen-community-1.0, y este repositorio GGUF la hereda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con profundidad recurrente (looped LLM), capas L16-L31 ejecutadas dos veces por token (T=2); incluye drafter MTP de 1,4B en blk.48 |
| Parametros totales | 117.862.668.928 (~117,9B, segun safetensors del modelo base) |
| Parametros activos | ~6B (denominacion A6B); no se detalla el desglose exacto en la informacion disponible |
| Longitud de contexto | 65.536 tokens (configuracion de evaluacion del autor, "Adamant", con KV q4_0) |
| Tipos de cuantizacion | Q2_K_XL, IQ3_XXS, IQ4_XS (nucleo recurrente); Q8_0 bit-exacto en densas/atencion/compartidas/MTP; IQ4_NL en tabla PLE |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (con soporte de drafter MTP) |

## Arquitectura y entrenamiento

El modelo base Groot-65B-A6B-261023 es un MoE de 256 expertos descrito como hermano podado de Qwen3.8-Flash-Next, que conserva la tabla PLE de n-gramas de 51B y un drafter MTP de 1,4B empaquetado en el bloque 48. Sobre esa base, el autor aplica un adaptador de bucle de profundidad recurrente de tipo "sliced T=2": las capas centrales L16-L31 se ejecutan dos veces por token antes de pasar por la coda L37-L47. El adaptador se porta en zero-shot desde alesha-pro/Looped-Qwen3.8-Flash-Next mediante un descubrimiento de correspondencia de routers: se empareja cada `mlp.gate.weight [256, 2560]` del modelo de 256 expertos con la matriz `[512, 2560]` del modelo de 512 expertos, obteniendo una biyección 1-a-1 en las 48 capas con `min_cos = 1.00000` y `rel_L2 = 0.0003-0.0005`, sin reentrenamiento. Con el mapa `groot256_expert_map.json` se recortan los 24 tensores LoRA de router de `[512, 16]` a `[256, 16]` y el perfil de "hotness" de expertos `qwen4exp-48x256.prof`.

La innovación técnica principal es la cuantización LoopUD: dado que el error de cuantización en el núcleo recurrente se compone dos veces por token, los tres niveles fijan el 100 % de L16-L31 en IQ3_XXS o IQ4_XS, mantienen el 100 % de densas, atención, compartidas, HC, SSM, indexer y el MTP de blk.48 en Q8_0 bit-exacto, y solo aplican compresión de baja precisión a las capas tempranas no recurrentes L00-L13. Todas las calibraciones usan la imatrix IsValorum de 1,25M. No se detallan en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento multi-paso, incluyendo matemáticas de varios pasos (evaluado en 10 tareas de "Multi-Step Math").
- Generación de código Python con verificación por tests unitarios (8 tareas `pass@1`).
- Tool calling en paralelo (parallel tool calling) y recuperación de errores en harness tipo BoB/Hermes.
- Verificación de afirmaciones citadas (cited-claim verification) y parcheo quirúrgico de código (surgical code patching).
- Planificación de dependencias (dependency scheduling).
- Extracción de aguja en contexto largo (needle extraction de 6K tokens).
- Decodificación especulativa mediante drafter MTP de 1,4B integrado.
- Modo de razonamiento recurrente T=2 (bucle de profundidad) activable como adaptador zero-shot.
- Capacidades multilingües: no disponible.

## Casos de uso

- Razonamiento matemático multi-paso en local: el adaptador T=2 mejora el rendimiento en tareas de matemáticas de varios pasos (el autor reporta 25/26 en el nivel Flagship frente a 21/26 en T=1), por lo que es adecuado para asistentes de resolución de problemas que deban ejecutarse en una estación de trabajo con 64 GB de RAM y una GPU de 16 GB.
- Generación de código en producción con verificación: el nivel Flagship alcanza 8/8 en `pass@1` sobre tareas Python con tests unitarios según el autor, lo que permite integrarlo en pipelines de CI/CD para generar parches y validarlos automáticamente antes de fusionar.
- Agentes con tool calling en paralelo: el modelo soporta llamadas a herramientas concurrentes y recuperación de errores, útil para orquestadores que consulten varias APIs (por ejemplo, calendario, correo y base de datos) en una sola iteración.
- Asistencia técnica con contexto largo: con 65.536 tokens de ventana y KV en q4_0, puede mantener conversaciones multi-turno con documentación extensa adjunta, extraer datos concretos de contratos o manuales de 6K tokens y citar la fuente.
- Refactorización y parcheo de código asistido: la capacidad de "surgical code patching" permite aplicar cambios localizados en repositorios grandes sin reescribir ficheros completos, reduciendo el riesgo de regresiones.
- Despliegue en hardware de consumo: los tres niveles (54,92-62,00 GiB) están pensados para equipos de 32-64 GB de RAM con GPU de 16 GB (RTX 4070 Ti SUPER en las pruebas del autor), lo que habilita prototipado de agentes en máquinas de escritorio en lugar de clústeres.
- Investigación sobre cuantización consciente de bucles: el repositorio sirve como referencia reproducible para estudiar cómo afecta la cuantización al error compuesto en arquitecturas de profundidad recurrente.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor, evaluados de forma determinista (temperatura 0) en una RTX 4070 Ti SUPER (16 GB) con Ryzen 9 9950X y 64 GB de RAM, contexto 65.536, KV q4_0 y MTP de 1,4B, sobre 26 tareas calificadas programáticamente (10 de matemáticas multi-paso, 8 de código Python con `pass@1` y 8 de harness de asistente). No se han verificado de forma independiente.

| Modelo / cuantizacion | Expertos (GiB) | Codigo T=1 | Codigo T=2 | Total T=1 | Total T=2 | tok/s T=1 | tok/s T=2 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Uniform Groot 8V32D-FIQ (IQ2_XXS) | 20,2 | 4/8 (50 %) | 6/8 (75 %) | 21/26 | 23/26 | 115,0 | 84,2 |
| Fast: Broot LoopUD-Q2_K_XL | 21,3 | 5/8 (62,5 %) | 6/8 (75 %) | 22/26 | 22/26 | 108,0 | 74,9 |
| Mid: Broot LoopUD-IQ3_XXS | 23,3 | 3/8 (37,5 %) | 7/8 (87,5 %) | 20/26 | 24/26 | 93,1 | 71,6 |
| Flagship: Broot LoopUD-IQ4_XS | 29,0 | 4/8 (50 %) | 8/8 (100 %) | 21/26 | 25/26 | 82,4 | 58,4 |
| Ref 125B: QFN UD-IQ2_XS (512 exp) | 38,8 | 7/8 (87,5 %) | 8/8 (100 %) | 25/26 | 26/26 | 101,8 | 74,3 |

Perplejidad en WikiText-2 y divergencia KL (5.100 tokens puntuados, KLD respecto a Broot IQ4_XS T=1):

| Modelo / cuantizacion | PPL T=1 | PPL T=2 | KLD T=1 | KLD T=2 | Top-1 T=1 | Top-1 T=2 |
|---|---:|---:|---:|---:|---:|---:|
| Flagship: Broot LoopUD-IQ4_XS | 7,226 ± 0,279 (ref) | 7,637 ± 0,298 | 0,000 | 0,307 | 100,0 % | 78,4 % |
| Mid: Broot LoopUD-IQ3_XXS | 7,797 ± 0,304 | 8,126 ± 0,321 | 0,323 | 0,478 | 77,5 % | 73,3 % |
| Uniform Groot 8V32D-FIQ | 8,675 ± 0,351 | 9,116 ± 0,370 | 0,540 | 0,656 | 72,3 % | 69,0 % |
| Fast: Broot LoopUD-Q2_K_XL | 8,772 ± 0,352 | 9,180 ± 0,371 | 0,544 | 0,654 | 71,9 % | 68,7 % |
| Ref 125B: QFN UD-IQ2_XS | 2,530 ± (dato truncado en la model card) | no disponible | no disponible | no disponible | no disponible | no disponible |

Advertencia: la tabla de "benchmarks oficiales" de la model card (GPQA-Super-Diamond-Pro-Max al 104,7 %, SWE-Bench-Galactic al 99,9 %, ARC-AGI-9, AIME 2029) está declarada por el autor como sátira y no debe citarse como resultado real. Tampoco se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los expertos MoE ocupan entre 21,3 GiB (Fast) y 29,0 GiB (Flagship); el autor ejecuta los tres niveles en una GPU de 16 GB con offload a RAM del sistema, por lo que se requiere al menos 32 GB de RAM (Fast) y 64 GB recomendados (Mid y Flagship).
- Tamaño en disco: 54,92 GiB (Fast, Q2_K_XL), 56,81 GiB (Mid, IQ3_XXS) y 62,00 GiB (Flagship, IQ4_XS); el repositorio completo ocupa 186,8 GB.
- GPU recomendadas: RTX 4070 Ti SUPER (16 GB) validada por el autor; por capacidad, caben también RTX 4090 (24 GB), A100 (40/80 GB) y H100 (80 GB), aunque no se han publicado pruebas en estas.
- Cabe en GPU de consumo: sí, con offload parcial a RAM; no cabe íntegramente en GPUs de 16 GB sin offload dado el tamaño de los expertos.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio) por el formato GGUF y el soporte de MTP; vLLM y TGI no están confirmados para este formato en la información disponible.
- Latencia y throughput estimados (autor, RTX 4070 Ti SUPER): 108,0 tok/s (Fast T=1), 93,1 tok/s (Mid T=1), 82,4 tok/s (Flagship T=1); con bucle T=2 bajan a 74,9, 71,6 y 58,4 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (segun autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Broot-65B-A6B LoopUD-IQ4_XS | ~117,9B totales, ~6B activos | 65.536 | 25/26 total, 8/8 codigo (T=2) | qwen-community-1.0 | GGUF en HF |
| Qwen3.8-Flash-Next (QFN) UD-IQ2_XS | 125B (512 expertos) | no disponible | 26/26 total, 8/8 codigo (T=2) | no disponible | GGUF (referencia del autor) |
| Groot 8V32D-FIQ uniforme | ~117,9B totales | no disponible | 23/26 total, 6/8 codigo (T=2) | qwen-community-1.0 (heredada) | GGUF |
| Groot-65B-A6B-261023 (base, sin bucle) | ~117,9B totales | no disponible | no disponible | qwen-community-1.0 | safetensors en HF |

La comparativa se limita a los modelos incluidos en la propia model card; no se dispone de datos verificados frente a alternativas externas de la misma categoría.

## Limitaciones y advertencias

- La model card contiene una sección de benchmarks deliberadamente ficticia y satírica; los únicos datos con metodología descrita son los de las tablas controladas, y aun así no han sido verificados de forma independiente.
- El adaptador de bucle T=2 degrada la perplejidad respecto a T=1 (de 7,226 a 7,637 en el Flagship) y reduce el top-1 de 100 % a 78,4 %, por lo que no es una mejora gratuita: aumenta el razonamiento en algunas tareas a costa de fidelidad de lenguaje y velocidad.
- El rendimiento en código del nivel Mid en T=1 es llamativamente bajo (3/8, 37,5 %), lo que sugiere sensibilidad a la cuantización y posibles inconsistencias entre niveles; conviene validar cada nivel por separado en el caso de uso concreto.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad ni de calibración; el modelo base no incluye información sobre datos de entrenamiento ni sobre RLHF/DPO.
- Idiomas soportados: no disponible; no hay evidencia de calidad multilingüe más allá del inglés de las evaluaciones.
- Restricciones de licencia: la licencia qwen-community-1.0 puede imponer condiciones al uso comercial; debe revisarse antes de desplegar en producción, y el autor la etiqueta como "other".
- El repositorio depende de un adaptador portado en zero-shot desde otro modelo (alesha-pro/Looped-Qwen3.8-Flash-Next); la correspondencia de routers se valida solo por similitud coseno, sin evaluación exhaustiva de la fidelidad del bucle.
- El despliegue requiere offload a RAM en GPUs de 16 GB, con la penalización de latencia asociada y dependencia de la implementación de llama.cpp para el MTP y el bucle.
- El tamaño del repositorio (186,8 GB) y la descarga de ficheros de 55-62 GiB pueden ser prohibitivos en entornos con ancho de banda limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thestashthai/Broot-65B-A6B-GGUF
- Modelo base: https://huggingface.co/GrootTeam/Groot-65B-A6B-261023
- Adaptador de bucle de referencia: https://huggingface.co/alesha-pro/Looped-Qwen3.8-Flash-Next
- Artículo técnico del autor: https://canopyseeds.com/knowledge/broot-65b-looped-quant/
