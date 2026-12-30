# tamtonaquib/sketchohm

## Resumen

SketchOhm es un pipeline de visión por computador orientado a la digitalización de esquemas de circuitos dibujados a mano. Lo desarrolla el usuario tamtonaquib y se distribuye como un repositorio ONNX de licencia Apache 2.0 con dos modelos: SketchNet (segmentación y detección de componentes) y un OCR CRNN+CTC para leer etiquetas de valores. El sistema convierte una foto o escaneo de un circuito dibujado a mano —con resistencias, condensadores, bobinas, baterías DC, diodos y tierra— en una netlist SPICE, reconstruye los nodos eléctricos y ejecuta una simulación DC y transitoria mediante análisis nodal modificado (MNA).

La relevancia es doble: por un lado, ambos modelos son extremadamente compactos (1,1M y 0,69M de parámetros, 4,4 MB y 2,8 MB en FP32 ONNX), lo que permite ejecutar todo el pipeline en el navegador (el Space público es estático y corre íntegramente en cliente). Por otro lado, el repositorio incluye código de inferencia, el generador de datos sintéticos, el simulador y el decoder sin dependencias de PyTorch, solo `numpy`, `scipy`, `pillow` y `onnxruntime`.

No es un modelo de lenguaje: la información disponible no describe arquitectura transformer, ventana de contexto ni capacidades textuales generativas. Los apartados de arquitectura, capacidades y hardware se adaptan a la naturaleza real del modelo (visión + OCR + simulación).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision: U-Net de 4 etapas (Anchuras de canal 24/48/72/96/120, BatchNorm + SiLU) con cabeceras de segmentación, heatmap, regresión de bbox y orientación. OCR: CRNN con 5 bloques convolucionales (32/64/128/128/128), BiGRU de 2 capas (96 ocultos) y cabeza CTC |
| Parametros totales | SketchNet: ~1,1M. OCR: ~0,69M (~1,8M en conjunto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible. Pesos publicados en FP32 ONNX (4,4 MB y 2,8 MB) |
| Idiomas soportados | No disponibles (OCR de caracteres de etiquetas: `R`, `C`, `L`, `V`, `D`, dígitos y sufijos de unidades; 24 caracteres + blank) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

SketchNet es una U-Net de cuatro etapas con anchura base 24 y canales 24/48/72/96/120 por etapa. Sobre la salida del encoder-decoder se añaden varias cabeceras: segmentación de píxeles de cable y de texto a resolución 384x384 (pérdida BCE + Dice); a 96x96 con stride 4, un heatmap de centros de componentes de 6 clases (sigma gaussiana 1,5 celdas, focal loss estilo CenterNet), regresión del tamaño de bbox y clasificación de orientación en 4 direcciones. Se entrenó durante 14 épocas con AdamW y autocast bf16 sobre 18.000 bocetos sintéticos.

El OCR es un CRNN de cinco bloques convolucionales con reducción espacial hasta 40 pasos temporales, dos capas BiGRU de 96 unidades ocultas y cabeza CTC de 25 clases (blank + 24 caracteres). Se entrenó 20 épocas sobre 86.763 recortes de etiquetas extraídos de los bocetos de entrenamiento.

El decoder reconstruye la topología eléctrica a partir de las componentes conexas de la máscara de cables, ajusta los terminales de componentes a la región de cable más cercana y empareja cada caja de OCR con el componente compatible más próximo por tipo y distancia, marcando valores por defecto cuando una etiqueta no puede leerse. El simulador resuelve el circuito mediante análisis nodal modificado con fuentes de tensión ideales, resistencias, condensadores, inductores y diodos de Shockley (iteración de Newton, `Is=2.52e-9`, `n=1.752`); calcula el punto de operación DC y un transitorio de encendido con Euler implícito, con ventana temporal derivada de las constantes RC/RL y los periodos LC, y emite una netlist SPICE. Los datos de entrenamiento son íntegramente sintéticos: circuitos generados sobre subgrafos de rejilla 3x3 a 4x4 con ciclos, renderizado con temblor de trazo, seis fuentes de escritura manual, grano de tinta y papel, papel rayado opcional, gradientes de iluminación, desenfoque, ruido de sensor y compresión JPEG. Partición: 18.000 train / 1.000 val / 1.000 test / 500 OOD (fuentes fuera de distribución y efectos fotográficos más agresivos).

## Capacidades

- Detección y clasificación de seis tipos de componente (R, C, L, V, D, GND) con orientación en cuatro direcciones.
- Segmentación de cables y de etiquetas de texto sobre imágenes 384x384.
- Lectura de etiquetas de valores mediante OCR CRNN+CTC (por ejemplo `R1 10k`, `C1 100n`, `L1 10m`, `V1 5V`, `D1`).
- Reconstrucción automática de nodos eléctricos por componentes conexas de la máscara de cables.
- Simulación DC y transitoria (Euler implícito) con análisis nodal modificado y diodos Shockley.
- Emisión de netlist SPICE.
- Edición manual de valores en una tabla editable y re-simulación inmediata.
- Ejecución 100% en cliente en el Space estático (solo ONNX Runtime), sin backend con PyTorch.

## Casos de uso

- Digitalización de apuntes de electrónica: subir una foto de un circuito dibujado en papel a mano alzada y obtener componentes, valores y netlist SPICE para incorporarlos a un blog, una memoria de prácticas o una entrega de laboratorio.
- Simulación educativa rápida: comprobar el punto de operación DC de un divisor de tensión, filtro RC o circuito con diodo antes de montarlo en protoboard, editando valores en la tabla y re-simulando sin instalar un simulador de escritorio.
- Prototipado de esquemas para clase o taller: convertir un boceto en netlist exportable a SPICE para su uso posterior con ngspice, LTspice u otros simuladores tradicionales.
- Corrección de ejercicios en aula: el pipeline detecta componentes y valores leídos, aplica valores por defecto cuando una etiqueta no se reconoce y emite advertencias; el docente puede revisar y editar la tabla antes de re-simular.
- Integración en un cuaderno de laboratorio digital: ejecutar inferencia offline con `onnxruntime` sobre una colección de fotos de cuadernos y almacenar las netlists generadas como registro estructurado.
- Herramienta de bajo coste en dispositivos embebidos o navegador: al pesar 4,4 MB y 2,8 MB en FP32 ONNX, se puede servir desde un sitio estático (como hace el Space público) sin servidor GPU.
- Reconocimiento de esquemas en documentos analógicos: OCR + visión extraen componentes y valores de fichas escaneadas para alimentar inventarios o tareas de verificación eléctrica sencilla.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre conjuntos sintéticos (evaluación extremo a extremo: imagen cruda -> visión -> OCR -> reconstrucción de topología -> simulación frente a la netlist exacta de generación).

Conjunto in-distribution, 1.000 bocetos:

| Metrica | Valor |
|---|---|
| Precisión / recall / F1 de detección de componentes | 100,0% / 100,0% / 100,0% |
| Exactitud de valores de componente | 96,2% |
| Precisión / recall / F1 de conectividad | 100,0% / 99,8% / 99,9% |
| Exactitud de conexión a tierra | 100,0% |
| Circuitos que simulan con éxito | 99,9% |
| IoU / Dice de máscara de cables | 0,903 / 0,949 |
| Dice de máscara de texto | 0,977 |
| MAE de tensión por componente | 1,240 V |
| Error relativo absoluto de corriente por componente (mediana) | 0,0000 |
| MAE de tensión de nodos ordenados | 3,033 V |

Conjunto out-of-distribution, 500 bocetos (dos fuentes de escritura excluidas del entrenamiento y degradaciones fotográficas más fuertes):

| Metrica | Valor |
|---|---|
| Precisión / recall / F1 de detección de componentes | 100,0% / 100,0% / 100,0% |
| Exactitud de valores de componente | 82,0% |
| Precisión / recall / F1 de conectividad | 100,0% / 99,9% / 100,0% |
| Exactitud de conexión a tierra | 99,9% |
| Circuitos que simulan con éxito | 98,0% |
| IoU / Dice de máscara de cables | 0,882 / 0,937 |
| Dice de máscara de texto | 0,962 |
| MAE de tensión por componente | 7,512 V |
| Error relativo absoluto de corriente por componente (mediana) | 0,0000 |
| MAE de tensión de nodos ordenados | 19,309 V |

Exactitud de etiquetas OCR:

| Split | Recortes | Coincidencia exacta | CER |
|---|---|---|---|
| val | 5396 | 99,98% | 0,01% |
| test | 5423 | 99,87% | 0,06% |
| ood | 2699 | 77,25% | 7,10% |

El autor señala que las diferencias de tensión en simulación están dominadas por una pequeña fracción de valores mal leídos (especialmente en fuentes OOD), que se propagan a las tensiones de nodo. No se han publicado resultados de benchmarks en formato MMLU, HumanEval o GSM8K, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: los dos modelos ocupan 4,4 MB y 2,8 MB en FP32 ONNX; en memoria de trabajo, la entrada de segmentación es 384x384 por lo que el pico queda en el rango de decenas de megas, no disponible cifra exacta publicada.
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecutarse en CPU mediante ONNX Runtime, no requiere GPU.
- Cabida en hardware de consumo: sí. Funciona en portátiles, en navegador (Space estático) y sin PyTorch, lo que reduce la huella.
- Opciones de despliegue: `onnxruntime` en Python (`pip install numpy scipy pillow onnxruntime`; `python infer.py sketch.png --model-dir .`), y en el Space de Hugging Face mediante ejecución cliente-side.
- Latencia y throughput: no disponibles. El Space estático funciona en cliente y el pipeline está pensado para procesar un boceto por ejecución, sin cifras de throughput publicadas.

## Comparativa con modelos similares

No se han publicado modelos comparables en la información disponible. No hay referencias cruzadas a alternativas de detección de esquemas de circuitos a mano alzada ni a OCR de etiquetas de circuitos en el repositorio. La categoría combinada (visión + OCR + simulación) es poco común y el autor no ofrece comparativa con herramientas como esquemas de reconocimiento comercial o SPICE a partir de imagen. No disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| SketchOhm (SketchNet + OCR) | ~1,8M | No aplica | Apache 2.0 | ONNX, repositorio en HF | F1 detección 100%, OCR OOD 77,25% exact-match |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los datos de entrenamiento son 100% sintéticos (18.000 bocetos con seis fuentes de escritura generadas). La evaluación realista depende del conjunto OOD, donde la exactitud de valores cae al 82,0% y el MAE de tensión sube a 7,512 V (frente a 1,240 V in-distribution).
- La degradación OOD del OCR es notable: 77,25% de coincidencia exacta y CER 7,10% frente a 99,87% y 0,06% en test in-distribution. Un valor mal leído se propaga a la simulación; el demo compensa con tabla editable.
- Solo se soporta un circuito plano y conectado con cuatro tipos de componente (R, C, L, D) y fuente de tensión DC ideal, más tierra. No hay fuentes de corriente, transistores ni componentes activos complejos.
- Los cruces de cables deben dibujarse con hueco para indicar no conexión; un trazo sin hueco se interpreta como nodo.
- Detección y conectividad se reportan al 100% sobre datos sintéticos, pero no hay validación con colecciones reales de esquemas escaneados o fotografías de bocetos manuscritos a mano alzada con fuentes humanas reales.
- Licencia Apache 2.0: permite uso comercial, modificaciones y redistribución con atribución y aviso de licencia, sin restricciones adicionales conocidas.
- No hay información sobre sesgos, ni sobre manejo de derecha a izquierda o alfabetos distintos de los caracteres `R`, `C`, `L`, `V`, `D`, dígitos y sufijos de unidades.
- Al ser un pipeline de visión + simulación, no dispone de "modo pensamiento", tool calling ni agentes multi-paso; cualquier descripción de tales capacidades sería inexacta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay señal de validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tamtonaquib/sketchohm
- Demo Space: https://huggingface.co/spaces/tamtonaquib/sketchohm-demo
- Repositorio del autor: no disponible (el código de inferencia, entrenamiento, generador de datos y simulador se incluye dentro del propio repositorio de Hugging Face)
- Paper / publicación: no disponible
- Blog del autor: no disponible
