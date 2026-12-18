# WaveCut/Looped-Qwen3.8-Flash-Next-Adapter-NInfer.all

## Resumen

Looped-Qwen3.8-Flash-Next-Adapter-NInfer.all es un adaptador de bucle (loop adapter) para el modelo base Qwen/Qwen3.8-Flash-Next, empaquetado como overlay para NInfer-all, el fork de NInfer mantenido por WaveCut (iamwavecut). El adaptador procede del trabajo de Jason Titus «Looped Qwen3.8-Flash-Next» y su checkpoint `ckpt_final`, con 70,2 millones de parámetros en FP32. Su funcion es convertir el modelo base en un transformer con profundidad recurrente: las capas 16 a 31 se ejecutan dos veces por token, de modo que la segunda pasada reentra en el nucleo desde el estado que deja la primera.

Tecnicamente es un artefacto pequeno (un unico fichero `.ninfer` de 277.118.976 bytes, 0,26 GiB) que no contiene pesos base ni tokenizador, solo 854 tensores FP32 (860 objetos) con mezcladores de entrada y entre pasadas sobre la pila de hyper-connections de cuatro flujos, actualizaciones de bajo rango (rank 16, alpha 32) en las proyecciones de Gated DeltaNet, en la atencion dispersa, en el router MoE y en el experto compartido. Es relevante porque demuestra una via de aumento de capacidad de razonamiento (mas pasadas de computo por token) sin reentrenar el modelo base completo y sin aumentar el numero de parametros del backbone.

El uso esta restringido a NInfer-all (rama `master` de iamwavecut/ninfer-all) en versiones 2026-12-02.2 o superiores; NInfer upstream y versiones antiguas no leen el fichero. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looped transformer) sobre Qwen3.8-Flash-Next; adaptador de bajo rango con hyper-connections de cuatro flujos |
| Parametros totales | 70,2 M en FP32 (solo el adaptador; el modelo base no esta incluido) |
| Parametros activos | No disponible (el modelo base es MoE segun los tags, pero no se publican cifras de parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en FP32; las bases compatibles se ofrecen en GSQ-RCO Q2_0, UD-IQ2_XS, GSQ-RCO IQ3_S y UD-IQ3_XXS |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (un fichero de 277.118.976 bytes, SHA-256 `c3115093505b87f9638e48329715272d43fbac0e2453a05789385a0e0e495d69`); el checkpoint original es safetensors (`ckpt_final.safetensors`) |

## Arquitectura y entrenamiento

El adaptador modifica el comportamiento de inferencia del backbone sin tocar sus pesos: al arrancar con `--loop-adapter`, NInfer-all ejecuta dos veces las capas 16-31 por cada token. La segunda pasada reentra en el nucleo desde el estado residual de la primera a traves de un mezclador de entrada (rank 128 sobre la pila de 10.240 valores) y de un mezclador entre pasadas antes de cada una de las 16 capas del nucleo (rank 128). Ademas, aplica actualizaciones de bajo rango (rank 16, alpha 32) a las proyecciones `qkv`, `z`, `a`, `b` y de salida de Gated DeltaNet, a las proyecciones query, key, value y output de la atencion dispersa, a los logits del router MoE y a las proyecciones `gate`, `up` y `down` del experto compartido. En el nucleo las actualizaciones estan condicionadas por la pasada (gated); en las capas 32-39 no llevan puerta. Por defecto se aplican dos pasadas y no se usa LoopCD.

El fichero contiene 854 tensores FP32 en 860 objetos, todos los valores tal como se publicaron, y excluye los nueve tensores `dflash_bridges` del checkpoint original (una perdida de entrenamiento). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO. El adaptador se apoya en los drafters del modelo base (MTP shared-Q8_0 e incoai DFlash2), que se conservan junto con el bucle.

## Capacidades

- Generacion de texto y razonamiento con profundidad recurrente: el nucleo se ejecuta dos veces por token, lo que incrementa el computo efectivo por token sin anadir parametros al backbone.
- Capacidades heredadas de Qwen3.8-Flash-Next: codigo, matematicas y razonamiento general (el autor etiqueta el artefacto como `reasoning`, `moe` y `qwen3.8`).
- Soporte de decodificacion especulativa mediante los drafters MTP y DFlash2 del modelo base.
- Compatibilidad con bases cuantizadas (GSQ-RCO Q2_0, UD-IQ2_XS, GSQ-RCO IQ3_S, UD-IQ3_XXS) y con tablas n-gram (FP8 de 48,38 GiB o IQ4_NL de 26,92 GiB).
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada (se heredarian del modelo base, pero no se detallan).
- Modo de pensamiento (thinking) y vision o audio: no disponible.

## Casos de uso

- Evaluacion de investigacion sobre profundidad recurrente: el adaptador permite reproducir el experimento de looped transformer sobre Qwen3.8-Flash-Next con un unico fichero de 0,26 GiB, sin reentrenar el modelo base, para comparar rendimiento con y sin `--loop-adapter`.
- Razonamiento con mayor presupuesto de computo por token en local: en escenarios donde la latencia no es critica pero si la calidad (resolucion de problemas matematicos, analisis de codigo), la doble pasada por las capas 16-31 aporta computo adicional sin cambiar el modelo base.
- Despliegue en estaciones de trabajo con GPU de gama alta: al combinarse con bases cuantizadas IQ2_XS o IQ3_S y tablas n-gram, permite servir un modelo MoE grande en memoria ajustada manteniendo el bucle activo.
- Ajuste fino de adaptadores ligeros: el formato de actualizaciones de bajo rango (rank 16) sirve como plantilla para experimentar con adaptadores de bucle sobre otros checkpoints de la familia Qwen3.8.
- Integracion en pipelines de NInfer-all: el overlay se carga al inicio con `--loop-adapter` sobre un artefacto base compatible, lo que facilita pruebas A/B en un mismo servidor cambiando solo la bandera de arranque.
- Analisis de decodificacion especulativa: al conservar los drafters MTP y DFlash2 junto con el bucle, permite medir el impacto de la profundidad recurrente en la tasa de aceptacion de los borradores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del adaptador: despreciable, 0,26 GiB en FP32 (277.118.976 bytes); el consumo real lo determina el modelo base y la tabla n-gram.
- Tablas n-gram obligatorias: FP8 de 48,38 GiB (recomendada) o IQ4_NL de 26,92 GiB (solo si falta espacio en disco, no recomendada).
- GPU recomendadas: no disponible en la informacion proporcionada; el autor menciona alquiler de GPU para mantener NInfer-all, sin detallar modelos concretos.
- Cabe en GPU de consumo: no disponible; depende de la base cuantizada elegida (IQ2_XS/IQ3_XXS) y de la tabla n-gram, que por si sola excede la VRAM de cualquier GPU de consumo.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de iamwavecut/ninfer-all), version 2026-12-02.2 o posterior, o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. NInfer upstream no es compatible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen3.8-Flash-Next-Adapter-NInfer.all | 70,2 M (adaptador) | No disponible | No disponible | MIT | Solo NInfer-all |
| Qwen3.8-Flash-Next (base) | No disponible | No disponible | No disponible | No disponible | NInfer-all y otros runtimes |
| Looped Qwen3.8-Flash-Next (sliderforthewin) | 70,2 M (checkpoint original) | No disponible | No disponible | No disponible | Hugging Face (safetensors) |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Dependencia estricta de NInfer-all: NInfer upstream y versiones anteriores a 2026-12-02.2 no leen el fichero; el artefacto no es portable a vLLM, llama.cpp, Ollama ni TGI.
- La base Coder IQ1_M con poda de expertos rechaza el adaptador: su router puntua 256 expertos por capa, mientras que las actualizaciones del adaptador esperan 512.
- El fichero no incluye pesos base ni tokenizador: sin un artefacto base compatible y una tabla n-gram no es funcional.
- La tabla n-gram IQ4_NL (26,92 GiB) no esta recomendada por el autor; solo debe usarse con restricciones de disco.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma: no disponibles; se heredan del modelo base Qwen3.8-Flash-Next.
- Licencia MIT declarada, pero el uso comercial efectivo depende de la licencia del modelo base Qwen3.8-Flash-Next, no detallada en la informacion disponible.
- Proyecto mantenido por un unico autor con costes de GPU financiados de su bolsillo; el propio autor solicita patrocinadores, lo que supone un riesgo de continuidad.
- El modelo tiene 170 descargas y 3 likes: ecosistema muy reducido y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Looped-Qwen3.8-Flash-Next-Adapter-NInfer.all
- Checkpoint original: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Documentacion del bucle: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md#looped-qwen38-flash-next
- Base GSQ-RCO Q2_0: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all
- Base UD-IQ2_XS: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer-all
- Base GSQ-RCO IQ3_S: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-all
- Base UD-IQ3_XXS: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-all
- Tabla n-gram FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Tabla n-gram IQ4_NL: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Contacto del autor: https://selit.ski/#contact
