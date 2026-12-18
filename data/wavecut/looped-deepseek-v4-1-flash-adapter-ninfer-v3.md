# WaveCut/Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-v3

## Resumen

Looped DeepSeek-V4.1-Flash Adapter NInfer-v3 es un adaptador (no un modelo completo) publicado por WaveCut para el modelo base DeepSeek-V4.1-Flash-1017 de DeepSeek. Su funcion es convertir un artefacto de DeepSeek-V4.1-Flash en un transformer con profundidad recurrente: los bloques 24 a 35 se ejecutan dos veces por token, de modo que la segunda pasada reentra en el nucleo desde el estado que dejo la primera. El adaptador anade actualizaciones de rango 16 a las proyecciones query, key/value y output de la atencion y al experto compartido, tanto en el nucleo como en los bloques 36 a 39.

El artefacto ocupa 0,3 GB y contiene dos checkpoints de 141.725.696 bytes cada uno (488 tensores en FP32, unos 35,4 M de parametros por checkpoint), sin pesos base ni tokenizador. Es relevante porque demuestra una via de escalado en profundidad por computo (recurrent depth) sobre un modelo MoE de DeepSeek sin reentrenar los expertos enrutados, y porque permite comparar dos recetas de inferencia (pasadas dobles con LoopCD 0,3 frente a pasadas dobles sin LoopCD) sobre el mismo modelo base.

La limitacion principal es de ecosistema: el adaptador solo funciona con NInfer-all, el fork de NInfer mantenido por el propio autor (rama `master` de iamwavecut/ninfer-all), y requiere builds desde 2026-12-03.1 (los overlays) o 2026-12-17.4 (build compatible indicada en la ficha). NInfer upstream y las versiones antiguas no leen estos ficheros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador para transformer MoE con profundidad recurrente (looped transformer); actualizaciones de rango 16 en atencion y experto compartido |
| Parametros totales | 35,4 M por checkpoint (FP32); 488 tensores por checkpoint |
| Parametros activos | No disponible (depende del modelo base DeepSeek-V4.1-Flash-1017) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador (se distribuye en FP32); los bases asociados usan IQ1_M, IQ2_XXS e IQ4_NL |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (dos ficheros de 141.725.696 bytes cada uno) |

Datos adicionales del repositorio: tamano total 0,3 GB, 193 descargas, 0 likes, libreria `ninfer`, creado el 2026-12-02 y actualizado el 2026-12-17. El campo `pipeline` figura como no disponible.

## Arquitectura y entrenamiento

El adaptador implementa un esquema de profundidad recurrente sobre DeepSeek-V4.1-Flash. Con `--loop-adapter`, los bloques 24 a 35 del modelo base se ejecutan dos veces por token: la segunda pasada reentra en el nucleo a partir del estado residual de la primera, mediante una entrada sobre cada uno de los cuatro flujos de hyper-connection. El adaptador aplica actualizaciones de rango 16 a las proyecciones query, key/value y output de la atencion y al experto compartido, tanto en el nucleo como en los bloques 36 a 39. No modifica ningun experto enrutado, lo que permite aplicarlo igualmente sobre builds con expertos podados (como el base Coder IQ2_XXS).

Los dos checkpoints corresponden a `checkpoints/r5a-000250` (opcion por defecto de la release para la receta de 1,75 bits, con dos pasadas y LoopCD 0,3) y a la raiz del repositorio `r5a-000300` (opcion por defecto para pesos de precision completa, dos pasadas sin LoopCD). El adaptador procede del trabajo de Jason Titus, Looped DeepSeek-V4.1-Flash, y WaveCut lo empaqueta como overlays para NInfer-all. No se han publicado en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Razonamiento incrementado por profundidad recurrente: al ejecutar dos veces los bloques 24 a 35, el modelo dispone de mas pasos de computo por token sin aumentar el numero de parametros del base.
- Compatibilidad con el modo de razonamiento del modelo base DeepSeek-V4.1-Flash (la ficha etiqueta el artefacto como `reasoning`); no se detalla el formato de las etiquetas think.
- Soporte de vision a traves de la torre de vision incluida en los artefactos base asociados (GSQ-RCO IQ1_M e IQ2_XXS).
- Decodificacion especulativa mediante el drafter STQ DSpark presente en los bases.
- Servidor compatible con las APIs de OpenAI y Anthropic, segun la model card.
- Seleccion de checkpoint en tiempo de arranque mediante `--loop-adapter nombre:fichero`, con opcion de LoopCD 0,3 o sin LoopCD.
- Gestion de memoria de expertos con `--expert-residency host` (expertos enrutados en memoria de host con cache en GPU) o `disk`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no documentados de forma explicita para el adaptador.

## Casos de uso

- Evaluacion de profundidad recurrente en produccion: comparar el mismo base DeepSeek-V4.1-Flash con y sin `--loop-adapter` para medir la ganancia de calidad por token frente al coste de una segunda pasada por los bloques 24-35.
- Investigacion sobre escalado por computo en inferencia: usar los dos checkpoints (r5a-000250 con LoopCD 0,3 y r5a-000300 sin LoopCD) como pareja controlada para estudiar el efecto de LoopCD en tareas de razonamiento.
- Despliegue de razonamiento con presupuesto de VRAM ajustado: combinando el adaptador con el base GSQ-RCO IQ1_M y `--expert-residency host`, los expertos enrutados residen en memoria de host y solo se cachean en GPU, lo que permite servir un MoE grande en una GPU de gama alta.
- Codigo asistido sobre base podado: el adaptador no toca expertos enrutados, por lo que puede aplicarse sobre el base Coder IQ2_XXS (expertos podados) y mantener el ahorro de memoria del build de codigo.
- Integracion en pipelines con API OpenAI o Anthropic: `ninfer-serve` expone endpoints compatibles, de modo que el modelo looped puede sustituir a un endpoint existente sin reescribir el cliente.
- Experimentos de memoria y latencia: alternar `--expert-residency host` y `disk` para caracterizar el equilibrio entre RAM de host, VRAM y tiempo de carga en un MoE de DeepSeek-V4.1-Flash.
- Reproduccion de resultados: los ficheros incluyen su informe de conversion y van acompanados de `SHA256SUMS` y `NOTICE`, lo que facilita verificar la integridad de los pesos antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la documentacion de Looped DeepSeek-V4.1 en el repositorio de NInfer-all para "las matematicas, las opciones y todas las mediciones", pero no incluye cifras en la ficha. Las mediciones mencionadas en la ficha se realizaron sobre el base IQ1_M.

## Requisitos de hardware

- El adaptador en si ocupa 0,3 GB en disco y 0,13 GiB por checkpoint; el requisito real lo marca el modelo base DeepSeek-V4.1-Flash-1017.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del base (IQ1_M o IQ2_XXS) y de la residencia de expertos elegida.
- GPU recomendadas: no disponibles de forma explicita. El autor indica que paga alquileres de GPU de varios cientos de dolares al mes para NInfer-all, lo que sugiere GPUs de centro de datos, pero no se nombra ningun modelo concreto.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: `ninfer-serve` de NInfer-all (builds desde 2026-12-03.1 para los overlays; build compatible 2026-12-17.4), o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Requiere ademas la tabla Engram `DeepSeek-V4.1-Flash-Engram-IQ4_NL-ninfer-v3.ninfer` (filas IQ4_NL, el unico formato de fila que NInfer-all lee para este modelo).
- Latencia y throughput: no disponibles.
- Flags relevantes: `--loop-adapter`, `--ngram-table`, `--expert-residency host|disk`, `--model-id`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped DeepSeek-V4.1-Flash Adapter NInfer-v3 (este) | Adaptador looped para MoE DeepSeek | 35,4 M por checkpoint | No disponible | MIT | Hugging Face, solo NInfer-all |
| Looped DeepSeek-V4.1-Flash (sliderforthewin) | Adaptador original de Jason Titus | 35,4 M (mismo origen) | No disponible | No disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1017 | Modelo base MoE | No disponible | No disponible | No disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1017 GSQ-RCO IQ1_M (WaveCut) | Base cuantizado para NInfer-all | No disponible | No disponible | No disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1017 GSQ-RCO Coder IQ2_XXS (WaveCut) | Base cuantizado con expertos podados | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita a los artefactos del mismo ecosistema porque la informacion disponible no incluye modelos de otra familia con profundidad recurrente.

## Limitaciones y advertencias

- Dependencia fuerte de NInfer-all: el adaptador no funciona con NInfer upstream ni con builds anteriores a 2026-12-03.1; la ficha indica que NInfer-all es un fork mantenido por una sola persona que busca patrocinio para sufragar el alquiler de GPUs.
- No es un modelo autonomo: no contiene pesos base ni tokenizador; sin un artefacto DeepSeek-V4.1-Flash compatible y sin la tabla Engram IQ4_NL no se puede ejecutar.
- Requiere nombrar el fichero tras dos puntos (`--loop-adapter repo:fichero`) porque el repositorio contiene dos checkpoints con comportamiento distinto (con y sin LoopCD 0,3).
- Coste de inferencia: dos pasadas por los bloques 24-35 incrementan el computo por token respecto al base sin adaptador; no hay cifras publicadas de esa penalizacion.
- Sesgos conocidos: no disponibles; hereda los del modelo base DeepSeek-V4.1-Flash, que no se documentan en esta ficha.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas y longitud de contexto: no disponibles.
- Licencia MIT para el adaptador, pero el uso comercial del conjunto depende tambien de la licencia del modelo base DeepSeek-V4.1-Flash-1017 y de los artefactos cuantizados de ISTA-DASLab, no detalladas aqui.
- Los pesos se distribuyen en FP32 sin cuantizar; no hay versiones GGUF ni safetensors de este adaptador.
- El proyecto tiene 193 descargas y 0 likes: no hay evidencia publica de validacion por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Looped-DeepSeek-V4.1-Flash-Adapter-NInfer-v3
- Adaptador original de Jason Titus: https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Build compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Documentacion de Looped DeepSeek-V4.1: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md#looped-deepseek-v41
- Base GSQ-RCO IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-all
- Base GSQ-RCO Coder IQ2_XXS: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-Coder-IQ2_XXS-NInfer-all
- Tabla Engram IQ4_NL: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-all
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor: https://selit.ski/#contact
