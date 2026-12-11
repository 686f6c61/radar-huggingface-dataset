# Qualzz20/afv_fiber_9um

## Resumen

AFV Fiber 9um es un modelo de segmentación 3D de fibras de papiro, desarrollado por el usuario Qualzz20 y afinado a partir de scrollprize/fiber_hz_vt. No es un modelo de lenguaje: es una red de segmentación volumétrica basada en nnU-Net, entrenada en el contexto del Vesuvius Challenge para detectar la estructura de fibras (verticales y horizontales) en tomografías de rollos de papiro carbonizados. El modelo se distribuye con licencia Apache 2.0 y un tamaño de repositorio de 0,6 GB, lo que corresponde únicamente al backbone de segmentación exportado.

La relevancia del modelo radica en su especialización a resolución nativa de aproximadamente 8,64 o 9,362 µm por vóxel, combinando CT original y CT Volcomp q8 en rejilla nativa. Incorpora pérdidas auxiliares de línea central (centreline) y afinidad, junto con aumento geométrico por compresión, para mejorar la detección de fibras en volúmenes deformados. El autor declara explícitamente que no se reclama precisión sobre un conjunto de test independiente, y que la validación con pseudo-etiquetas de profesor ancestral no constituye verdad de referencia.

El modelo se publica como pesos finales V6 (EMA en el paso 7624), no como el mejor EMA de la ejecución (paso 2624). Su uso previsto es la inferencia sobre volúmenes CT con ventanas de 128³ y solapamiento, orientada a pipelines de investigación arqueológica digital y reconstrucción de textos en rollos de Herculano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nnU-Net (backbone de segmentación 3D); solo se exporta el backbone |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de inferencia de 128³ vóxeles |
| Tipos de cuantizacion | no disponible; inferencia en BF16 según la comparación publicada |
| Idiomas soportados | no aplica (modelo de visión/segmentación, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de 0,6 GB; formato concreto no especificado) |

## Arquitectura y entrenamiento

El modelo es un nnU-Net adaptado a segmentación volumétrica de fibras, afinado desde scrollprize/fiber_hz_vt. La salida conserva el diseño del modelo base con cuatro clases: fondo, fibra vertical, fibra horizontal e intersección. La clase 3 (intersección) no recibió objetivos positivos de fine-tuning y fue penalizada en vóxeles conocidos de clases 0, 1 y 2, por lo que el autor advierte que no debe usarse como detector de intersecciones validado.

El entrenamiento sigue una linaje explícito: inicial, expanded-01, PHerc0358 completo (V3), multirrollo (V4), corpus expandido (V5) y aumento centrado en centro/vacío (V6). Se emplearon pseudo-etiquetas parciales automáticas, pérdidas auxiliares de línea central y afinidad, y aumento geométrico por compresión, que es distinto del códec de almacenamiento de la fuente. Los escaneos de entrenamiento abarcan los papiros PHerc0125, 0175A, 0191, 0211, 0257, 0268, 0306B, 0358, 0800 y 1447. El corpus final V5/V6 contiene 356 regiones de entrenamiento, de las cuales PHerc0125 aporta 25 (7,02%) y 7,863 de 99,526 metros de fibras pseudo-etiquetadas (7,90%). El muestreador V6 selecciona uniformemente entre nueve rollos, con una cuota esperada del 11,11% para PHerc0125. PHerc0813 y regiones separadas de PHerc1447 se usan como validación de pseudo-etiquetas de profesor ancestral, no como verdad de referencia independiente.

## Capacidades

- Segmentación 3D de fibras verticales y horizontales en tomografías de papiros carbonizados.
- Detección de estructura de fibras a resolución nativa de 8,64 o 9,362 µm por vóxel.
- Inferencia por ventanas de 128³ vóxeles con solapamiento y mezcla gaussiana de probabilidades.
- Soporte de espejado (mirroring) en tiempo de test, con compromiso entre velocidad y predicciones no cuantificado.
- Compatibilidad con normalización de cargador, precisión y espejado configurables en inferencia.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Reconstrucción de textos en rollos de Herculano: el modelo segmenta las fibras del papiro en volúmenes CT para que las capas puedan aplanarse y virtualmente desenrollarse, paso previo a la lectura de la tinta.
- Investigación arqueológica digital: permite generar mapas de fibras verticales y horizontales sobre escaneos de múltiples papiros (PHerc0125, 0175A, 0191, etc.) para comparar estructura entre rollos.
- Validación de pipelines de segmentación: sirve como referencia afinada frente al modelo base scrollprize/fiber_hz_vt en experimentos con ventanas de 128³ y distintas estrategias de solapamiento.
- Preprocesado para modelos de detección de tinta: las predicciones de fibras pueden alimentar etapas posteriores de alineación de capas y detección de escritura.
- Análisis de deformaciones por compresión: el aumento geométrico por compresión usado en entrenamiento hace al modelo adecuado para volúmenes con papiro deformado, aunque sin métrica de precisión declarada.
- Docencia y reproducción científica: el repositorio de entrenamiento documenta configuraciones y procedencia, lo que facilita reproducir el flujo con entradas congeladas y checkpoints padre.
- Evaluación comparativa cualitativa: la comparación 3D publicada sobre un cubo de 256³ en PHerc0125 permite contrastar visualmente el modelo frente al HZ/VT original con umbral de confianza del 60%.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se reclama precisión sobre un test independiente y que la comparación visual sobre PHerc0125 es cualitativa, no un benchmark de exactitud en datos reservados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 0,6 GB y la comparación publicada usa precisión BF16 con ventanas de 128³.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del backbone (0,6 GB) sugiere que podría caber en GPU de consumo, pero no hay dato verificado.
- Opciones de despliegue: no disponible; el modelo es un backbone nnU-Net, por lo que el despliegue habitual sería mediante el framework nnU-Net, no mediante vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| AFV Fiber 9um (este) | nnU-Net 3D afinado | 128³ vóxeles | Apache 2.0 | Hugging Face, 0 descargas |
| scrollprize/fiber_hz_vt | nnU-Net 3D (modelo base) | no disponible | no disponible | Hugging Face (modelo base) |
| Otros modelos del Vesuvius Challenge | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La clase 3 (intersección) no fue validada: no recibió objetivos positivos de fine-tuning y fue penalizada en vóxeles de clases 0, 1 y 2; no debe usarse como detector de intersecciones.
- No se declara precisión sobre un test independiente; la validación con pseudo-etiquetas de profesor ancestral (PHerc0813 y PHerc1447) no es verdad de referencia.
- La comparación visual sobre PHerc0125 es cualitativa y el cubo mostrado pertenece a un rollo presente en el corpus de entrenamiento, aunque sin solapamiento con cajas de regiones de entrenamiento V4–V6; no establece independencia respecto al preentrenamiento del modelo base.
- El espejado en inferencia es opcional y su desactivación intercambia velocidad por predicciones sin una afirmación cuantificada de precisión.
- Los planes de inferencia pueden diferir del entrenamiento en normalización del cargador, precisión y espejado.
- El archivo de entrenamiento excluye la caché de CT y la infraestructura de orquestación; la reconstrucción exacta requiere entradas congeladas y checkpoints padre no incluidos.
- Solo se exporta el backbone de segmentación, no el pipeline completo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías de exactitud para producción.
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni razonamiento; cualquier uso fuera de segmentación volumétrica es inadecuado.

## Enlaces

- Hugging Face: https://huggingface.co/Qualzz20/afv_fiber_9um
- Modelo base: https://huggingface.co/scrollprize/fiber_hz_vt
- Repositorio de entrenamiento: https://github.com/Qualzz/afv-fiber-9um-training
- Procedencia de la comparación: https://github.com/Qualzz/afv-fiber-9um-training/blob/main/docs/COMPARISON.md
