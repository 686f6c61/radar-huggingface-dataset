# savvadesogle/Muse-Glimmer-1.5-30B-KVQSA-13Global

## Resumen

Muse-Glimmer-1.5-30B-KVQSA-13Global es un adaptador de atención dispersa (sparse attention) publicado por Mark Abass (nxtlvltech) bajo el identificador `savvadesogle/Muse-Glimmer-1.5-30B-KVQSA-13Global`. Se monta sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B` y no lo sustituye: añade un selector KVQSA de 4 cabezas y dimensión 128, con bloques de 4 tokens, exclusivamente a las 13 capas globales de atención completa (NoPE) del modelo base. El objetivo es reducir el coste de memoria y de ancho de banda durante la decodificación con contextos de entre 128K y 1M de tokens, donde esas 13 capas concentran la mayor parte del tráfico de KV.

El adaptador suma 55,38 millones de parámetros repartidos entre las 13 capas globales (211,28 MiB en F32 en disco y unos 106 MiB empaquetados en BF16 en tiempo de ejecución) y deja intactas las 39 capas de ventana deslizante (ventana de 2048) y todos los pesos base de Muse. Su interés actual radica en que permite servir contextos de un millón de tokens en una sola tarjeta Intel Arc Pro B70 con 21,85 GiB de VRAM residente, multiplicando por 2,5-3,2 el rendimiento frente a la atención densa sin degradar la precisión en pruebas NIAH. La licencia del adaptador es Apache-2.0 y los pesos base conservan su licencia original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de atención dispersa KVQSA (selector top-k por bloques de 4 tokens, 4 cabezas x 128 dim) sobre transformer híbrido con 52 capas: 39 de ventana deslizante (2048) y 13 globales NoPE |
| Parametros totales | 55,38 M en el adaptador (el modelo base de 30B no está incluido en el repositorio) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | Hasta 1.000.000 de tokens (evaluado a 8K, 16K, 256K, 512K y 1M) con `--qsa-topk 512` (compresión de KV 8x) |
| Tipos de cuantizacion | No disponible para el adaptador (se distribuye en F32/BF16); el motor B-Line soporta KV en int4 e int8 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 para el adaptador; los pesos base se rigen por su licencia upstream |
| Formato de pesos | safetensors (adaptador standalone; el repo ocupa 0,2 GB) |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B tiene 52 capas de transformer: 39 capas de atención de ventana deslizante con ventana de 2048 y 13 capas globales de atención completa sin RoPE (NoPE, `rope_theta = 0.0`) en las posiciones 3, 7, 11, 15, 19, 23, 27, 31, 35, 39, 43, 47 y 51. El adaptador añade a esas 13 capas un mecanismo KVQSA que selecciona qué bloques de KV atender mediante un selector destilado de 4 cabezas y dimensión 128, con bloques de 4 tokens y top-k configurable (512 en las evaluaciones publicadas). No modifica las 39 capas de ventana deslizante ni ningún peso base, y su ausencia en el motor (omitir `--qsa-model`) preserva salidas densas bit-exactas (5 de 5 pruebas).

No se dispone de detalles sobre el corpus de entrenamiento, el número de tokens ni si hubo RLHF o DPO para el modelo base, porque el repositorio contiene únicamente el adaptador. La model card indica que el adaptador es de tipo "clean-room", sin código ni pesos propietarios, y que la atribución del motor B-Line (Apache-2.0) se conserva en su fichero NOTICE. La evaluación en fase 1 (PyTorch) reporta 12 de 12 aciertos en streaming NIAH (6 de 6 a 8K y 6 de 6 a 16K frente a 1 de 12 con selección aleatoria), 100,0 % de recall de bloques needle en las 13 capas globales y una variación de NLL de -0,00048 a 16K con K = 512.

## Capacidades

- Generación de texto en inglés con contextos extremadamente largos (hasta 1M de tokens) mediante atención dispersa sobre las capas globales.
- Atención selectiva top-k por bloques de 4 tokens (`--qsa-topk 512`), con compresión de KV de 8x en las capas globales.
- Compatibilidad con el motor bare-metal C++/SYCL B-Line v1.5.0 sobre GPU Intel Xe2 con instrucciones XMX DPAS.
- Ejecución con KV en GPU (VRAM) o en memoria de host (`KV_HOST=1`), lo que permite servir 512K-1M de contexto con menos VRAM.
- Decodificación especulativa en el motor (drafter QAT, árboles de borrador de 7 y 15 nodos) para acelerar la generación.
- Modo greedy (T=0.0) y muestreo (T=1.0, p=0.95) evaluados en los benchmarks del autor.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni razonamiento multi-paso específicas para este adaptador.
- Capacidad multilingüe: solo inglés declarado; no disponible para otros idiomas.

## Casos de uso

- Análisis de repositorios y documentación extensa: el adaptador reduce el coste de decodificación con contextos de 256K-1M, lo que permite cargar ficheros completos de código o documentación técnica en una sola ventana sin fragmentar.
- Recuperación en contexto largo (NIAH y recuperación de pasajes): las evaluaciones a 8K, 16K, 256K, 512K y 1M con NIAH confirman la capacidad de localizar información enterrada en prompts largos con KV en host o en VRAM.
- Despliegue en hardware Intel Arc Pro B70: el adaptador está pensado para una o dos tarjetas B70 con el motor B-Line; con 21,85 GiB de VRAM residente a 1M de contexto cabe en el envelope de 24 GB de la Arc Pro B60.
- Servicio de chat con historial muy largo: con 126,30 tok/s a 256K (T=1.0, KV en host) y 54,70 tok/s a 1M (T=1.0), el adaptador mantiene tasas utilizables para conversaciones de muchos turnos.
- Inferencia con memoria limitada: usar KV en host (`KV_HOST=1`) permite contextos de 512K con 17,64 GiB de VRAM, útil cuando no hay espacio para el KV completo en GPU.
- Evaluación comparativa de atención dispersa: el interruptor `--qsa-model` permiten medir la ganancia del adaptador frente al modelo denso bit-exacto en el mismo motor, útil en investigación de atención eficiente.
- Procesamiento por lotes con una sola ranura (`--slots 1`): los benchmarks publicados están medidos en modo de una ranura, adecuado para cargas de evaluación reproducible con 1 o 2 GPU.

## Benchmarks y rendimiento

Datos publicados por el autor con B-Line v1.5.0, `--slots 1`, `FAULT_DELTA = 0`, decodificación pura vía SSE (sin TTFT de prefill) y drafter QAT Full + Head (`--drafter-wide 15 --drafter-cut 0 --drafter-tree 7 --drafter-tree-wide 15 --draft-vocab 0 --drafter-int4 1`, Copy Lookup desactivado).

| Configuracion | Contexto | KV | VRAM pico | Temp | Denso tok/s | KVQSA tok/s | NIAH | Speedup |
|---|---|---|---|---|---|---|---|---|
| 1x Arc Pro B70, DBlaze-P8 | 256K (260.000 tok) | Host-RAM | 17,37 GiB | 1,0 | 42,92 | 126,30 | True | 2,94x |
| 1x Arc Pro B70, DBlaze-P8 | 256K (260.000 tok) | Host-RAM | 17,37 GiB | 0,0 | 53,87 | 39,65 | True | 0,74x |
| 1x Arc Pro B70, DBlaze-P8 | 512K (520.000 tok) | Host-RAM | 17,64 GiB | 1,0 | — | 37,06 | True | — |
| 1x Arc Pro B70, DBlaze-P8 | 512K (520.000 tok) | Host-RAM | 17,64 GiB | 0,0 | 26,36 | 85,06 | True | 3,23x |
| 1x Arc Pro B70, DBlaze-P8 | 1M (1.000.000 tok) | GPU-VRAM | 21,85 GiB | 1,0 | 21,28 | 54,70 | True | 2,57x |
| 1x Arc Pro B70, DBlaze-P8 | 1M (1.000.000 tok) | GPU-VRAM | 21,85 GiB | 0,0 | 57,18 | 163,92 | True | 2,87x |

Los pasos de verificación del decodificador especulativo pasan de 122,56 ms (denso) a 54,78 ms (KVQSA) a 256K, de 207,02 ms a 59,79 ms a 512K y de 103,87 ms a 48,77 ms a 1M. Con dos tarjetas Arc Pro B70 en TP2 (FAULT_DELTA = 0) se reportan 77,44 tok/s (T=1.0, 1,83x) y 151,50 tok/s (T=0.0, 1,87x) a 1M de contexto con NIAH PASS en 13 de 13 capas, así como 158,20 tok/s a 256K con KV en host (T=1.0, 3,54x), 42,26 tok/s en modo Plain a 512K con KV en host (4,30x) y 50,55 tok/s en modo Plain a 256K con KV en VRAM (+26,5 % frente a 39,96 tok/s del denso). Las pruebas en fase 1 (PyTorch) dieron 12 de 12 en NIAH (6/6 a 8K y 6/6 a 16K frente a 1/12 aleatorio), 100,0 % de recall de bloques needle en las 13 capas globales y ΔNLL = -0,00048 a 16K.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Una sola Intel Arc Pro B70: 21,85 GiB de VRAM pico con KV en GPU a 1M de contexto; 17,37-17,64 GiB con KV en host a 256K-512K. El autor indica que 21,85 GiB cabe en el envelope de 24 GB de la Arc Pro B60, aunque no se ha medido en una B60 física.
- Dos Intel Arc Pro B70 en TP2: configuración validada con FAULT_DELTA = 0 para los benchmarks de 256K a 1M.
- VRAM estimada para el adaptador solo: 211,28 MiB en F32 en disco y unos 106 MiB empaquetados en BF16 en tiempo de ejecución, más el modelo base de 30B y el almacén KV correspondiente.
- GPU compatibles según la documentación: Intel Xe2 con XMX DPAS (Arc Pro B70, y B60 dentro del envelope de memoria). No se documenta soporte validado para A100, H100 ni RTX 4090.
- Motor de despliegue: B-Line v1.5.0 (C++/SYCL), con `--qsa-model muse_kvqsa_13global.safetensors --qsa-topk 512`, `--tp 1|2`, `--kv int4|int8` y `KV_HOST=1` para KV en memoria de host.
- Latencia y throughput medidos: pasos de verificación de 48,77 ms a 1M, 54,78 ms a 256K y 59,79 ms a 512K en KVQSA; 54,70 tok/s (T=1.0) y 163,92 tok/s (T=0.0) a 1M en una B70; 126,30 tok/s a 256K con KV en host (T=1.0) y replicación independiente en una segunda tarjeta de 89,99 tok/s a 512K (T=0.0, 3,41x).
- Modo de servicio: los benchmarks se han medido con `--slots 1` y decodificación especulativa activada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-KVQSA-13Global (este adaptador) | 55,38 M en adaptador sobre modelo base de 30B | Hasta 1M | 54,70 tok/s a 1M (1x B70, T=1.0); 163,92 tok/s (T=0.0); 12/12 NIAH a 8K-16K | Apache-2.0 (adaptador) | Hugging Face, 0 descargas; motor B-Line en GitHub |
| Muse-Glimmer-1.5-30B denso (modelo base) | 30B (no detallado) | 128K-1M según la model card | 21,28 tok/s a 1M (T=1.0); 57,18 tok/s (T=0.0) en 1x B70 | Licencia upstream del modelo base | `meta-models/Muse-Glimmer-1.5-30B` |
| Alternativas de atención dispersa o long-context de 30B | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables de terceros con los que contrastar parámetros, contexto, licencia y rendimiento.

## Limitaciones y advertencias

- El adaptador no incluye los pesos base: sin el modelo `meta-models/Muse-Glimmer-1.5-30B` no es funcional, y esos pesos mantienen su licencia upstream, que puede restringir el uso comercial aunque el adaptador sea Apache-2.0.
- Los benchmarks publicados corresponden a una configuración muy concreta (B-Line v1.5.0, SYCL, XMX, una sola ranura, decodificación especulativa activada) y no son extrapolables a otros motores ni a GPU de otros fabricantes.
- La ganancia no es uniforme: a 256K con T=0.0 el adaptador rindió 39,65 tok/s frente a 53,87 tok/s del denso (0,74x), porque el modelo KVQSA produjo respuestas más concisas (unos 2,2 tok/step) que el denso (unos 6,6 tok/step) pese a un paso de verificación 2,24x más rápido.
- Los datos de VRAM a 1M (21,85 GiB) se verificaron en una B70; el autor indica que no se ha medido en una B60 física, por lo que el ajuste en el envelope de 24 GB de la B60 está inferido.
- Idioma: solo inglés; no hay evaluación multilingüe publicada.
- El repositorio tiene 0 descargas y 0 likes y se creó el 27 de diciembre de 2026: la adopción comunitaria y la madurez del proyecto son aún nulas, por lo que conviene auditar los pesos y el motor antes de usarlo en producción.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones específicas de sesgo, toxicidad o tasas de alucinación; las pruebas NIAH muestran recuperación en contexto largo, no fiabilidad factual general.
- El mecanismo depende de las etiquetas del modelo base (13 capas globales NoPE con `rope_theta = 0.0`); cambiar el modelo base o su configuración de capas invalida el adaptador.
- La licencia Apache-2.0 solo cubre los pesos del adaptador; la documentación recomienda preservar la atribución del motor B-Line en su fichero NOTICE.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/savvadesogle/Muse-Glimmer-1.5-30B-KVQSA-13Global
- Modelo base: `meta-models/Muse-Glimmer-1.5-30B` (no se ha proporcionado URL directa)
- Motor B-Line: https://github.com/nxtlvlyt/b-line
- Licencia y NOTICE de B-Line: https://github.com/nxtlvlyt/b-line/blob/main/NOTICE
- Fichero de pesos del adaptador citado en la model card: `muse_kvqsa_13global.safetensors`
- Infografía antes/después de contexto de 1M: `muse-1m-before-after-infographic.png` (incluida en el repositorio)
