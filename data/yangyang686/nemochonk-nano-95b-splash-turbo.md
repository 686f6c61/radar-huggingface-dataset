# yangyang686/NemoChonk-Nano-95B-Splash-turbo

## Resumen

NemoChonk-Nano-95B-Splash-turbo no es un modelo de pesos, sino un repositorio de parches y kernels de motor para Splash (proyecto de incoai, versión 1.9.3) publicado por el usuario yangyang686. Su objetivo es acelerar la inferencia del modelo NemoChonk Nano 95B (variante de Mistral 5 Nano, 95B de parámetros, arquitectura Mixture-of-Experts con 7B activos) en hardware Apple Silicon, concretamente un M4 Max con 40 núcleos GPU y 128 GB de memoria. El repositorio no contiene pesos: incluye el ejecutable `engine/splash`, dos kernels Metal (`splash-overlay-ane_ffn.metal`, `splash-overlay-head_screen.metal`, `splash-overlay-token_indexer.metal`) y un archivo `draft-head-mean.f32` de 1 bit de cribado de vocabulario.

El problema que resuelve es el coste del prefill con prompts largos y el de la recuperación de contexto durante la decodificación en sesiones largas. Según los datos del autor, con el mismo archivo de modelo y la misma caché vacía, el prefill pasa de 1.157 a 1.496 tokens/s en prompts de 8.000 tokens (+29 %) y de 1.059 a 1.460 tokens/s en prompts de 22.000 tokens (+38 %). En una sesión de 397.000 tokens, el prefill baja de 556 s a 370 s (un tercio menos) y la decodificación sube de 56 a 71-74 tokens/s (aproximadamente +30 %). La memoria máxima se mantiene en 63 GB en esa sesión.

Es relevante porque combina dos palancas poco habituales en motores de inferencia local: derivar parte del trabajo de los mixers MoE al Neural Engine mediante la interfaz privada de Apple, y añadir un cribado de 1 bit del vocabulario para el modelo borrador de decodificación especulativa. El autor advierte de que la interfaz de Apple no es pública y que una actualización de macOS puede romper el parche.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (modelo base Mistral 5 Nano / NemoChonk Nano 95B) |
| Parámetros totales | 95B (según denominación del modelo base) |
| Parámetros activos | 7B (indicado por el sufijo A7B del checkpoint referenciado) |
| Longitud de contexto | Hasta 397.000 tokens medidos; opción `--max-context 512K` este muestra que el motor soporta al menos 512K |
| Tipos de cuantización | Checkpoint oQ4e (cuantización 4 bits con formato oQ, 58,5 GB) |
| Idiomas soportados | En, vi |
| Licencia | Apache 2.0 para el parche/motor; el modelo base está bajo licencia de Mistral |
| Formato de pesos | No aplica al repositorio (no contiene pesos); el checkpoint referenciado se distribuye en formato oQ4e |

## Arquitectura y entrenamiento

El repositorio contiene modificaciones sobre el motor Splash 1.9.3, no un modelo entrenado. Las cuatro modificaciones anunciadas son: (1) reparto del trabajo de los mixers MoE entre GPU y Neural Engine del M4 Max, basado en el pull request 1607 de Splash de Carlo Arpini, adaptado a los chunks de prompt de NemoChonk; (2) reescritura del kernel que escanea el índice de tokens, responsable de la mayor parte de la mejora en la escritura en sesiones largas; (3) cribado de 1 bit del vocabulario para elegir candidatos del modelo borrador, desactivable con `SPLASH_HEAD_SCREEN=0`; y (4) carga diferida de la parte visual del modelo con la primera imagen, desactivable con `SPLASH_DEFER_VISION=0`.

El parche completo está en `splash-1.9.3-nemo.patch`. El autor indica que no se dispone de información sobre el entrenamiento del modelo base en este repositorio, dado que este solo distribuye el motor y las modificaciones. La única afirmación relacionada con el comportamiento del modelo es que el redondeo del Neural Engine difiere del de la GPU, con una divergencia de predicción del siguiente token medida como KL de 0,002 frente a GPU sola, comparable a la que aparece al trocear el prompt en otro tamaño. También reporta que el modelo pasó 20/20 llamadas de herramienta y conservó 40/40 hechos tras compactar una conversación larga.

## Capacidades

- Generación de texto y razonamiento con contexto de hasta 397.000 tokens en las pruebas reportadas.
- Decodificación especulativa con modelo borrador dedicado (`tlwu/NemoChonk-Nano-95B-A7B-DFlash2`, 1,1 GB) y cribado de vocabulario de 1 bit.
- Soporte de imágenes (vision): el autor indica que la parte visual se carga con la primera imagen y que pasó preguntas sobre imágenes, aunque no ofrece detalle de benchmarks de visión.
- Soporte de tool calling: 20 de 20 llamadas de herramienta correctas en las pruebas del autor.
- Soporte de conversaciones largas con compactación: 40 de 40 hechos retenidos tras compactar.
- Multilingüe limitado a inglés y vietnamita (etiquetas `en`, `vi`), con documentación en vietnamita.
- Modo servidor HTTP local con `splash serve` en `http://127.0.0.1:8000`, con opciones como `--port` y `--max-context 512K`.

## Casos de uso

- Inferencia local de contexto largo en Mac: procesar documentos técnicos de 100.000-400.000 tokens en una máquina M4 Max con 128 GB, donde el turbo reduce el tiempo de prefill de 556 s a 370 s en el caso de 397.000 tokens.
- Análisis de repositorios de código completos o bases de documentación: el contexto amplio y la mejora del kernel de índice de tokens hacen viable la consulta sobre corpus extensos en una sola sesión.
- Asistentes conversacionales de larga duración con compactación de memoria: el cribado de vocabulario y la mejora de la fase de escritura sostienen sesiones con más de 40 hechos retenidos tras compactar, según el autor.
- Automatización con tool calling: el modelo ejecuta llamadas de herramienta (20/20 en las pruebas reportadas), lo que permite integrarlo en flujos de agente controlados desde el servidor local de Splash.
- Evaluación y desarrollo de motores de inferencia en Apple Silicon: el parche sirve como referencia reproducible para aplicar el reparto MoE en Neural Engine (PR 1607) sobre Splash 1.9.3.
- Comparación de rendimiento de motores: con `TURBO=0 zsh start.sh` se puede lanzar el Splash de serie para contrastar tiempos de prefill, decodificación y memoria en el mismo hardware.
- Procesamiento de imagen puntual: la carga diferida de la parte visual reduce el consumo inicial de memoria de 59,5 GB a 56 GB hasta la primera imagen, lo cual es útil en despliegues donde la visión es opcional.

## Benchmarks y rendimiento

Mediciones del autor en un M4 Max, 40 núcleos GPU, 128 GB, macOS 27.3.1, mismo archivo de modelo y caché vacía:

| Escenario | Stock Splash 1.9.3 | Turbo | Variación |
|---|---|---|---|
| Lectura de ~1.600 tokens | 1.155 tokens/s | 1.227 tokens/s | +6 % |
| Lectura de ~8.000 tokens | 1.157 tokens/s | 1.496 tokens/s | +29 % |
| Lectura de ~22.000 tokens | 1.059 tokens/s | 1.460 tokens/s | +38 % |
| Lectura de 397.000 tokens | 556 s | 370 s | un tercio menos de tiempo |
| Escritura en chat corto | 84 a 96 tokens/s | 90 a 98 tokens/s | 0 a 8 % |
| Escritura a 397.000 tokens | 56 tokens/s | 71 a 74 tokens/s | ~+30 % |
| Memoria al arrancar | 59,5 GB | 56 GB hasta la primera imagen | -3,5 GB |
| Memoria máxima en sesión de 397.000 tokens | 62 a 63 GB | 63 GB | sin cambios |

El autor advierte que las tres primeras filas se ejecutaron en orden turbo, stock y turbo, con dos prompts por longitud; que las filas de 397.000 tokens son sesiones largas individuales; y que una Mac caliente ralentiza ambos motores (turbo leyó 22.000 tokens a 1.532 tokens/s al principio y a 1.388 tokens/s unos minutos después). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU: M4 Max con 40 núcleos GPU. Otras variantes M4 arrancan pero no fueron medidas; en cualquier otro hardware `start.sh` ejecuta el Splash de serie salvo que se fuerce con `TURBO=force`.
- Memoria: 128 GB recomendados; el modelo consume 56 GB por sí solo y el autor no ha probado con 96 GB. El máximo medido en una sesión de 397.000 tokens es de 63 GB.
- Disco: unos 61 GB libres para el modelo base (58,5 GB), el modelo borrador (1,1 GB) y el motor Splash.
- Sistema operativo: macOS 26.4 o posterior (macOS 27.3.1 en las mediciones).
- Despliegue: el motor Splash con el parche, servidor local en `http://127.0.0.1:8000`; opción `--disable-ane` para mantener todo en GPU y `TURBO=0` para volver al Splash de serie.
- Latencia y rendimiento estimados: prefill de 370 s para 397.000 tokens; decodificación de 71-74 tokens/s en esa misma sesión; el autor no reporta latencia primera-token ni throughput bajo carga concurrente.
- Nota sobre GPU compartida: si la GPU está ocupada con otra tarea, como una videollamada, el rendimiento esperado es menor.

## Comparativa con modelos similares

| Motor / variante | Parcheado por | Mejora reportada | Memoria en sesión de 397K | Requisitos |
|---|---|---|---|---|
| Splash 1.9.3 de serie | incoai | Referencia | 62-63 GB | M4 Max, macOS 26.4+ |
| NemoChonk-Nano-95B-Splash-turbo | yangyang686 | +29-38 % en prefill de 8K-22K; decodificación a 397K de 56 a 71-74 tokens/s | 63 GB | M4 Max, macOS 26.4+, 128 GB |
| NemoChonk-Nano-95B-oMLX-turbo | yangyang686 | No disponible en la información | 80 GB en sesión de 397K; 91 GB al reabrir | oMLX 0.8.10.dev1, 2,3 GB extra para Neural Engine |

No se dispone en la información proporcionada de comparativas de modelos alternativos de la misma categoría (95B MoE, 7B activos) en términos de MMLU, HumanEval u otros benchmarks; el autor solo contrasta su parche con el Splash de serie y con su parche anterior para oMLX.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: es un motor modificado que descarga los pesos de terceros (`underlotus/NemoChonk-Nano-95B-A7B-Heretic-oQ4e-mtp`) y un modelo borrador (`tlwu/NemoChonk-Nano-95B-A7B-DFlash2`).
- El parche usa una interfaz privada del Neural Engine de Apple, igual que el Splash de serie; una actualización de macOS puede romperlo. `--disable-ane` fuerza todo a la GPU.
- La sesión más larga medida fue de 397.000 tokens; el autor no ha probado sesiones de muchas horas continuas.
- Solo se ha probado un archivo de modelo (el cuantizado oQ4e de underlotus).
- El modelo base está bajo la licencia de Mistral; el parche bajo Apache 2.0. El checkpointer referenciado es una variante "uncensored", con las implicaciones de uso que ello conlleva.
- El redondeo del Neural Engine introduce diferencias bit a bit frente a la GPU (KL de 0,002 en la predicción del siguiente token); puede afectar a requisitos estrictos de reproducibilidad.
- El rendimiento decae si la GPU está ocupada con otras tareas, y una Mac caliente reduce las cifras de prefill reportadas.
- El repositorio tiene 0 descargas y 0 likes, con fecha de creación y actualización el 2026-12-31: es una publicación muy reciente sin validación comunitaria.
- La documentación está disponible en inglés y en vietnamita; no hay documentación en castellano.

## Enlaces

- Hugging Face: https://huggingface.co/yangyang686/NemoChonk-Nano-95B-Splash-turbo
- Splash (motor base, incoai): https://github.com/incoai/splash
- Pull request 1607 de Splash (reparto de mixers en Neural Engine, Carlo Arpini): https://github.com/incoai/splash/pull/1607
- Parche anterior para oMLX con el mismo parche de Neural Engine: https://huggingface.co/yangyang686/NemoChonk-Nano-95B-oMLX-turbo
- Modelo base cuantizado: https://huggingface.co/underlotus/NemoChonk-Nano-95B-A7B-Heretic-oQ4e-mtp
- Modelo borrador: https://huggingface.co/tlwu/NemoChonk-Nano-95B-A7B-DFlash2
