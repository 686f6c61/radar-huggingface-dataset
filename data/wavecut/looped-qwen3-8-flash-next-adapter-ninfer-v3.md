# WaveCut/Looped-Qwen3.8-Flash-Next-Adapter-NInfer-v3

## Resumen

Looped Qwen3.8-Flash-Next-NInfer-v3 es un adaptador de tipo overlay publicado por WaveCut para el modelo base Qwen/Qwen3.8-Flash-Next, orientado a convertir el transformer en un modelo de profundidad recurrente ("looped transformer"). El adaptador añade un bucle sobre las capas 16-31 del modelo base, de modo que cada token atraviesa dos veces el núcleo, con mezcladores de entrada y de cruce de pasada sobre la pila de hyper-connections de cuatro flujos, además de actualizaciones de bajo rango en las proyecciones del núcleo, en el router MoE y en el experto compartido.

El artefacto no contiene pesos base ni tokenizador: es un único fichero `.ninfer` de 277.118.976 bytes (0,26 GiB) con 854 tensores FP32 (860 objetos) que se acoplan en tiempo de carga al artefacto base. Su utilidad práctica es permitir experimentar con razonamiento recurrente sobre un MoE grande sin reentrenar el modelo completo, siempre que se use el motor NInfer-all del autor (rama `master` de iamwavecut/ninfer-all, versión `2026-12-02.2` o posterior).

Es relevante ahora porque muestra una vía de bajo coste (adaptador de 0,26 GiB) para incrementar la profundidad efectiva de un MoE de decenas de miles de millones de parámetros, combinada con decodificadores especulativos (MTP shared-Q8_0, DFlash2) y cuantizaciones agresivas (IQ2_XS, IQ3_XXS, IQ3_S, Q2_0). La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de profundidad recurrente sobre transformer MoE con hyper-connections de cuatro flujos y capas Gated DeltaNet más atención dispersa |
| Parametros totales | 70,2 M en el adaptador (FP32, checkpoint merged `ckpt_final`); parametros del modelo base no disponibles |
| Parametros activos | No disponible (el modelo base es MoE; el adaptador no declara activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en FP32; las bases compatibles listadas usan GSQ-RCO Q2_0, UD-IQ2_XS, GSQ-RCO IQ3_S y UD-IQ3_XXS |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (un único fichero de 277.118.976 bytes, SHA-256 `c3115093505b87f9638e48329715272d43fbac0e2453a05789385a0e0e495d69`) |

## Arquitectura y entrenamiento

El adaptador implementa un bucle de dos pasadas sobre las capas 16-31 del modelo base. La primera pasada deja un estado que la segunda reentra mediante un mixer de entrada de rango 128 sobre la pila de hyper-connections de 10.240 valores, más un mixer de cruce antes de cada una de las 16 capas del núcleo (también de rango 128). Sobre eso se añaden actualizaciones de bajo rango (rank 16, alpha 32) en las proyecciones `qkv`, `z`, `a`, `b` y de salida de Gated DeltaNet, en query, key, value y salida de la atención dispersa, en los logits del router MoE y en `gate`, `up` y `down` del experto compartido. Las actualizaciones están condicionadas por pasada dentro del núcleo y sin condicionar en las capas 32-39. Por defecto se aplican dos pasadas y sin LoopCD.

El adaptador se publica como 854 tensores FP32 (860 objetos) con los valores tal cual se publicaron; se omiten los nueve tensores `dflash_bridges` del checkpoint original por ser una pérdida de entrenamiento. La conversión lee únicamente el `config.json` del checkpoint base. No se dispone de datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO. El adaptador es incompatible con el build Coder IQ1_M podado de expertos, cuyo router puntúa 256 expertos por capa frente a las 512 actualizaciones del adaptador.

## Capacidades

- Generación de texto y razonamiento mixto (el adaptador está etiquetado como `reasoning` y el modelo base pertenece a la familia Qwen3.8-Flash-Next).
- Profundidad recurrente: ejecución de dos pasadas sobre las capas 16-31 para aumentar el cómputo por token sin cargar pesos adicionales (bucle aplicado en tiempo de inferencia).
- Compatibilidad con decodificadores especulativos del ecosistema: MTP shared-Q8_0 y DFlash2 de incoai, que se mantienen junto al bucle.
- Compatibilidad con cuantizaciones GGUF de ISTA-DASLab y Unsloth Dynamic v3.1 en las bases soportadas.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en transformers recurrentes: reproducir el bucle de dos pasadas sobre las capas 16-31 de un Qwen3.8-Flash-Next cuantizado para medir el efecto de la profundidad recurrente sin entrenar un modelo desde cero.
- Ajuste de profundidad efectiva por token: activar o desactivar `--loop-adapter` en NInfer-all según el presupuesto de latencia, usando el adaptador en tareas de razonamiento y la base sin él en tareas triviales.
- Experimentación con decodificación especulativa: combinar el bucle con MTP shared-Q8_0 y DFlash2 para analizar si la especulación compensa el coste adicional de la segunda pasada.
- Despliegue en GPUs de gama alta con memoria limitada: usar el adaptador de 0,26 GiB sobre una base IQ2_XS o IQ3_XXS junto con la tabla n-gram FP8 (48,38 GiB) o la IQ4_NL (26,92 GiB) para servir un MoE grande en un nodo.
- Evaluación comparativa de cuantizaciones: correr el mismo adaptador sobre Q2_0, IQ2_XS, IQ3_S e IQ3_XXS para medir degradación de calidad con idéntica geometría de bucle.
- Reproducción de resultados del blog del autor: ejecutar exactamente las mediciones publicadas en la página `looped-flash.html` con la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del adaptador: 0,26 GiB en FP32 (277.118.976 bytes), marginal frente a los pesos base.
- Pesos base: no disponibles en la información proporcionada; las cuantizaciones compatibles (Q2_0, IQ2_XS, IQ3_XXS, IQ3_S) indican que el modelo base es un MoE de gran tamaño.
- Tabla n-gram requerida: 48,38 GiB en FP8 para la tabla recomendada; 26,92 GiB para la IQ4_NL, desaconsejada salvo falta de disco.
- GPUs recomendadas: no disponible. El motor se distribuye en imágenes CUDA 13.4 y CUDA 12.9 (esta última para Pascal y Volta), lo que indica soporte de GPUs NVIDIA desde Volta en adelante.
- ¿Cabe en GPU de consumo? No disponible como afirmación; el autor declara pagar alquileres de GPU de "varios cientos de dólares al mes", lo que apunta a hardware profesional, pero la cifra concreta no se publica.
- Opciones de despliegue: motor NInfer-all (rama `master` de iamwavecut/ninfer-all, versión `2026-12-02.2` o superior) con el flag `--loop-adapter`; imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9` para Pascal y Volta). El NInfer estándar y versiones anteriores no leen el overlay.
- Latencia y throughput: no disponibles; el coste es el de ejecutar dos veces las capas 16-31 del modelo base por cada token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped Qwen3.8-Flash-Next-Adapters-NInfer-v3 (este) | 70,2 M de adaptador FP32 sobre base no disponible | No disponible | Sin benchmarks publicados | MIT | Hugging Face, requiere NInfer-all |
| Looped Qwen3.8-Flash-Next (sliderforthewin) | 70,2 M en `ckpt_final` (origen del adaptador) | No disponible | Sin benchmarks publicados aquí | No disponible | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (base) | No disponible | No disponible | Sin benchmarks publicados aquí | No disponible | Hugging Face |
| Bases cuantizadas WaveCut (Q2_0, IQ2_XS, IQ3_S, IQ3_XXS) | No disponible | No disponible | Sin benchmarks publicados aquí | No disponible | Hugging Face |

## Limitaciones y advertencias

- Dependencia dura de NInfer-all: el artefacto no funciona con el NInfer upstream ni con releases anteriores al `2026-12-02.2`.
- No contiene pesos base ni tokenizador; sin un artefacto base compatible al que acoplarlo, el fichero `.ninfer` es inútil.
- Incompatible con el build Coder IQ1_M podado de expertos (router con 256 expertos por capa frente a las 512 actualizaciones del adaptador).
- Requiere una tabla n-gram de gran tamaño (48,38 GiB en FP8); la alternativa de 26,92 GiB está explícitamente desaconsejada.
- El coste de inferencia se multiplica por la segunda pasada sobre las capas 16-31; no se publican medidas de latencia o throughput.
- Sin información sobre sesgos, idiomas soportados, contexto máximo, alucinación o calidad de razonamiento del adaptador.
- No se documentan datos de entrenamiento ni procedimiento de ajuste; la reproducibilidad depende del código del autor y de la versión de NInfer-all.
- Licencia MIT en el adaptador, pero la licencia del modelo base Qwen3.8-Flash-Next no se detalla en la información disponible y puede imponer condiciones adicionales para uso comercial.
- El artefacto procede de un autor individual (WaveCut) y el propio autor solicita patrocinio para cubrir el coste de los alquileres de GPU, con variaciones de infraestructura no garantizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Looped-Qwen3.8-Flash-Next-Adapter-NInfer-v3
- Adaptador origen (sliderforthewin): https://huggingface.co/sliderforthewin/Looped-Qwen3.8-Flash-Next
- Documentación técnica del bucle: https://iamwavecut.github.io/ninfer-all/docs/looped-flash.html#looped-qwen38-flash-next
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Base GSQ-RCO Q2_0: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-Q2_0-NInfer-all
- Base UD-IQ2_XS: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ2_XS-NInfer-all
- Base GSQ-RCO IQ3_S: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-all
- Base UD-IQ3_XXS: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-UD-IQ3_XXS-NInfer-all
- Tabla n-gram FP8: https://huggingface.co/WaveCut/Edge0-ngram-table-FP8-NInfer-all
- Tabla n-gram IQ4_NL: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Contacto del autor: https://selit.ski/#contact
