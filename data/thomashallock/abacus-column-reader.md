# thomashallock/abacus-column-reader

## Resumen

abacus-column-reader es una red neuronal convolucional de 331.799 parámetros (1,3 MB en formato TF.js) desarrollada por el usuario thomashallock. Su función es leer una sola columna de un ábaco impreso en 3D del proyecto Abacus Studio a partir de una imagen en escala de grises de 64 × 128 píxeles, determinando si la cuenta superior (heaven bead) está activada y cuántas cuentas inferiores (earth beads) lo están, lo que equivale a un dígito entre 0 y 9. Es la última etapa del lector de cámara de abaci.one, tras abacus-frame-finder y abacus-column-counter.

El modelo resuelve un problema concreto de visión por computador en el navegador: convertir una foto de un ábaco infantil en el número que representa, con rechazo explícito de columnas ilegibles (tapadas por una mano o que no son columnas de ábaco). Para ello incorpora una cabeza de compuerta (gate) que se pliega en las salidas del lector base, de modo que una columna no legible produce una confianza cercana a cero sin necesidad de modificar la aplicación cliente.

Es relevante por su planteamiento de entrenamiento exclusivamente sintético: se entrenó solo con renders generados por Blender y generadores procedurales, sin ninguna fotografía real en el conjunto de entrenamiento. Las fotografías reales se usaron únicamente para medir el modelo. Todo el pipeline corre en el navegador vía TensorFlow.js, sin servidor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN convolucional (4 bloques Conv 3×3 + BatchNorm + ReLU + MaxPool 2, seguidos de capas densas) con dos cabezas de salida y una compuerta plegada |
| Parámetros totales | 331.799 (200.598 del lector base + 131.201 de la compuerta) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | TF.js GraphModel (`model.json` + `group1-shard1of1.bin`) y Keras 3 (`.keras`) |

## Arquitectura y entrenamiento

El lector base consta de cuatro bloques de convolución 3×3 con 16, 32, 64 y 64 filtros respectivamente, sin sesgo, cada uno seguido de BatchNorm, ReLU y MaxPool 2, con dropout de 0,25. Tras el aplanado (2.048 características) hay una capa densa de 64 unidades con dropout de 0,4, que se ramifica en dos cabezas densas de 64 unidades: una salida de 1 neurona para la cuenta superior y una salida de 5 neuronas con softmax para las cuentas inferiores. La compuerta es una cabeza adicional (Dense 64 → dropout → Dense 1 con sigmoide) entrenada sobre las características congeladas del lector y plegada en las salidas mediante las fórmulas `heaven' = 0.5 + (heaven − 0.5)·g²` y `earth' = earth·g² + (1 − g²)/5`.

El entrenamiento se realizó en tres fases sobre recortes de columnas renderizadas. La fase raíz partió de cero con 5.808 columnas dibujadas del diseño impreso de 4 columnas. La fase base se inicializó desde la raíz y se entrenó 30 épocas (lr 3×10⁻⁴, 94 minutos en CPU de portátil) con 131.000 columnas dibujadas de cuatro renderizadores: diseño impreso con colores aleatorios de marco y cuentas (29.408), su aspecto original (29.408), varillas de un generador procedural general (5.336) y recortes de ranuras de impresiones Studio de 3 a 21 columnas (66.677). La fase de compuerta B se entrenó 26 épocas con 124.198 columnas de ábaco dibujadas frente a 19.098 imágenes de no-ábaco dibujadas, incluyendo ranuras Studio cubiertas al menos en cuatro novenos por una mano u objeto. La validación se hizo sobre imágenes dibujadas: ábaco clasificado como ábaco en el 98,8 % de los casos y no-ábaco clasificado como ábaco en el 2,7 %. Se usó TensorFlow 2.19 sobre varios hilos de CPU.

## Capacidades

- Clasificación de una columna de ábaco en un dígito de 0 a 9 a partir de una imagen en escala de grises de 64 × 128 píxeles.
- Predicción de dos salidas independientes: probabilidad de cuenta superior activada y distribución softmax sobre 0 a 4 cuentas inferiores.
- Cálculo de una puntuación de confianza en el rango [0, 1] mediante `sqrt(|heaven − 0.5| · 2 · max(earth))`.
- Rechazo de columnas ilegibles: la compuerta plegada hace que columnas tapadas o que no son de ábaco produzcan confianza cercana a cero.
- Inferencia en el navegador mediante TensorFlow.js, sin backend ni servidor.
- Integración en un pipeline de visión de varias etapas junto a abacus-frame-finder y abacus-column-counter.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, visión general ni audio.

## Casos de uso

- Lectura de ábacos en aplicaciones educativas: la app abaci.one usa el modelo para convertir la foto de un ábaco infantil en el número que el niño ha representado, con rechazo automático de columnas tapadas por la mano.
- Procesamiento en el dispositivo sin subir imágenes: al ejecutarse como TF.js en el navegador, permite que una aplicación web lea ábacos sin enviar fotografías a un servidor, lo que simplifica el cumplimiento de privacidad.
- Digitalización de ejercicios de ábaco en el aula: un docente puede fotografiar varios ábacos con un teléfono y obtener los números configurados, siempre que el pipeline previo (detección de marco y conteo de columnas) esté disponible.
- Control de calidad en la impresión 3D de ábacos: el modelo puede verificar que las columnas de una pieza impresa son legibles y que las cuentas están en posiciones válidas antes de su uso.
- Componente de un sistema de corrección automática: combinado con las etapas anteriores, permite validar si el número configurado en un ábaco coincide con la respuesta esperada de un ejercicio.
- Investigación en entrenamiento con datos sintéticos: sirve como ejemplo reproducible de un clasificador entrenado solo con renders y validado contra fotografías reales, útil para estudiar la brecha entre dominio sintético y real.
- Prototipado de lectores de instrumentos manuales: la arquitectura ligera (331.799 parámetros, 1,3 MB) es un punto de partida para adaptar la técnica a otros instrumentos con cuentas o posiciones discretas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Métrica | Valor |
|---|---|
| Precisión por columna (dígito 0-9) | 98,5 % |
| Números completos leídos correctamente (todas las columnas aceptadas y correctas) | 90,6 % |
| Columnas erróneas entre las aceptadas (con el umbral de 0,5 de la app) | 0,98 % |

El conjunto de prueba es el conjunto de test retenido de renders de ábaco Studio (semilla 59003), sin columna cubierta y con recortes de ranura desde esquinas exactas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB; el modelo pesa 1,3 MB en TF.js y 1,4 MB en Keras.
- GPU recomendadas: no requiere GPU; está diseñado para ejecutarse en CPU, incluida la de un teléfono móvil.
- Cabe en cualquier GPU de consumo y en dispositivos móviles; también en CPU de portátil (el entrenamiento de la fase base se completó en 94 minutos en CPU de portátil).
- Opciones de despliegue: TensorFlow.js en navegador (formato principal), Keras 3 para reentrenamiento o exportación, y conversión a otros formatos no documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abacus-column-reader | 331.799 | Clasificación de columna de ábaco (dígito 0-9 con rechazo) | no aplica | Apache 2.0 | Hugging Face, TF.js |
| abacus-column-counter | no disponible | Conteo de columnas en la imagen del ábaco | no aplica | no disponible | Hugging Face |
| abacus-frame-finder | no disponible | Detección y rectificación del marco del ábaco | no aplica | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no es posible comparar rendimiento numérico entre ellos.

## Limitaciones y advertencias

- Entrenado exclusivamente con renders sintéticos; no se usó ninguna fotografía real como ejemplo de entrenamiento, lo que puede introducir una brecha de dominio frente a fotografías reales no medidas.
- El rendimiento declarado (98,5 % por columna, 90,6 % de números completos) procede de un conjunto de test sintético y está marcado como no verificado.
- La compuerta de rechazo puede descartar columnas legibles en condiciones de iluminación o ángulo distintas a las de los renders de entrenamiento.
- El modelo solo lee una columna; requiere las etapas previas del pipeline (detección de marco y conteo de columnas) para producir un número completo.
- No procesa texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni soporte por parte del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación externa.
- No se documentan sesgos conocidos ni riesgos de alucinación en el sentido de modelos generativos, al tratarse de un clasificador.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/thomashallock/abacus-column-reader)
- [abacus-frame-finder](https://huggingface.co/thomashallock/abacus-frame-finder)
- [abacus-column-counter](https://huggingface.co/thomashallock/abacus-column-counter)
- [Abacus Studio (abaci.one)](https://abaci.one/create/abacus)
- [Aplicación abaci.one](https://abaci.one)
- [Código del pipeline de visión en GitHub](https://github.com/antialias/abaci-one/tree/main/apps/web/src/lib/vision)
