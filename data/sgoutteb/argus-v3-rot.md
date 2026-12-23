# sgoutteb/argus-v3-rot

## Resumen

Argus-v3-rot es un ajuste fino (fine-tune) de Argus-v3, un modelo de deteccion de tinta en papiros carbonizados de Herculano a partir de tomografias (CT) del Vesuvius Challenge. Lo publica el usuario sgoutteb en Hugging Face y su proposito es eliminar la dependencia de la orientacion de las fibras del papiro: Argus-v3 rinde peor (y genera una neblina de fondo) cuando las fibras aparecen en diagonal en la imagen renderizada, mientras que Argus-v3-rot produce, a cualquier angulo en el plano, una salida equivalente a la de Argus-v3 con las fibras alineadas con los ejes del pixel.

Se trata de un checkpoint de 0,1 GB, con la misma red y el mismo formato de fichero (`argus-v3.pth`) que Argus-v3, por lo que funciona como reemplazo directo en `python -m vesuvius.ink_detection.inference.infer` y en cualquier herramienta que cargue Argus-v3 o Reader-v3. El entrenamiento es por autodestilacion sin etiquetas de tinta, usando Argus-v3 congelado como profesor sobre cinco renders de superficie sin etiquetar.

Su relevancia es practica: evita tener que rotar la superficie antes de la inferencia (que solo corrige un angulo global) y mantiene un fondo limpio incluso cuando la orientacion de las fibras varia localmente dentro de un mismo segmento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Argus-v3; red de segmentacion sobre parches de 384 px) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint en fp16, fichero `.pth`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch), mismo layout que `argus-v3.pth` |
| Tamano del repositorio | 0,1 GB |
| Modelo base | ruiconte/argus-v3 |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La arquitectura no se detalla en la informacion disponible; el modelo hereda la red de Argus-v3 y opera sobre parches de 384 px con solapamiento 0,5 y mezcla Hann, igual que el comando `infer` de referencia. El checkpoint corresponde al paso 2000 de un entrenamiento por autodestilacion sin etiquetas de tinta: el profesor (Argus-v3 congelado) se ejecuta sobre el area rotada para que las fibras queden sobre los ejes del pixel, y el estudiante ve un parche de 384 px de la misma area a un angulo aleatorio y aprende el mapa del profesor rotado en consecuencia, con perdida BCE ponderada por Hann.

Se anade un ancla L2-SP con peso 0,1 para mantener los pesos cerca de Argus-v3 y evitar el olvido de los rollos ausentes en los renders de entrenamiento. Los datos son cinco renders de superficie sin etiquetar (PHerc0306B, PHerc0175A, dos de PHerc0483B y PHerc0846B); un render de PHerc0826 se reservo para validacion y PHerc0841 no se uso. El entrenamiento fue de 2000 pasos, batch 4, SGD con Nesterov (momento 0,99, lr 1e-4, coseno), fp16, en una unica GPU Kaggle T4.

## Capacidades

- Deteccion de tinta en superficies de papiro segmentadas a partir de tomografias, devolviendo un mapa de probabilidad por pixel.
- Inferencia independiente del angulo de las fibras en el plano, sin necesidad de rotar la superficie previamente.
- Reemplazo directo de Argus-v3 y Reader-v3 en los flujos de inferencia existentes (`vesuvius.ink_detection.inference.infer`), con el mismo formato de fichero y la misma interfaz.
- Funciona con superficies cuyo angulo de fibra varia localmente, caso en el que la rotacion global no es suficiente.
- Compatibilidad con el protocolo de inferencia de Argus-v3: direccion forward, ventana central de 17 capas y solapamiento 0,5.
- No es un modelo de lenguaje: no tiene generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Lectura de segmentos de papiro con fibras en diagonal: se ejecuta la inferencia directamente sobre el render sin rotar la superficie, y el modelo mantiene un fondo limpio donde Argus-v3 genera neblina.
- Segmentos con orientacion de fibra variable: al no depender de un angulo global, el modelo produce un mapa homogeneo en areas donde la fibra cambia de direccion dentro de la misma region.
- Integracion en pipelines existentes del Vesuvius Challenge: al ser un reemplazo directo de `argus-v3.pth`, basta sustituir el fichero de pesos en el comando de inferencia para obtener el beneficio sin cambiar el codigo.
- Validacion y comparacion de metodos de deteccion de tinta: sirve como referencia en estudios sobre robustez a rotacion, junto con el codigo de `ink-rotation-study`.
- Procesado por lotes de renders de superficie: al eliminar el paso de rotacion previa, se simplifica la cadena de preprocesado y se reduce el riesgo de errores de alineacion.
- Segmentacion de rollos no incluidos en el entrenamiento: el ancla L2-SP busca limitar el olvido de rollos ausentes en los renders de entrenamiento, aunque la evaluacion publicada solo cubre PHerc0841.

## Benchmarks y rendimiento

Evaluacion sobre las etiquetas publicas de tinta de PHerc0841 (3 segmentos, 7 regiones, 14,7 millones de pixeles etiquetados, nunca usados en entrenamiento, direccion inversa, 17 capas centrales, mismo protocolo para ambos modelos):

| Modelo | Orientacion | AUC | AP | Mejor F1 | p media (fondo) |
|---|---|---:|---:|---:|---:|
| Argus-v3 | original | 0,7789 | 0,5936 | 0,5627 | 0,329 |
| Argus-v3-rot | original | 0,7764 | 0,6017 | 0,5652 | 0,275 |
| Argus-v3 | alineada | 0,7788 | 0,5892 | 0,5606 | 0,308 |
| Argus-v3-rot | alineada | 0,7772 | 0,5965 | 0,5606 | 0,269 |
| Argus-v3 | diagonal | 0,7704 | 0,5861 | 0,5561 | 0,395 |
| Argus-v3-rot | diagonal | 0,7726 | 0,6017 | 0,5623 | 0,288 |

Resultados adicionales:

| Metrica | Argus-v3 | Argus-v3-rot |
|---|---|---|
| AP con `infer` estandar (7 regiones) | inferior en 6 de 7 | +0,008 agregado |
| AP con fibras en diagonal (7 regiones) | inferior en 7 de 7 | +0,016 agregado, hasta +0,052 |
| Rango de AP segun orientacion | 0,586-0,594 | 0,597-0,602 |
| Diferencia media frente a Argus-v3 alineado, peor angulo (PHerc0826) | 0,319 | 0,101 |
| Diferencia media frente a Argus-v3 alineado, angulo alineado (PHerc0826) | 0,012 | 0,019 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el checkpoint ocupa 0,1 GB en fp16 y la memoria necesaria depende del tamano de parche (384 px) y del modelo base.
- GPU recomendadas: no disponible; el entrenamiento se realizo en una Kaggle T4, lo que sugiere que la inferencia es viable en GPU de gama media.
- Cabe en GPU de consumo: no confirmado explicitamente, pero el entrenamiento en una T4 indica requisitos moderados.
- Opciones de despliegue: inferencia mediante el paquete `vesuvius.ink_detection.inference.infer` con el fichero `argus-v3-rot.pth`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (AP, PHerc0841) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Argus-v3-rot | Fine-tune de deteccion de tinta | no disponible | no disponible | 0,597-0,602 segun orientacion | MIT | Hugging Face (sgoutteb/argus-v3-rot) |
| Argus-v3 | Deteccion de tinta | no disponible | no disponible | 0,586-0,594 segun orientacion | MIT | Hugging Face (ruiconte/argus-v3) |
| Reader-v3 | Deteccion de tinta | no disponible | no disponible | no disponible | MIT | Hugging Face (domenicor046/reader-v3) |

## Limitaciones y advertencias

- Ganancia absoluta pequena frente a las etiquetas: las etiquetas de PHerc0841 son gruesas y estan parcialmente desplazadas; el beneficio principal es un mapa mas limpio e independiente de la orientacion, no un salto en AUC.
- Probabilidades mas bajas tambien sobre tinta (media 0,551 frente a 0,619 de Argus-v3 en PHerc0841): el mejor F1 es el mismo, pero el umbral optimo es algo menor.
- Trazos mas tenues: en PHerc0846B la dispersion tinta/fondo (p90 - p50) es 0,435, frente a 0,522 de Argus-v3 y 0,576 de Argus-v3 con la superficie rotada para alinear las fibras. Para segmentos con una inclinacion clara, Argus-v3 con alineacion de fibras (`fibre_aligned_infer.py`) sigue siendo mas contrastado.
- Un unico entrenamiento sobre 5 renders y evaluacion en un solo rollo etiquetado (PHerc0841); PHerc0846B esta en el conjunto de entrenamiento, por lo que los resultados sobre el no son independientes.
- Hereda el resto de caracteristicas y limitaciones de Argus-v3 (resolucion, ventana de capas, direccion).
- Licencia MIT, pero los pesos derivan de Argus-v3 (MIT) y Reader-v3 (MIT); se aplican tambien sus terminos.
- No es un modelo de lenguaje: no dispone de capacidades de generacion de texto, razonamiento ni multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sgoutteb/argus-v3-rot
- Modelo base Argus-v3: https://huggingface.co/ruiconte/argus-v3
- Reader-v3: https://huggingface.co/domenicor046/reader-v3
- Estudio y codigo de entrenamiento/evaluacion: https://github.com/sgoutteb/ink-rotation-study
- Script de fine-tune: https://github.com/sgoutteb/ink-rotation-study/tree/main/scripts/train
- Vesuvius Challenge (datos abiertos): https://scrollprize.org
