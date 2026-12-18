# WaveCut/Looped-Qwen3.8-Flash-Next-Adapter-NInfer-v3

## Resumen

Looped-Qwen3.8-Flash-Next-Adapter-NInfer-v3 es un adaptador de bucle (loop adapter) publicado por WaveCut que convierte un artefacto de Qwen3.8-Flash-Next en un transformer con profundidad recurrente: las capas nucleares 16-31 se ejecutan dos veces por token. El adaptador no es un modelo independiente, sino un overlay de 70,2 M de parametros FP32 que se acopla en tiempo de arranque mediante la opcion `--loop-adapter` del runtime NInfer-all, un fork de NInfer mantenido por el propio autor.

El adaptador esta pensado para el runtime NInfer-all (rama `master`), que soporta la reentrada de capas mediante mezcladores de entrada y de cruce entre pasadas sobre la pila de hyper-conexiones de cuatro flujos del modelo base, ademas de actualizaciones de bajo rango en las proyecciones del nucleo, el router MoE y el experto compartido. Requiere NInfer-all `2026-12-02.2` o superior; el NInfer original y las versiones antiguas no leen este fichero.

Su relevancia es acotada pero tecnica: demuestra como aplicar profundidad recurrente a un modelo MoE con atencion hibrida (Gated DeltaNet y atencion dispersa) sin reentrenar los pesos base, a cambio de un coste de computo adicional por token y de una dependencia fuerte de un runtime no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de bucle (looped transformer / recurrent depth) sobre Qwen3.8-Flash-Next, MoE con atencion hibrida (Gated DeltaNet + atencion dispersa) |
| Parametros totales | 70,2 M FP32 en el adaptador (854 tensores FP32 como 860 objetos); los del modelo base no se detallan |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador se distribuye en FP32; el modelo base admite GGUF GSQ-RCO Q2_0, IQ3_S, UD-IQ2_XS y UD-IQ3_XXS |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (un fichero de 277.118.976 bytes, 0,26 GiB); conversion desde `ckpt_final.safetensors` |

## Arquitectura y entrenamiento

El adaptador implementa un esquema de profundidad recurrente sobre las capas 16-31 del modelo base: cada token atraviesa esas 16 capas dos veces, y la segunda pasada reentra en el nucleo desde el estado que dejo la primera. Para ello incorpora un mezclador de entrada de rango 128 sobre la pila de 10.240 valores, un mezclador de cruce entre pasadas de rango 128 antes de cada una de las 16 capas nucleares, y actualizaciones de rango 16 (alpha 32) sobre las proyecciones `qkv`, `z`, `a`, `b` y de salida de Gated DeltaNet, las proyecciones query, key, value y output de la atencion dispersa, los logits del router MoE y las proyecciones `gate`, `up` y `down` del experto compartido.

Las actualizaciones estan condicionadas por pasada dentro del nucleo y sin condicionar en las capas 32-39. Por defecto se aplican dos pasadas y no se activa LoopCD. El adaptador se deriva del trabajo de Jason Titus "Looped Qwen3.8-Flash-Next" y de su `ckpt_final` fusionado; no se documenta en la informacion disponible que haya entrenamiento adicional por parte de WaveCut, solo conversion y empaquetado. Los nueve tensores `dflash_bridges` del checkpoint original (una perdida de entrenamiento) quedan excluidos.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3.8-Flash-Next, con el refuerzo de una segunda pasada por las capas nucleares.
- Incremento de profundidad efectiva sin aumentar el numero de parametros del modelo base, a costa de duplicar el computo de las capas 16-31.
- Compatibilidad con los borradores (drafters) del modelo base, que se conservan con el bucle: MTP shared-Q8_0 y DFlash2 de incoai, lo que permite decodificacion especulativa.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada; se asume lo que ofrezca el modelo base.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Investigacion sobre profundidad recurrente: el adaptador permite medir el efecto de reentrar en las capas 16-31 sobre un MoE real, comparando con y sin `--loop-adapter` sobre el mismo artefacto base.
- Experimentos de razonamiento con presupuesto de computo variable: al ejecutarse dos pasadas por token, se puede evaluar si la calidad en tareas de razonamiento justifica el coste adicional frente al modelo base sin bucle.
- Decodificacion especulativa con drafters MTP y DFlash2: el adaptador conserva los borradores del base, de modo que se puede medir el impacto del bucle en la tasa de aceptacion y en el throughput.
- Despliegue en entornos con VRAM limitada: al no anadir pesos base, el adaptador (0,26 GiB) se superpone a bases cuantizadas IQ2_XS o IQ3_XXS, utiles para servidores con GPUs de gama media.
- Evaluacion comparativa de cuantizaciones: el mismo adaptador funciona sobre cuatro bases distintas (GSQ-RCO Q2_0, UD-IQ2_XS, GSQ-RCO IQ3_S, UD-IQ3_XXS), lo que facilita estudiar la interaccion entre cuantizacion y profundidad recurrente.
- Pruebas de integracion de runtimes: sirve como caso de prueba para validar el soporte de adaptadores de bucle en NInfer-all y detectar regresiones entre builds.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las mediciones se realizaron sobre la base UD-IQ2_XS, pero no incluye cifras de rendimiento en la informacion proporcionada.

## Requisitos de hardware

- El adaptador ocupa 0,26 GiB en disco (277.118.976 bytes) y 70,2 M de parametros FP32 en memoria; la VRAM dominante la determina el modelo base cuantizado.
- Requiere ademas una tabla de n-gramas: la recomendada es la FP8 de 48,38 GiB; la IQ4_NL de 26,92 GiB solo se aconseja si falta espacio en disco.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende de la base cuantizada elegida y de la tabla de n-gramas.
- Opciones de despliegue: exclusivamente NInfer-all (build `2026-12-02.2` o superior, build compatible `2026-12-17.4`), ya sea desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. vLLM, llama.cpp, Ollama y TGI no estan soportados segun la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen3.8-Flash-Next-Adapter-NInfer-v3 (este) | 70,2 M en adaptador FP32 | no disponible | Bucle de 2 pasadas sobre capas 16-31 de un MoE | MIT | Solo NInfer-all |
| Looped-Qwen3.8-Flash-Next (sliderforthewin) | no disponible | no disponible | Adaptador original de bucle, `ckpt_final` | no disponible | Hugging Face |
| Qwen3.8-Flash-Next (base) | no disponible | no disponible | MoE con atencion hibrida | no disponible | Hugging Face |
| Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all | no disponible | no disponible | Base cuantizada sin bucle | no disponible | NInfer-all |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de parametros, contexto ni rendimiento de alternativas de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia critica del runtime: el artefacto solo funciona en NInfer-all; el NInfer original y las versiones anteriores a `2026-12-02.2` no lo leen.
- El adaptador no incluye pesos base ni tokenizador; sin un artefacto Qwen3.8-Flash-Next compatible no es funcional.
- La base Coder IQ1_M con expertos podados rechaza el adaptador: su router puntua 256 expertos por capa, mientras las actualizaciones del adaptador asumen 512.
- La tabla de n-gramas FP8 recomendada ocupa 48,38 GiB, un requisito de disco considerable; la alternativa IQ4_NL (26,92 GiB) no se recomienda salvo falta de espacio.
- El bucle duplica el computo de las capas 16-31 por token, con el consiguiente aumento de latencia frente al modelo base sin `--loop-adapter`.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma: no disponibles en la informacion proporcionada; dependen del modelo base.
- La licencia MIT cubre el adaptador, pero no se detallan las condiciones de uso comercial del modelo base.
- No se han publicado benchmarks que cuantifiquen la ganancia del bucle, por lo que la mejora de calidad no esta verificada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Looped-Qwen3.8-Flash-Next-Adapter-NInfer-v3
- Adaptador original de Jason Titus: https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Documentacion tecnica del bucle: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md#looped-qwen38-flash-next
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Base GSQ-RCO Q2_0: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all
- Base UD-IQ2_XS: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer-all
- Base GSQ-RCO IQ3_S: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-all
- Base UD-IQ3_XXS: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-all
- Tabla de n-gramas FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Tabla de n-gramas IQ4_NL: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Contacto del autor: https://selit.ski/#contact
