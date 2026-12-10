# snehit70/surfaceguard-steel-defects

## Resumen

SurfaceGuard es un conjunto de pesos para segmentación de defectos superficiales en tiras de acero, desarrollado por el usuario de Hugging Face `snehit70` como proyecto final del curso "Deep Learning and Generative AI" del programa IITM BS (T3 2026), en el marco de una competición de Kaggle denominada *Industrial Surface Defect Detection*. El repositorio no contiene un modelo único, sino un ensamblado de cinco checkpoints entrenados con dos arquitecturas de segmentación semántica distintas: U-Net con encoders ConvNeXt-Base y EfficientNetV2-S, y SegFormer con encoders MiT-B2 y MiT-B3.

El modelo resuelve una tarea de visión por computador muy concreta: dada una imagen de una tira de acero en escala de grises de 128 x 800 píxeles (replicada a tres canales y normalizada con estadísticas de ImageNet), produce logits de máscara para cuatro clases de defecto (a, b, c, d) más una cabeza de presencia de cuatro vías que indica qué clases están presentes en la imagen. La inferencia final promedia las cinco redes con sus correspondientes volteos horizontal y vertical, y aplica umbrales por clase, área mínima de blob y un corte de presencia definidos en el fichero `final_ensemble.json`.

Su relevancia es acotada pero clara: es un ejemplo reproducible de ensamblado multi-arquitectura para control de calidad industrial, con código de inferencia publicado en GitHub y una demo en Spaces. No es un modelo de propósito general ni un modelo fundacional: es un artefacto de competición con licencia no especificada, sin idiomas (no procesa texto) y sin documentación de sesgos o limitaciones más allá de la métrica de la competición.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado de 5 modelos: U-Net (encoder ConvNeXt-Base IN-22k), U-Net (encoder EfficientNetV2-S), SegFormer (encoder MiT-B2), SegFormer (encoder MiT-B3) y SegFormer (encoder MiT-B2 con fine-tuning sobre pseudo-etiquetas de test) |
| Parametros totales | no disponible (el repo ocupa 0,9 GB en pesos; el recuento por checkpoint no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 128 x 800 en entrenamiento, hasta 256 x 1600 en algunos checkpoints) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos PyTorch en punto flotante; existe exportación a ONNX según los tags) |
| Idiomas soportados | no aplica (modelo de imagen; los tags de idioma figuran como no disponibles) |
| Licencia | no disponible |
| Formato de pesos | `.pth` (PyTorch, con clave `model_state_dict`); tag de ONNX en el repositorio |

## Arquitectura y entrenamiento

El ensamblado combina dos familias de segmentación semántica. Por un lado, dos U-Net: una con encoder ConvNeXt-Base preentrenado en ImageNet-22k a resolución de entrada 192 x 1216, y otra con encoder EfficientNetV2-S a 256 x 1600. Por otro, tres SegFormer: dos con encoder MiT-B2 (una de ellas con fine-tuning sobre pseudo-etiquetas generadas a partir del conjunto de test) y una con encoder MiT-B3, todas a 256 x 1600 salvo la variante MiT-B2 de 192 x 1216. Todas las redes comparten una cabeza de segmentación de 4 clases y una cabeza auxiliar de presencia de 4 vías.

El entrenamiento se realizó sobre el conjunto de la competición de Kaggle, con imágenes de tiras de acero en escala de grises convertidas a tres canales y normalizadas con media y desviación típica de ImageNet. La innovación técnica principal no está en la arquitectura sino en el procedimiento de ensamblado: promedio con pesos iguales de las cinco redes evaluadas sobre la imagen original y sus volteos izquierda-derecha y arriba-abajo (test-time augmentation), seguido de un post-procesado específico por clase con umbral de probabilidad, filtrado por área mínima de componente conexa y un umbral de corte para la cabeza de presencia. Los detalles de composición del dataset, número de épocas, función de pérdida y si hubo aumento de datos más allá de los volteos no se documentan en la model card.

## Capacidades

- Segmentación semántica de defectos superficiales en imágenes de tiras de acero, con cuatro clases de defecto etiquetadas como a, b, c y d.
- Predicción de presencia por clase mediante una cabeza auxiliar de cuatro vías, útil para descartar imágenes sin defecto de una clase concreta.
- Procesamiento de imágenes en escala de grises replicadas a tres canales con normalización ImageNet.
- Test-time augmentation integrada en el pipeline de inferencia (volteos horizontal y vertical promediados).
- Exportación a ONNX según los tags del repositorio, lo que permite despliegue fuera de PyTorch.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni procesamiento de lenguaje natural.
- No dispone de modo de razonamiento explícito, visión general, audio ni otras modalidades.

## Casos de uso

- Inspección automática en línea de producción siderúrgica: el ensamblado recibe tiras de acero de 128 x 800 píxeles y devuelve máscaras por clase de defecto, lo que permite señalizar tramos con defectos tipo a, b, c o d en una línea de laminación en caliente o en frío.
- Control de calidad previo al envío: la cabeza de presencia de cuatro vías permite clasificar rápidamente si una bobina o chapa contiene alguna de las clases de defecto antes de aplicar la segmentación completa, reduciendo coste computacional en lotes sin defecto.
- Generación de datasets anotados: las máscaras predichas pueden usarse como pre-etiquetado para revisión humana, acelerando la creación de conjuntos de entrenamiento para modelos posteriores.
- Monitorización de deriva del proceso: al ejecutar el modelo sobre imágenes capturadas periódicamente, la evolución de la tasa de defectos por clase sirve como indicador de cambios en el proceso de fabricación.
- Integración en pipelines de visión industrial con ONNX Runtime: la exportación a ONNX permite desplegar el ensamblado en entornos de producción con aceleración por GPU o CPU sin dependencia de PyTorch.
- Prototipado e investigación académica: el código de inferencia publicado en GitHub y la demo en Spaces permiten reproducir el ensamblado y servir como base para experimentos con otras arquitecturas de segmentación en dominios industriales.
- Detección de defectos en otros materiales con textura similar: con reentrenamiento de las cabezas, la combinación U-Net + SegFormer puede adaptarse a superficies metálicas o textiles, aunque el modelo publicado no está validado fuera del dominio del acero.

## Benchmarks y rendimiento

Los únicos datos publicados son la métrica de la competición y el resultado en el leaderboard público de Kaggle. La métrica combina Dice sobre pares con defecto (peso 0,7) y exactitud sobre pares vacíos (peso 0,3). No se publican resultados por clase ni comparaciones con otros modelos en la información disponible.

| Metrica | Valor |
|---|---|
| Metrica de competicion (0,7 x Dice + 0,3 x accuracy en vacios) | 0,7854 en validacion (antes de los reentrenamientos `_full`) |
| Leaderboard publico de Kaggle | 0,74897 (Version 34) |
| MMLU, HumanEval, GSM8K u otros benchmarks de texto | no aplica (modelo de visión) |
| Benchmarks de segmentación estandar (mIoU en Cityscapes, ADE20K, etc.) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 0,9 GB, lo que sugiere que cada checkpoint individual cabe holgadamente en GPUs de consumo, pero el ensamblado de cinco redes con TTA (tres pasadas por red) multiplica el coste.
- GPU recomendadas: no especificadas por el autor. Por el tamaño de los encoders (ConvNeXt-Base, EfficientNetV2-S, MiT-B2, MiT-B3) y las resoluciones de entrada (hasta 256 x 1600), una GPU con 8-16 GB de VRAM es suficiente para ejecutar el ensamblado en serie; para paralelizar las cinco redes se recomienda 24 GB o más (RTX 3090, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB o superiores ejecutando los modelos secuencialmente; no hay confirmación oficial.
- Opciones de despliegue: PyTorch nativo (código en `src/surfaceguard` del repositorio de GitHub), exportación a ONNX con ONNX Runtime, y la demo en Hugging Face Spaces. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación.
- Latencia y throughput: no disponibles. El coste real depende del número de redes que se ejecuten en paralelo y de si se aplica TTA completa (tres pasadas por red).

## Comparativa con modelos similares

No se han publicado comparaciones con otros modelos en la información disponible. Como referencia cualitativa, la categoría equivale a segmentadores semánticos con backbone CNN o transformer (U-Net, SegFormer, DeepLabV3+) entrenados para inspección industrial; el repositorio no incluye métricas frente a ninguno de ellos.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SurfaceGuard (este modelo) | no disponible | Imagen 128 x 800 (hasta 256 x 1600) | 0,74897 en leaderboard de Kaggle | no disponible | Hugging Face + GitHub + Space |
| U-Net con encoder ConvNeXt-Base (genérico) | no disponible en la información | Imagen variable | no disponible | según implementación | segmentation-models-pytorch |
| SegFormer MiT-B3 (genérico) | no disponible en la información | Imagen variable | no disponible | según implementación | Hugging Face Transformers |

## Limitaciones y advertencias

- Modelo de dominio muy específico: entrenado para tiras de acero en escala de grises con cuatro clases de defecto (a, b, c, d); no está validado en otros materiales, iluminaciones o cámaras.
- Licencia no especificada: no se puede asumir uso comercial sin contactar con el autor; el repositorio no incluye fichero de licencia.
- Sin documentación de sesgos: no se describe la distribución del dataset de entrenamiento ni posibles desequilibrios entre clases de defecto, lo que impide evaluar el comportamiento en clases raras.
- Riesgo de alucinación en el sentido de falsos positivos: la cabeza de presencia y los umbrales por clase están ajustados para la métrica de la competición (0,7 x Dice + 0,3 x accuracy), no necesariamente para minimizar falsos positivos en producción.
- Dependencia de umbrales y post-procesado: el rendimiento publicado depende de `final_ensemble.json` (umbrales por clase, área mínima de blob y corte de presencia); cambiar estos parámetros altera sustancialmente los resultados.
- Coste de inferencia elevado: el ensamblado de cinco redes con TTA implica hasta quince pasadas por imagen, lo que puede ser inviable en líneas de producción con requisitos de tiempo real estricto.
- Sin mantenimiento ni versionado claro: el repositorio tiene 0 descargas y 0 likes, y la model card no documenta el proceso de entrenamiento (épocas, pérdida, composición del dataset), lo que dificulta la reproducibilidad.
- Fecha de creación futura en los metadatos (2026-12-10): conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/snehit70/surfaceguard-steel-defects
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/snehit70/surfaceguard
- Repositorio de código en GitHub: https://github.com/24f2005206/dlgenai-t326 (ruta `src/surfaceguard`)
- Paper: no disponible
- Blog del autor: no disponible
