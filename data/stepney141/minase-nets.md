# stepney141/minase-nets

## Resumen

`stepney141/minase-nets` es un repositorio de redes de evaluación neuronal para [minase](https://github.com/stepney141/minase), un motor de *chu shogi* (una variante del shogi con tablero de 12x12 y reglas ampliadas) escrito en Rust. No se trata de un modelo de lenguaje ni de un modelo generativo: los ficheros son pesos de función de evaluación (redes NNUE y redes ONNX de estilo AlphaZero para búsqueda PV-MCTS) que el motor consulta para valorar posiciones durante una partida.

Los pesos publicados son pequenos en términos de almacenamiento (el directorio aparece con 0.0 GB) y su estructura sigue las convenciones de nombres de arquitectura de YaneuraOu: A-type (`direct_a_<FT>` en formato `DSA1` directo con SCReLU, o `sfnn_a_<FT>x<L1>x<L2>_psqt` en formato LayerStack de tatara) y HalfKP_vm (`halfkpvm_<FT>x<L1>x<L2>` en formato `Simple`). El repositorio es relevante para la comunidad de motores de ajedrez y shogi variantes porque documenta versiones concretas con SHA-256, gating de fuerza medido y compatibilidad con versiones específicas del motor (por ejemplo, las redes A-type solo son legibles desde minase 3.0.1).

La licencia es CC BY 4.0 para todos los ficheros, y el autor incluye instrucciones de atribución y de uso mediante las opciones USI `EvalFile` / `NnModel`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un transformer: redes neuronales de evaluación NNUE (`DSA1` direct SCReLU, LayerStack `sfnn_`, `Simple` `halfkpvm`) y redes ONNX AlphaZero-style para PV-MCTS |
| Parametros totales | No disponible (las anchuras publicadas son 128 features en `direct_a_128` y 256x16x32 en `sfnn_a_256x16x32_psqt`; no se publican conteos totales de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (red de evaluación de tablero); no disponible |
| Tipos de cuantizacion | No disponible; se publican pesos `.nnue` (formato binario NNUE) y `.onnx` (pesos ONNX) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 (Creative Commons Attribution 4.0 International) |
| Formato de pesos | `.nnue` (NNUE, formatos tatara y `DSA1` direct) y `.onnx` (PV-MCTS) |

## Arquitectura y entrenamiento

Las redes NNUE publicadas emplean tres variantes arquitectónicas. La A-type directa (`direct_a_<FT>`, formato `DSA1`) aplica SCReLU (ReLU con recorte y elevación al cuadrado) directamente a la primera capa y añade un término lineal midgame/endgame interpolado por número de piezas, sin capas ocultas. La A-type `sfnn_` usa el formato `LayerStack` de tatara, con productos por pares de las dos perspectivas, SCReLU recortada al cuadrado y una salida de *skip* en la primera capa oculta; las dimensiones se indican como `<FT>x<L1>x<L2>` (por ejemplo `256x16x32`, donde `L1` incluye la salida de skip y YaneuraOu escribe la misma capa como 15 en lugar de 16) y el sufijo `_psqt` marca arquitecturas con `PSQT=1`. La variante `HalfKP_vm` (`halfkpvm_<FT>x<L1>x<L2>`, formato `Simple` de tatara) usa el conjunto de características HalfKP con perspectiva de rey. El conjunto A-type cubre todas las piezas del tablero, incluidos los reyes, sin condicionar por la casilla del rey.

Los datos de entrenamiento no se detallan en la model card más allá del conjunto de reglas asociado a cada red (`lishogi` o `JCSA`): el nombre del fichero codifica el conjunto de reglas empleado para el entrenamiento, la corrección de resultados y las partidas de validación. Las redes publicadas tienen fechas de 2026-11-18, 2026-11-24 y 2026-12-15; los informes enlazados describen iteraciones de generación (gen 3), protocolos STC/LTC y corrección de resultados de partidas. También existen redes de estilo AlphaZero en ONNX para el modo `--search mcts`, aunque la model card no detalla su arquitectura interna ni su entrenamiento.

## Capacidades

- Evaluación de posiciones de chu shogi para motores de búsqueda alfa-beta con valores de evaluación estáticos.
- Integración con el motor minase mediante opciones USI `EvalFile` (redes NNUE) y `NnModel` (redes PV-MCTS en ONNX).
- Verificación de integridad: el motor informa del SHA-256 completo de 64 caracteres en `info string network_sha256 <sha256>` antes de `readyok`.
- Soporte de dos conjuntos de reglas documentados en los nombres: `lishogi` y `JCSA`.
- Evaluación con corrección de resultados de partidas y filtros de control de tiempo STC/LTC en el proceso de desarrollo de las redes.
- Búsqueda PV-MCTS (AlphaZero-style) mediante redes `.onnx` para el modo `--search mcts` del motor.
- No soporta generación de texto, razonamiento lingüístico, visión, audio, tool calling ni agentes; no son capacidades aplicables a este tipo de artefacto.

## Casos de uso

- Motor de chu shogi en competiciones o análisis: sustituir la función de evaluación heurística por la red `direct_a_128` o `sfnn_a_256x16x32_psqt` mediante la opción `EvalFile` y seleccionar el conjunto de reglas (`lishogi` o `JCSA`), obteniendo evaluaciones más precisas en la búsqueda alfa-beta.
- Replicación y auditoría de fuerza: los informes de gating STC/LTC permiten reproducir los enfrentamientos entre generaciones de la red (por ejemplo, generación 3 frente a generación 2) y validar cambios de arquitectura antes de publicarlos.
- Desarrollo de variantes de NNUE para chu shogi: el formato `DSA1` directo con SCReLU y término lineal interpolado por número de piezas sirve como base para experimentar con nuevas anchuras de características (`FT`) y comparar su coste de inferencia.
- Entrenamiento de datos de juego con técnicas de corrección de resultados: los ficheros documentados como `lishogi` con corrección de resultados permiten reproducir la metodología de corrección de resultados en partidas propias del usuario.
- Integración en pipelines de análisis de partidas: usar el motor con la red publicada para evaluar posiciones de partidas guardadas, generando métricas de calidad de jugada y curvas de evaluación.
- Investigación en búsqueda PV-MCTS sobre juegos de tablero: las redes `.onnx` en el directorio `zero/` permiten experimentar con el modo `--search mcts` del motor sin entrenar desde cero.
- Despliegue de una torre de análisis local: descargar una red, verificar su SHA-256 y configurar `minase` en un entorno de escritorio o servidor; el tamaño reducido de los ficheros permite mantener varias redes (A-type, HalfKP_vm y ONNX) en disco y alternar entre ellas por conjunto de reglas.
- Archivación y trazabilidad de pesos: la convención de nombres `minase-<method>-<arch>-<rules>-<YYYYMMDD>-<sha256-prefix8>.<ext>` junto con el digest completo en el motor facilita la reproducibilidad de resultados en estudios publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza mediciones de fuerza específicas del motor (informes de auditoría, STC y LTC en el repositorio de minase) asociadas a cada red, pero no presenta valores numéricos de benchmarks en el propio repositorio de Hugging Face.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card. Dado que las anchuras publicadas son de 128 y 256x16x32, el consumo esperable de memoria por red es de unos pocos megabytes o decenas de megabytes, muy inferior al de un modelo de lenguaje de miles de millones de parámetros; no se ha verificado en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada. El motor `minase` se describe como escrito en Rust y su ejecución con redes NNUE de estas anchuras es viable en CPU.
- Compatibilidad con consumer GPU: no se declara soporte gráfico ni requisitos específicos en la model card; no disponible.
- Opciones de despliegue: el binario `minase` con las opciones USI `EvalFile` y `NnModel` (y CECP mediante `new`). No se indican vLLM, llama.cpp, Ollama ni TGI, que no aplican a este artefacto.
- Latencia y throughput estimados: no disponibles. La card menciona mediciones de tiempo corto (STC) y largo (LTC) para el gating de fuerza, pero sin cifras de latencia por posición.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano/arquitectura | Conjunto de reglas | Licencia | Notas |
|---|---|---|---|---|---|
| `stepney141/minase-nets` | Redes NNUE y ONNX para chu shogi (minase) | A-type directa/ancho 128; `sfnn_a_256x16x32_psqt`; `halfkpvm_256x32x32`; ONNX PV-MCTS | `lishogi`, `JCSA` | CC BY 4.0 | Incluye SHA-256 y registro de mediciones; versiones de compatibilidad del motor documentadas |
| Redes NNUE de YaneuraOu | Redes NNUE para shogi estándar | Formatos `tatara` y arquitecturas YaneuraOu (p. ej. `halfkp_256x2-32-32`) | shogi estándar | no disponible en la referencia | La model card adopta la nomenclatura de YaneuraOu, pero no compara resultados |
| Redes AlphaZero para juegos de tablero | Redes ONNX para PV-MCTS | no disponible | no disponible | no disponible | Solo se documenta el directorio `zero/` del repositorio; no hay comparación con otros motores |

No se dispone de comparativas con otros motores de chu shogi en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite tareas de generación de texto, código, visión, audio ni razonamiento lingüístico; las filas de parámetros, contexto e idiomas de la ficha no aplican.
- El repositorio ocupa 0.0 GB en el momento de la consulta; las redes A-type en `main` no son legibles por las versiones antiguas de minase. Las redes para minase 3.0.0 (nomenclatura `P` en lugar de `A`) solo están en la revisión `01ccc6f471e9696a37acfb3a2ac753c0add15a39`.
- La corrección y fuerza de cada red depende del conjunto de reglas declarado en su nombre (`lishogi` o `JCSA`); usar una red con el conjunto de reglas equivocado puede degradar la evaluación.
- Licencia CC BY 4.0: es obligatoria la atribución y la indicación de la licencia al redistribuir redes o derivados; el autor proporciona una cadena de atribución de ejemplo. El motor `minase` tiene una licencia independiente que debe consultarse en su repositorio.
- No se publican métricas de error de evaluación, sesgos ni comportamiento fuera de los conjuntos de datos de entrenamiento descritos.
- No se documentan requisitos de hardware, rendimiento de inferencia ni compatibilidad con aceleradores; cualquier plan de producción debe validarse empíricamente con el binario y la red elegidos.
- La documentación y las mediciones viven principalmente en el repositorio del motor; si esas páginas cambian o desaparecen, la trazabilidad de los resultados se pierde.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stepney141/minase-nets
- Repositorio del motor minase: https://github.com/stepney141/minase
- Revisión con redes para minase 3.0.0: https://huggingface.co/stepney141/minase-nets/tree/01ccc6f471e9696a37acfb3a2ac753c0add15a39/nnue/p
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Auditoría de fuerza (normal play): https://github.com/stepney141/minase/blob/master/docs/audits/2026-12-19-normal-play-strength.md
- Medición LTC `direct` SCReLU frente a red corregida: https://github.com/stepney141/minase/blob/master/docs/measurements/adhoc/direct-screlu-mean-horse-vs-corrected-gate-ltc.md
- Medición LTC `direct` SCReLU frente a master (generación 3): https://github.com/stepney141/minase/blob/master/docs/measurements/adhoc/direct-screlu-after-shortest-scaling-vs-master-ltc.md
- Entrenamiento del marco NNUE tatara y HalfKP_vm: https://github.com/stepney141/minase/blob/master/docs/measurements/nnue-tatara-framework-and-halfkp-vm/nnue-tatara-framework-and-halfkp-vm-training.md
- Medición STC del marco NNUE tatara: https://github.com/stepney141/minase/blob/master/docs/measurements/nnue-tatara-framework-and-halfkp-vm/nnue-tatara-framework-and-halfkp-vm-stc.md
- Entrenamiento de la generación 3 de NNUE: https://github.com/stepney141/minase/blob/master/docs/measurements/nnue-generation-iteration/nnue-generation-iteration-gen3-training.md
- STC de la generación 3 frente a la generación 2: https://github.com/stepney141/minase/blob/master/docs/measurements/nnue-generation-iteration/nnue-generation-iteration-gen3-stc.md
- STC de la generación 3 frente a la red JCSA: https://github.com/stepney141/minase/blob/master/docs/measurements/nnue-generation-iteration/nnue-generation-iteration-gen3-master-stc.md
