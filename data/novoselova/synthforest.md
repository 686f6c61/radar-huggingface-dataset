# novoselova/synthforest

## Resumen

SynthForest es un conjunto de modelos de visión por computador para teledetección forestal, desarrollados por Iaroslava Novoselova, Jian Song y Naoto Yokoya, y publicados junto al artículo *SynthForest: A Multi-Task Synthetic Dataset for Real-World Forest Vision* (arXiv:2612.03462). El repositorio agrupa cinco checkpoints orientados a dos tareas concretas: estimación de altura de dosel (canopy height) y delineación de copas de árboles (tree-crown delineation).

Todos los modelos parten de un codificador DINOv3 ViT-L/16 (LVD-1689M) congelado; en este repositorio solo se almacenan los parámetros entrenados, mientras que el backbone debe obtenerse por separado bajo la licencia de DINOv3. El modelo principal de altura, Syn-20, combina DINOv3 con una cabeza DPT y trabaja con entradas de 20 cm de resolución. Los modelos de delineación de copas se basan en Mask R-CNN con distintas variantes de supervisión sintética, fusión de altura y adaptación Mean Teacher.

La relevancia del proyecto radica en su enfoque de entrenamiento con datos sintéticos para tareas forestales del mundo real, una línea de trabajo que busca reducir la dependencia de anotaciones manuales costosas en teledetección. El repositorio ocupa 0,4 GB y se distribuye bajo licencia CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv3 ViT-L/16 (LVD-1689M) congelado + cabeza DPT (Syn-20) / Mask R-CNN (delineación de copas) |
| Parametros totales | no disponible (solo se publican los parámetros entrenados; el backbone se carga aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | CC BY 4.0 para los pesos del repositorio; el backbone DINOv3 queda sujeto a su propia licencia |
| Formato de pesos | checkpoints PyTorch (`.pth`) |

## Arquitectura y entrenamiento

El componente común es un ViT-L/16 de DINOv3 (LVD-1689M) congelado, que actúa como extractor de características. Sobre él se entrenan cabezas específicas por tarea. Para la estimación de altura de dosel, el modelo Syn-20 (`syn20.pth`) añade una cabeza DPT y opera con entradas de 20 cm de resolución. Para la delineación de copas se emplean detectores Mask R-CNN con cuatro variantes: supervisión puramente sintética (`maskrcnn_syn.pth`), fusión de la altura estimada por Syn-20 en las escalas P8/P16 (`maskrcnn_syn_hf.pth`), adaptación de dominio mediante Mean Teacher (`maskrcnn_syn_mt.pth`) y la combinación de ambas (`maskrcnn_syn_hf_mt.pth`).

El entrenamiento se realiza sobre el dataset sintético SynthForest, también publicado por los autores. Todos los checkpoints corresponden a la iteración final de entrenamiento; en los modelos Mean Teacher los pesos almacenados son los del profesor EMA. No se dispone de información sobre el número de tokens, la composición detallada del dataset ni el uso de técnicas de refuerzo como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Estimación de altura de dosel forestal a partir de imágenes de 20 cm de resolución (modelo Syn-20).
- Delineación de copas de árboles mediante segmentación de instancias con Mask R-CNN.
- Fusión de información de altura en el detector de copas (variantes `_hf`), que incorpora las predicciones de Syn-20 en las escalas P8/P16.
- Adaptación de dominio no supervisada mediante Mean Teacher (variantes `_mt`), pensada para trasladar la supervisión sintética a imágenes reales.
- Procesamiento de imágenes de teledetección (remote sensing) orientado a aplicaciones forestales.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, tool calling ni agentes.

## Casos de uso

- Inventario forestal automatizado: Syn-20 permite estimar la altura del dosel a partir de ortoimágenes de 20 cm, lo que facilita el cálculo de métricas de estructura forestal sin mediciones de campo exhaustivas.
- Monitorización de masas forestales con imágenes de dron o satélite: la combinación de estimación de altura y delineación de copas permite caracterizar la estructura del bosque a escala de rodal.
- Detección y conteo de árboles individuales: los modelos Mask R-CNN delimitan copas como instancias, lo que sirve para inventariar densidad arbórea y detectar cambios.
- Seguimiento de reforestación y restauración: la comparación temporal de alturas de dosel estimadas permite evaluar el crecimiento de plantaciones.
- Adaptación a imágenes reales con supervisión sintética: las variantes Mean Teacher están diseñadas para reducir la brecha de dominio entre el dataset sintético y las imágenes reales, útil cuando no hay anotaciones reales disponibles.
- Investigación en teledetección: el repositorio y el dataset SynthForest sirven como base reproducible para experimentos de visión forestal y para comparar métodos de adaptación de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas 4, 5 y a la figura 6 del artículo (arXiv:2612.03462) para los resultados de Syn-20 y de las variantes de Mask R-CNN, pero los valores numéricos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB, pero el backbone DINOv3 ViT-L/16 debe cargarse adicionalmente y su huella en memoria no se detalla.
- GPU recomendadas: no disponible; al tratarse de un ViT-L/16 con cabeza DPT y detectores Mask R-CNN, se espera que requiera GPU con memoria suficiente para un ViT grande, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: los checkpoints se cargan desde el repositorio de código oficial (https://github.com/iaroslavanovoselova/SynthForest) mediante la CLI `synthforest`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de estimación de altura de dosel ni de delineación de copas con los que establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El backbone DINOv3 no está incluido en el repositorio y debe obtenerse por separado bajo la licencia de DINOv3, que puede imponer restricciones adicionales distintas de CC BY 4.0.
- Los modelos están entrenados con supervisión sintética; el rendimiento en imágenes reales depende de las variantes de adaptación (Mean Teacher) y de la fusión de altura, por lo que las variantes sin `_mt` pueden sufrir brecha de dominio.
- No hay información sobre sesgos, robustez frente a condiciones atmosféricas, estacionalidad o tipos de bosque no representados en el dataset sintético.
- No se dispone de métricas publicadas en la información proporcionada para evaluar el riesgo de error en producción.
- La licencia CC BY 4.0 exige atribución; conviene revisar los términos de la licencia de DINOv3 antes de un uso comercial del pipeline completo.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validación comunitaria extensa todavía.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/novoselova/synthforest
- Dataset SynthForest: https://huggingface.co/datasets/novoselova/synthforest
- Artículo (arXiv): https://arxiv.org/abs/2612.03462
- Código: https://github.com/iaroslavanovoselova/SynthForest
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
