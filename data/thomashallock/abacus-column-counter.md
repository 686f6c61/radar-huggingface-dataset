# thomashallock/abacus-column-counter

## Resumen
`abacus-column-counter` es un modelo de clasificación de imágenes desarrollado por el usuario thomashallock que identifica el tipo de ábaco (Abacus Studio impreso en 3D o sorobán 1/4) y el número de columnas o varillas a partir de una imagen enderezada del mismo. Forma parte del lector de cámara de la aplicación abaci.one, situándose entre `abacus-frame-finder` (que detecta las esquinas del marco) y `abacus-row-reader` (que lee la fila completa).

Se trata de una red convolucional de 2,95 millones de parámetros (11,8 MB en formato TF.js) entrenada desde cero exclusivamente con datos sintéticos renderizados en Blender, sin fotografías reales ni pesos preentrenados. La versión 3 amplía el reconocimiento a sorobanes pequeños de 3 a 8 varillas y añade el modo Desk View de macOS, además de corregir el orden de canales (BGR en lugar de RGB) y reducir los falsos rechazos.

Su relevancia radica en que sustituye la suposición previa de columnas fijas por una segmentación basada en las columnas reales del ábaco, ejecutándose íntegramente en navegador mediante TensorFlow.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional tipo encoder-decoder (U-Net) de 5 niveles con cabecera de clasificación densa |
| Parametros totales | 2.951.988 |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión; entrada de 96 x 384 x 3 píxeles) |
| Tipos de cuantizacion | no disponible (pesos exportados en float32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | TF.js (model.json + group1-shard1of1.bin), Keras 3 (.keras) |

## Arquitectura y entrenamiento
La red consta de un encoder convolucional de cinco niveles con stride 32, un decoder tipo U-Net que retorna a stride 2, un mapa de calor unidimensional promediado en altura y una cabecera de clasificación sobre las características profundas aplanadas junto con el perfil de anchura (Dense 256 → 35). La salida total es un tensor de `(N, 227)` logits: 192 bins de mapa de calor (cada bin corresponde a x = 2·b + 0,5 píxeles) más 35 clases (34 pares tipo/conteo y "can't count").

El entrenamiento se realizó íntegramente con imágenes renderizadas en Blender de ábacos Studio (3 a 21 columnas) y sorobanes 1/4 (3 a 8, 9, 11, 13, 15, 17, 19, 21, 23 y 27 varillas). La versión 2 se entrenó desde cero y las versiones posteriores partieron de los pesos anteriores. La versión 3 añadió sorobanes pequeños, vistas Desk View con compresión en profundidad, nuevas condiciones de iluminación y apariencia, y relajó el criterio de rechazo. La entrada es un tensor `(N, 96, 384, 3)` en orden azul-verde-rojo con valores 0-255, obtenido al enderezar el marco desde sus cuatro esquinas sobre un lienzo normalizado en anchura con márgenes laterales de 32 mm y superior/inferior de 12 mm.

## Capacidades
- Clasificación del tipo de ábaco (Abacus Studio o sorobán 1/4) y del número de columnas o varillas.
- Localización de cada columna o varilla mediante mapa de calor codificado en 192 bins.
- Detección de casos no clasificables ("can't count") y abstención ("not sure") cuando la confianza es inferior a 0,95 o los picos del mapa no coinciden con el conteo.
- Funcionamiento en navegador y en dispositivo mediante TensorFlow.js.
- Reconocimiento de sorobanes pequeños de 3 a 8 varillas.
- Soporte para vistas de cámara de teléfono y Desk View de macOS.
- Sin capacidades de texto, código, visión general, tool calling ni agentes; es un modelo de visión especializado en una única tarea.

## Casos de uso
- Corrección de ejercicios de cálculo con ábaco en aula: la aplicación captura una foto del ábaco, el modelo identifica tipo y número de columnas, y `abacus-row-reader` lee cada fila sobre las posiciones segmentadas.
- Lectura de ábacos infantiles de pocas varillas en aplicaciones educativas: la versión 3 reconoce sorobanes de 3 a 8 varillas, el tamaño habitual en aulas de primaria.
- Digitalización de ábacos impresos en 3D (Abacus Studio): el modelo distingue la variante de hasta 21 columnas y la segmenta para lectura automática.
- Aplicaciones de escritorio con cámara integrada: la compatibilidad con Desk View de macOS permite usar el portátil como lector sin soporte físico adicional.
- Control de calidad en fabricación de ábacos impresos: verificación automática del número de columnas a partir de una fotografía enderezada.
- Asistencia a personas con discapacidad visual: integración en el flujo de cámara de abaci.one para reconocer la configuración del ábaco y leer su estado.
- Investigación sobre visión con datos sintéticos: el modelo sirve como caso de estudio de entrenamiento exclusivamente con renders de Blender, sin fotografías reales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks numéricos en la información disponible. La model card indica que cada versión conserva sus propias puntuaciones en su etiqueta correspondiente (`v2-20261204` y `v1-20261203`), pero no incluye valores concretos en el texto proporcionado.

## Requisitos de hardware
- VRAM estimada para inferencia: muy baja; el modelo pesa 11,8 MB en TF.js y 35,7 MB en Keras (float32), por lo que cabría en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, GPU integrada o en el navegador mediante WebGL/WebGPU.
- Cabe en cualquier GPU consumer actual y en dispositivos móviles.
- Opciones de despliegue: TensorFlow.js en navegador (la vía principal, según el flujo de abaci.one), Keras 3 en Python y conversión a otros formatos mediante TensorFlow.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No hay datos de modelos comparables en la información proporcionada. Los modelos relacionados citados en la model card pertenecen al mismo pipeline y no son alternativas equivalentes: `abacus-frame-finder` detecta las esquinas del marco y `abacus-row-reader` lee la fila completa.

| Modelo | Funcion | Parametros | Licencia | Disponibilidad |
|---|---|---|---|---|
| abacus-column-counter | Tipo y cuenta de columnas/varillas | 2,95 M | Apache 2.0 | Hugging Face (TF.js, Keras) |
| abacus-frame-finder | Esquinas del marco | no disponible | no disponible | Hugging Face |
| abacus-row-reader | Lectura de fila completa | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias
- Entrenado únicamente con datos sintéticos de Blender; el rendimiento sobre fotografías con condiciones no vistas (iluminación, oclusiones, ángulos extremos) no está garantizado.
- Riesgo de clasificación errónea en ábacos cuyo trazo de marco o apertura quede cortado en el lienzo, casos marcados como "can't count".
- La salida depende de la regla de lectura de la aplicación (umbral de probabilidad ≥ 0,95 y coincidencia exacta de picos ≥ 0,5); fuera de ese flujo hay que reimplementar la lógica de postprocesado.
- El orden de canales es BGR, no RGB; la model card advierte explícitamente de ello en las versiones 1 y 2, y la versión 3 lo sigue manteniendo.
- Licencia Apache 2.0: permite uso comercial y modificaciones, sin restricciones destacables para producción.
- No se publican métricas de precisión en el texto disponible, por lo que no es posible evaluar cuantitativamente su fiabilidad.
- La lista de clases debe leerse dinámicamente desde `counter.json`; posiciones fijas en el código pueden romperse al añadirse clases en versiones futuras.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/thomashallock/abacus-column-counter
- Versión anterior v2: https://huggingface.co/thomashallock/abacus-column-counter/tree/v2-20261204
- Versión anterior v1: https://huggingface.co/thomashallock/abacus-column-counter/tree/v1-20261203
- Modelo complementario frame-finder: https://huggingface.co/thomashallock/abacus-frame-finder
- Modelo complementario row-reader: https://huggingface.co/thomashallock/abacus-row-reader
- Modelo anterior column-reader: https://huggingface.co/thomashallock/abacus-column-reader
- Aplicación abaci.one: https://abaci.one
- Repositorio de código del pipeline de visión: https://github.com/antialias/abaci-one/tree/main/apps/web/src/lib/vision
- Página de creación de ábacos: https://abaci.one/create/abacus
