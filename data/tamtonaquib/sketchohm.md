# tamtonaquib/sketchohm

## Resumen

SketchOhm es un pipeline de visión por computador publicado por el usuario tamtonaquib que convierte un boceto o escaneo de un circuito eléctrico dibujado a mano en un netlist, reconstruye la topología eléctrica y simula el circuito en corriente continua y transitorio. El sistema combina dos modelos ONNX pequeños: `SketchNet`, una U-Net compacta de 1,1 M de parámetros que segmenta cables y texto y detecta componentes, y un modelo OCR CRNN + CTC de 0,69 M de parámetros que lee las etiquetas de valor de cada componente. La reconstrucción de nodos y la simulación se resuelven en código (decodificador y resolvedor de análisis nodal modificado, MNA) sin necesidad de PyTorch.

El interés del proyecto es su escala extrema: ambos modelos suman menos de 2 M de parámetros y alrededor de 7,2 MB en FP32 ONNX, lo que permite ejecutarlos íntegramente en el navegador (el Space asociado es un Static Space que corre en cliente). Está orientado a un dominio muy acotado: circuitos planos y conectados con resistencias, condensadores, bobinas, fuentes de tensión continua, diodos y tierra.

La evaluación publicada se realizó sobre bocetos sintéticos, no sobre dibujos reales, y aunque los números en distribución son muy altos (detección de componentes 100 % F1, precisión de valores 96,2 %), la prueba fuera de distribución baja la precisión de valores al 82 % y el CER de OCR al 7,10 %, lo que marca el principal límite práctico del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos modelos: U-Net de 4 etapas (SketchNet) para visión + CRNN con BiGRU y CTC para OCR; decodificador de topología y simulador MNA en código |
| Parametros totales | Aproximadamente 1,79 M (1,1 M en SketchNet + 0,69 M en el OCR) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de 384x384 píxeles para segmentación y 96x96 a zancada 4 para el heatmap de componentes) |
| Tipos de cuantizacion | No disponible (los pesos publicados son ONNX FP32; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | No disponible (solo reconoce caracteres de etiquetas: 24 caracteres más el token blanco de CTC) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32: 4,4 MB SketchNet y 2,8 MB OCR) |

## Arquitectura y entrenamiento

SketchNet es una U-Net de 4 etapas con anchura base 24 (canales 24/48/72/96/120, BatchNorm y activación SiLU). Tiene tres cabezas: segmentación binaria de cables y de texto a 384x384 con pérdida BCE + Dice; a 96x96 (zancada 4) un heatmap de centros de componente de 6 clases con objetivo gaussiano (sigma 1,5 celdas) y pérdida focal de CenterNet; y regresión de tamaño de caja y clasificación de orientación en 4 direcciones. Se entrenó durante 14 épocas con AdamW y autocast bf16 sobre 18.000 bocetos sintéticos.

El OCR es un CRNN de 5 bloques convolucionales (32/64/128/128/128) que reduce la anchura a zancada 8 hasta 40 pasos temporales, seguido de un BiGRU de 2 capas con 96 unidades ocultas y una cabeza CTC de 25 clases (blanco más 24 caracteres). Se entrenó 20 épocas sobre 86.763 recortes de etiqueta extraídos de los bocetos de entrenamiento. El decodificador toma las componentes conexas de la máscara de cables como nodos eléctricos, ajusta los terminales detectados a la región de cable más cercana y empareja cada caja de OCR con el componente compatible más próximo; si un valor no se puede leer, se marca y se aplica un valor por defecto. El simulador implementa análisis nodal modificado con corrientes de rama para fuentes ideales de tensión, resistencias, condensadores, bobinas y diodos de Shockley (iteración de Newton, `Is=2.52e-9`, `n=1.752`), calcula el punto de operación DC y un transitorio de encendido por Euler implícito con ventana temporal derivada de las constantes RC/RL y los periodos LC, y emite un netlist SPICE.

El dataset sintético se genera sobre subgrafos de rejilla de 3x3 a 4x4 con ciclos, colapsando aristas de cable en nodos eléctricos y descartando circuitos que no resuelven limpiamente. El renderizado añade temblor de trazo, 6 fuentes de escritura manual, símbolos con jitter, grano de tinta y papel, papel rayado opcional, gradientes de iluminación, desenfoque, ruido de sensor y compresión JPEG. El coste de entrenamiento declarado es de unos 2,57 USD en créditos promocionales (1,80 USD de ráfaga final de GPU efímera más 0,77 USD de una ráfaga preliminar abortada).

## Capacidades

- Reconocimiento de símbolos de circuito dibujados a mano: resistencia en zigzag (R), condensador de placas paralelas (C), bobina de cuatro lazos (L), batería (V), diodo (D) y tierra (GND).
- Segmentación de cables y de texto con máscaras de píxel, además de detección de centros de componente con caja y orientación.
- OCR de etiquetas con formato tipo `R1 10k`, `C1 100n`, `L1 10m`, `V1 5V`, `D1`.
- Reconstrucción de topología: las componentes conexas de la máscara de cables se convierten en nodos eléctricos; los cruces sin conexión se representan con un hueco en el trazo.
- Simulación DC (punto de operación) y transitoria de encendido con diodos de Shockley y fuentes ideales de tensión.
- Generación de netlist SPICE como salida del pipeline.
- Edición manual de valores en la demo con re-simulación instantánea cuando un valor se lee mal.
- Ejecución totalmente en cliente en el Space público (Static Space con los mismos modelos ONNX), sin servidor ni dependencia de PyTorch.
- No soporta: visión general, generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Digitalización de apuntes de electrónica: un estudiante fotografía un esquema dibujado en papel rayado y obtiene el netlist SPICE y el punto de operación DC sin introducir el circuito a mano.
- Docencia y corrección automática: el pipeline compara la simulación del circuito reconstruido con el netlist de referencia del enunciado, lo que permite detectar errores de valores o de conexión en ejercicios entregados como imagen.
- Prototipado rápido de circuitos sencillos: en una fase temprana de diseño, dibujar el esquema en una pizarra y obtener tensiones de nodo y corrientes por componente antes de montar la maqueta.
- Integración en herramientas de documentación técnica: el netlist SPICE emitido se puede versionar junto al boceto escaneado para mantener trazabilidad entre la idea dibujada y el esquema formal.
- Aplicación web offline de cálculo de circuitos: los modelos ONNX de 7,2 MB en total caben en un paquete web y se ejecutan en el navegador, lo que permite una herramienta de simulación sin backend ni envío de imágenes a un servidor.
- Generación de datos sintéticos para otros modelos de visión: el generador de bocetos y el simulador incluidos permiten producir pares imagen-netlist etiquetados para entrenar o evaluar detectores de símbolos eléctricos.
- Validación de lectura de valores en entornos de laboratorio: la tabla editable de la demo permite corregir manualmente un valor mal leído y re-simular al instante, útil cuando el OCR falla con caligrafías poco habituales.

## Benchmarks y rendimiento

Evaluación en distribución sobre 1.000 bocetos sintéticos retenidos:

| Metrica | Valor |
|---|---|
| Deteccion de componentes (precision / recall / F1) | 100,0 % / 100,0 % / 100,0 % |
| Precision de valores de componente | 96,2 % |
| Conectividad (precision / recall / F1) | 100,0 % / 99,8 % / 99,9 % |
| Acierto de conexion a tierra | 100,0 % |
| Circuitos reconstruidos que simulan correctamente | 99,9 % |
| IoU / Dice de la mascara de cables | 0,903 / 0,949 |
| Dice de la mascara de texto | 0,977 |
| MAE de tension de componente | 1,240 V |
| Error relativo absoluto de corriente por componente (mediana) | 0,0000 |
| MAE de tension de nodo ordenada | 3,033 V |

Evaluación fuera de distribución sobre 500 bocetos (dos fuentes de escritura manual excluidas del entrenamiento, con más desenfoque, ruido, variación de iluminación y compresión JPEG):

| Metrica | Valor |
|---|---|
| Deteccion de componentes (precision / recall / F1) | 100,0 % / 100,0 % / 100,0 % |
| Precision de valores de componente | 82,0 % |
| Conectividad (precision / recall / F1) | 100,0 % / 99,9 % / 100,0 % |
| Acierto de conexion a tierra | 99,9 % |
| Circuitos reconstruidos que simulan correctamente | 98,0 % |
| IoU / Dice de la mascara de cables | 0,882 / 0,937 |
| Dice de la mascara de texto | 0,962 |
| MAE de tension de componente | 7,512 V |
| Error relativo absoluto de corriente por componente (mediana) | 0,0000 |
| MAE de tension de nodo ordenada | 19,309 V |

Precision del OCR sobre recortes de etiqueta:

| Split | Recortes | Coincidencia exacta | CER |
|---|---|---|---|
| val | 5.396 | 99,98 % | 0,01 % |
| test | 5.423 | 99,87 % | 0,06 % |
| ood | 2.699 | 77,25 % | 7,10 % |

No se han publicado resultados de benchmarks en la informacion disponible frente a modelos externos de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 500 MB en FP32 por el tamano de los pesos (7,2 MB en total); el grueso del consumo es la activacion de la U-Net a 384x384, que en la practica cabe en cualquier GPU consumer y tambien en CPU.
- GPU recomendadas: no se requiere GPU; el autor indica que la inferencia funciona con `onnxruntime` en CPU. Cualquier GPU moderna (RTX 3060 o superior, A100, H100) reduce la latencia de forma marginal dado el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de memoria, y en CPU de escritorio.
- Opciones de despliegue: `onnxruntime` en Python (`pip install numpy scipy pillow onnxruntime`) mediante el script `infer.py` incluido; ejecucion en navegador en el Static Space oficial; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SketchOhm | ~1,79 M (1,1 M vision + 0,69 M OCR) | Imagen 384x384 | 100 % F1 en deteccion y 96,2 % de precision de valores en bocetos sinteticos; 82,0 % de valores en OOD | Apache 2.0 | Hugging Face, ONNX, demo en Static Space |
| Modelos generales de OCR de texto impreso | No disponible | No disponible | No disponible | No disponible | No disponible |
| Detectores de simbolos electricos entrenados con datos reales | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificados de modelos de codigo abierto directamente comparables en reconocimiento de esquemas electricos dibujados a mano. Las alternativas comerciales de digitalizacion de esquematicos no publican parametros ni metricas comparables en la informacion disponible.

## Limitaciones y advertencias

- La evaluacion completa se realizo sobre bocetos sinteticos generados por el propio autor; no hay datos publicados de rendimiento sobre fotografias reales de cuadernos o pizarras, que constituyen el caso de uso natural.
- La precision de lectura de valores cae de 96,2 % a 82,0 % fuera de distribucion, y el CER del OCR sube de 0,06 % a 7,10 % con caligrafias no vistas. Los errores de valor se propagan a las tensiones de nodo (MAE de 19,309 V en OOD frente a 3,033 V en distribucion).
- El sistema solo acepta un circuito plano y conectado con un conjunto cerrado de simbolos: resistencia, condensador, bobina, fuente ideal de tension continua, diodo y tierra. No reconoce transistores, fuentes de corriente, amplificadores operacionales, componentes activos complejos ni circuitos multiconectados en jerarquia.
- Los cruces de cables deben dibujarse con un hueco para indicar que no conectan; sin ese hueco, el decodificador fusiona las regiones de cable en un mismo nodo y produce una topologia incorrecta.
- El modelo de diodo es el de Shockley con parametros fijos (`Is=2.52e-9`, `n=1.752`) y las fuentes de tension son ideales, sin resistencia interna; los resultados no representan el comportamiento de componentes reales.
- La salida debe revisarse antes de usarse: el propio autor recomienda corregir los valores mal leidos en la tabla editable de la demo y re-simular.
- No hay documentacion sobre sesgos, idiomas soportados ni robustez frente a rotacion arbitraria del papel: la entrada se procesa a 384x384, de modo que dibujos muy grandes o muy pequeño-rotados pueden degradar la segmentacion.
- La licencia Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no impone restricciones de uso adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente por parte de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/tamtonaquib/sketchohm
- Demo en Static Space: https://huggingface.co/spaces/tamtonaquib/sketchohm-demo
