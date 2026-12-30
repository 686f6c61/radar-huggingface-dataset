# RDS777/reader-v5-layer-order

## Resumen

Reader V5 es un modelo de deteccion de tinta desarrollado por el usuario RDS777 (con codigo base de DomRusso2) para el Vesuvius Challenge, la iniciativa de lectura de los papiros carbonizados de Herculano. El modelo procesa volumenes de superficie de 9 micrometros procedentes de tomografias de rollos de papiro para predecir donde hay tinta, lo que permite recuperar texto de documentos ilegibles desde hace casi dos milenios.

La publicacion es una revision tecnica que corrige un fallo del parametro `--direction auto` de la herramienta `read-sv`: en paginas desplegadas con geometrias irregulares, la seleccion de teselas descartaba la mayor parte de la superficie y elegia el orden de capas equivocado, guardando solo el mapa ilegible. La correccion amplia la seleccion a hasta 24 teselas distribuidas sobre el papiro y anade una comprobacion geometrica (`direction_from_shape`) que deduce el orden de capas a partir de las normales del mallado y el eje del rollo, sin modelo adicional.

El modelo se distribuye con pesos liberados bajo licencia MIT y se evalua sobre 159 paginas de 11 rollos. La relevancia actual radica en que mejora la cobertura de la deteccion de tinta en geometrias reales de papiro, donde las paginas rara vez son rectangulos, y cuantifica por primera vez la cobertura de la heuristica de orden de capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal de deteccion de tinta sobre volumenes; detalles no en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no aplica (entrada de volumen 3D, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (salida: probabilidad de tinta por viven; etiquetas de texto en griego/latin no confirmadas en la card) |
| Licencia | MIT |
| Formato de pesos | `reader-v5.pt` (PyTorch checkpoint) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo mas alla de que es un modelo convolutional o de segmentacion aplicado a volumenes de superficie OME-Zarr y mallados tifxyz. Los pesos publicados se cargan con `--ckpt reader-v5.pt`. El codigo de referencia es `DomRusso2/reader-v5` en el commit `6b9b3d21`.

El entrenamiento y las evaluaciones se realizan sobre los 159 volumenes de superficie de 9 micrometros publicados, repartidos en 11 rollos. El elemento tecnico destacable de esta version es el post-procesado geométrico: `find_direction` coloca una rejilla 3x3 sobre el lienzo y descarta teselas con menos del 25% de papiro; la correccion selecciona hasta 24 teselas validas repartidas por la pagina. Ademas, `direction_from_shape` estima el eje del rollo a partir de las normales del mallado y responde solo cuando la hoja gira al menos media vuelta alrededor del eje y el 90% de las normales son coherentes; si ambas heurísticas discrepan, se guardan los dos mapas en lugar de descartar uno.

## Capacidades

- Deteccion de tinta pixel a pixel sobre volumenes de superficie OME-Zarr de papiros.
- Generacion de mapas de probabilidad de tinta en formato PNG a partir de mallas tifxyz.
- Seleccion automatica del orden de capas (`--direction auto`) con heuristica de formas geometricas.
- Escritura de dos mapas cuando el orden de capas no es concluyente.
- Compatibilidad con los formatos de entrada y salida existentes sin nuevas opciones de linea de comandos.
- Evaluacion con etiquetas publicas de tinta (metricas AUC).

## Casos de uso

- Lectura de papiros carbonizados: a partir de un escaneo OME-Zarr y una malla tifxyz, el modelo genera un mapa de tinta que los investigadores pueden inspeccionar para transcribir texto perdido.
- Validacion de segmentaciones: comprobar si una segmentacion de rollo produce un mapa de tinta coherente segun el orden de capas estimado por la forma.
- Replicacion de experimentos del Vesuvius Challenge: reproducir resultados sobre las 159 paginas publicadas de 11 rollos con los pesos y ajustes por defecto.
- Revision de graficos de tinta: generar mapas en ambas orientaciones cuando la geometria no permite decidir, y compararlos manualmente.
- Investigacion sobre orientacion de mallas: usar `direction_from_shape` como referencia geometrica para estudiar el eje de rollos en datos nuevos.
- Integracion en pipelines de restauracion digital: sustituir la seleccion antigua de teselas por la nueva de hasta 24 teselas, a cambio de un coste mayor (3 s frente a 1 s en T4; 40-60 s frente a 10 s en CPU de 4 nucleos).

## Benchmarks y rendimiento

| Escenario | Metrica | Resultado |
|---|---|---|
| PHerc0841 segmento 20260221022814, `--direction auto` antiguo | AUC vs etiquetas publicas | 0.555 (orden incorrecto) frente a 0.855 (orden correcto) |
| Fix 1: seleccion ampliada de teselas frente a dos referencias | Paginas con acuerdo | 51 -> 61 de 62 paginas |
| 14 paginas etiquetadas (voto de normales adaptado de Volume Cartographer PR #48) | Aciertos | 13 correctos, 1 erroneo |
| 14 paginas etiquetadas, comprobacion de forma (`direction_from_shape`) | Aciertos | 12 correctos, 2 silencios |
| 45 mallas PHerc0500P2 frente a referencia geometrica | Aciertos / errores | Voto: 9 aciertos, 36 errores; comprobacion de forma: 45 silencios |

## Requisitos de hardware

- GPU: probado en NVIDIA T4 (3 s por inferencia con la seleccion ampliada, frente a 1 s de la version anterior).
- CPU: 4 nucleos (40-60 s por inferencia con la seleccion ampliada, frente a 10 s de la version anterior).
- VRAM estimada: no disponible en la model card.
- Opciones de despliegue: ejecucion directa con `reader-v5` (subcomandos `read-sv` y `read-tifxyz`) sobre checkpoint `reader-v5.pt`.
- Latencia: 3 s por inferencia en T4; 40-60 s en CPU de 4 nucleos (con `--direction auto` y seleccion de 24 teselas).

## Comparativa con modelos similares

| Modelo / proyecto | Enfoque | Cobertura de orden de capas | Licencia |
|---|---|---|---|
| Reader V5 (esta version) | Seleccion de hasta 24 teselas + comprobacion de forma (media vuelta, 90% normales) | 12/14 aciertos, 2 silencios en etiquetadas; 45 silencios en PHerc0500P2 | MIT |
| Reader V3 (referencia citada) | Separacion de tinta etiquetada y fondo para validar cuadrados | no disponible | no disponible |
| `v8in-12gb/auto_order.py` (Bullo27) | Normales de malla + eje del rollo (2 oct 2026) | no disponible | no disponible |
| `vesuvius-autocalib` (Kaymue-commits) | Puntuacion de bandas horizontales sin etiquetas | no disponible | no disponible |
| `vesuvius_depth_order_toolkit` (GANavyVet) | Comparacion de ambos ordenes frente a mapa de referencia o etiquetas | no disponible | no disponible |
| Nieuwlaar `ink9um-dense-native` | Control de orden en PHerc0139 (AUC 0.81 vs 0.51 al invertir) | Control, no seleccion automatica | no disponible |

## Limitaciones y advertencias

- El parametro `--direction auto` original era incorrecto en paginas desplegadas; en 80 de 159 paginas quedaban 4 teselas o menos y en 3 paginas ninguna. Esta ficha describe la correccion, no el comportamiento previo.
- `direction_from_shape` se limita deliberadamente a casos con al menos media vuelta alrededor del eje y 90% de normales coincidentes; en el resto se abstiene y guarda ambos mapas.
- El umbral de media vuelta se fijo tras observar PHerc0500P2, por lo que puede haber sesgo de ajuste a esos datos.
- Todas las referencias usadas son "reverse"; una respuesta constante "reverse" tambien acertaria en todos los casos, lo que debilita la interpretacion de los resultados de aciertos.
- La arquitectura, parametros, idiomas y detalles de entrenamiento no estan documentados en la model card.
- El coste computacional se multiplica por 3 en GPU y por 4-6 en CPU al habilitar la seleccion de 24 teselas.
- Licencia MIT permite uso comercial, pero no se documentan restricciones de datos del Vesuvius Challenge en la card.

## Enlaces

- Hugging Face: https://huggingface.co/RDS777/reader-v5-layer-order
- Codigo: https://github.com/DomRusso2/reader-v5 (commit `6b9b3d21`)
- Etiquetas de tinta Herculaneum: https://huggingface.co/datasets/vincentl065/herculaneum-ink-labels
- `AndreasHad04` puntuacion XS: https://github.com/AndreasHad04/villa-apple-silicon/blob/919bc2778920fa7aa8e17ee7483e63339a19d00d/bench/xs_score.py
- `archie-fox` vesuvius-lite: https://github.com/archie-fox/vesuvius-lite
- `GANavyVet` vesuvius_depth_order_toolkit: https://github.com/GANavyVet/vesuvius_depth_order_toolkit
- `Kaymue-commits` vesuvius-autocalib: https://github.com/Kaymue-commits/vesuvius-autocalib
- `Bullo27` v8in-12gb auto_order: https://github.com/Bullo27/v8in-12gb/blob/f0f1048d6a182deae07806933e6e05fb02d82c42/auto_order.py
- `Nieuwlaar` ink9um-dense-native: https://huggingface.co/Nieuwlaar/ink9um-dense-native
- `mletic` vesuvius-meshfree-ink: https://github.com/mletic/vesuvius-meshfree-ink
- `ScrollPrize` villa orientation_check: https://github.com/ScrollPrize/villa
- `Dreamskid` HercuLabels: https://github.com/Dreamskid/herculabels
- Volume Cartographer PR #48: https://github.com/educelab/volume-cartographer/pull/48
