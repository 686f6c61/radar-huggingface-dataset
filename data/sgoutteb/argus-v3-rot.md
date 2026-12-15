# sgoutteb/argus-v3-rot

## Resumen

Argus-v3-rot es un fine-tune del modelo Argus-v3 (a su vez derivado de Reader-v3) desarrollado por el usuario sgoutteb para la detección de tinta en tomografías computerizadas (CT) de papiros carbonizados del Vesuvius Challenge. El problema que aborda es la dependencia de la orientación de las fibras del papiro: Argus-v3 produce mapas de tinta óptimos cuando las fibras son horizontales o verticales en la imagen renderizada, pero genera una neblina de fondo cuando están en diagonal. Este checkpoint elimina esa dependencia sin necesidad de rotar la superficie antes de la inferencia.

El modelo mantiene la misma arquitectura y el mismo formato de fichero que `argus-v3.pth`, por lo que actúa como reemplazo directo en el pipeline `vesuvius.ink_detection.inference.infer`. Se entrenó mediante autodestilación sin etiquetas de tinta, usando Argus-v3 congelado como profesor sobre renders rotados para alinear las fibras con los ejes del píxel. El repositorio ocupa 0,1 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para detección de tinta (herencia de Argus-v3/Reader-v3; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión sobre parches de 384 px) |
| Tipos de cuantizacion | no disponible (checkpoint en fp16 durante entrenamiento; formato `.pth`) |
| Idiomas soportados | no aplica (modelo de imagen, no de texto) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch), compatible con `argus-v3.pth` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Argus-v3, que procesa parches de 384 píxeles con solapamiento de 0,5 y mezcla Hann en la inferencia. No se dispone de detalles adicionales sobre capas, número de parámetros ni diseño interno del backbone en la información proporcionada.

El entrenamiento se realizó por autodestilación sin etiquetas de tinta. El profesor (Argus-v3 congelado) se ejecuta con el protocolo estándar de `infer` sobre el área rotada para que las fibras queden alineadas con los ejes del píxel. El estudiante ve un parche de 384 px de la misma área a un ángulo aleatorio y aprende a predecir el mapa del profesor rotado de forma correspondiente, con pérdida BCE ponderada por Hann. Se añade una penalización L2-SP con peso 0,1 para mantener los pesos cerca de Argus-v3 y evitar olvido de rollos ausentes en los renders de entrenamiento. Los datos son 5 renders de superficie sin etiquetar (PHerc0306B, PHerc0175A, PHerc0483B, PHerc0846B y uno más), con PHerc0826 reservado para validación y PHerc0841 sin usar. El entrenamiento fue de 2000 pasos, batch 4, SGD con Nesterov (momento 0,99, lr 1e-4, cosine), fp16, en una única GPU Kaggle T4.

## Capacidades

- Detección de tinta en volúmenes CT de papiros carbonizados del Vesuvius Challenge.
- Inferencia invariante a la orientación de las fibras del papiro en el plano de la imagen.
- Compatibilidad directa como reemplazo de Argus-v3 y Reader-v3 en herramientas existentes.
- Procesamiento por parches de 384 px con solapamiento configurable (0,5 por defecto).
- Soporte de dirección de inferencia (`forward`/`reverse`) y ventana de capas configurable.
- No es un modelo de texto: no tiene capacidades de generación, razonamiento, código, tool calling ni multilingüismo.

## Casos de uso

- Lectura de segmentos de papiro con fibras en diagonal: el modelo produce mapas de tinta sin la neblina de fondo que aparece en Argus-v3 cuando las fibras no están alineadas con los ejes, lo que facilita la interpretación visual de los trazos.
- Procesamiento de superficies con orientación de fibra variable localmente: a diferencia de rotar la superficie globalmente antes de la inferencia, este checkpoint mantiene el rendimiento cuando la orientación cambia dentro de una misma región.
- Sustitución directa en pipelines existentes de Vesuvius: al compartir formato `.pth` y protocolo de inferencia con Argus-v3, se puede integrar en `vesuvius.ink_detection.inference.infer` sin cambios en el código ni herramientas de rotación adicionales.
- Segmentación de tinta en volúmenes CT con umbralización: el modelo entrega mapas de probabilidad de tinta; aunque las probabilidades son algo más bajas que en Argus-v3, el umbral óptimo se ajusta ligeramente a la baja y el F1 máximo se mantiene.
- Validación y estudio de orientación de fibras: el repositorio asociado (`ink-rotation-study`) incluye scripts de entrenamiento y evaluación que permiten reproducir el experimento y comparar orientaciones.
- Procesamiento por lotes en entornos con recursos limitados: el entrenamiento se realizó en una sola GPU T4, lo que sugiere que la inferencia es viable en GPUs de gama media, aunque no se publican requisitos de VRAM para inferencia.

## Benchmarks y rendimiento

Evaluación sobre las etiquetas públicas de tinta de PHerc0841 (3 segmentos, 7 regiones, 14,7 M de píxeles etiquetados, nunca usados en entrenamiento, dirección inversa, 17 capas centrales, mismo protocolo para ambos modelos):

| Modelo | Orientación | AUC | AP | Mejor F1 | Media p (fondo) |
|---|---|---:|---:|---:|---:|
| Argus-v3 | original | 0,7789 | 0,5936 | 0,5627 | 0,329 |
| Argus-v3-rot | original | 0,7764 | 0,6017 | 0,5652 | 0,275 |
| Argus-v3 | alineada | 0,7788 | 0,5892 | 0,5606 | 0,308 |
| Argus-v3-rot | alineada | 0,7772 | 0,5965 | 0,5606 | 0,269 |
| Argus-v3 | diagonal | 0,7704 | 0,5861 | 0,5561 | 0,395 |
| Argus-v3-rot | diagonal | 0,7726 | 0,6017 | 0,5623 | 0,288 |

Resultados adicionales reportados: con `infer` estándar, AP superior en 6 de 7 regiones (+0,008 agregado), AUC sin cambios dentro del ruido (−0,0025 agregado, superior en 3 de 7 regiones) y fondo un 16 % menor. Con fibras en diagonal, AP superior en 7 de 7 regiones (+0,016 agregado, hasta +0,052) y desaparición de la neblina. La AP se mantiene en 0,597–0,602 en todas las orientaciones (Argus-v3: 0,586–0,594). En el render de validación PHerc0826, la diferencia media absoluta frente a Argus-v3 con fibras alineadas baja de 0,319 a 0,101 en el peor ángulo (fibras en diagonal) y sube de 0,012 a 0,019 en el ángulo alineado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una única GPU Kaggle T4 (16 GB), lo que sugiere que la inferencia es viable en GPUs de gama media.
- Cabe en GPU de consumo: no confirmado explícitamente, pero el entrenamiento en T4 indica que no requiere hardware de centro de datos.
- Opciones de despliegue: `python -m vesuvius.ink_detection.inference.infer` (pipeline oficial de Vesuvius); compatible con herramientas que cargan Argus-v3 o Reader-v3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Formato | Contexto/entrada | Rendimiento (PHerc0841, AP diagonal) |
|---|---|---|---|---|---|
| Argus-v3-rot | Fine-tune de Argus-v3 | MIT | `.pth` | Parches 384 px | 0,6017 |
| Argus-v3 | Detección de tinta | MIT | `.pth` | Parches 384 px | 0,5861 |
| Reader-v3 | Detección de tinta (base de Argus-v3) | MIT | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ganancia absoluta pequeña frente a las etiquetas: las etiquetas de PHerc0841 son gruesas y parcialmente desplazadas; el beneficio principal es un mapa más limpio e independiente de la orientación, no un salto en AUC.
- Probabilidades más bajas también en tinta (media 0,551 frente a 0,619 en PHerc0841): el mejor F1 es el mismo, pero si se umbraliza el mapa, el umbral óptimo es algo más bajo que con Argus-v3.
- Trazos más tenues: en PHerc0846B (render de entrenamiento, fibras inclinadas 21°), la neblina desaparece pero el contraste tinta/fondo (p90 − p50) es 0,435 frente a 0,522 de Argus-v3 y 0,576 de Argus-v3 con la superficie rotada para alinear las fibras. Para leer un segmento con una inclinación clara de fibras, Argus-v3 con alineación de fibras (`fibre_aligned_infer.py`) sigue siendo más contrastado.
- Un solo entrenamiento sobre 5 renders y evaluación en un único rollo etiquetado (PHerc0841); PHerc0846B está en el conjunto de entrenamiento, por lo que los resultados sobre él no son independientes.
- Hereda todas las demás limitaciones de Argus-v3 (resolución, ventana de capas, dirección).
- No es un modelo de texto ni de propósito general: no tiene capacidades de lenguaje, razonamiento o generación.

## Enlaces

- Hugging Face: https://huggingface.co/sgoutteb/argus-v3-rot
- Modelo base Argus-v3: https://huggingface.co/ruiconte/argus-v3
- Reader-v3 (base de Argus-v3): https://huggingface.co/domenicor046/reader-v3
- Repositorio de estudio y código: https://github.com/sgoutteb/ink-rotation-study
- Script de entrenamiento: https://github.com/sgoutteb/ink-rotation-study/tree/main/scripts/train
- Vesuvius Challenge: https://scrollprize.org
