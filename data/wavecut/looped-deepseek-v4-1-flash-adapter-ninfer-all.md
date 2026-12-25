# WaveCut/Looped-DeepSeek-V4.1-Flash-Adapter-NInfer.all

## Resumen

Looped-DeepSeek-V4.1-Flash-Adapter-NInfer.all es un adaptador en formato nativo de NInfer-all que convierte el checkpoint base DeepSeek-V4.1-Flash-1017 en una variante "looped" (transformer recurrente en profundidad). El adaptador proviene del checkpoint `v41-000060` de Jason Titus, empaquetado por WaveCut como overlay de 126.009.344 bytes (0,12 GiB) con 428 tensores en FP32. Al cargarse con `--loop-adapter`, los bloques 24 a 35 del modelo base se ejecutan dos veces por token: la segunda pasada reentra en el núcleo desde el estado que dejó la primera, mediante una entrada sobre cada uno de los cuatro streams de hiperconexión, y añade actualizaciones de rango 16 a las proyecciones query, key/value y output de la atención y al experto compartido (en el núcleo y en los bloques 36 y 37). Los bloques 38 y 39 permanecen intactos.

La relevancia de este artefacto es de nicho: no es un modelo autónomo, sino un complemento específico para el motor NInfer-all (build 2026-12-17.1 o posterior, imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4`). Su interés técnico reside en que permite evaluar decodificación recurrente en profundidad sobre un MoE de DeepSeek sin necesidad de reentrenar el modelo base, a costa de un sobrecoste de cómputo controlado por `--loop-passes`. No contiene pesos base ni tokenizador, y los pesos del adaptador son solo 31,5 millones de parámetros FP32.

Para la variante DeepSeek-V4.1-Flash-1214 existe un adaptador específico en el repositorio hermano `WaveCut/Looped-DeepSeek-V4.1-Flash-1214-Adapter-NInfer-all`. El repositorio conserva además dos overlays de checkpoints obsoletos (`r5a-000300` y `r5a-000250`) que el autor desaconseja porque, sobre pesos de baja precisión, el razonamiento puede no terminar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre transformer MoE (DeepSeek-V4.1-Flash) con profundidad recurrente ("looped"): bloques 24-35 repetidos 2 veces por token |
| Parametros totales | 31,5 M en el adaptador (FP32, 428 tensores); el modelo base no está incluido |
| Parametros activos | No aplica al adaptador; el MoE base no está cuantificado en este dato |
| Longitud de contexto | No disponible en el adaptador; heredada del modelo base DeepSeek-V4.1-Flash-1017 |
| Tipos de cuantizacion | Adaptador en FP32 (sin cuantizar); el modelo base soporta artefactos IQ1_M e IQ2_XXS de ISTA-DASLab, y tabla Engram en IQ4_NL |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (formato nativo de NInfer-all, 126.009.344 bytes, SHA-256 `5a87fcb15b41869b28ad7fb54774c2c84c2b4b8ac7ecdc8122eb82b86fa37d50`); no contiene pesos base ni tokenizador |

## Arquitectura y entrenamiento

El adaptador implementa un mecanismo de repetición de bloques (recurrent depth) sobre el núcleo de DeepSeek-V4.1-Flash. Concretamente, reentra en los bloques 24-35 del MoE base añadiendo una entrada adicional en cada uno de los cuatro streams de hiperconexión y actualizaciones de rango 16 (LoRA de rango 16) en las proyecciones query, key/value y output de la atención, así como en el experto compartido, tanto en el núcleo como en los bloques 36 y 37. Los bloques 38 y 39 mantienen los pesos del modelo base sin modificar. Los expertos enrutados no se alteran, lo que permite aplicar el adaptador también sobre la variante Coder con expertos podados.

El checkpoint `v41-000060` es el recomendado por el autor original (Jason Titus) para todos los motores. Los datos de entrenamiento específicos del adaptador (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. Sí se documentan mediciones sobre LiveCodeBench v6 (53 problemas, hasta 64K tokens cada uno, pesos en precisión completa con vLLM): el modelo base resolvió 47 problemas, 46 con dos pasadas y 48 con tres pasadas y LoopCD a 0,3, mientras que la longitud media de la respuesta con razonamiento cayó de 18.121 tokens a 14.350 (dos pasadas) y 14.014 (tres pasadas con LoopCD).

## Capacidades

- Razonamiento de tipo "thinking" heredado del modelo base DeepSeek-V4.1-Flash, con etiquetas think en la model card del checkpoint original.
- Generación de código con razonamiento extendido; el autor reporta mejoras en problemas difíciles de LiveCodeBench v6 con `--loop-passes 3 --loop-cd-omega 0.3`.
- Configuración de pasadas de bucle: 2 pasadas por defecto para velocidad, chat, agentes y borradores DSpark; 3 pasadas con LoopCD a 0,3 para problemas de programación difíciles; 1 pasada (o sin `--loop-adapter`) para el comportamiento del modelo base.
- Soporte de agentes y razonamiento multi-paso heredado del modelo base.
- Integración con el borrador especulativo DSpark del repositorio base (STQ drafter).
- Capacidades de visión heredadas del modelo base cuando se combina con el artefacto GSQ-RCO IQ1_M, que incluye torre de visión.
- Multilingüe: no disponible.

## Casos de uso

- Razonamiento en profundidad para problemas complejos de programación: configurar `--loop-passes 3 --loop-cd-omega 0.3` sobre un artefacto DeepSeek-V4.1-Flash-1017 para problemas que requieran razonamiento extenso, aprovechando que el autor reporta 48 problemas resueltos frente a 47 del modelo base en LiveCodeBench v6.
- Chat y agentes de baja latencia: usar la configuración por defecto (dos pasadas, sin LoopCD) cuando el objetivo es interacción rápida; el autor la recomienda explícitamente para chat, agentes y borradores DSpark.
- Producción con borradores especulativos: combinar el adaptador con el drafter STQ DSpark incluido en los artefactos base IQ1_M o IQ2_XXS para reducir latencia de generación en motores de decodificación especulativa.
- Investigación sobre decodificación recurrente en profundidad: evaluar el efecto de `--loop-passes` y `--loop-cd-omega` sobre el comportamiento del núcleo de un MoE de DeepSeek sin modificar los pesos base, útil en estudios de dinámica de profundidad de transformers.
- Despliegue de código con expertos podados: aplicar el adaptador sobre la variante GSQ-RCO Coder IQ2_XXS (que incluye el mismo drafter y torre de visión), ya que el adaptador no modifica los expertos enrutados.
- Reproducción de benchmarks propios: usar el adaptador como overlay reversible (basta con omitir `--loop-adapter`) para comparar la misma infraestructura con y sin bucle, controlando el efecto de la recursión.
- Prototipado de flujos de razonamiento con reducción de tokens: aprovechar que la longitud media de respuesta con razonamiento cae de 18.121 a 14.014 tokens en la configuración de tres pasadas, relevante para controlar costes de generación en servicios con cuotas por token.

## Benchmarks y rendimiento

Resultados del autor original sobre LiveCodeBench v6 (53 problemas, hasta 64K tokens cada uno, pesos en precisión completa en vLLM):

| Configuración | Problemas resueltos | Tokens medios de respuesta (con razonamiento) |
|---|---|---|
| Modelo base (sin bucle) | 47 | 18.121 |
| Dos pasadas (valor por defecto) | 46 | 14.350 |
| Tres pasadas con LoopCD 0,3 | 48 | 14.014 |

No se han publicado resultados de benchmarks en la información disponible para los artefactos cuantizados de NInfer-all; el autor indica explícitamente que la calidad de respuesta sobre pesos cuantizados no fue medida.

## Requisitos de hardware

- Adaptador: 126.009.344 bytes (0,12 GiB) en FP32; el requisito dominante es el del modelo base DeepSeek-V4.1-Flash-1017 sobre el que se aplica.
- VRAM del modelo base: no disponible en la información proporcionada; depende del artefacto (IQ1_M o IQ2_XXS) y de la tabla Engram IQ4_NL.
- GPU recomendadas: no disponibles como dato explícito; la imagen Docker documentada usa CUDA 13.4, orientada a GPU NVIDIA.
- Motores compatibles: exclusivamente NInfer-all (build 2026-12-17.1 o posterior, binario Linux/Windows o imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4`). No es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: no disponibles. El coste computacional del bucle es controlable mediante `--loop-passes` (1, 2 o 3 pasadas sobre bloques 24-35).
- Advertencia de compatibilidad: el adaptador apunta a DeepSeek-V4.1-Flash-1017; para la variante 1214 existe un adaptador separado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (LCB v6) | Licencia | Motor |
|---|---|---|---|---|---|---|
| Looped-DeepSeek-V4.1-Flash (adaptador NInfer.all, este) | Adaptador recurrente sobre MoE | 31,5 M en adaptador | Heredado (no disponible) | 48/53 con 3 pasadas y LoopCD 0,3 | MIT | NInfer-all |
| DeepSeek-V4.1-Flash-1017 (sin adaptador) | MoE transformer | No disponible | No disponible | 47/53 | No disponible | NInfer-all, vLLM (vía pesos) |
| Looped-DeepSeek-V4.1-Flash-1214-Adapter-NInfer.all | Adaptador recurrente sobre MoE | No disponible | Heredado | No disponible | No disponible | NInfer-all |
| Looped-DeepSeek-V4.1-Flash (checkpoint original de Jason Titus) | Adaptador recurrente | No disponible | No disponible | 48/53 (medida en precisión completa con vLLM) | No disponible | NInfer-all (vivido vía overlay), vLLM en producción |

La diferencia operativa clave frente al checkpoint original es el formato: este artefacto está empaquetado para NInfer-all (`.ninfer`, sobre los pesos cuantizados IQ1_M/IQ2_XXS del repositorio WaveCut), mientras que las mediciones publicadas del autor original se realizaron con pesos en precisión completa en vLLM.

## Limitaciones y advertencias

- Es un adaptador, no un modelo: no contiene pesos base ni tokenizador y no produce salida por sí solo.
- Dependencia total de NInfer-all: requiere la versión 2026-12-17.1 o posterior; no funciona con los motores habituales del ecosistema.
- Solo para DeepSeek-V4.1-Flash-1017: aplicarlo a DeepSeek-V4.1-Flash-1214 no es correcto según la documentación del autor.
- Calidad no medida sobre cuantización: las cifras de LiveCodeBench v6 se obtuvieron con pesos en precisión completa en vLLM, no sobre los artefactos IQ1_M/IQ2_XXS de NInfer-all.
- Riesgo de bucles infinitos: los overlays de checkpoints obsoletos (`r5a-000300` y `r5a-000250`) pueden producir razonamiento que no termina en pesos de baja precisión; el autor recomienda no usarlos.
- Riesgo de alucinación: heredado del modelo base; no hay evaluación específica del adaptador sobre sesgos o alucinación.
- El rendimiento con dos pasadas es ligeramente inferior al del modelo base en LiveCodeBench v6 (46 frente a 47 problemas), por lo que el bucle no mejora de forma universal.
- Idiomas soportados: no disponibles; imposible garantizar calidad multiclenguaje.
- Licencia MIT del adaptador: permisiva, pero los derechos sobre el modelo base DeepSeek-V4.1-Flash-1017 y los artefactos de ISTA-DASLab deben verificarse por separado antes de uso comercial.
- Limitación de recursos de mantenimiento: el autor de NInfer-all solicita patrocinio para costear GPU; la sostenibilidad a largo plazo del motor no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Looped-DeepSeek-V4.1-Flash-Adapter-NInfer.all
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Checkpoint original: https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- Adaptador para la variante 1214: https://huggingface.co/WaveCut/Looped-DeepSeek-V4.1-Flash-1214-Adapter-NInfer-all
- Artefacto base GSQ-RCO IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all
- Artefacto base GSQ-RCO Coder IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-all
- Tabla Engram IQ4_NL: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- Documentación matemática y opciones: https://iamwavecut.github.io/ninfer-all/docs/looped-deepseek.html
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases: https://github.com/iamwavecut/ninfer-all/releases/latest
- Contacto del autor: https://selit.ski/#contact
