# WaveCut/Looped-Qwen3.8-Flash-Next-Adapter-NInfer.all

## Resumen

Looped-Qwen3.8-Flash-Next-Adapter-NInfer.all es un adaptador de tipo overlay publicado por WaveCut para ejecutar el adaptador "Looped Qwen3.8-Flash-Next" (obra de Jason Titus, usuario sliderforthewin) sobre el motor de inferencia NInfer-all, un fork de NInfer mantenido por el propio autor. No es un modelo completo: es un fichero `.ninfer` de 277.118.976 bytes (0,26 GiB) que contiene 854 tensores FP32 (860 objetos) y que se acopla en tiempo de arranque a un artefacto base Qwen3.8-Flash-Next mediante la opción `--loop-adapter`.

El adaptador convierte el modelo base en un transformer con profundidad recurrente ("looped transformer"): las capas núcleo 16-31 se ejecutan dos veces por token, de modo que la segunda pasada reentra en el núcleo desde el estado que dejó la primera. Para ello añade un mixer de entrada de rango 128 sobre la pila de hyper-connection de cuatro flujos, un mixer entre pasadas antes de cada una de las 16 capas núcleo y actualizaciones de bajo rango (rango 16, alpha 32) sobre las proyecciones de Gated DeltaNet, atención dispersa, router MoE y experto compartido. El adaptador se publica bajo licencia MIT, pesa 0,3 GB en el repositorio y acumula 160 descargas y 3 likes en el momento de la consulta.

Su relevancia es acotada pero técnica: demuestra una vía de aumentar la profundidad efectiva de un MoE grande sin reentrenar el modelo base, a coste de un adaptador de 70,2 millones de parámetros FP32. La contrapartida es una dependencia estricta de NInfer-all (versión `2026-12-02.2` o posterior) y de una tabla n-gram de 48,38 GiB en FP8, lo que limita su uso a entornos muy concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looped transformer) sobre base MoE con Gated DeltaNet y atención dispersa; hyper-connection de cuatro flujos |
| Parametros totales | 70,2 M (adaptador, FP32); el modelo base no se incluye en el repositorio |
| Parametros activos | No disponible (el adaptador no declara el número de parámetros activos del MoE base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en FP32; los artefactos base compatibles son GSQ-RCO Q2_0, UD-IQ2_XS, GSQ-RCO IQ3_S y UD-IQ3_XXS |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (fichero único de 277.118.976 bytes, SHA-256 `c3115093505b87f9638e48329715272d43fbac0e2453a05789385a0e0e495d69`) |

## Arquitectura y entrenamiento

El adaptador actúa sobre las capas núcleo 16-31 del modelo base, que se ejecutan dos veces por token. La segunda pasada reentra en el núcleo desde el estado residual de la primera a través de un mixer de entrada (rango 128 sobre la pila de 10.240 valores de las hyper-connections) y de un mixer entre pasadas situado antes de cada una de las 16 capas núcleo (también de rango 128). Sobre las proyecciones internas se aplican actualizaciones de bajo rango (rango 16, alpha 32) en las proyecciones `qkv`, `z`, `a`, `b` y de salida de Gated DeltaNet, en las proyecciones de query, key, value y salida de la atención dispersa, en los logits del router MoE y en `gate`, `up` y `down` del experto compartido. Estas actualizaciones están condicionadas por pasada (gated) dentro del núcleo y sin condición (ungated) en las capas 32-39.

El comportamiento por defecto es de dos pasadas y sin LoopCD. El checkpoint original incluía nueve tensores `dflash_bridges` (una pérdida de entrenamiento) que se han excluido de la conversión. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni sobre si se empleó RLHF, DPO u otra técnica de alineamiento. Tampoco se documentan innovaciones como decodificación especulativa propia: los artefactos base compatibles conservan sus drafters (shared-Q8_0 MTP e incoai's DFlash2) junto con el bucle.

## Capacidades

- Generación de texto y razonamiento: el adaptador está etiquetado como `reasoning` y su propósito declarado es aumentar la profundidad efectiva del modelo base mediante dos pasadas por el núcleo.
- Razonamiento multi-paso: la profundidad recurrente permite reutilizar las mismas capas núcleo en dos pasadas, lo que en principio favorece tareas de cómputo iterativo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el repositorio no declara idiomas.
- Capacidades especiales: el adaptador modifica el router MoE y el experto compartido, pero no se documentan modos de pensamiento, visión ni audio.
- Restricción funcional: el adaptador solo se lee con NInfer-all `2026-12-02.2` o posterior; NInfer estándar y versiones anteriores no lo cargan. Sin `--loop-adapter`, el artefacto base se ejecuta como el modelo base.

## Casos de uso

- Investigación sobre profundidad recurrente en transformers: el adaptador permite comparar, sobre el mismo modelo base, el comportamiento con una pasada frente a dos pasadas por el núcleo 16-31, sin reentrenar los pesos base. Es adecuado porque el cambio queda aislado en un fichero de 0,26 GiB y se activa con un flag.
- Evaluación de técnicas de bajo rango en MoE: las actualizaciones de rango 16 sobre router y experto compartido permiten estudiar el efecto de intervenir solo en componentes de enrutamiento y expertos compartidos, manteniendo congelado el resto del modelo.
- Experimentos de razonamiento iterativo: la doble pasada por el núcleo es un mecanismo de cómputo adicional por token que se puede medir frente a la línea base en tareas de matemáticas o lógica, siempre que se disponga de la infraestructura NInfer-all.
- Reproducción de resultados publicados: el autor documenta las mediciones en `docs/looped-qwen.md` del repositorio ninfer-all; el adaptador permite replicar esas cifras con los mismos artefactos base (UD-IQ2_XS y las otras tres variantes de geometría equivalente).
- Integración en pipelines de inferencia con NInfer-all: el adaptador se adjunta en el arranque mediante `--loop-adapter` junto a un artefacto Qwen3.8-Flash-Next y su tabla n-gram, lo que permite desplegar la variante recurrente en el mismo contenedor (`ghcr.io/iamwavecut/ninfer-all`) que ya use el equipo.
- Estudio de compatibilidad de cuantizaciones: al existir cuatro bases compatibles (GSQ-RCO Q2_0, UD-IQ2_XS, GSQ-RCO IQ3_S, UD-IQ3_XXS), el adaptador sirve para comparar el efecto del bucle bajo distintas cuantizaciones del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las mediciones del documento `docs/looped-qwen.md` del repositorio ninfer-all, pero no incluye cifras en el repositorio del adaptador.

## Requisitos de hardware

- VRAM del adaptador: 0,26 GiB en FP32 (854 tensores); el modelo base y la tabla n-gram dominan el consumo.
- Tabla n-gram obligatoria: 48,38 GiB en FP8 (recomendada); existe una alternativa IQ4_NL de 26,92 GiB que el autor desaconseja y reserva para casos de poco espacio en disco.
- GPU recomendadas: no disponible en la información proporcionada; el autor menciona que paga alquileres de GPU para NInfer-all, sin especificar modelos.
- Cabe en GPU de consumo: no disponible; el requisito de tabla n-gram de 48,38 GiB hace inviable el despliegue en GPU de consumo convencional.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`), versión `2026-12-02.2` o posterior, o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer estándar no es compatible.
- Latencia y throughput: no disponibles.
- Restricción adicional: la build Coder IQ1_M con expertos podados rechaza el adaptador porque su router puntúa 256 expertos por capa mientras las actualizaciones del adaptador son para 512.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Looped-Qwen3.8-Flash-Next-Adapter-NInfer.all | 70,2 M (adaptador FP32) | No disponible | MIT | Hugging Face, formato `.ninfer` | Requiere NInfer-all ≥ `2026-12-02.2` y tabla n-gram de 48,38 GiB |
| sliderforthewin/Looped-Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Hugging Face | Checkpoint original del adaptador (`ckpt_final`, 70,2 M FP32); incluye tensores `dflash_bridges` |
| Qwen/Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | Hugging Face | Modelo base MoE; sin bucle, una pasada por el núcleo |
| WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer.all | No disponible | No disponible | No disponible | Hugging Face | Artefacto base compatible con el adaptador; conserva drafters shared-Q8_0 MTP y DFlash2 |

## Limitaciones y advertencias

- Dependencia estricta de NInfer-all: el adaptador no funciona con NInfer estándar ni con versiones anteriores a `2026-12-02.2`.
- Requisito de almacenamiento elevado: la tabla n-gram FP8 ocupa 48,38 GiB; la alternativa IQ4_NL (26,92 GiB) no está recomendada por el autor.
- Incompatibilidad con la build Coder IQ1_M con expertos podados: el router puntúa 256 expertos por capa frente a los 512 que esperan las actualizaciones del adaptador.
- No incluye pesos base ni tokenizador: el fichero `.ninfer` solo contiene el adaptador, por lo que no es un modelo autónomo.
- Idiomas, contexto y benchmarks no documentados: no hay información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe.
- Licencia MIT en el adaptador, pero la licencia del modelo base Qwen3.8-Flash-Next no se declara en la información disponible; conviene verificarla antes de uso comercial.
- Exclusión de tensores `dflash_bridges`: la conversión omite los nueve tensores correspondientes a una pérdida de entrenamiento, por lo que el adaptador no reproduce exactamente el checkpoint original.
- Estado del proyecto: el autor solicita patrocinio para sufragar el alquiler de GPU de NInfer-all, lo que indica que el mantenimiento del motor depende de financiación externa.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/WaveCut/Looped-Qwen3.8-Flash-Next-Adapter-NInfer.all
- Adaptador original de Jason Titus: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Documentación del bucle: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md#looped-qwen38-flash-next
- Base GSQ-RCO Q2_0: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer.all
- Base UD-IQ2_XS: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer.all
- Base GSQ-RCO IQ3_S: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer.all
- Base UD-IQ3_XXS: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer.all
- Tabla n-gram FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer.all
- Tabla n-gram IQ4_NL: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer.all
- Contacto del autor: https://selit.ski/#contact
