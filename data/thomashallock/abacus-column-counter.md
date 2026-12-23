# thomashallock/abacus-column-counter

## Resumen

`abacus-column-counter` es una red neuronal convolucional de 2,95 M de parámetros (11,8 MB en formato TF.js) desarrollada por thomashallock que clasifica imágenes de ábacos: identifica el tipo de ábaco (Abacus Studio impreso en 3D o sorobán 1/4) y cuenta sus columnas o varillas, además de localizar la posición de cada una mediante un mapa de calor de 192 bins. Es el componente intermedio de la cadena de visión por computador de la aplicación abaci.one: recibe el marco ya enderezado por `abacus-frame-finder` y entrega los cortes que utiliza `abacus-column-reader`.

Su relevancia radica en que sustituye la heurística anterior de la aplicación, que asumía un número fijo de columnas según la configuración del usuario y dividía el ábaco en intervalos iguales. Con este modelo, la aplicación corta el ábaco en sus columnas reales. Está entrenado desde cero exclusivamente con datos sintéticos renderizados en Blender, sin pesos preentrenados ni fotografías reales, y se ejecuta íntegramente en el navegador mediante TensorFlow.js.

La versión 3 añade seis clases nuevas para sorobanes pequeños de 3 a 8 varillas, soporte para la vista de escritorio (Desk View) de las cámaras de MacBook y una regla más permisiva para declarar "no se puede contar". El modelo está en producción en abaci.one desde el 9 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con encoder de 5 niveles (stride 32), decoder tipo U-Net hasta stride 2, mapa de calor 1D promediado en altura y cabeza de clasificación (Dense 256 → 35) |
| Parametros totales | 2.951.988 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de 96 × 384 × 3 píxeles) |
| Tipos de cuantizacion | no disponible (pesos exportados en float32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | TF.js graph model (`model.json` + `group1-shard1of1.bin`, 11,8 MB) y Keras 3 (`.keras`, 35,7 MB) |

## Arquitectura y entrenamiento

La red es una CNN pura construida con capas estándar de Keras: un encoder convolucional de cinco niveles con stride 32, un decoder tipo U-Net que vuelve a stride 2, un mapa de calor unidimensional promediado en altura y una cabeza de clasificación que combina las características profundas aplanadas con el perfil de anchura (Dense 256 → 35 logits). La salida total es de 227 logits: 192 bins de mapa de calor (el bin *b* corresponde a x = 2·b + 0,5 px en el lienzo) más 35 clases (34 pares tipo/conteo definidos en `counter.json` y una clase "no se puede contar").

El entrenamiento es completamente sintético: todas las imágenes son renderizados de Blender, sin fotografías reales ni pesos preentrenados. La versión 2 se entrenó desde cero y cada iteración posterior partió de los pesos anteriores. Los datos de la versión 3 incluyen vistas de escritorio de abaci y sorobanes, los nuevos aspectos visuales (cubiertas superiores cortas, cuentas casi en contacto, escritura en los travesaños, marcos oscuros con cuentas claras, escritorios del color del marco), sorobanes pequeños de 3 a 8 varillas y la compresión de profundidad medida en la vista de escritorio. No se menciona RLHF ni DPO, al no tratarse de un modelo de lenguaje.

La entrada es un tensor `(N, 96, 384, 3)` en orden de canales azul-verde-rojo (orden de OpenCV, no RGB), con valores 0-255, correspondiente al marco enderezado desde sus cuatro esquinas sobre un lienzo normalizado en anchura con márgenes laterales de 32 mm y 12 mm arriba y abajo. La regla de lectura de la aplicación exige que la clase con mayor probabilidad tenga al menos 0,95 y que exactamente ese número de picos del mapa de calor superen 0,5; en caso contrario devuelve "no estoy seguro" y la aplicación recurre a la configuración del usuario.

## Capacidades

- Clasificación de imágenes de ábacos: distingue entre Abacus Studio (impreso en 3D, de 3 a 21 columnas) y sorobán 1/4 (de 3 a 8, 9, 11, 13, 15, 17, 19, 21, 23 o 27 varillas).
- Conteo de columnas o varillas con localización espacial: emite un mapa de calor de 192 bins que marca dónde está cada columna, información crítica para el recorte posterior.
- Detección de casos no válidos: devuelve la clase "no se puede contar" cuando la abertura por la que corren las cuentas no está completa en el lienzo o el contorno pierde un extremo.
- Funcionamiento en el navegador mediante TensorFlow.js, sin servidor ni conexión de red.
- Soporte para dos fuentes de cámara: teléfono en soporte y vista de escritorio de MacBook.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, por ser un modelo de visión especializado.

## Casos de uso

- Lectura de ábaco en tiempo real desde el navegador: la aplicación captura la imagen, `abacus-frame-finder` endereza el marco y este modelo identifica el tipo y cuenta las columnas antes de pasar cada corte a `abacus-column-reader`. La inferencia se ejecuta en el dispositivo con TF.js, sin enviar imágenes a ningún servidor.
- Digitalización de sorobanes infantiles: la versión 3 incorpora las clases de 3 a 8 varillas, lo que permite usar la aplicación con los ábacos pequeños que emplean niños en el aula sin configurar manualmente el número de varillas.
- Uso con la cámara integrada de un MacBook: la vista de escritorio, con su perspectiva pronunciada y su compresión de profundidad, está contemplada en el entrenamiento, de modo que la aplicación puede leer el ábaco desde el escritorio sin teléfono en soporte.
- Control de calidad en la fabricación de ábacos impresos en 3D: el modelo verifica automáticamente que un Abacus Studio tiene el número de columnas esperado (de 3 a 21) a partir de una fotografía enderezada.
- Integración en pipelines de visión propios: los archivos TF.js son idénticos byte a byte a los que sirve abaci.one como `column-counter/joint-c2dSF-f32-20261209`, por lo que cualquier desarrollador puede reproducir el comportamiento de producción con el código abierto de `apps/web/src/lib/vision/`.
- Filtrado previo en aplicaciones de reconocimiento de ábacos: la clase "no se puede contar" y el umbral de confianza de 0,95 permiten descartar capturas defectuosas antes de invocar el lector de columnas, evitando errores en cascada.
- Referencia para entrenamiento con datos sintéticos: el modelo y su kit de entrenamiento (con `counter/score2.py` como referencia en Python) sirven como ejemplo de pipeline completo de renderizado en Blender, exportación a TF.js y despliegue en navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que las versiones anteriores conservan sus propias puntuaciones en sus etiquetas (`v2-20261204` con puntuaciones de desarrollo y `v1-20261203` con puntuaciones retenidas), pero no incluye cifras concretas de precisión ni comparaciones numéricas para esta versión.

## Requisitos de hardware

- VRAM estimada: inferior a 50 MB para el modelo TF.js de 11,8 MB en float32; el modelo Keras de 35,7 MB requiere algo más de memoria durante la carga.
- GPU recomendadas: no requiere GPU dedicada; está diseñado para ejecutarse en el navegador con WebGL o WebGPU mediante TensorFlow.js, tanto en equipos de escritorio como en móviles.
- Cabe en cualquier GPU de consumo e incluso en CPU; con 2,95 M de parámetros y una entrada de 96 × 384, la inferencia es viable en tiempo real en dispositivos móviles.
- Opciones de despliegue: TensorFlow.js (`tf.loadGraphModel('model.json')`) en navegador; Keras 3 en Python para reevaluación o reentrenamiento.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de clasificación de ábacos; los únicos modelos relacionados son los otros componentes de la misma cadena de abaci.one:

| Modelo | Función | Parámetros | Licencia |
|---|---|---|---|
| `abacus-frame-finder` | Localiza las cuatro esquinas del marco | no disponible | no disponible |
| `abacus-column-counter` | Identifica tipo y cuenta columnas; localiza cada una | 2,95 M | Apache 2.0 |
| `abacus-column-reader` | Lee el valor de cada columna | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado solo con datos sintéticos renderizados en Blender: el rendimiento con fotografías reales fuera de las condiciones simuladas (iluminación, ángulos, materiales) no está documentado.
- Depende de un preprocesado estricto: la entrada debe ser el marco enderezado con el warp exacto de `columnCounter.ts` (márgenes de 32 mm laterales y 12 mm arriba y abajo, anchura recortada a 35-760 mm) y en orden de canales azul-verde-rojo; alimentarlo en RGB produce resultados incorrectos.
- La lista de clases debe leerse de `counter.json`, nunca por posición: las seis clases nuevas de sorobanes pequeños se añadieron después de los demás sorobanes.
- Umbral de confianza alto (0,95 de probabilidad de clase y exactamente ese número de picos ≥ 0,5): en condiciones dudosas el modelo devuelve "no estoy seguro" y la aplicación recurre a la configuración del usuario, lo que puede degradar silenciosamente la precisión del recorte.
- En el teléfono se exigen dos ejecuciones consecutivas coincidentes antes de aceptar el resultado, lo que añade latencia.
- El modelo solo cubre los tipos y conteos listados (Abacus Studio de 3 a 21 columnas; sorobán de 3 a 8, 9, 11, 13, 15, 17, 19, 21, 23 o 27 varillas); ábacos de otras configuraciones caerán en "no se puede contar".
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero no se ofrece garantía alguna sobre el rendimiento en producción.
- No es un modelo de lenguaje: no tiene capacidades de texto, tool calling ni multilingües.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thomashallock/abacus-column-counter
- Versión anterior v2: https://huggingface.co/thomashallock/abacus-column-counter/tree/v2-20261204
- Versión anterior v1: https://huggingface.co/thomashallock/abacus-column-counter/tree/v1-20261203
- Modelo previo de la cadena: https://huggingface.co/thomashallock/abacus-frame-finder
- Modelo posterior de la cadena: https://huggingface.co/thomashallock/abacus-column-reader
- Aplicación abaci.one: https://abaci.one
- Generador de ábacos Abacus Studio: https://abaci.one/create/abacus
- Código de visión de la aplicación: https://github.com/antialias/abaci-one/tree/main/apps/web/src/lib/vision
