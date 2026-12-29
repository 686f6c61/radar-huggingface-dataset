# RDS777/wrapcode

## Resumen

`wrapcode` es una herramienta de código abierto, publicada por el usuario RDS777 en Hugging Face bajo licencia MIT, orientada al reto Vesuvius (virtual unwrapping de papiros de Herculano). No es un modelo de lenguaje ni una red neuronal entrenada: es un método basado en el análisis de patrones de fibras verticales del papiro para decidir si dos fragmentos de un rollo, separados por una laguna de entre 5 y 22 mm, pertenecen a la misma vuelta (winding) del rollo.

El problema que aborda es la reconstrucción del orden de vueltas en rollos carbonizados y físicamente destruidos, donde el tramo de papiro que falta entre dos mitades no se puede observar. `wrapcode` responde a partir del propio papiro, con un margen de puntuación entre candidatos, y exporta el enlace como una colección de puntos VC3D (`same_windings.json`) en el formato que lee el ajuste espiral como restricción de misma vuelta. Funciona en CPU y no requiere entrenamiento.

Su relevancia actual radica en que ofrece una alternativa rápida a `fiberjoin` para generar restricciones de vue lta en la reconstrucción de PHercParis4, con resultados medidos y controles de estabilidad publicados, aunque el propio autor advierte de que no se ha ejecutado ningún ajuste espiral con estos enlaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (metodo basado en analisis de patrones de fibras; no es una red neuronal ni un transformer) |
| Parametros totales | No disponible (no aplica: no hay pesos entrenados) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | No disponible (no hay pesos; entradas y salidas en JSON, CSV y colecciones de puntos VC3D) |

## Arquitectura y entrenamiento

`wrapcode` no es un modelo entrenado. Es un algoritmo determinista que compara patrones de fibras verticales cerca del reverso de la hoja de papiro. La diferencia entre las dos puntuaciones más altas se interpreta como un margen de ranking, no como una probabilidad. El método se ejecuta en CPU y, según la model card, no requiere entrenamiento.

Los datos de referencia son las superficies aplanadas de PHercParis4 (volumen OME-Zarr y malla tifxyz con tamaño de vóxel en micrómetros). El autor indica que la regla, los ajustes y los márgenes se fijaron antes de calcular las puntuaciones, y que el papiro situado en la laguna se oculta a ambos métodos durante la evaluación. La model card menciona dependencias de ejecución (`numpy`, `scipy`, `torch`, `numcodecs`, `tifffile`, `imagecodecs`) y un script de prueba (`test_wrapcode.py`), pero no describe ninguna fase de entrenamiento ni de ajuste de parámetros.

## Capacidades

- Emparejamiento de fragmentos de papiro separados por lagunas de 5 a 22 mm para determinar si están en la misma vuelta del rollo.
- Exportación de enlaces confiables como colección de puntos VC3D (`same_windings.json`), formato que lee el ajuste espiral como restricción de misma vuelta.
- Informe de margen de puntuación entre candidatos y de queries marcadas como inciertas o rechazadas.
- Evaluación de al menos cuatro candidatos por consulta, con desplazamiento lateral máximo estimado de entre 0,97 y 1,72 mm según la laguna.
- Conversión de coordenadas de escaneo de 2,4 µm a vóxeles de ajuste de 9,6 µm mediante `--point-factor 0.25`.
- Ejecución en CPU sin GPU ni entrenamiento.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, agentes, capacidades multilingües ni modo de pensamiento, por no ser un modelo de lenguaje.

## Casos de uso

- Generación de restricciones de misma vuelta para el ajuste espiral de PHercParis4: el programa procesa consultas de fragmentos superiores e inferiores, devuelve la vuelta candidata más probable y escribe un fichero de puntos VC3D que el ajuste espiral consume como restricción.
- Reconstrucción de rollos carbonizados de Herculano en el marco del Vesuvius Challenge: permite proponer continuidades de hoja en zonas donde el papiro está ausente, sin depender de un modelo entrenado que haya que reentrenar por escaneo.
- Verificación cruzada de resultados de `fiberjoin`: el autor publica comparativas con la misma cantidad de respuestas por método; `wrapcode` sirve como segundo método para contrastar enlaces dudosos antes de incorporarlos a un ajuste.
- Auditoría de enlaces mediante controles: con los ficheros de `results/` se pueden reproducir los controles (eliminación de la vuelta verdadera, sustitución de códigos por ruido, perturbación de profundidad) para comprobar la estabilidad de un enlace concreto.
- Filtrado de candidatos en pipelines de reconstrucción: la consulta exige al menos cuatro candidatos medibles y solo exporta enlaces si ambas piezas tienen puntos de malla válidos, lo que reduce la incorporación de restricciones ruidosas.
- Estudio metodológico comparativo: la especificación de márgenes fijos y la ocultación del papiro en la laguna permiten evaluar de forma reproducible el rendimiento de métodos basados en fibras frente a métodos que siguen la hoja en el escaneo.

## Benchmarks y rendimiento

Resultados en PHercParis4 (25 vueltas, w028 a w052; 36 zonas; 111 lugares por laguna), con márgenes fijos y el mismo número de respuestas propias más confiables por método:

| Laguna | Respuestas de wrapcode | Aciertos | `fiberjoin` 0.7.0 solo fibras, mismas respuestas | Diferencia, intervalo del 95 % |
|---|---|---|---|---|
| 2 mm | 63 de 111 | 60 | 61 | -9 a +3 puntos, sin diferencia demostrada |
| 5 mm | 53 de 111 | 52 | 39 | +11 a +40 puntos |
| 12 mm | 39 de 111 | 39 | 25 | +19 a +59 puntos |
| 22 mm | 19 de 111 | 19 | 10 | +32 a +77 puntos |

Comparación contra `fiberjoin` completo (fibras más seguimiento de la hoja en el escaneo):

| Laguna y rejilla | Lugares | Respuestas comparadas | Aciertos de wrapcode | Aciertos de `fiberjoin` completo |
|---|---|---|---|---|
| 2 mm, rejilla de 192 µm | 36 | 18 | 16 | 18 |
| 2 mm, rejilla de 48 µm | 33 | 16 | 14 | 16 |
| 5 mm, rejilla de 192 µm (ajuste por defecto) | 29 | 15 | 14 | 8 |
| 5 mm, rejilla de 48 µm | 26 | 13 | 12 | 11 |
| 12 mm, rejilla de 192 µm (ajuste por defecto) | 83 | 30 | 30 | 13 |
| 12 mm, rejilla de 48 µm | 47 | 18 | 18 | 14 |

Controles de estabilidad (mismos 111 lugares, márgenes sin cambios):

| Control | 2 mm | 5 mm | 12 mm | 22 mm |
|---|---|---|---|---|
| Vuelta verdadera eliminada de la lista: respuestas confiadas, todas erróneas | 11 de 111 | 4 de 111 | 0 de 111 | 0 de 111 |
| Códigos sustituidos por ruido, máscaras reales conservadas | azar | azar | azar | azar |
| Superficie desplazada en profundidad de forma aleatoria, 20 µm: aciertos entre las confiadas | 56 de 58 | 51 de 54 | 38 de 38 | 20 de 20 |
| Superficie desplazada en profundidad de forma aleatoria, 40 µm: aciertos entre las confiadas | 55 de 56 | 47 de 51 | 32 de 33 | 15 de 15 |

Observaciones incluidas en la model card: en el conjunto de 444 consultas (`paris4_all.json`), todas las elecciones y márgenes coinciden con el banco de pruebas (mayor diferencia de margen: 0,00005). De los 174 enlaces confiados del fichero `paris4_same_windings.json`, cuatro son erróneos y se conservan para poder reproducir el fichero. A 12 y 22 mm se informa del mejor de dos ajustes de solo fibras con el mismo número de respuestas; los intervalos remuestrean zonas completas y no se ajustaron por la elección de ajuste. A 12 mm, `fiberjoin` completo no pudo seguir la hoja en 28 de 111 lugares (192 µm) y en 8 de 55 (48 µm), que quedan fuera de la comparación; tampoco se probó a 22 mm.

## Requisitos de hardware

- VRAM estimada: no aplica. El método se ejecuta en CPU y no utiliza pesos entrenados.
- GPU recomendadas: ninguna requerida; el autor indica ejecución en CPU.
- GPU de consumo: no aplica.
- Librerías y dependencias: `numpy`, `scipy`, `torch`, `numcodecs`, `tifffile`, `imagecodecs`.
- Despliegue: script de línea de comandos (`python wrapcode.py example.json --out result --point-factor 0.25`) y batería de pruebas (`python test_wrapcode.py`).
- Consumo de recursos y tiempos: no disponibles de forma agregada. Se menciona un límite de tiempo alcanzado en la ejecución de 12 mm con rejilla de 48 µm tras 55 de 111 lugares, y que `fiberjoin` completo es lento, pero no se publican cifras concretas de latencia, throughput ni memoria.
- Almacenamiento: no disponible. Los ejemplos leen superficies directamente del bucket público de PHercParis4.

## Comparativa con modelos similares

| Herramienta | Enfoque | Mismo conjunto de prueba | Licencia | Coste de ejecución |
|---|---|---|---|---|
| `wrapcode` | Patrones de fibras verticales cerca del reverso de la hoja | PHercParis4, 111 lugares por laguna | MIT | CPU, sin entrenamiento |
| `fiberjoin` 0.7.0 (solo fibras) | Fibras verticales | Mismo conjunto, mismas respuestas comparadas | No disponible | No disponible |
| `fiberjoin` completo | Fibras más seguimiento de la hoja en el escaneo | Mismo conjunto; sin probar a 22 mm; fallos de seguimiento a 2 y 12 mm | No disponible | Descrito como lento |

A 5 mm y 12 mm con rejilla de 192 µm, `wrapcode` supera a `fiberjoin` completo en aciertos (14 frente a 8 y 30 frente a 13, respectivamente). Con rejilla de 48 µm la diferencia no está establecida (a 12 mm, intervalo de 0 a +58 puntos), y a 2 mm `fiberjoin` completo acierta más (18 frente a 16 en 192 µm; 16 frente a 14 en 48 µm). El autor declara explícitamente que no afirma superar a `fiberjoin` completo en general. No se dispone de comparación con otros métodos del Vesuvius Challenge.

## Limitaciones y advertencias

- No se ha ejecutado ningún ajuste espiral con estos enlaces: se respeta el formato y el fichero se exporta, pero la ganancia en el ajuste no está medida.
- En el test de Paris 4, la pieza inferior correcta procede de la misma página publicada que la pieza superior, de modo que los enlaces correctos repiten relaciones ya codificadas en los datos de entrada.
- El margen de puntuación es un margen de ranking, no una probabilidad calibrada.
- Cuatro respuestas confiadas resultaron erróneas en el banco de pruebas original: tres a 2 mm y una a 5 mm. Debe verificarse un enlace antes de usarlo como restricción.
- A 12 mm, ninguna de las dos perturbaciones de profundidad produjo una respuesta confiada correcta en las vueltas w046 a w052; a 40 µm, la respuesta confiada para z19-w048 seleccionó w047.
- El fichero `paris4_same_windings.json` contiene 174 enlaces confiados, con cuatro erróneos conservados a propósito para reproducibilidad; el autor advierte de que no debe introducirse directamente en un ajuste.
- Limitación de entrada: se exige un mínimo de cuatro candidatos medibles y candidatos situados a un ángulo similar alrededor del rollo; el desplazamiento lateral máximo varía entre aproximadamente 0,97 y 1,72 mm según la laguna.
- Cobertura de evaluación desigual: a 2 mm el número de respuestas confiables (63 de 111) y de aciertos (60) es alto, pero entre las más confiables se concentran los tres errores a esa laguna; a 22 mm solo hay 19 respuestas confiables de 111.
- Resultados solo disponibles para PHercParis4; no se documenta generalización a otros rollos del Vesuvius Challenge.
- En cuanto a licencia, el código se publica con MIT, que permite uso comercial con atribución; no se detalla la licencia de los datos de PHercParis4 ni la de las herramientas comparadas.
- Restricción de uso del fichero de resultados: los intervalos de comparación remuestrean zonas y no se ajustaron por la elección de ajuste, por lo que deben leerse como diferencias de precisión entre métodos y no como tasa de error absoluta de `wrapcode`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RDS777/wrapcode
- Ficheros de resultados del autor en el repositorio: `results/` (`paris4_comparison.csv`, `paris4_answers.json`, `paris4_same_windings.json`, `paris4_links.csv`)
- Fichero de consultas de referencia: `paris4_all.json`
- Ejemplo de uso en la model card: `example.json`, `wrapcode.py`, `test_wrapcode.py`
- Otros enlaces (paper, blog, repositorio de código, demo): no disponibles en la información proporcionada.
