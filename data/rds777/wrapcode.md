# RDS777/wrapcode

## Resumen

`wrapcode` es una herramienta de código abierto (licencia MIT) publicada por el usuario RDS777 en Hugging Face, etiquetada dentro del ámbito del Vesuvius Challenge y del desenrollado virtual de papiros de Herculano. No es un modelo generativo de lenguaje, sino un método de emparejamiento geométrico: responde a la pregunta de si dos fragmentos de un rollo de papiro situados uno encima del otro, con una separación de entre 5 y 22 mm, pertenecen a la misma vuelta del espiral. La respuesta se obtiene comparando patrones de fibras verticales cerca del reverso de la hoja, sin entrenamiento y ejecutándose en CPU.

El resultado se expresa como una puntuación con margen entre las dos mejores candidatas (un margen de ordenación, no una probabilidad) y se exporta como una colección de puntos en formato VC3D (`same_windings.json`), que el ajuste en espiral lee como restricción de misma vuelta. La relevancia actual radica en que el desenrollado virtual de rollos carbonizados depende críticamente de reconstruir la continuidad de las vueltas cuando falta material entre fragmentos, y este método ofrece una alternativa ligera y sin entrenamiento frente a aproximaciones basadas en seguimiento de la hoja en el escaneo.

El alcance es deliberadamente limitado y el propio autor lo documenta: los buenos resultados se sostienen solo en las vueltas w028 a w052 de PHercParis4, mientras que en las vueltas exteriores w059 a w076 los márgenes no transfieren y muchas respuestas confiadas son erróneas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; método algorítmico de comparación de patrones de fibras verticales del papiro (sin entrenamiento, ejecución en CPU) |
| Parametros totales | No disponible (no aplica: no hay pesos entrenados) |
| Parametros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | No hay pesos; salida en JSON (`same_windings.json`, colección de puntos VC3D) |

## Arquitectura y entrenamiento

`wrapcode` no emplea una red neuronal ni requiere entrenamiento. El procedimiento compara los patrones de fibras verticales situados cerca del reverso de la hoja entre dos fragmentos de papiro separados por un hueco de 5 a 22 mm, con 6 a 8 vueltas candidatas al mismo ángulo en cada posición evaluada. El papiro presente en el hueco se oculta a ambos métodos comparados, de modo que la decisión se toma solo con la información disponible en los extremos.

La salida se organiza como una puntuación por candidata y un margen entre las dos puntuaciones más altas; el autor insiste en que ese margen es una medida de ordenación y no una probabilidad calibrada. El método se evaluó sobre PHercParis4 con márgenes congelados y reglas fijadas antes de calcular las puntuaciones, en 25 vueltas (w028 a w052), 36 zonas y 111 posiciones por hueco. Se incluyeron controles de estabilidad: eliminación de la vuelta verdadera de la lista de candidatas, sustitución de códigos por ruido manteniendo las máscaras reales y desplazamiento aleatorio de la superficie en profundidad (20 y 40 µm).

## Capacidades

- Emparejamiento de fragmentos de papiro entre huecos de 5, 12 y 22 mm para determinar si comparten vuelta del espiral.
- Asignación de una puntuación por vuelta candidata y cálculo del margen entre las dos mejores.
- Exportación del enlace como colección de puntos VC3D (`same_windings.json`) consumible por el ajuste en espiral como restricción de misma vuelta.
- Ejecución en CPU sin entrenamiento ni GPU.
- Evaluación con controles de estabilidad documentados (vuelta verdadera eliminada, códigos sustituidos por ruido, desplazamiento de superficie en profundidad).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, capacidades de agente ni multilingüismo: no es un modelo de lenguaje.

## Casos de uso

- Restricción de misma vuelta en el ajuste en espiral de rollos de Herculano: el archivo `same_windings.json` se introduce directamente en el pipeline de reconstrucción para fijar que dos fragmentos separados por un hueco pertenecen a la misma vuelta, lo que reduce la ambigüedad del ajuste.
- Reconstrucción de rollos con zonas perdidas: cuando entre dos fragmentos faltan entre 5 y 22 mm de papiro, el método propone el enlace usando solo las fibras visibles en los extremos, sin depender del material ausente.
- Verificación cruzada de resultados de `fiberjoin`: en los huecos de 5 y 12 mm con la rejilla por defecto de 192 µm, `wrapcode` superó a `fiberjoin` completo (5 mm: 14 aciertos frente a 8; 12 mm: 30 frente a 13), por lo que sirve como segunda opinión en esas condiciones.
- Filtrado de candidatas en la fase de exploración: al devolver una puntuación y un margen, permite priorizar qué enlaces revisar manualmente y cuáles descartar antes de ejecutar métodos más costosos como el seguimiento completo de la hoja en el escaneo.
- Procesado por lotes en entornos sin GPU: al ejecutarse en CPU y no requerir entrenamiento, es viable en máquinas modestas para barrer muchas posiciones y huecos de un rollo.
- Evaluación metodológica de márgenes: los controles publicados (ruido, eliminación de la vuelta verdadera, desplazamiento en profundidad) sirven como plantilla para validar otros métodos de enlace de vueltas antes de usarlos en producción.

## Benchmarks y rendimiento

Resultados en PHercParis4, vueltas w028 a w052, 36 zonas, 111 posiciones por hueco, márgenes fijados de antemano. Cada método se puntúa sobre el mismo número de sus propias respuestas más confiadas.

| Hueco | Respuestas de `wrapcode` | Aciertos | `fiberjoin` 0.7.0 (solo fibras), mismo número de respuestas | Diferencia, intervalo del 95 % |
|---|---|---|---|---|
| 2 mm | 63 de 111 | 60 | 61 | -9 a +3 puntos, sin diferencia demostrada |
| 5 mm | 53 de 111 | 52 | 39 | +11 a +40 puntos |
| 12 mm | 39 de 111 | 39 | 25 | +19 a +59 puntos |
| 22 mm | 19 de 111 | 19 | 10 | +32 a +77 puntos |

Frente a `fiberjoin` completo (fibras más seguimiento de la hoja en el escaneo):

| Hueco | Posiciones | Respuestas comparadas | Aciertos de `wrapcode` | Aciertos de `fiberjoin` completo |
|---|---|---|---|---|
| 2 mm, rejilla 192 µm | 36 | 18 | 16 | 18 |
| 2 mm, rejilla 48 µm | 33 | 16 | 14 | 16 |
| 5 mm, rejilla 192 µm (ajuste por defecto) | 29 | 15 | 14 | 8 |
| 5 mm, rejilla 48 µm | 26 | 13 | 12 | 11 |
| 12 mm, rejilla 192 µm (ajuste por defecto) | 83 | 30 | 30 | 13 |
| 12 mm, rejilla 48 µm | 47 | 18 | 18 | 14 |

Con la rejilla fina de 48 µm la diferencia no queda establecida en ninguno de los dos huecos (12 mm: 0 a +58 puntos). La ejecución de 12 mm a 48 µm agotó su límite de tiempo tras 55 de las 111 posiciones. En 12 mm, `fiberjoin` completo no pudo seguir la hoja en 28 de 111 posiciones (192 µm) y 8 de 55 (48 µm), que quedan fuera de la comparación. No se probó `fiberjoin` completo a 22 mm.

Vuelta exterior (w059 a w076, 36 zonas, 132 posiciones por hueco, 127 a 22 mm), mismos márgenes:

| Hueco | Respuestas confiadas | Aciertos | Fallos | Mejor puntuación = vuelta verdadera (todas las posiciones) | Igual, en w028 a w052 |
|---|---|---|---|---|---|
| 2 mm | 22 | 12 | 10 | 44 de 132 | 83 de 111 |
| 5 mm | 17 | 10 | 7 | 30 de 132 | 81 de 111 |
| 12 mm | 4 | 2 | 2 | 18 de 132 | 68 de 111 |
| 22 mm | 0 | 0 | 0 | 17 de 127 | 58 de 111 |

Controles de estabilidad (mismas 111 posiciones, márgenes sin cambios):

| Control | 2 mm | 5 mm | 12 mm | 22 mm |
|---|---|---|---|---|
| Vuelta verdadera eliminada de la lista: respuestas confiadas, todas erróneas | 11 de 111 | 4 de 111 | 0 de 111 | 0 de 111 |
| Códigos sustituidos por ruido, máscaras reales conservadas | azar | azar | azar | azar |
| Superficie desplazada en profundidad al azar, 20 µm: aciertos entre confiadas | 56 de 58 | 51 de 54 | 38 de 38 | 20 de 20 |
| Superficie desplazada en profundidad al azar, 40 µm: aciertos entre confiadas | 55 de 56 | 47 de 51 | 32 de 33 | 15 de 15 |

Cuatro respuestas confiadas fueron erróneas en el benchmark original, tres de ellas a 2 mm.

## Requisitos de hardware

- Inferencia en CPU; el autor indica explícitamente que el método corre en CPU y no requiere entrenamiento.
- No se especifica VRAM ni GPU recomendada porque no hay modelo de pesos que cargar; no se requiere A100, H100 ni RTX 4090.
- Cabe en cualquier máquina convencional, incluidos portátiles sin GPU dedicada.
- No hay indicaciones de despliegue con vLLM, llama.cpp, Ollama o TGI: no aplica a este tipo de herramienta. La integración se realiza mediante los archivos JSON de salida y las guías/scripts del repositorio.
- Latencia y throughput no disponibles de forma numérica. El único dato relacionado es que `fiberjoin` completo es lento y que una ejecución de 12 mm con rejilla de 48 µm agotó su límite de tiempo tras 55 de 111 posiciones; no se reportan tiempos absolutos de `wrapcode`.

## Comparativa con modelos similares

| Criterio | `wrapcode` | `fiberjoin` 0.7.0 (solo fibras) | `fiberjoin` completo (fibras + seguimiento de hoja) |
|---|---|---|---|
| Tipo | Comparación de patrones de fibras, sin entrenamiento, CPU | Método basado en fibras | Fibras más seguimiento de la hoja en el escaneo, lento |
| Hueco de 2 mm | 60 de 63 | 61 con el mismo número de respuestas | 18 de 18 (192 µm), 16 de 16 (48 µm) |
| Hueco de 5 mm | 52 de 53 | 39 | 8 de 15 (192 µm), 11 de 13 (48 µm) |
| Hueco de 12 mm | 39 de 39 | 25 | 13 de 30 (192 µm), 14 de 18 (48 µm) |
| Hueco de 22 mm | 19 de 19 | 10 | No probado |
| Rejilla fina 48 µm | Diferencia no establecida frente a `fiberjoin` completo | Mejor configuración entre dos a 12 y 22 mm | Diferencia no establecida |
| Salida | Puntuación, margen y `same_windings.json` | Enlaces entre fragmentos | Enlaces entre fragmentos |
| Licencia | MIT | No disponible | No disponible |

No se dispone de información sobre otros métodos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Las vueltas exteriores (w059 a w076) no son fiables con los márgenes congelados: 12 aciertos y 10 fallos a 2 mm, 10 y 7 a 5 mm, 2 y 2 a 12 mm, ninguno a 22 mm. El autor no sabe si se debe a que el patrón de fibras es más débil o a que las mallas de referencia son menos seguras.
- Los buenos resultados documentados se limitan a las vueltas w028 a w052 de PHercParis4; fuera de ese rango no debe confiarse en el margen sin una prueba previa.
- El margen es una diferencia de ordenación entre puntuaciones, no una probabilidad calibrada; una respuesta "confiada" puede ser errónea (se contabilizaron cuatro respuestas confiadas erróneas en el benchmark original, tres a 2 mm).
- Frente a `fiberjoin` completo con la rejilla fina de 48 µm no se demuestra superioridad en ningún hueco; a 2 mm el método es ligeramente inferior (16 de 18 y 14 de 16 en `wrapcode` frente a 18 de 18 y 16 de 16).
- El experimento de voto entre vueltas vecinas para estimar un desplazamiento común no se confirmó en w059 a w076 (añadió 2 aciertos de 259, intervalo del 95 % de 0 a +2,4 puntos) y no se incluye en el paquete.
- A 12 mm con rejilla de 48 µm la ejecución no terminó por límite de tiempo; los resultados de esa configuración son parciales.
- El método depende de máscaras y mallas de referencia de calidad; no se ha separado la contribución del patrón de fibras de la incertidumbre de la referencia.
- Uso comercial: la licencia MIT lo permite sin restricciones documentadas, pero el repositorio tiene 0 descargas y 1 like, lo que indica ausencia de validación externa por parte de terceros.
- No se declaran idiomas, sesgos demográficos ni riesgos de alucinación porque no es un modelo de lenguaje; cualquier uso fuera del emparejamiento de vueltas en papiros de Herculano carece de respaldo experimental.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RDS777/wrapcode
- No se proporcionan en la información disponible otros enlaces a papers, blogs, repositorios de código ni demostraciones.
