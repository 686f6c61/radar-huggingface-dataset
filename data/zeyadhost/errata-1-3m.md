# zeyadhost/errata-1.3m

## Resumen

Errata-1.3M es un modelo de generación de interpretaciones musicales simbólicas para piano solo, desarrollado por zeyadhost. Su tarea es convertir una partitura (en formato MIDI o MusicXML) en una interpretación expresiva completa: para cada nota genera el instante de ataque (onset), el instante de liberación (offset), la velocidad (velocity) y el estado del pedal de resonancia, condicionado por un estado emocional (valence, arousal, tension) y, opcionalmente, por un texto descriptivo.

El modelo tiene 1.328.837 parámetros y se distribuye como un único archivo de pesos PyTorch de aproximadamente 6,6 MB, pensado para ejecutarse en CPU en cuestión de segundos. Es la versión reducida de una familia que incluye Errata-14M (14.092.037 parámetros), descrita por el autor como la escala con mejores resultados hasta la fecha.

La relevancia del proyecto no está solo en el modelo, sino en el benchmark de siete pruebas que lo acompaña para evaluar interpretaciones simbólicas frente a interpretaciones humanas, en un canal de errores humanos (notas equivocadas, octavas incorrectas y deslices temporales a tasas humanas) y en la documentación explícita de variantes descartadas. Todo ello lo convierte en una referencia útil para investigación en generación musical expresiva y en evaluación de modelos simbólicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de flow matching condicional |
| Parametros totales | 1.328.837 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos PyTorch en precisión original; el autor no documenta cuantizaciones) |
| Idiomas soportados | en (condición de texto en inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt) |

## Arquitectura y entrenamiento

Errata-1.3M es un transformer de flow matching condicional. La entrada es una representación simbólica de la partitura (notas en MIDI o MusicXML) junto con una condición afectiva definida por tres ejes (valence, arousal y tension) y, de forma opcional, una condición de texto. La salida es una interpretación completa a nivel de nota: onset, offset, velocity y pedal de resonancia. El enfoque de flow matching modela la distribución de interpretaciones humanas condicionada por la partitura y el estado afectivo, en lugar de predecir una única interpretación determinista.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La documentación disponible indica que las métricas publicadas se calculan sobre un split de test congelado a nivel de pieza (n)ASAP, con una escala de cfg y una semilla declaradas, y que los archivos de resultados en bruto están en el repositorio de GitHub. El autor documenta además un bucle de auto-evolución que se probó y no funcionó, así como una variante de estado afectivo construida y no recomendada; ambas se presentan como parte de la contribución.

## Capacidades

- Generación de interpretaciones expresivas de piano solo a partir de partituras en MIDI o MusicXML.
- Predicción por nota de onset, offset, velocity y estado del pedal de resonancia.
- Condicionamiento afectivo mediante tres ejes: valence, arousal y tension.
- Condicionamiento opcional por texto en inglés.
- Canal de errores humanos: introduce notas equivocadas, octavas incorrectas y deslices temporales a tasas humanas.
- Evaluación mediante un benchmark de siete pruebas que compara interpretaciones simbólicas con interpretaciones humanas.
- Inferencia en CPU en segundos, con un checkpoint de 6,6 MB.
- No dispone de tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Investigación en generación musical expresiva: el modelo sirve como línea base ligera para experimentar con condicionamiento afectivo y flow matching en dominios simbólicos, con la ventaja de que la inferencia cabe en CPU y tarda segundos.
- Evaluación reproducible de modelos musicales: el benchmark de siete pruebas y los archivos de resultados en bruto permiten comparar nuevas propuestas contra interpretaciones humanas en un split congelado a nivel de pieza.
- Prototipado de sistemas de acompañamiento o práctica pianística: dado un MIDI de una pieza, el modelo produce una interpretación con dinámica y pedal, útil para generar versiones de referencia o variantes expresivas en herramientas de estudio.
- Generación de datos sintéticos con errores realistas: el canal de errores humanos permite construir datasets de interpretaciones con notas equivocadas y deslices temporales a tasas controladas, útiles para entrenar sistemas de corrección o detección de errores.
- Renderizado de interpretaciones para escucha comparativa: el paquete de escucha del repositorio incluye doce renders de tres extractos en ambos tamaños y con dos semillas, lo que facilita evaluaciones A/B informales antes de invertir en modelos mayores.
- Condicionamiento por emoción en instalaciones interactivas: los ejes valence, arousal y tension permiten que una aplicación seleccione el carácter de la interpretación generada en función de la entrada del usuario.
- Educación musical y análisis de estilo: comparar la salida del modelo con interpretaciones humanas de la misma pieza ayuda a estudiar cómo varían la dinámica, el tempo y el pedal entre intérpretes.

## Benchmarks y rendimiento

Las métricas publicadas en la model card corresponden a Errata-14M v4 (la escala mayor), no a Errata-1.3M. Se incluyen aquí porque son las únicas cifras disponibles en la información proporcionada; no hay resultados de benchmarks específicos para el checkpoint de 1.3M.

| Medida | Duration-W1 + head | 14M calibrado |
|---|---:|---:|
| Mean JSD | 0,09169 | 0,08457 |
| Velocity MAE | 14,114 | 12,230 |
| Velocity JSD | 0,04334 | 0,03699 |
| Duration JSD | 0,08586 | 0,08120 |
| IOI JSD | 0,08483 | 0,07754 |
| Pedal JSD | 0,15274 | 0,14255 |
| Active depth JSD | 0,14604 | 0,14291 |
| Dwell JSD | 0,28562 | 0,28395 |
| Pedal interval IoU | 0,6291 | 0,6326 |
| Matched velocity r | 0,3360 | 0,5193 |
| Matched duration r | 0,6254 | 0,6214 |
| Matched IOI r | 0,8532 | 0,8520 |

El autor indica que estas cifras describen 109 interpretaciones de 26 piezas bajo una condición concreta (cuadrante emocional tomado de la grabación de referencia y primer prompt de ese cuadrante). La calidad en modo solo-partitura y con texto libre no se midió. También se publica una corrección de los suelos humanos: el suelo de pares iguales daba un JSD expresivo medio de 0,0483 y el suelo emparejado leave-one-out, que el autor considera la comparación correcta, da 0,0591.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa unos 6,6 MB, por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; el autor destaca que el modelo está dimensionado para CPU y que la inferencia tarda segundos.
- Cabe en GPU consumer: sí, con un margen muy amplio dado el tamaño del archivo de pesos.
- Opciones de despliegue: carga mediante `huggingface_hub.hf_hub_download` y ejecución con `infer.py` del repositorio de GitHub usando el parámetro `--checkpoint`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo simbólico.
- Latencia y throughput: el autor indica inferencia en segundos en CPU; no se publican cifras más detalladas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Errata-1.3M | 1.328.837 | no disponible | no disponible para esta escala | MIT | Hugging Face y GitHub |
| Errata-14M | 14.092.037 | no disponible | mejor escala según el autor; Mean JSD 0,08457 en la pasada congelada | MIT | Hugging Face y GitHub |
| Otros modelos de interpretación simbólica | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es interna a la familia Errata: el autor señala que Errata-14M es la escala con mejores resultados hasta la fecha. No se han encontrado en la información disponible modelos comparables de terceros con datos verificables.

## Limitaciones y advertencias

- Las métricas publicadas corresponden a Errata-14M v4, no al checkpoint de 1.3M; no hay cifras de rendimiento específicas para esta escala.
- Las cifras de 14M se midieron solo en distancia expresiva, bajo una condición concreta de emoción y prompt; la calidad en modo solo-partitura y con texto libre no se ha medido.
- Las correlaciones de timing emparejado (duration e IOI) empeoraron en la versión calibrada, y los JSD de duración e IOI siguen siendo más del doble que las referencias humanas emparejadas.
- El Dwell JSD permanece por encima de 0,2394 y la Velocity MAE superó 13 en 32 tomas.
- La escucha ciega no tiene votos, por lo que no hay validación perceptiva publicada.
- El autor documenta una corrección de validación: el barrido original de pedal contaba cambios que el renderizador suprime, lo que alteró 43 de 48 puntuaciones de validación; recomienda usar los scripts corregidos.
- Varias variantes fueron rechazadas en validación (regresión de partitura y emoción, escalado de acordes y ataques, ODE medio, calibración de velocity ajustada al entrenamiento, expansión de valores de pedal activo); no deben asumirse como mejoras disponibles.
- El bucle de auto-evolución se probó y no funcionó, y la variante de estado afectivo se construyó pero no se recomienda.
- La condición de texto está en inglés; no se documenta soporte multilingüe.
- La licencia MIT permite uso comercial, pero no se documentan garantías de calidad para producción ni validación perceptiva.
- No se dispone de información sobre sesgos del modelo ni sobre el dataset de entrenamiento.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/zeyadhost/errata-1.3m
- Hugging Face (Errata-14M): https://huggingface.co/zeyadhost/errata-14m
- Repositorio de código, benchmark y paper: https://github.com/zeyadhost/errata-piano
- Demo interactiva: https://zeyadhost-errata-demo.static.hf.space/
- Paquete de escucha: https://github.com/zeyadhost/errata-piano/tree/main/outputs/listening-pack
- Scripts corregidos de validación: https://github.com/zeyadhost/errata-piano/tree/00c8883d911467426be5587d3e53887a9575ca4c
- Informe de calibración: https://github.com/zeyadhost/errata-piano/blob/00c8883d911467426be5587d3e53887a9575ca4c/outputs/calibration_report.md
- Mediciones congeladas: https://github.com/zeyadhost/errata-piano/blob/v4-14m-calibrated/outputs/calibration_frozen.json
- Release de GitHub v4-14m-calibrated: https://github.com/zeyadhost/errata-piano/releases/tag/v4-14m-calibrated
