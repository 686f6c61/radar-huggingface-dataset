# ryangdev/tabletopcv-demo-v020

## Resumen

TabletopCV Demo Bundle v0.20.0 (names only) es un paquete de pesos ONNX y bancos de embeddings publicado por ryangdev para alimentar la demo web de reconocimiento de cartas de juegos de mesa en https://tabletop.cv/demo/. No es un modelo de lenguaje, sino un sistema de visión por computador compuesto por un detector de objetos (`detector.onnx`, familia YOLOX-s adaptada a cuadriláteros de cuatro esquinas) y un extractor de características (`recognizer.onnx`, DINOv2-small con embedding global de 256 dimensiones y capas espaciales intermedias).

El paquete resuelve el problema de identificar cartas de juegos de coleccionismo (Riftbound, One Piece Card Game y Yu-Gi-Oh!) en una mesa a partir de imágenes, combinando detección de posición y orientación con búsqueda aproximada en bancos de vectores por juego. La versión "names only" elimina por completo ilustraciones y URLs de imágenes: solo contiene vectores, nombres e identificadores, lo que permite redistribuir el artefacto sin material con derechos de autor.

Es relevante ahora porque demuestra un patrón de despliegue en navegador con ONNX (pesos cuantizados a int8w, 9,12 MB para el detector y 22,33 MB para el reconocedor) y porque separa el modelo universal de los índices específicos de cada juego, de modo que un mismo par de redes sirve para varios catálogos. Los metadatos de la ficha no indican ventana de contexto ni idiomas, al no tratarse de un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLOX-s con cabeza de cuadrilateros (`yolox-s-quad-960x544-v3`) + extractor DINOv2-small (`univ-occ-v2-dinov2-s`) |
| Parametros totales | No disponible (el repositorio publica pesos ONNX, no recuento de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica: modelo de vision) |
| Tipos de cuantizacion | Pesos int8 (`int8w`) en ambos modelos ONNX |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`detector.onnx`, `recognizer.onnx`) + JSON de bancos de embeddings e indices espaciales |

## Arquitectura y entrenamiento

El sistema consta de dos CNNs en ONNX. El detector se identifica como `yolox-s-quad-960x544-v3`, una variante de YOLOX-small que resuelve entrada de 960x544 píxeles y produce cuadriláteros de cuatro esquinas, con clases para cara, reverso y mano, con pesos cuantizados a int8 (9,12 MB). El reconocedor, `univ-occ-v2-dinov2-s`, se basa en DINOv2-small y genera un embedding global de 256 dimensiones junto con un embedding espacial de nivel intermedio, en int8 (22,33 MB).

Junto a los pesos se distribuyen bancos `namesOnly` con vectores, nombres e IDs, más índices espaciales de parches: 1.443 entradas de banco y 1.547 cartas de catálogo para Riftbound, 4.995 entradas y 5.887 cartas para One Piece Card Game, y 14.606 entradas y 14.641 cartas para Yu-Gi-Oh!. El repositorio no documenta número de tokens, composición del dataset, régimen de entrenamiento ni técnicas de ajuste como RLHF o DPO; tampoco se menciona una innovación de arquitectura más allá de la cabeza de cuadriláteros y del esquema de dos embeddings (global y espacial).

## Capacidades

- Detección de objetos con localización en cuadriláteros de cuatro esquinas, adecuada para cartas con orientación y perspectiva arbitrarias.
- Clasificación de regiones como cara, reverso y mano dentro de la escena.
- Extracción de características de imagen (embedding global de 256 dimensiones y parche espacial intermedio) para búsqueda por similitud.
- Reconocimiento de cartas mediante búsqueda en bancos de embeddings por juego, con índices espaciales para refinar coincidencias.
- Cobertura de tres catálogos: Riftbound, One Piece Card Game y Yu-Gi-Oh!.
- Ejecución en navegador mediante ONNX con pesos int8 y caché compartida entre juegos (los pesos universales se descargan una vez).
- No dispone de generación de texto, tool calling, capacidades de agente, modo de razonamiento, visión generativa ni audio.

## Casos de uso

- Demo web de reconocimiento de cartas: carga las dos redes ONNX en el navegador y resuelve detección y búsqueda de identidad sin backend, gracias a los 9,12 MB y 22,33 MB de los pesos int8.
- Escaneo de tableros de Yu-Gi-Oh! en aplicaciones de torneo: el banco de 14.606 entradas y 14.641 cartas permite identificar la carta exacta y su posición a partir del embedding espacial.
- Inventario y control de colecciones para One Piece Card Game: la coincidencia por vectores sobre 4.995 entradas permite clasificar fotografías de lotes de cartas sin almacenar imágenes de catálogo.
- Asistencia en partidas de Riftbound: el detector de cuadriláteros separa caras, reversos y manos, y el banco de 1.443 entradas identifica cada carta en tiempo de juego.
- Integración en herramientas de terceros independientes: el repositorio de GitHub permite empaquetar los ONNX en aplicaciones de escritorio o móvil con runtime de ONNX, dada la licencia Apache-2.0.
- Investigación en reconocimiento de objetos con geometría arbitraria: el pipeline sirve como referencia para evaluar cabezas de cuatro esquinas frente a cajas alineadas en el eje.
- Reutilización del reconocedor universal para nuevos juegos: al estar separados los pesos universales de los índices por juego, se puede añadir un catálogo nuevo generando un banco de embeddings propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación; por el tamaño de los pesos (9,12 MB y 22,33 MB en int8), la huella en memoria es de decenas de megabytes.
- GPU recomendadas: no disponible. El diseño apunta a inferencia en navegador con ONNX, por lo que la ejecución en CPU es viable.
- Cabe en GPU de consumo: los pesos son muy reducidos, pero no hay mediciones publicadas que confirmen latencias en modelos concretos.
- Opciones de despliegue: ONNX Runtime (incluido el runtime web del navegador), dado que los artefactos son `detector.onnx` y `recognizer.onnx`.
- Latencia y throughput: no disponible. La resolución de entrada del detector (960x544) y la cuantización int8 son los únicos indicadores documentados.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye comparaciones con otros modelos de detección o reconocimiento de cartas.

## Limitaciones y advertencias

- Cobertura limitada a tres juegos (Riftbound, One Piece Card Game y Yu-Gi-Oh!); fuera de esos catálogos el reconocimiento no está soportado por los bancos publicados.
- No se documentan el número de parámetros, la composición del dataset de entrenamiento ni las métricas de precisión, por lo que la calidad en escenas reales debe validarse por cuenta propia.
- El paquete no contiene imágenes de cartas ni ilustraciones: sin acceso a un catálogo visual propio, solo dispondrá de nombres, IDs y vectores.
- Los metadatos no especifican idiomas ni sesgos conocidos; al ser un sistema de visión, el riesgo de alucinación se traslada a falsos positivos en la búsqueda por similitud, no mitigados en la documentación.
- Es un proyecto de aficionados independiente, no afiliado ni respaldado por Riot Games, Bandai o Konami; el uso comercial de nombres y catálogos de terceros puede estar sujeto a restricciones ajenas a la licencia del paquete.
- Aunque los pesos están bajo Apache-2.0, la precisión de la cuantización int8 no viene acompañada de evaluación publicada del impacto frente a pesos sin cuantizar.
- Repositorio recién creado, con 0 descargas y 0 likes en el momento de redactar la ficha; no hay evidencia de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/ryangdev/tabletopcv-demo-v020
- Demo en navegador: https://tabletop.cv/demo/
- Repositorio del toolkit: https://github.com/ryangswe/tabletopcv (versiones v0.20.0 / v0.22.0)
- Paper, blog y otros enlaces: no disponible en la información proporcionada.
