# pictograph/pg-coco-vit-b16

## Resumen
PG-COCO-ViT-b16 es un modelo de clasificación de imágenes construido sobre la arquitectura ViT-B/16 y publicado por el proyecto Pictograph (organización pictograph-research). Toma imágenes de 224x224 píxeles en precisión FP32 y las clasifica en 55 clases definidas en su propio etiquetado, que mezclan categorías de objetos, escenas y actividades (por ejemplo skateboarding, cat, kitchen, portrait o street). El modelo se distribuye como pesos ONNX junto a un config.json, pensado para ejecutarse con el SDK de Pictograph o con ONNX Runtime directamente.

El modelo fue entrenado sobre el dataset COCO-CLS-5k, un conjunto de 5.000 imágenes derivado de COCO, durante 40 épocas con batch size 32 y learning rate 1e-05. Es relevante dentro del ecosistema open source por su carácter ligero y portátil (repo de 0,3 GB en ONNX), lo que facilita su despliegue en CPU o entornos sin GPU, y por servir como ejemplo de un pipeline de clasificación cerrado con preprocesado y postprocesado documentados.

Su principal limitación es la licencia: uso no comercial únicamente, condicionada por las licencias de las imágenes de COCO (la mayoría CC NonCommercial), lo que restringe su empleo en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-B/16 (Vision Transformer base, patch size 16) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32) |
| Idiomas soportados | no disponible (clasificación de imágenes) |
| Licencia | custom-license (uso no comercial) |
| Formato de pesos | ONNX (pg-coco-vit-b16.onnx) + config.json |

## Arquitectura y entrenamiento
El modelo emplea un Vision Transformer ViT-B/16, que divide la imagen de 224x224 en parches de 16x16 y procesa la secuencia de parches mediante bloques de auto-atención. La salida se proyecta a 55 clases, según el orden documentado en la model card. No se detallan en la información disponible aspectos como número de cabezas de atención, dimensión oculta ni inicialización de pesos.

El entrenamiento se realizó sobre COCO-CLS-5k (5.000 imágenes) durante 40 épocas, con batch size 32, learning rate 1e-05 y precisión FP32. No se menciona el uso de técnicas de alineación como RLHF, DPO ni aumentos de datos específicos, ni una configuración de validación o partición train/test más allá del tamaño total del dataset. La versión publicada es la 1.0.0.

## Capacidades
- Clasificación de imágenes en 55 clases (objetos, escenas y actividades: skateboarding, skiing, bathroom, bird, frisbee, giraffe, soccer, teddy bear, elephant, vintage photo, bear, zebra, tennis, train, baseball, cat, dog, airplane, kitchen, kitesurfing, kite, boat, beach, surfing, horse, vase, livestock, bedroom, fruit, living room, market, motorcycle, portrait, clock, street, fire hydrant, bus, luggage, bench, pizza, office, electronics, child, video games, dining, formal wear, donut, dessert, meal, vegetables, cake, hot dog, street sign, stop sign, other).
- Clasificación con ranking de clases y confianza por clase (según el ejemplo de salida de la model card).
- Entrada de imagen de 224x224 en formato NCHW float32.
- No se describen capacidades de detección de objetos con bounding boxes, segmentación, visión generativa, tool calling, agentes ni multilingüismo (al ser un modelo de visión, no aplica generación de texto).
- Despliegue portable en ONNX Runtime, con opción de ejecución en CPU (CPUExecutionProvider).

## Casos de uso
- Clasificación rápida de imágenes en lote en entornos sin GPU: con pesos ONNX en FP32 y un tamaño de repo de 0,3 GB, el modelo puede ejecutarse en CPU con ONNX Runtime para etiquetar colecciones de fotos en procesos batch, gracias a su input fijo de 224x224 y salida de 55 clases.
- Organización y etiquetado de colecciones fotográficas personales o de fondos de archivo: el modelo asigna categorías como beach, street, kitchen o portrait, útil para indexar imágenes por tema en bibliotecas digitales no comerciales.
- Filtrado previo en pipelines de curación de datasets: al clasificar en clases gruesas y dispone de una clase "other", puede servir como primer filtro para separar imágenes relevantes de ruido antes de modelos más pesados.
- Demo o componente educativo de visión por computador: la inclusión de config.json y el SDK con pre/postprocesado exacto lo hacen adecuado para pruebas de concepto, talleres y validación de pipelines ONNX.
- Análisis de catálogos de imágenes de alimentos en contexto de investigación: clases como pizza, donut, dessert, meal, vegetables, cake o hot dog permiten agrupar imágenes de comida en estudios no comerciales.
- Prototipado de servicios de moderación o triaje visual en fase de investigación: la salida con ranking y confianza por clase permite aplicar umbrales y derivar a revisión humana las imágenes con baja confianza.
- Integración en aplicaciones de escritorio o edge con backend ONNX: al no requerir GPU y pesar 0,3 GB, puede embeberse en herramientas locales para clasificación de imágenes sin conexión, siempre que el uso sea no comercial.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre el dataset pictograph/coco-cls-5k (COCO-CLS-5k):

| Metrica | Valor |
|---|---:|
| Accuracy | 0,7244 (72,44 %) |
| F1 | 0,6224 (62,24 %) |
| Precision | 0,6619 (66,19 %) |
| Recall | 0,614 (61,4 %) |

No se han publicado resultados de benchmarks comparativos con otros modelos estándar (por ejemplo, MMLU, HumanEval o GSM8K, no aplicables a este tipo de modelo) en la información disponible. Las métricas anteriores no figuran como verificadas (verified: false).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible explícitamente; el modelo se ejecuta en FP32 y el repo ONNX ocupa 0,3 GB, por lo que el consumo de memoria será del orden del tamaño de los pesos más activaciones de una imagen 224x224, aunque no se aporta cifra concreta.
- GPU recomendadas: no especificadas por el autor; por su tamaño y formato ONNX, puede ejecutarse en GPU de gama consumer o en CPU.
- Cabe en GPU consumer: sí, por el tamaño de pesos en ONNX (0,3 GB en repositorio); no se indica una tarjeta concreta.
- Opciones de despliegue: SDK de Pictograph (pip install "pictograph[inference]"), ONNX Runtime con CPUExecutionProvider, y endpoint alojado en Pictograph (pictograph.io). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo de visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se proporcionan en la información disponible modelos comparables ni datos de los mismos. Como referencia estructural, el propio modelo se define como ViT-B/16 entrenado sobre COCO-CLS-5k, pero no se ofrecen tablas comparativas con alternativas.

| Modelo | Arquitectura | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PG-COCO-ViT-b16 | ViT-B/16 | Imagen 224x224 | Accuracy 72,44 % en COCO-CLS-5k | custom-license (no comercial) | Hugging Face + Pictograph |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Licencia no comercial: el uso está restringido a fines no comerciales, tanto por la licencia personalizada del modelo como por las licencias de las imágenes de COCO-CLS-5k (la mayoría CC NonCommercial según la model card).
- Sesgos conocidos: no se documentan sesgos específicos, pero el entrenamiento con 5.000 imágenes de COCO puede heredar sesgos de composición y etiquetado del dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea; con F1 de 0,6224 y recall de 0,614, la precisión por clase puede ser desigual.
- Limitaciones de contexto o idioma: no aplica idioma; la entrada está fijada a 224x224 y el modelo no describe robustez ante resoluciones o dominios distintos de los de entrenamiento.
- Caveat para producción: las métricas declaradas no están verificadas (verified: false); no hay información sobre validación cruzada ni partición de test independiente.
- El orden de las 55 clases debe respetarse tal como se documenta; un desajuste en el mapeo de índices invalida las predicciones.
- La clase "other" y categorías mixtas (objetos, escenas y actividades) implican solapamientos que pueden reducir la precisión en imágenes ambiguas.

## Enlaces
- Hugging Face: https://huggingface.co/pictograph/pg-coco-vit-b16
- Modelo en Pictograph: https://pictograph.io/models/pictograph-research/pg-coco-vit-b16
- Organización Pictograph Research: https://pictograph.io/org/pictograph-research
- Dataset COCO-CLS-5k: https://huggingface.co/datasets/pictograph/coco-cls-5k
- Documentación del SDK: https://pictograph.io/docs
- Guía de inferencia local: https://pictograph.io/docs/local-inference
- Paper de COCO (Lin et al., ECCV 2014): citado en la model card (sin URL directa)
