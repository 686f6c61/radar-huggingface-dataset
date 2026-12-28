# RDS777/pherc1447-two-scans

## Resumen

`RDS777/pherc1447-two-scans` no es un modelo de lenguaje, sino un repositorio de transformación geométrica que alinea dos escaneos de tomografía del papiro carbonizado PHerc1447 (el rollo de Herculano sobre el que trabaja la Vesuvius Challenge). El 23 de diciembre de 2026 se publicó un segundo escaneo del rollo con parámetros de adquisición distintos (8,139 µm de vóxel, 99 keV, 1,65 m de distancia frente a los 8,640 µm, 116 keV y 1,2 m del primero), de modo que las mallas, etiquetas de tinta y predicciones ya trazadas sobre el primer volumen quedaban desplazadas respecto al nuevo.

El repositorio resuelve ese problema con una transformación rígida más una corrección suave a lo largo del eje z (splines cúbicos, 16 términos por eje), ajustada sobre 339 cubos de 256 vóxeles emparejados por correlación cruzada 3D. El resultado mueve un punto entre volúmenes con un error mediano de aproximadamente 1 vóxel y permite convertir carpetas `tifxyz` manteniendo su rejilla, por lo que las etiquetas de tinta dibujadas sobre la rejilla siguen siendo válidas. Es relevante ahora porque permite reutilizar sin reanotar todo el trabajo previo de la comunidad sobre PHerc1447.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica: transformación geométrica 3D (matriz 4×4 más splines cúbicos de 16 términos por eje a lo largo de z), no es un modelo neuronal |
| Parámetros totales | No disponible (no es un modelo de pesos) |
| Parámetros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantización | No aplica |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT (código y transformación); los datos de imagen y escaneos siguen CC BY-NC 4.0 de Vesuvius Challenge |
| Formato de pesos | No disponible: el repositorio contiene `transform.json`, `points.json`, `check_results.json` y scripts Python (`align.py`, `fit.py`, `crossval.py`, `check.py`, `test_align.py`) |

Datos de los volúmenes alineados:

| | Escaneo antiguo | Escaneo nuevo |
|---|---|---|
| Volumen | `20250521151220` | `20261223111419` |
| Vóxel | 8,640 µm | 8,139 µm |
| Energía, distancia | 116 keV, 1,2 m | 99 keV, 1,65 m |
| Tamaño (z y x) | 24297 × 8343 × 8343 | 23878 × 8732 × 8732 |

## Arquitectura y entrenamiento

No hay entrenamiento en el sentido habitual. El procedimiento de construcción descrito por el autor consta de tres pasos: primero se prueban todas las rotaciones alrededor del eje del rollo sobre volúmenes de baja resolución, en ambos sentidos, mediante correlación cruzada 3D, y la mejor se refina en niveles más finos (el tamaño de vóxel resultante coincide con el real al 0,1 % sin imponerlo); después se emparejan 339 cubos de 256 vóxeles distribuidos a lo largo del rollo, todos con emparejamiento nítido; por último se ajusta una matriz más curvas suaves en z (splines cúbicos, 16 términos por eje) sobre esos 339 puntos, eligiendo el tamaño del modelo dejando alturas completas fuera del ajuste.

La transformación es un campo suave, no una matriz rígida, porque el rollo giró media vuelta entre escaneos y además se deformó ligeramente; una única matriz 4×4 no puede seguir esa deformación. El repositorio incluye `points.json` con los 339 emparejamientos, `fit.py` para reconstruir `transform.json`, `crossval.py` para reproducir la validación cruzada y `test_align.py` para las pruebas unitarias.

## Capacidades

- Mapeo de puntos 3D entre el escaneo antiguo y el nuevo en ambos sentidos: `align.old_to_new(points)` y `align.new_to_old(points)` sobre arrays `(n, 3)`, y CLI con `python align.py --point x y z` (más `--back` para el sentido inverso).
- Conversión de carpetas `tifxyz` completas de un volumen al otro (`python align.py my_segment my_segment_on_new`), conservando la rejilla para que las etiquetas de tinta y predicciones sigan siendo válidas; actualiza `meta.json` con el nuevo volumen, tamaño de vóxel y escala.
- Aviso automático cuando se consulta fuera del rango medido (z antiguo de 1500 a 22500 sobre 24297).
- No es un modelo de lenguaje: no ofrece generación de texto, código, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Migración de mallas y superficies trazadas: cualquier segmento `tifxyz` producido sobre el escaneo `20250521151220` se transporta al escaneo `20261223111419` con un solo comando, evitando repetir el trazado manual de las superficies del rollo.
- Reutilización de etiquetas de tinta: las etiquetas dibujadas sobre la rejilla de una superficie siguen válidas tras el movimiento, porque la rejilla se conserva; esto permite entrenar o evaluar lectores de tinta sobre el escaneo nuevo sin reanotar.
- Evaluación de lectores de tinta en el escaneo nuevo: trasladar predicciones y etiquetas existentes (por ejemplo, las de w058, w060 y w062) para comparar el rendimiento de un lector como Reader V5 entre ambos volúmenes.
- Fusión de mapas de tinta de los dos escaneos: el propio autor probó a combinar los mapas de ambos volúmenes tras un alineamiento local más fino, con resultados mixtos (ver la sección de benchmarks), de modo que el caso de uso es válido pero no garantiza mejora.
- Registro de reconstrucciones de otros volúmenes: el README remite a la issue 3139 de `ScrollPrize/villa` y a `vctomo-align` para los demás volúmenes del 23 de diciembre, que son reconstrucciones nuevas de escaneos antiguos y no escaneos nuevos.
- Verificación de calidad del alineamiento: `check.py` mide puntos aleatorios directamente contra el bucket público de Vesuvius Challenge (unos diez minutos, requiere `zarr>=3`, `fsspec`, `aiohttp`, `vc-delta3d` y `scipy`), útil para validar la transformación antes de usarla en un pipeline de anotación.
- Integración en pipelines de anotación: el script solo necesita `numpy` y `tifffile`, por lo que puede insertarse como paso previo en flujos que conviertan segmentos entre volúmenes antes de generar etiquetas o entrenar modelos.

## Benchmarks y rendimiento

Precisión de la transformación (errores en distancia 3D, en vóxeles):

| Comprobación | Lugares | Error mediano | Percentil 95 |
|---|---|---|---|
| Puntos aleatorios nuevos, sorteados tras el ajuste | 100 | 1,07 vóxeles | 2,18 vóxeles |
| Alturas completas dejadas fuera del ajuste, por turnos | 322 | 0,94 vóxeles | 2,32 vóxeles |
| Mismos lugares con una matriz afín simple | 322 | 6,00 vóxeles | 13,7 vóxeles |

Los 100 puntos nuevos dieron coincidencia clara; el peor caso está a 2,7 vóxeles. El error se reparte en 0,21 vóxeles en x, 0,21 en y y 0,90 en z (la mayor parte a lo largo de la altura del rollo). En el turno w062, ocho parches aleatorios de 512 × 512 píxeles muestreados en ambos escaneos solo con la transformación muestran un desplazamiento dentro de la lámina de 0,64 píxeles de mediana y 1,33 como máximo, con correlación de textura fina de 0,85 de mediana (mínimo 0,79); la profundidad no se midió allí.

Efecto de fusionar los dos escaneos en la lectura de tinta (Reader V5, etiquetas públicas parcialmente generadas con ayuda de un modelo, tras alineamiento local más fino):

| AUC | Escaneo antiguo | Escaneo nuevo | Ambos mapas fusionados |
|---|---|---|---|
| w058 | 0,870 | 0,855 | 0,874 (+0,004, intervalo del 95 % de −0,006 a +0,013) |
| w060 | 0,818 | 0,778 | 0,808 (−0,010, intervalo del 95 % de −0,017 a −0,002) |

## Requisitos de hardware

- No requiere GPU: es un script de Python con dependencias mínimas (`numpy` y `tifffile`) para el mapeo de puntos y carpetas `tifxyz`.
- La verificación contra el bucket público (`check.py`) necesita `zarr>=3`, `fsspec`, `aiohttp`, `vc-delta3d` y `scipy`, y tarda aproximadamente diez minutos; el consumo de memoria y disco no está detallado en la información disponible.
- No aplica VRAM de inferencia ni despliegue con vLLM, llama.cpp, Ollama o TGI: no hay pesos de modelo.
- Latencia y throughput: no disponibles; el único dato temporal es la duración de `check.py` (unos diez minutos).

## Comparativa con modelos similares

No hay modelos comparables en sentido estricto porque el repositorio no es un modelo de IA. Alternativas mencionadas por el autor para el mismo problema de registro de volúmenes de la Vesuvius Challenge:

| Alternativa | Tipo | Ámbito | Licencia | Disponibilidad |
|---|---|---|---|---|
| `RDS777/pherc1447-two-scans` | Transformación matriz + splines ajustada a 339 cubos | Par específico de escaneos de PHerc1447 (antiguo `20250521151220` a nuevo `20261223111419`) | MIT (código y transformación) | Hugging Face, 0 descargas, 0 likes, repo de 0,0 GB |
| `vctomo-align` (AndreasHad04) | Herramienta de alineamiento de tomografías | Volúmenes del 23 de diciembre que son reconstrucciones nuevas de escaneos antiguos | No disponible | GitHub |
| Issue 3139 de `ScrollPrize/villa` (campbelltron1) | Hilo técnico sobre los mismos volúmenes | Reconstrucciones nuevas de escaneos antiguos | No disponible | GitHub |

## Limitaciones y advertencias

- Cobertura limitada: medida para z antiguo de 1500 a 22500 sobre 24297; fuera de ese rango la herramienta avisa y el resultado es una conjetura.
- Precisión de aproximadamente un vóxel, no mejor; si se necesita más, hay que refinar localmente.
- Fusionar los dos escaneos no mejoró la lectura de tinta en la prueba del autor: en w060 la fusión empeoró el AUC en 0,010 (intervalo del 95 % de −0,017 a −0,002) y en w058 la mejora de +0,004 no es concluyente (intervalo de −0,006 a +0,013). El escaneo nuevo no es automáticamente mejor para Reader V5; son dos páginas de un rollo y un solo lector, por lo que no dice nada sobre otros lectores.
- Los demás volúmenes del 23 de diciembre son reconstrucciones nuevas de escaneos antiguos, no escaneos nuevos; esta transformación no aplica a ellos.
- Licencia: el código y la transformación son MIT, pero los escaneos y la imagen de ejemplo son datos de Vesuvius Challenge bajo CC BY-NC 4.0, y las etiquetas de w058, w060 y w062 son CC BY-NC 4.0 de YoussefMoNader; el uso comercial de esos datos no está permitido por esa licencia.
- Repositorio sin descargas ni likes y de tamaño 0,0 GB en el momento de la consulta; no hay pipeline declarado ni idiomas declarados.
- El autor indica que el trabajo se hizo con asistentes de IA (Claude); conviene revisar el código antes de integrarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RDS777/pherc1447-two-scans
- Issue 3139 de ScrollPrize/villa: https://github.com/ScrollPrize/villa/issues/3139
- vctomo-align: https://github.com/AndreasHad04/vctomo-align
- Etiquetas de tinta de PHerc1447 (YoussefMoNader): https://huggingface.co/datasets/YoussefMoNader/ink-8um-pherc1447-surfaces
- Reader V5 (DomRusso2): https://github.com/DomRusso2/reader-v5
