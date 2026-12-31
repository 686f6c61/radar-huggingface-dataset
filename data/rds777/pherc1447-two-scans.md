# RDS777/pherc1447-two-scans

## Resumen

RDS777/pherc1447-two-scans es un repositorio de herramientas y transformaciones geometricas, no un modelo de lenguaje ni una red neuronal entrenada. Lo publica el usuario RDS777 en Hugging Face y resuelve un problema concreto: el 23 de diciembre de 2026 el Vesuvius Challenge publico un segundo escaneo del papiro PHerc1447, y todo el trabajo trazado hasta entonces (mallas, etiquetas de tinta, predicciones) estaba referenciado al primer escaneo. Este repositorio proporciona una transformacion continua que convierte coordenadas entre ambos escaneos, en los dos sentidos.

El problema tecnico es que el papiro sufrio una rotacion de medio giro y una ligera flexion entre ambas adquisiciones, de modo que una matriz afin 4x4 unica no basta para seguirlo. La solucion combina una matriz global con curvas suaves (splines cubicos, 16 terminos por eje) a lo largo del eje z del volumen, ajustadas sobre 339 correspondencias locales medidas en cubos de 256 voxeles.

Su relevancia actual es practica: cualquier investigador que quiera migrar segmentos (carpetas tifxyz) del escaneo antiguo al nuevo sin perder la rejilla sobre la que se dibujaron las etiquetas de tinta puede hacerlo con el script incluido. El repositorio ocupa 0,0 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: transformacion geometrica (matriz afin 4x4 mas splines cubicos de 16 terminos por eje a lo largo de z) |
| Parametros totales | No aplica (no es un modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No aplica |
| Licencia | MIT |
| Formato de pesos | No aplica; artefactos JSON (`transform.json`, `points.json`, `check_results.json`) y scripts Python |

Datos de los volumentes cubiertos por la transformacion:

| Parametro | Escaneo antiguo | Escaneo nuevo |
|---|---|---|
| Volumen | `20250521151220` | `20261223111419` |
| Voxel | 8,640 µm | 8,139 µm |
| Energia y distancia | 116 keV, 1,2 m | 99 keV, 1,65 m |
| Tamano (z × y × x) | 24297 × 8343 × 8343 | 23878 × 8732 × 8732 |
| Pieza o superficie | Segmento de 512 × 512 px de w062 | Posicion exacta segun la transformacion, sin ajuste local |

## Arquitectura y entrenamiento

No es un modelo entrenable ni una red neuronal. El procedimiento de construccion de la transformacion se describe con detalle en el README del repositorio y consta de tres fases. Primero se probaron todas las rotaciones alrededor del eje del papiro sobre volumentes gruesos, en ambas orientaciones, mediante correlacion cruzada 3D, y la mejor se refino en niveles mas finos; el tamano de los voxeles resulto correcto con un margen de error del 0,1 % sin haberse impuesto como restriccion. Despues se emparejaron, uno a uno, 339 cubos de 256 voxeles a lo largo del papiro, arriba y abajo, y los 339 dieron un emparejamiento nitido. Por ultimo se ajusto a esos 339 puntos una matriz mas curvas suaves dependientes de z (splines cubicos, 16 terminos por eje), cuyo numero de terminos se eligio mediante validacion cruzada dejando alturas completas fuera del ajuste.

Los artefactos reproducibles incluyen `points.json` (las 339 correspondencias), `fit.py` (reconstruye `transform.json` a partir de ellas), `crossval.py` (imprime las dos ultimas filas de la tabla de error), `check.py` (mide posiciones frescas directamente del bucket publico, tarda unos diez minutos y requiere `zarr>=3`, `fsspec`, `aiohttp`, `vc-delta3d` y `scipy`) y `test_align.py` (pruebas unitarias). La interfaz de uso es `align.old_to_new(points)` y `align.new_to_old(points)` sobre arrays de forma (n, 3), o los comandos de `align.py` con `--point x y z` y `--back` para invertir, y con una carpeta tifxyz como entrada para migrar segmentos completos. Al mover un segmento tifxyz se conserva su rejilla, de modo que las etiquetas de tinta y las predicciones dibujadas sobre esa rejilla siguen siendo validas; `meta.json` recibe el volumen, el tamano de voxel y la escala nuevos.

Precision declarada:

| Comprobacion | Lugares | Error mediano | Percentil 95 |
|---|---|---|---|
| Lugares aleatorios frescos, sorteados tras el ajuste | 100 | 1,07 voxeles | 2,18 voxeles |
| Alturas completas excluidas del ajuste, por turnos | 322 | 0,94 voxeles | 2,32 voxeles |
| Mismos lugares, usando una matriz afin simple | 322 | 6,00 voxeles | 13,7 voxeles |

El error se mide como distancia 3D en voxeles del escaneo antiguo; la mayor parte recae en la altura del papiro: mediana de 0,21 voxeles en x, 0,21 en y y 0,90 en z. En el turno w062, ocho piezas de 512 × 512 px sorteadas al azar se muestrearon en ambos escaneos solo con la transformacion: el desplazamiento residual dentro de la hoja es de 0,64 px de mediana y 1,33 px como maximo, y la textura fina de ambos escaneos correlaciona a 0,85 (mediana, minimo 0,79); la profundidad no se midio alli.

## Capacidades

- Conversion de coordenadas punto a punto entre el escaneo antiguo y el nuevo de PHerc1447, en ambos sentidos, mediante `align.old_to_new` y `align.new_to_old`.
- Migracion de segmentos completos en formato tifxyz conservando la rejilla, con actualizacion de `meta.json` (volumen, tamano de voxel y escala).
- Reconstruccion reproducible de la transformacion desde los 339 pares de puntos medidos (`fit.py`).
- Validacion de la transformacion mediante posiciones aleatorias frescas (`check.py`) y validacion cruzada por alturas (`crossval.py`).
- Pruebas unitarias de la interfaz (`test_align.py`).
- Aviso automatico cuando se consulta una coordenada z fuera del rango calibrado (z del escaneo antiguo entre 1500 y 22500 de 24297).
- No ofrece generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni soporte multilingue: no es un modelo de lenguaje.

## Casos de uso

- Migracion de etiquetas de tinta existentes: las etiquetas y predicciones trazadas sobre mallas del escaneo antiguo pueden trasladarse al nuevo escaneo con `align.py mi_segmento mi_segmento_nuevo`. Como el segmento desplazado conserva su rejilla, las etiquetas dibujadas sobre ella siguen alineadas sin remuestrear.
- Combinacion de ambos escaneos en pipelines de lectura de tinta: antes de fusionar mapas de probabilidad del escaneo antiguo y del nuevo hay que llevarlos al mismo sistema de coordenadas; esta transformacion permite hacerlo con un error mediano de aproximadamente un voxel, suficiente como paso previo a un ajuste local mas fino.
- Reentrenamiento o reevaluacion de modelos de lectura sobre el nuevo escaneo: los conjuntos de datos anotados en el escaneo antiguo pueden convertirse al nuevo volumen para medir si un lector concreto rinde mejor con la nueva adquisicion.
- Trazado y reconstruccion de superficies: los trazados existentes (mallas) pueden recolocarse en el escaneo nuevo para continuar el trazado con la resolucion de voxel mejorada (8,139 µm frente a 8,640 µm).
- Verificacion cruzada de otros proyectos de alineamiento: el repositorio compara su salida con las de `pherc1447-rescan` de ckchmod y `vesuvius-remount-1447` de NicholasWierenga sobre los mismos 100 puntos de `check_results.json`, por lo que sirve como referencia para auditar dichas herramientas.
- Analisis de deformacion del papiro entre adquisiciones: la componente no afin de la transformacion cuantifica cuanto se flexiono el papiro (la matriz 4x4 sola deja errores de 6,00 voxeles de mediana frente a 0,94 con las curvas), util para estudios de conservacion o de comportamiento material.
- Integracion en scripts de investigacion en Python: la API `old_to_new(points)` acepta arrays (n, 3), de modo que cualquier pipeline que haya almacenado coordenadas de puntos de interes en el escaneo antiguo puede convertirlas en lote.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos en la informacion disponible, porque el repositorio no contiene ningun modelo. Si se publican metricas de error geometrico y de lectura de tinta, tal como se detalla en la seccion de arquitectura y entrenamiento:

| Metrica | Valor |
|---|---|
| Error mediano en 100 lugares frescos | 1,07 voxeles (95 %: 2,18; maximo: 2,7) |
| Error mediano con alturas excluidas (322 lugares) | 0,94 voxeles (95 %: 2,32) |
| Error mediano con matriz afin simple (322 lugares) | 6,00 voxeles (95 %: 13,7) |
| Desplazamiento residual en hoja, w062 | 0,64 px mediana, 1,33 px maximo |
| Correlacion de textura fina entre escaneos | 0,85 mediana, 0,79 minima |

Comparacion con herramientas alternativas sobre los mismos 100 puntos de `check_results.json` (distancias 3D en voxeles del escaneo antiguo; mediana, percentil 95 y maximo):

| Herramienta | Error mediano / p95 / maximo | Puntos con el menor error |
|---|---|---|
| Remount (NicholasWierenga) | 0,403 / 1,474 / 1,926 | 80 |
| Rescan (ckchmod) | 0,972 / 2,227 / 2,676 | 8 |
| Este repositorio (2bf0a4f0) | 1,067 / 2,176 / 2,702 | 12 |

Un punto en z = 1680 cae por debajo del rango de calibracion de Remount; aun asi, Remount obtuvo la mediana mas baja tambien sobre los 99 puntos restantes (0,401 frente a 0,966 de Rescan y 1,067 de este repositorio). Las posiciones de referencia provienen de emparejamientos locales redondeados hechos por los autores; no se volvieron a medir las imagenes y los errores no miden la legibilidad de la tinta.

Efecto sobre la lectura de tinta con Reader V5 (etiquetas publicas, en parte generadas con ayuda de un modelo):

| AUC | Escaneo antiguo | Escaneo nuevo | Ambos mapas fusionados |
|---|---|---|---|
| w058 | 0,870 | 0,855 | 0,874 (+0,004; intervalo del 95 %: −0,006 a +0,013) |
| w060 | 0,818 | 0,778 | 0,808 (−0,010; intervalo del 95 %: −0,017 a −0,002) |

## Requisitos de hardware

- No requiere GPU: la transformacion es una matriz mas splines evaluados sobre arrays NumPy, por lo que la inferencia es CPU.
- Dependencias de ejecucion basicas: `numpy` y `tifffile`.
- Dependencias para la comprobacion completa (`check.py`): `zarr>=3`, `fsspec`, `aiohttp`, `vc-delta3d` y `scipy`; la comprobacion tarda aproximadamente diez minutos y lee del bucket publico.
- Memoria y almacenamiento: el repo ocupa 0,0 GB; los volumentes completos de los que depende no forman parte del repositorio (los volumentes miden 24297 × 8343 × 8343 y 23878 × 8732 × 8732 voxeles).
- No aplican opciones de despliegue de modelos (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No hay modelos comparables en el sentido de modelos de lenguaje; la comparativa pertinente es entre herramientas de alineamiento de los dos escaneos de PHerc1447:

| Herramienta | Metodo | Error mediano (100 puntos) | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este repositorio (`RDS777/pherc1447-two-scans`) | Matriz mas splines cubicos por eje (16 terminos) | 1,067 voxeles | MIT | Hugging Face y scripts incluidos |
| `ckchmod/pherc1447-rescan` | Modelo suministrado por el autor | 0,972 voxeles | No disponible | GitHub (commit 41f68c30, 25 de diciembre de 2026) |
| `NicholasWierenga/vesuvius-remount-1447` | Reconstruccion intermedia | 0,403 voxeles | No disponible | GitHub (commit c3257e7d, 26 de diciembre de 2026) |

Informacion adicional recogida: los otros volumenes publicados el 23 de diciembre son reconstrucciones nuevas de escaneos antiguos, no escaneos nuevos; el repositorio remite para ello a la issue 3139 de Villa (`campbelltron1`) y a la herramienta `vctomo-align`.

## Limitaciones y advertencias

- Rango de calibracion limitado: la transformacion esta medida para z del escaneo antiguo entre 1500 y 22500 de 24297. Fuera de ese intervalo la herramienta emite un aviso y el resultado es una conjetura.
- Precision maxima aproximada de un voxel; si se necesita mas, hay que refinar localmente.
- Fusionar los dos escaneos no mejoro la lectura de tinta en la prueba del autor: con Reader V5, w060 paso de 0,818 (escaneo antiguo) a 0,808 al fusionar ambos mapas, y w058 solo gano 0,004. La muestra es de dos paginas de un papiro y un solo lector, por lo que no dice nada sobre otros lectores.
- Las metricas de error no miden la legibilidad de la tinta, y las posiciones de referencia provienen de emparejamientos locales redondeados por los propios autores, sin nueva medicion de las imagenes.
- No se comprobo si los otros proyectos usaron puntos cercanos para el ajuste, lo que impide garantizar que la comparativa sea completamente independiente.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con conservacion del aviso de copyright y de la licencia; no impone restricciones adicionales.
- No es un modelo de lenguaje ni un extractor de texto: no genera, interpreta ni clasifica contenido, solo transforma coordenadas. Cualquier expectativa de generacion, razonamiento o soporte multilingue es inaplicable.
- El repositorio no incluye los volumentes; las comprobaciones requieren acceso al bucket publico del Vesuvius Challenge.
- Dependencia de la version concreta de una implementacion de lector (Reader V5) y de etiquetas publicas generadas en parte con ayuda de un modelo, lo que puede sesgar las cifras de AUC.

## Enlaces

- Hugging Face: https://huggingface.co/RDS777/pherc1447-two-scans
- Herramienta `pherc1447-rescan` de ckchmod: https://github.com/ckchmod/pherc1447-rescan/tree/41f68c30369d59a1ebe22be5f2edf26c4bb0a126
- Herramienta `vesuvius-remount-1447` de NicholasWierenga: https://github.com/NicholasWierenga/vesuvius-remount-1447/tree/c3257e7dbe6e8c06cf1dbff2ff5225f54331435d
- Issue 3139 de Villa: https://github.com/ScrollPrize/villa/issues/3139
- Archivos locales citados en el README: `align.py`, `fit.py`, `crossval.py`, `check.py`, `test_align.py`, `transform.json`, `points.json`, `check_results.json`
