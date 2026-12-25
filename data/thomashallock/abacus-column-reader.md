# thomashallock/abacus-column-reader

## Resumen

`abacus-column-reader` es una red neuronal convolucional pequeña (332 000 parámetros, 1,3 MB en formato TF.js) desarrollada por el usuario thomashallock para leer una columna individual de un ábaco a partir de una imagen en escala de grises de 64 × 128 píxeles. Devuelve simultáneamente si la cuenta superior (heaven bead) está activada, cuántas cuentas inferiores (earth beads) lo están y, plegada en esas mismas salidas, una probabilidad de que la imagen corresponda realmente a una columna de ábaco legible.

Forma parte de la cadena de lectura por cámara del proyecto abaci.one: tras `abacus-frame-finder` y `abacus-column-counter`, este modelo convierte la imagen recortada de una columna en un dígito. Es relevante por tres motivos: funciona íntegramente en el navegador con TensorFlow.js, se entrenó exclusivamente con dibujos renderizados en Blender (sin fotografías reales como ejemplos de entrenamiento) y añade una compuerta de legibilidad que permite descartar recortes tapados por una mano o que no son ábacos sin cambiar la aplicación cliente.

La versión 3, publicada en diciembre de 2026, amplía el soporte a vistas de escritorio inclinadas, a marcos y cuentas de formas diversas y a ábacos soroban además de los ábacos impresos en 3D de Abacus Studio. Fue la versión activa en abaci.one entre el 22 y el 23 de diciembre de 2026, sustituida después por `abacus-row-reader` y conservada como respaldo.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (CNN) exportada como modelo de grafo TF.js |
| Parámetros totales | 332 000 (aproximadamente) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imagen; entrada fija de 64 × 128 píxeles) |
| Tipos de cuantización | no disponible (pesos TF.js y Keras 3 en tamaño completo, 1,3 MB y 1,4 MB) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | TF.js (`model.json` + `group1-shard1of1.bin`) y Keras 3 (`column-reader-shapes.keras`); archivo auxiliar JSON `soroban-cut.json` |

## Arquitectura y entrenamiento

La red es una CNN de 332 000 parámetros que recibe un tensor `(N, 128, 64, 1)` en float32 con valores normalizados de gris divididos por 255. Produce dos salidas: `output_0` de forma `(N, 1)`, probabilidad de que la cuenta superior esté activada, y `output_1` de forma `(N, 5)`, distribución softmax sobre 0 a 4 cuentas inferiores activadas. El dígito se calcula como `5 · [heaven > 0.5] + argmax(earth)` y la confianza como `sqrt(|heaven − 0.5| · 2 · max(earth))`, en el rango [0, 1].

El entrenamiento se realizó únicamente con dibujos renderizados en Blender; ninguna fotografía real fue usada como ejemplo de entrenamiento. Las imágenes reales se emplearon en fases anteriores del desarrollo para elegir la receta y para validar el modelo antes de publicarlo. La versión 3 incorpora un proceso de destilación peculiar: sus pesos son la media ponderada al 50 % entre el lector anterior (versión 2) y un modelo entrenado con los nuevos marcos y formas de cuentas, con esa proporción fijada de antemano y no buscada por búsqueda de hiperparámetros.

Un elemento técnico destacable es la compuerta de legibilidad (`gate`): una cabeza separada `g = P(esta es una columna de ábaco legible)` entrenada sobre las características congeladas del lector y plegada en las salidas mediante `heaven' = 0.5 + (heaven − 0.5)·g²` y `earth' = earth·g² + (1 − g²)/5`. Cuando la columna está tapada o no es un ábaco, la salida queda en heaven ≈ 0.5 y una distribución plana en earth, de modo que la confianza se acerca a cero y la aplicación rechaza el recorte sin necesidad de lógica adicional. La aplicación acepta un fotograma solo si la confianza de todas las columnas es ≥ 0,5 y tres fotogramas consecutivos coinciden.

El archivo `soroban-cut.json` define el rango de profundidad del recorte para soroban (`"depth": [-0.12, 1.17]`, en proporciones de la profundidad del contorno detectado) y pertenece a estos pesos: debe leerse del directorio del modelo en lugar de codificarse en duro. Sin el archivo se asume el rango 0 a 1.

## Capacidades

- Clasificación de imagen de una columna de ábaco en tres señales simultáneas: cuenta superior activada, número de cuentas inferiores activadas y probabilidad de legibilidad.
- Lectura de ábacos soroban y de ábacos impresos en 3D de Abacus Studio con marcos y cuentas de formas variadas.
- Funcionamiento en navegador y en dispositivo (on-device) mediante TensorFlow.js, sin servidor ni GPU.
- Soporte de vistas inclinadas de escritorio (Desk View de macOS), con imágenes rectificadas y cuentas alargadas por el procesado del sistema.
- Cálculo de puntuación de confianza por columna en [0, 1] y mecanismo de rechazo de recortes no legibles mediante la compuerta.
- Compatibilidad con el recorte de soroban (`soroban-cut.json`) para reutilizar el mismo cortador de columnas que usan los ábacos Studio.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Digitalización de ábacos físicos desde el móvil: la aplicación captura el marco, el contador localiza las varillas y este modelo lee cada columna; el resultado es el número representado en el ábaco, útil para aplicaciones educativas de cálculo con soroban.
- Aplicaciones web de entrenamiento en cálculo mental con ábaco: integrado vía TensorFlow.js, valida en el navegador lo que el usuario ha dispuesto físicamente y compara con el objetivo propuesto, sin enviar imágenes a un servidor.
- Corrección automática en el aula: un profesor o un alumno fotografía el ábaco al terminar un ejercicio y la aplicación obtiene la cifra con un filtro de confianza que descarta tomas tapadas por la mano.
- Uso con cámara de portátil en posición de escritorio: la variante Desk View permite leer el ábaco colocado delante del ordenador, ampliando el escenario más allá del móvil sobre soporte.
- Lectura de ábacos impresos en 3D de Abacus Studio: el modelo reconoce los marcos y cuentas específicos de ese diseño, lo que permite usar el ecosistema físico y digital del proyecto de forma conjunta.
- Control de calidad en la captura: la compuerta de legibilidad y el umbral de confianza de 0,5 permiten rechazar automáticamente recortes en los que la cuenta superior ha quedado cortada o la columna está ocluida, un fallo documentado en una versión soroban anterior que leía un 5 como 0.
- Integración como respaldo de un lector de fila completa: cuando `abacus-row-reader` no está disponible, la aplicación vuelve a este lector por columnas, manteniendo la funcionalidad de lectura con un artefacto de 1,3 MB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que existen puntuaciones de versiones anteriores (desarrollo para `v2-20261204` y pruebas retenidas y con imágenes reales para `v1-20261203`), pero indica explícitamente que ninguna de esas puntuaciones corresponde a la versión 3. Tampoco se ofrecen cifras de precisión ni de latencia para esta versión.

## Requisitos de hardware

- Inferencia en navegador con TensorFlow.js (`tf.loadGraphModel('model.json')`), sin requisitos de GPU dedicada; el modelo pesa 1,3 MB.
- Ejecución viable en CPU de dispositivos móviles y portátiles por el tamaño reducido de la red (332 000 parámetros, entrada de 64 × 128 en una sola escala de gris).
- No se especifica VRAM ni GPU recomendada en la documentación disponible; no disponible.
- Capacidad de aceleración mediante WebGL/WebGPU que ofrezca el backend de TensorFlow.js en el navegador, sin datos de rendimiento publicados.
- Opciones de despliegue: TensorFlow.js en navegador o en dispositivo, y Keras 3 para reexportación o reentrenamiento (`keras/column-reader-shapes.keras`). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `thomashallock/abacus-column-reader` (v3) | CNN de clasificación de imagen, TF.js | 332 000 (aprox.) | 64 × 128 en gris | Apache 2.0 | Hugging Face, abaci.one |
| `thomashallock/abacus-column-reader` v2 (`v2-20261204`) | Versión anterior del mismo lector | No disponible | 64 × 128 en gris | Apache 2.0 | Rama/tag en Hugging Face |
| `thomashallock/abacus-column-reader` v1 (`v1-20261203`) | Versión anterior del mismo lector | No disponible | No disponible | Apache 2.0 | Rama/tag en Hugging Face |
| `thomashallock/abacus-row-reader` | Lector de fila completa, sustituto en producción | No disponible | No disponible | No disponible | Hugging Face (referenciado) |
| `thomashallock/abacus-frame-finder` | Etapa previa: detección del marco | No disponible | No disponible | No disponible | Hugging Face (referenciado) |
| `thomashallock/abacus-column-counter` | Etapa previa: recuento de varillas | No disponible | No disponible | No disponible | Hugging Face (referenciado) |

No se identifican en la información disponible modelos de terceros comparables para lectura de ábacos por visión.

## Limitaciones y advertencias

- Los datos de entrenamiento son exclusivamente dibujos renderizados en Blender; el rendimiento con fotografías reales no se documenta para esta versión y constituye un riesgo de dominio no cubierto.
- La versión 3 ya no está en producción en abaci.one: fue sustituida por `abacus-row-reader` el 23 de diciembre de 2026 y se conserva solo como respaldo, por lo que su mantenimiento futuro no está garantizado.
- El modelo solo procesa una columna; la rectificación del marco, el recuento de varillas y el recorte de cada columna dependen de los modelos previos (`abacus-frame-finder`, `abacus-column-counter`) y del cortador de la aplicación. Un fallo en esas etapas invalida la lectura.
- El recorte de soroban depende de `soroban-cut.json`; usar el rango por defecto 0 a 1 en vistas inclinadas puede cortar la cuenta superior y confundir un 5 con un 0, un fallo documentado en una versión anterior.
- La aceptación de una lectura exige confianza ≥ 0,5 en todas las columnas y tres fotogramas consecutivos coincidentes, lo que puede rechazar capturas correctas en condiciones de baja calidad.
- El modelo no dispone de componente de lenguaje ni de soporte multilingüe; no produce texto ni explicaciones.
- Riesgo de sesgo y de alucinación: no disponible como evaluación publicada; al ser un clasificador de imagen, el fallo se manifiesta como dígitos incorrectos con confianza alta en casos fuera de la distribución de entrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificación con las obligaciones estándar de atribución y aviso de licencia.
- No se publican métricas de precisión para esta versión, por lo que cualquier evaluación en producción requiere una validación propia con imágenes del entorno real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thomashallock/abacus-column-reader
- Versión anterior v2: https://huggingface.co/thomashallock/abacus-column-reader/tree/v2-20261204
- Versión anterior v1: https://huggingface.co/thomashallock/abacus-column-reader/tree/v1-20261203
- Modelo previo de detección de marco: https://huggingface.co/thomashallock/abacus-frame-finder
- Modelo previo de recuento de columnas: https://huggingface.co/thomashallock/abacus-column-counter
- Modelo sustituto de lectura por filas: https://huggingface.co/thomashallock/abacus-row-reader
- Aplicación abaci.one: https://abaci.one
- Diseño del ábaco impreso en 3D Abacus Studio: https://abaci.one/create/abacus
