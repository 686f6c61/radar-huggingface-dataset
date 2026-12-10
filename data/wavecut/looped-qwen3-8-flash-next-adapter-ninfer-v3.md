# WaveCut/Looped-Qwen3.8-Flash-Next-Adapter-NInfer-v3

## Resumen

Looped-Qwen3.8-Flash-Next-Adapter-NInfer-v3 es un adaptador de bucle (loop adapter) publicado por WaveCut que convierte un checkpoint de Qwen3.8-Flash-Next en un transformer recurrente en profundidad. No es un modelo completo: es una superposición de 0,26 GiB que se acopla en tiempo de arranque a un artefacto base de Qwen3.8-Flash-Next mediante la opción `--loop-adapter` del motor de inferencia NInfer-all. Una vez cargado, las capas núcleo 16-31 del modelo base se ejecutan dos veces por token, reentrando el núcleo desde el estado que dejó la primera pasada.

El adaptador procede del trabajo de Jason Titus (sliderforthewin/Looped-Qwen3.8-Flash-Next), cuyo `ckpt_final` contiene 70,2 M de parámetros en FP32. WaveCut lo empaqueta como overlay para NInfer-all en formato `.ninfer` (277.118.976 bytes, SHA-256 `c3115093...495d69`), sin pesos base ni tokenizador. La propuesta es relevante porque demuestra que se puede añadir computación recurrente a un MoE ya entrenado con un coste de parámetros mínimo y sin reentrenar el modelo completo.

El adaptador requiere NInfer-all `2026-12-02.2` o superior; las versiones estándar de NInfer y las anteriores no lo leen. Las mediciones publicadas se hicieron sobre la cuantización UD-IQ2_XS, aunque las otras tres bases soportadas comparten geometría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de bucle sobre transformer MoE con recurrent-depth (capas 16-31 ejecutadas dos veces por token) |
| Parametros totales | 70,2 M (adaptador, FP32); el modelo base no está incluido |
| Parametros activos | No disponible (depende del MoE base Qwen3.8-Flash-Next) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en FP32; las bases soportadas son GSQ-RCO Q2_0, UD-IQ2_XS, GSQ-RCO IQ3_S y UD-IQ3_XXS |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (formato propietario de NInfer-all); el checkpoint fuente es safetensors |

## Arquitectura y entrenamiento

El adaptador implementa un esquema de recurrent-depth sobre el núcleo del transformer base. Concretamente, las capas 16-31 se ejecutan dos veces por token: la segunda pasada reentra el núcleo desde el estado que dejó la primera, atravesando mixers de entrada y de paso cruzado sobre la pila de hiperconexiones de cuatro flujos, y añade actualizaciones de bajo rango a las proyecciones del núcleo, al router MoE y al experto compartido. Las actualizaciones del router y del experto compartido están condicionadas por pasada (gated) dentro del núcleo y sin condicionar (ungated) en las capas 32-39.

El contenido del adaptador son 854 tensores FP32 empaquetados como 860 objetos: la entrada (rango 128 sobre la pila de 10.240 valores), un mixer de paso cruzado antes de cada una de las 16 capas núcleo (rango 128), actualizaciones de rango 16 (alpha 32) sobre las proyecciones `qkv`, `z`, `a`, `b` y de salida del Gated DeltaNet, sobre las proyecciones query, key, value y de salida de la atención dispersa, sobre los logits del router y sobre `gate`, `up` y `down` del experto compartido. Por defecto aplica dos pasadas y no usa LoopCD. Los nueve tensores `dflash_bridges` del checkpoint original (una pérdida de entrenamiento) quedan excluidos de la conversión.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Razonamiento multi-paso: el bucle recurrente sobre las capas 16-31 incrementa la profundidad efectiva de cómputo sin añadir parámetros al modelo base.
- Generación de texto y razonamiento: hereda las capacidades del Qwen3.8-Flash-Next subyacente, aunque la model card no las detalla.
- Integración con decodificación especulativa: las bases soportadas conservan sus drafters (MTP shared-Q8_0 y DFlash2 de incoai) junto con el bucle.
- Compatibilidad con servidor OpenAI y Anthropic: NInfer-all expone ambos formatos de petición en el puerto 8080.
- Soporte de tabla n-gram: requiere una tabla n-gram externa (FP8 de 48,38 GiB recomendada, o IQ4_NL de 26,92 GiB como alternativa con menos disco).
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni agentes para este adaptador en concreto.

## Casos de uso

- Investigación en recurrent-depth: permite experimentar con profundidad recurrente sobre un MoE ya entrenado sin reentrenar, cargando el adaptador sobre cualquiera de las cuatro bases soportadas y comparando con el modelo base sin `--loop-adapter`.
- Evaluación de razonamiento con presupuesto de cómputo ajustado: el bucle duplica la ejecución del núcleo solo en las capas 16-31, un coste computacional acotado frente a reentrenar un modelo más profundo.
- Despliegue en servidor compatible con OpenAI y Anthropic: útil para integrar el modelo en aplicaciones existentes que ya hablan esos protocolos, apuntando al puerto 8080 de `ninfer-serve`.
- Experimentación con decodificación especulativa: combinación del bucle con MTP shared-Q8_0 y DFlash2 para estudiar el impacto del estado recurrente en la aceptación de drafts.
- Inferencia con expertos en memoria host: con `--expert-residency host` se mantienen los expertos enrutados en RAM con caché en GPU, útil en máquinas con poca VRAM pero suficiente RAM.
- Despliegue tensor-parallel en dos GPU: la base UD-IQ2_XS cabe en dos tarjetas de 48 GB con `--devices 0,1 --tensor-parallel`, un escenario realista para estaciones de trabajo con dos A6000 o L40S.
- Reproducción de la conversión: el comando documentado con `tools.convert` y la receta `loop_adapter` permite regenerar el `.ninfer` a partir del checkpoint de Titus y del `config.json` de Qwen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a la documentación del repositorio (`docs/looped-qwen.md`) para las mediciones, pero no incluye cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM del adaptador: 0,26 GiB en disco; en memoria, 854 tensores FP32 de 70,2 M de parámetros, aproximadamente 0,28 GB.
- VRAM del modelo base: depende de la cuantización. UD-IQ2_XS cabe en dos GPU de 48 GB con tensor-parallel según la model card.
- GPU recomendadas: dos tarjetas de 48 GB (A6000, L40S, A100 40/80 GB en par) para la configuración tensor-parallel documentada; alternativamente, una sola GPU con `--expert-residency host` y expertos en RAM.
- Cabe en GPU de consumo: no disponible en la información proporcionada; el requisito de tabla n-gram de 48,38 GiB (o 26,92 GiB en la variante reducida) y el tamaño del base sugieren que no es un objetivo de GPU de consumo.
- Opciones de despliegue: `ninfer-serve`, `ninfer` y `ninfer-perplexity` de NInfer-all, build de release o imagen Docker desde `2026-12-02.2`. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Motor |
|---|---|---|---|---|---|
| Looped-Qwen3.8-Flash-Next-Adapter-NInfer-v3 | 70,2 M (adaptador) | No disponible | Adaptador de bucle | MIT | NInfer-all |
| Qwen3.8-Flash-Next (base) | No disponible | No disponible | MoE transformer | No disponible | NInfer-all y otros |
| Looped-Qwen3.8-Flash-Next (Titus) | 70,2 M (ckpt_final) | No disponible | Adaptador de bucle | No disponible | Checkpoint safetensors |

La comparativa con modelos de la misma categoría (adaptadores de bucle o recurrent-depth) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere un artefacto base de Qwen3.8-Flash-Next y una tabla n-gram externa; sin `--loop-adapter` la base funciona como modelo base sin bucle.
- Dependencia estricta de versión: solo funciona con NInfer-all `2026-12-02.2` o superior; las versiones estándar de NInfer y anteriores no leen el overlay.
- Incompatibilidad con la build Coder IQ1_M: el router de esa variante puntúa 256 expertos por capa frente a los 512 que espera el adaptador, por lo que la rechaza.
- Tabla n-gram: la variante IQ4_NL (26,92 GiB) no se recomienda salvo falta de disco; la FP8 recomendada ocupa 48,38 GiB.
- Sin tokenizador ni pesos base en el paquete: hay que descargar por separado el base y la tabla n-gram.
- Sesgos y alucinaciones: no documentados en la información disponible; hereda los del modelo base Qwen3.8-Flash-Next, que tampoco se detallan.
- Idiomas: no disponibles.
- Licencia MIT permite uso comercial, pero las licencias de las bases y de la tabla n-gram deben verificarse por separado.
- La model card incluye una solicitud de patrocinio del autor; no afecta al uso técnico pero conviene tenerla en cuenta como contexto del proyecto.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/WaveCut/Looped-Qwen3.8-Flash-Next-Adapter-NInfer-v3
- Checkpoint de Titus: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Documentación del bucle: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md#looped-qwen38-flash-next
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Base GSQ-RCO Q2_0: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-v3
- Base UD-IQ2_XS: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer-v3
- Base GSQ-RCO IQ3_S: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-v3
- Base UD-IQ3_XXS: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-v3
- Tabla n-gram FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-v3
- Tabla n-gram IQ4_NL: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-v3
- Contacto del autor: https://selit.ski/#contact
