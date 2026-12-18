# WaveCut/Looped-DeepSeek-V4.1-Flash-Adapter-NInfer.all

## Resumen

Looped-DeepSeek-V4.1-Flash-Adapter-NInfer.all es un adaptador LoRA de bucle (looped transformer) publicado por WaveCut sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017. No es un modelo independiente: es un conjunto de dos checkpoints de 35,4 M de parámetros en FP32 cada uno que se acoplan en tiempo de carga a un artefacto DeepSeek-V4.1-Flash para hacer que los bloques 24-35 se ejecuten dos veces por token (recurrent depth), además de aplicar actualizaciones de rango 16 a las proyecciones de atención y al experto compartido.

El adaptador está empaquetado en formato `.ninfer` y solo funciona con NInfer-all, el fork de NInfer mantenido por el autor (rama `master`, build `2026-12-03.1` o posterior). El NInfer estándar no lee estos ficheros. Su relevancia radica en que permite experimentar con profundidad recurrente sobre un MoE de DeepSeek sin reentrenar el modelo base, con un coste de almacenamiento de apenas 0,13 GiB por checkpoint.

El repositorio no contiene pesos base ni tokenizador: solo los 488 tensores del adaptador (entrada, actualizaciones del núcleo y de la coda), sus informes de conversión, `SHA256SUMS` y `NOTICE`. Licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de bucle sobre transformer MoE (DeepSeek-V4.1-Flash); profundidad recurrente en bloques 24-35 |
| Parametros totales | 35,4 M por checkpoint (FP32); 488 tensores por fichero |
| Parametros activos | No aplica al adaptador; hereda los del modelo base (no disponible) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No aplica: adaptador en FP32; los pesos base se sirven en IQ1_M, IQ2_XXS o IQ4_NL segun el artefacto |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (NInfer v3); dos ficheros de 141.725.696 bytes (0,13 GiB) cada uno |

## Arquitectura y entrenamiento

El adaptador implementa un esquema de profundidad recurrente: con `--loop-adapter`, los bloques 24-35 del modelo base se ejecutan dos pasadas por token. La segunda pasada reentra en el núcleo desde el estado que dejó la primera, mediante una entrada sobre cada uno de los cuatro flujos de hiperconexión (hyper-connection streams), y suma actualizaciones de rango 16 a las proyecciones query, key/value y output de la atención, así como al experto compartido, tanto en el núcleo como en los bloques 36-39.

Se publican dos checkpoints: `r5a-000250` (opción de la release para la receta de 1,75 bits, con dos pasadas y LoopCD 0,3) y `r5a-000300` (opción para pesos a precisión completa, con dos pasadas y sin LoopCD). No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO. El adaptador no modifica ningún experto enrutado, por lo que es compatible con builds podados de expertos como la versión Coder IQ2_XXS. El autor referencia la documentación matemática y las mediciones en `docs/looped-qwen.md#looped-deepseek-v41` del repositorio ninfer-all.

## Capacidades

- Hereda las capacidades del modelo base DeepSeek-V4.1-Flash (generación de texto, razonamiento, código, matemáticas), aunque el repositorio no las detalla.
- Modo de razonamiento reforzado implícito: la segunda pasada sobre los bloques 24-35 aumenta la profundidad computacional efectiva sin añadir parámetros al base.
- Compatible con el drafter STQ DSpark y la torre de visión presentes en los artefactos base IQ1_M e IQ2_XXS.
- Soporte de tool calling y agentes: no disponible en la información proporcionada (depende del base).
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible en la información proporcionada.
- Servidor compatible con API de OpenAI y Anthropic (según el texto de la model card, que se corta en ese punto).

## Casos de uso

- Investigación en profundidad recurrente: permite comparar el rendimiento de DeepSeek-V4.1-Flash con y sin doble pasada en los bloques 24-35 usando el mismo artefacto base y `--loop-adapter`, sin reentrenar.
- Evaluación de recetas de cuantización extrema: el checkpoint `r5a-000250` está ajustado para la receta de 1,75 bits (IQ1_M), útil para medir cuánto recupera el adaptador en modelos muy comprimidos.
- Despliegue con memoria de expertos en host: combinado con `--expert-residency host`, permite servir el MoE en GPUs con VRAM limitada manteniendo los expertos enrutados en RAM.
- Pruebas de razonamiento multi-paso: la segunda pasada añade cómputo por token, adecuado para tareas de cadena de pensamiento donde interesa más profundidad que velocidad.
- Integración en pipelines compatibles con API OpenAI/Anthropic: el servidor `ninfer-serve` expone el modelo con `--model-id looped`, facilitando pruebas A/B frente al base.
- Experimentación con builds podados: al no tocar expertos enrutados, el adaptador funciona sobre el build Coder IQ2_XXS con expertos podados, útil para prototipos de código en hardware reducido.
- Reproducción de mediciones del autor: los dos checkpoints y sus informes de conversión permiten replicar los resultados documentados en el repositorio ninfer-all.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM del adaptador: 0,13 GiB por checkpoint en FP32; el requisito real lo marca el modelo base DeepSeek-V4.1-Flash.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el autor menciona alquiler de GPUs para NInfer-all, lo que sugiere requisitos superiores a una GPU de consumo para el base.
- Despliegue: exclusivamente NInfer-all (release build o imagen Docker `ghcr.io/iamwavecut/ninfer-all` desde `2026-12-03.1`). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Opciones de memoria: `--expert-residency host` (expertos en RAM con caché en GPU) o `disk` (lectura desde los ficheros del artefacto).
- Latencia y throughput: no disponibles; la doble pasada sobre 12 bloques incrementa el coste por token respecto al base.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-DeepSeek-V4.1-Flash-Adapter-NInfer.all | Adaptador LoRA de bucle | 35,4 M por checkpoint | No disponible | MIT | HF, solo NInfer-all |
| Looped-DeepSeek-V4.1-Flash (sliderforthewin) | Adaptador original | 35,4 M por checkpoint | No disponible | No disponible | HF |
| DeepSeek-V4.1-Flash-1017 (base) | MoE completo | No disponible | No disponible | No disponible | HF |

No se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Dependencia dura de NInfer-all: el NInfer estándar y las releases anteriores a `2026-12-03.1` no leen los ficheros `.ninfer`.
- El repositorio contiene dos checkpoints con el mismo nombre de extensión; `--loop-adapter` exige indicar el fichero tras dos puntos.
- Requiere descargar por separado el artefacto base (IQ1_M o IQ2_XXS) y la tabla Engram IQ4_NL; el adaptador no incluye pesos ni tokenizador.
- Sin datos de benchmarks, idiomas ni sesgos publicados; el riesgo de alucinación es el del modelo base.
- Las mediciones del autor se hicieron con IQ1_M; el comportamiento sobre IQ2_XXS no está documentado.
- El proyecto depende de un único mantenedor que solicita patrocinio para costear GPUs; riesgo de continuidad.
- Licencia MIT del adaptador, pero la del modelo base debe verificarse por separado antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Looped-DeepSeek-V4.1-Flash-Adapter-NInfer.all
- Adaptador original: https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Documentación Looped DeepSeek-V4.1: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md#looped-deepseek-v41
- Base IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all
- Base Coder IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-all
- Tabla Engram IQ4_NL: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- Contacto del autor: https://selit.ski/#contact
