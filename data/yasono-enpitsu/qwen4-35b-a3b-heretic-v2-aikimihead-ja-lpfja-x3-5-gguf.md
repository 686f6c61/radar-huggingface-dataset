# yasono-enpitsu/Qwen4-35B-A3B-Heretic-v2-AikimiHead-JA-LPFja-x3.5-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-v2-AikimiHead-JA-LPFja-x3.5-GGUF es una derivacion comunitaria no oficial del modelo Qwen4-35B-A3B de Alibaba Cloud, publicada por el usuario yasono-enpitsu en Hugging Face. Su objetivo es doble: reducir la tasa de rechazos (comportamiento "uncensored") y evitar que las respuestas en japones se contaminen con palabras en ingles o chino. Se distribuye exclusivamente en formato GGUF cuantizado (UD-Q4_K_XL), pensado para ejecucion local con llama.cpp y motores compatibles.

El modelo combina cuatro modificaciones sobre el modelo base: el checkpoint intermedio de OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2, la cabeza de salida japonesa de Aikimi/Qwen4-35B-A3B-JP, un parche de tokenizacion de mattyatea que restringe caracteres no JIS y una LoRA multilingue de LPFchan escalada 3,5x para penalizar palabras en ingles en contexto japones. El resultado pesa 56.376.690.560 parametros (segun metadatos del Hub) y ocupa un repositorio de 37,1 GB repartido en dos ficheros GGUF mas un proyector multimodal opcional.

Es relevante para desarrolladores que necesitan un modelo Qwen4 de gran tamano con buen comportamiento en japones en entornos locales con GPU de consumo, y que aceptan el trade-off de un modelo modificado sin garantias, con menor alineacion de seguridad y sin evaluacion exhaustiva publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); detalles internos exactos no disponibles |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | No disponible de forma explicita; el sufijo A3B del nombre sugiere aproximadamente 3B activos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (unica publicada en este repo); el proyector multimodal en BF16 |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 ficheros divididos) + mmproj-BF16.gguf |
| Tamano del repo | 37,1 GB |
| Fichero principal | 24,7 GB (parte 1 de 2) |
| Descargas | 5.402 |
| Creado / actualizado | 2026-12-07 / 2026-12-16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B de Alibaba Cloud, un transformer con mezcla de expertos (MoE) segun la nomenclatura oficial (35B totales, aproximadamente 3B activos). No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion, mecanismo de enrutamiento ni datos de entrenamiento del modelo base en la informacion proporcionada.

El proceso de modificacion es puramente de fusion de artefactos, no de entrenamiento desde cero. Sobre el checkpoint intermedio de OS-Software (que ya incorpora cambios en capas intermedias para reducir rechazos) se sustituyen los cuatro tensores de la cabeza de salida por los de la version japonesa de Aikimi, se aplica el parche `patch_qwen4_ja.py` de mattyatea para impedir la seleccion de kanjis fuera de JIS, hangul y palabras funcionales chinas, y se incrusta en la cabeza una LoRA de LPFchan (v2.0) escalada 3,5x para suprimir palabras inglesas en contexto japones. El segundo fichero GGUF (tablas n-gram/PLE) y el proyector multimodal `mmproj-BF16.gguf` se toman sin cambios de la cuantizacion de Unsloth.

## Capacidades

- Generacion de texto conversacional en japones e ingles, con menor mezcla de ingles y chino en respuestas japonesas que el modelo base.
- Razonamiento con modo de pensamiento (la evaluacion del autor se realizo "con pensamiento activado").
- Capacidad multimodal: el repositorio incluye `mmproj-BF16.gguf`, lo que indica soporte de entrada de imagen, aunque el autor advierte que la comprension de imagenes no se ha medido suficientemente.
- Menor tasa de rechazo que el modelo base (comportamiento "uncensored").
- Aritmetica y razonamiento matematico en japones (evaluado con MGSM en japones).
- Sentido comun en japones (evaluado con JCommonsenseQA).
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.
- Idiomas distintos de japones e ingles: no evaluados y no garantizados.

## Casos de uso

- Asistente conversacional en japones de uso local: el modelo esta optimizado para responder en japones sin contaminacion lexica en ingles o chino, lo que lo hace adecuado para interfaces de chat en japones desplegadas en estaciones de trabajo con GPU de consumo.
- Generacion de texto creativo en japones sin filtros excesivos: la modificacion "Heretic" reduce rechazos, util para escritura de ficcion o guiones donde el modelo base podria negarse a continuar.
- Evaluacion comparativa de tecnicas de fusion de modelos: el repositorio documenta con precision los cuatro componentes y sus versiones, lo que lo convierte en un caso de estudio reproducible de merging de cabezas de salida y LoRAs en formato GGUF.
- Razonamiento matematico en japones: con 91/100 en MGSM (japones) en la evaluacion del autor, es viable para asistencia en ejercicios y explicaciones matematicas en japones.
- Preguntas de sentido comun y QA en japones: 96/100 en JCommonsenseQA en la evaluacion del autor, util para sistemas de preguntas y respuestas en japones con conocimiento general.
- Experimentacion multimodal local: el `mmproj-BF16.gguf` incluido permite probar entrada de imagen en motores GGUF compatibles, aunque el autor no garantiza la calidad de la comprension visual.
- Base para derivaciones adicionales: al estar todo bajo Apache 2.0 y con NOTICE detallados, sirve como punto de partida para otras modificaciones comunitarias sobre Qwen4.

## Benchmarks y rendimiento

Evaluacion del autor (con modo de pensamiento activado, 100 preguntas por tarea, Strata 0.2.28, GPU RTX 5090):

| Tarea | Resultado |
|---|---|
| JCommonsenseQA | 96 / 100 |
| MGSM (japones) | 91 / 100 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte explicitamente que la mezcla de idiomas se reduce pero no desaparece, y que no ha medido suficientemente el rendimiento en contextos largos, comprension de imagenes ni idiomas distintos de japones e ingles.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero principal pesa 24,7 GB en UD-Q4_K_XL; con overhead de contexto y cache KV se recomienda al menos 28-32 GB de VRAM para uso comodo, y el repositorio completo ocupa 37,1 GB en disco.
- GPU recomendadas: el autor realizo las evaluaciones en una RTX 5090 (32 GB de VRAM). GPUs de 24 GB (RTX 4090, RTX 3090) pueden ejecutar el modelo con contexto reducido o descargando capas a CPU.
- GPU de consumo: cabe en RTX 5090 y, con margen ajustado, en RTX 4090/3090; en GPUs de 16 GB o menos requerira offloading parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp y motores compatibles con GGUF (Ollama, LM Studio, KoboldCpp, etc.); el tag `endpoints_compatible` del Hub indica compatibilidad con endpoints de inferencia estandar. No se documenta soporte de vLLM ni TGI para este artefacto GGUF.
- Latencia y throughput: no disponibles. El autor solo indica que las evaluaciones se ejecutaron en una RTX 5090 con modo de pensamiento activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion publicada | Licencia | Formato |
|---|---|---|---|---|---|
| yasono-enpitsu/Qwen4-35B-A3B-Heretic-v2-AikimiHead-JA-LPFja-x3.5-GGUF | 56,4 B totales (MoE, ~3 B activos por nombre) | No disponible | JCommonsenseQA 96/100, MGSM ja 91/100 (autor) | Apache 2.0 | GGUF UD-Q4_K_XL |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF | Mismo base Qwen4-35B-A3B | No disponible | No disponible | Apache 2.0 | GGUF |
| Aikimi/Qwen4-35B-A3B-JP-GGUF | Mismo base Qwen4-35B-A3B | No disponible | No disponible | Apache 2.0 | GGUF |
| unsloth/Qwen4-35B-A3B-GGUF | Mismo base Qwen4-35B-A3B | No disponible | No disponible | Apache 2.0 | GGUF (incluye UD-Q4_K_XL) |
| Qwen/Qwen4-35B-A3B | 35 B totales, ~3 B activos (segun nombre) | No disponible | No disponible en esta ficha | Apache 2.0 | Pesos originales |

Los cuatro derivados comparten el mismo modelo base y licencia; la diferencia principal de esta version es la combinacion de cabeza japonesa, parche de tokenizacion y LoRA multilingue escalada, con una evaluacion parcial publicada por el autor que los otros derivados no incluyen.

## Limitaciones y advertencias

- Modelo modificado para rechazar menos: la alineacion de seguridad es menor que la del Qwen4 original; el autor recomienda tratar todas las salidas como no confiables y verificarlas antes de usarlas.
- Riesgo de alucinacion: no se ha evaluado de forma especifica; al ser un modelo con menos rechazos, la probabilidad de generar contenido incorrecto con apariencia de seguridad aumenta.
- Mezcla de idiomas reducida pero no eliminada: el autor lo advierte explicitamente; pueden aparecer palabras en ingles o chino en respuestas japonesas, especialmente en contextos largos o dominios tecnicos.
- Rendimiento no medido en contextos largos, comprension de imagenes ni idiomas distintos de japones e ingles.
- Derivacion comunitaria no oficial: no esta respaldada por Qwen, Unsloth, OS-Software, Aikimi, mattyatea ni LPFchan.
- Licencia Apache 2.0 con NOTICE de terceros: el componente Aikimi incluye datos de entrenamiento con licencia CC BY-SA 3.0 (JaQuAD, derivado de Wikipedia japonesa), lo que puede imponer obligaciones adicionales de atribucion o share-alike en productos derivados; conviene revisar `notices/NOTICE-Aikimi.txt` antes de uso comercial.
- Sin garantias: el modelo se ofrece "as-is"; el autor declina responsabilidad por cualquier uso.
- Unica cuantizacion publicada: UD-Q4_K_XL; no hay versiones BF16, FP8 ni cuantizaciones menores en este repositorio.
- El autor indica que existe una version mas reciente del proyecto (Qwen4-35B-A3B-Enpitsu-JA) reconstruida sobre una base "Unbound" con GGUF Q4_K_M, NVFP4, FP8 y BF16; esta ficha describe la version Heretic-v2 solicitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Heretic-v2-AikimiHead-JA-LPFja-x3.5-GGUF
- Version mas reciente del autor: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Base "Heretic v2": https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
- Cabeza japonesa de Aikimi: https://huggingface.co/Aikimi/Qwen4-35B-A3B-JP-GGUF
- Parche japones de mattyatea: https://huggingface.co/mattyatea/Qwen4-35B-A3B-UD-IQ4_XS-JA-NoZhLeak-GGUF
- LoRA multilingue de LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
