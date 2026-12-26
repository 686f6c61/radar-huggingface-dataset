# thomashallock/abacus-frame-finder

## Resumen

`abacus-frame-finder` (variante joint-dZ, versión 5) es un modelo de detección de puntos clave publicado por thomashallock en Hugging Face que localiza un ábaco dentro de una imagen de cámara de móvil y devuelve, en orden, las cuatro esquinas del marco, con el lado del cielo (el de la cuenta de valor 5) arriba, junto con una probabilidad de presencia. Está formado por dos redes convolucionales pequeñas (etapa `find` con aproximadamente 1,49 M de parámetros y etapa `refine` con unos 0,91 M) exportadas a TensorFlow.js, con un peso total de unos 9,5 MB, pensadas para ejecutarse en el navegador.

El modelo resuelve el primer paso de un lector de ábacos por cámara: recortar y enderezar el ábaco antes de contar columnas y leer filas. Cubre dos familias: ábacos impresos en 3D del proyecto Abacus Studio (de 3 a 21 columnas) y sorobanes convencionales 1/4 (de 3 a 8 y de 9 a 27 varillas). Es relevante porque demuestra un flujo de entrenamiento exclusivamente con datos sintéticos generados en Blender y un despliegue totalmente local en el navegador, sin servidor ni GPU, integrado en abaci.one desde el 23 de diciembre de 2026.

La versión 5 añade sorobanes con las proporciones y tamaños de los modelos que se venden comercialmente, incluidos los largos y los de marco bajo, manteniendo la misma arquitectura, entradas, decodificación y umbral de 0,9 de la versión 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos CNN convolucionales en tándem (etapa `find` y etapa `refine`), basadas en MobileNetV2 (referencia arXiv:1801.04381) |
| Parametros totales | 1,49 M (`find`) + 0,91 M (`refine`) = aproximadamente 2,40 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión); entrada `find` de 192 × 320 píxeles y `refine` de 64 × 64 píxeles |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en float32 |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | TensorFlow.js GraphModel (`find-model.json` + `find.bin`, `refine-model.json` + `refine.bin`) y modelos Keras 3 (`keras/find-dZ.keras`, `keras/refine-dZ.keras`) |
| Pipeline declarado | keypoint-detection |
| Tamano del repositorio | 0,2 GB |
| Umbral de presencia | 0,9 (`sigmoid(here) ≥ 0,9`), definido en `finder.json` |

## Arquitectura y entrenamiento

El modelo se compone de dos etapas secuenciales. La etapa `find` recibe el fotograma de 720 × 1280 reducido a 180 × 320 y centrado en un lienzo de 192 × 320, en orden de canales azul-verde-rojo (orden de OpenCV, no RGB) con valores 0-255 que la propia red reescala a [-1, 1]. Devuelve un tensor de forma (N, 15361): cuatro mapas de calor de 80 × 48, uno por esquina nombrada (superior izquierda, superior derecha, inferior derecha, inferior izquierda según el ábaco con el cielo arriba), más un logit de presencia. Las esquinas se obtienen como la celda de máximo más un promedio suave 5 × 5. La etapa `refine` toma un recorte de 64 × 64 alrededor de cada esquina, cortado a través de la homografía actual con un margen de ±0,30 de la profundidad del ábaco, y produce un mapa de calor de 32 × 32 del que el llamador extrae un soft argmax; se ejecuta dos veces. El orden de las esquinas lo da la propia red, de modo que el llamador no necesita ninguna noción de "arriba".

El entrenamiento se hizo íntegramente con dibujos renderizados en Blender: piezas imprimibles del propio Abacus Studio (3 a 21 columnas, colores de marco y cuentas aleatorios, con y sin marcadores y textos opcionales) y sorobanes generados proceduralmente (3 a 27 varillas, múltiples formas de cuenta y estilos de marco), colocados sobre mesas inventadas con desorden, manos e iluminación variable. No se usó ni una sola fotografía real para entrenar; las imágenes reales se emplearon solo para comprobar el modelo y decidir su puesta en producción. Los tres modelos de la cadena y sus nubes de puntos no pasan el criterio propio de esa comprobación sobre fotos reales. No se especifica en la información disponible el número de tokens o de imágenes de entrenamiento, la composición exacta del conjunto ni si hubo ajuste por RLHF o DPO, algo poco habitual en un modelo de visión de este tipo. Las versiones 1 y 2 documentaban los canales como RGB, pero la aplicación siempre ha alimentado la red con el azul primero, que es el orden con el que se entrenó.

## Capacidades

- Detección de la presencia de un ábaco en un fotograma de cámara con una probabilidad calibrada contra un umbral de 0,9.
- Localización de las cuatro esquinas del marco del ábaco en orden canónico: superior izquierda, superior derecha, inferior derecha e inferior izquierda, con el lado del cielo (una cuenta) arriba.
- Delimitación de dos familias de ábaco: modelos impresos en 3D de Abacus Studio (3 a 21 columnas) y sorobanes 1/4 de 3 a 8 y de 9 a 27 varillas.
- Refinamiento subpíxel de cada esquina mediante una segunda red convolucional y soft argmax sobre un mapa de calor de 32 × 32.
- Funcionamiento íntegro en el navegador con TensorFlow.js, sin backend, sin red y sin GPU dedicada.
- Entrada preparada para vídeo de móvil en vertical (720 × 1280) con reducción a 180 × 320 en un lienzo de 192 × 320.
- No incluye generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües: su salida es exclusivamente geométrica.

## Casos de uso

- Lectura de ábacos con la cámara del móvil: la etapa `find` recorta y endereza el ábaco antes de pasar a `abacus-column-counter` y `abacus-row-reader`; el orden de esquinas garantiza la orientación sin necesidad de detectar "arriba".
- Aplicación web educativa para aprender sorobán: el modelo se ejecuta en el navegador con TensorFlow.js y 9,5 MB de pesos, de modo que la corrección de ejercicios no requiere subir vídeo ni datos personales a un servidor.
- Reconocimiento de ábacos impresos en 3D de Abacus Studio: al estar entrenado con renders de las propias piezas imprimibles (3 a 21 columnas), funciona bien con los colores y marcadores opcionales de ese ecosistema.
- Digitalización de inventario o catalogueado de colecciones de sorobanes: procesar lotes de fotos de sorobanes comerciales de 3 a 27 varillas, incluidos los largos y de marco bajo introducidos en la versión 5, para obtener la geometría del marco y alimentar un contador posterior.
- Asistente de compra o comparación de ábacos: a partir de una foto tomada en tienda o en catálogo, comprobar la presencia del ábaco y extraer sus esquinas para medir proporciones y número de varillas.
- Automatización de cálculo con ábaco físico en vídeo: como primitiva de visión en un pipeline de reconocimiento en tiempo continuo, la etapa `refine` (ejecutada dos veces por esquina) mantiene el marco ajustado mientras el usuario manipula las cuentas.
- Validación de datos sintéticos: el propio autor lo usa para evaluar cuánto se transfiere un modelo entrenado solo con renders de Blender a fotografías reales, un caso de estudio útil para proyectos con anotación escasa.

## Benchmarks y rendimiento

| Tarea | Conjunto | Metrica | Valor | Verificado |
|---|---|---|---|---|
| Detección de puntos clave (4 esquinas ordenadas + presencia) | Dibujos de conjuntos de elección, sorobanes largos en tamaños de venta (puntuaciones de desarrollo) | Precisión: sorobanes de 14 columnas o más, contados correctamente (desarrollo) | 86 | No |

Ese 86 % corresponde a la cadena completa (este modelo más el contador y el lector de filas) sobre dibujos de desarrollo, es decir, dibujos del mismo tipo que se usaron para elegir el modelo; no hay todavía puntuación en conjunto retenido para esta versión. El autor advierte explícitamente de que, con el mismo lector detrás, la cadena acertó ligeramente menos números completos en dibujos retenidos que con la versión 4. No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K y similares no aplican a este modelo).

## Requisitos de hardware

- Inferencia prevista en navegador con TensorFlow.js en float32; no se publican requisitos de VRAM porque el despliegue objetivo es en CPU o GPU del dispositivo del usuario.
- Tamaño de pesos: 5,8 MB (`find`) y 3,6 MB (`refine`) en TF.js; los modelos Keras suman 18,6 MB y 11,1 MB respectivamente.
- Cabe holgadamente en cualquier GPU de consumo y en móviles actuales: con unos 2,4 M de parámetros totales, la huella de memoria de pesos en float32 ronda los 10 MB antes de activaciones.
- GPU recomendadas: no aplica para el caso de uso principal; en un despliegue en servidor no se especifican modelos dados los requisitos tan bajos.
- Opciones de despliegue documentadas: TensorFlow.js en navegador (`tf.loadGraphModel`) y Keras 3 en Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada y contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| abacus-frame-finder (joint-dZ) | ~2,40 M (dos etapas) | Fotograma 192 × 320; recortes 64 × 64 | Apache 2.0 | TF.js GraphModel, Keras 3 | Hugging Face, abaci.one |
| abacus-frame-finder v4 (`v4-20261222`) | Mismo esqueleto de red | Mismo | Apache 2.0 | TF.js, Keras 3 | Tag en el mismo repositorio |
| abacus-column-counter | No disponible | No disponible | No disponible | No disponible | Hugging Face (etapa posterior de la cadena) |
| abacus-row-reader | No disponible | No disponible | No disponible | No disponible | Hugging Face (etapa posterior de la cadena) |

No se dispone de modelos de terceros comparables en la información proporcionada; las alternativas más cercanas son las versiones anteriores del propio modelo, cuyas puntuaciones no son válidas para la versión 5.

## Limitaciones y advertencias

- Entrenado solo con renders sintéticos de Blender: el autor indica que la cadena no pasa su propio criterio de validación sobre fotografías reales, por lo que puede fallar con imágenes de cámara no vistas.
- El umbral de 0,9 es una elección del propietario tomada sobre la versión 2 y mantenida para esta pareja: descarta antes las imágenes sin ábaco, a costa de rechazar algunas fotos válidas, sobre todo con una esquina oculta.
- La puntuación de 86 % es de desarrollo, sobre dibujos del mismo tipo que los usados para elegir el modelo; no hay puntuación en conjunto retenido para esta versión.
- Respecto a la versión 4, la cadena acertó ligeramente menos números completos en dibujos retenidos: la versión 5 no es mejor en todo.
- Orden de canales azul-verde-rojo (OpenCV) y no RGB: alimentar la red en RGB degrada la detección. Las tarjetas de las versiones 1 y 2 afirmaban RGB por error.
- La entrada espera un fotograma vertical de 720 × 1280 reducido a 180 × 320 y centrado en un lienzo de 192 × 320; otras relaciones de aspecto requieren preprocesado propio.
- La geometría de salida depende de tener el ábaco con el lado del cielo arriba; en sorobanes, "arriba" es el lado de la cuenta de valor 5.
- No procesa texto ni idiomas, por lo que no hay riesgos de sesgo lingüístico, pero tampoco capacidades multilingües.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación de avisos; no se declaran restricciones adicionales de uso.
- El umbral debe leerse de `finder.json` o de `keras/find-dZ.threshold.json` en lugar de fijarse en el código, para evitar desincronizaciones con futuras versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thomashallock/abacus-frame-finder
- Versión v4: https://huggingface.co/thomashallock/abacus-frame-finder/tree/v4-20261222
- Versión v3: https://huggingface.co/thomashallock/abacus-frame-finder/tree/v3-20261222
- Versión v2: https://huggingface.co/thomashallock/abacus-frame-finder/tree/v2-20261204
- Versión v1: https://huggingface.co/thomashallock/abacus-frame-finder/tree/v1-20261203
- Etapa posterior, contador de columnas: https://huggingface.co/thomashallock/abacus-column-counter
- Etapa posterior, lector de filas: https://huggingface.co/thomashallock/abacus-row-reader
- Aplicación: https://abaci.one
- Ábaco imprimible de Abacus Studio: https://abaci.one/create/abacus
- Paper de referencia de MobileNetV2: https://arxiv.org/abs/1801.04381
