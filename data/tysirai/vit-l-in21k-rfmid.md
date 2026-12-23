# tysirai/ViT-L-IN21k-RFMiD

## Resumen

ViT-L-IN21k-RFMiD es un modelo de clasificación multilabel de imágenes médicas de retina publicado por TysirAI en Hugging Face. Se construye sobre el encoder ViT-Large de Google Research (variante `vit_large_patch16_224.augreg_in21k_ft_in1k` de timm), preentrenado en ImageNet-21k y ajustado en ImageNet-1k, al que se añade una cabeza lineal con 28 clasificadores logísticos independientes, uno por cada patología del conjunto RFMiD (Retinal Fundus Multi-disease Image Dataset).

El modelo no entrena el encoder: lo congela y ajusta únicamente la cabeza sobre las 1.920 imágenes del split oficial de entrenamiento de RFMiD, con regularización C = 0,01 seleccionada por AUROC medio en validación. En el split de test del protocolo `retina/rfmid@v1` alcanza un AUROC medio de 0,880 (intervalo del 95 %: 0,855 a 0,908).

Su relevancia es acotada pero clara: demuestra un flujo de trabajo reproducible (encoder ViT preentrenado en visión general + sonda lineal) para cribado multilabel de retinopatías, con pesos del encoder referenciados externamente por commit y verificación SHA-256, y con una licencia Apache-2.0 en código y pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Large, patch 16, resolución 224) con cabeza lineal multilabel |
| Parametros totales | No disponible (el recuento del repositorio no está verificado; el encoder ViT-L/16 tiene del orden de 300 M, dato no confirmado en la información) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (clasificación de imágenes; no hay idiomas declarados) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento: términos de acceso de ImageNet y CC-BY-4.0 (RFMiD) |
| Formato de pesos | safetensors (solo la cabeza lineal en el repositorio; el encoder se carga desde `timm/vit_large_patch16_224.augreg_in21k_ft_in1k`) |

## Arquitectura y entrenamiento

El modelo sigue la línea de ViT presentada en Steiner et al., *How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers* (TMLR 2022). El backbone es un ViT-Large con parches de 16x16 a 224x224, preentrenado en ImageNet-21k y posteriormente ajustado en ImageNet-1k (`augreg_in21k_ft_in1k`). Sobre las características extraídas por ese encoder congelado se ajusta una cabeza de clasificación multilabel compuesta por 28 regresiones logísticas (una por etiqueta de patología de RFMiD), con estandarización de características plegada dentro de la cabeza y regularización C = 0,01.

El ajuste se realiza con la receta `probe/1` de TysirAI (`src/tysirai/packs/retina/recipes/vitl-in21k-rfmid-v1.yaml`) sobre las 1.920 imágenes del split oficial de entrenamiento de RFMiD; el hiperparámetro C se elige por AUROC medio en el split oficial de validación. El grafo de inferencia carga los pesos del encoder desde el repositorio de timm en el commit `0930ab33` y comprueba su SHA-256, de modo que el repositorio de TysirAI solo contiene la cabeza lineal. No se documenta RLHF, DPO ni aumento de datos específico en la información disponible.

## Capacidades

- Clasificación multilabel de imágenes de fondo de ojo en 28 etiquetas de patología de RFMiD.
- Salida de logits (`multilabel:logits`, tensor B x K) y probabilidades opcionales (`multilabel:probs`).
- Procesamiento por lotes (dimensión B en la entrada y en la salida).
- Extracción de características de retina mediante el encoder ViT-Large congelado.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador de imágenes.
- No hay capacidades multilingües, de audio ni de vídeo declaradas.

## Casos de uso

- Cribado preliminar de retinopatías en investigación: el modelo devuelve probabilidades por cada una de las 28 patologías de RFMiD, lo que permite priorizar imágenes para revisión oftalmológica en estudios retrospectivos.
- Etiquetado asistido de conjuntos de datos de fondo de ojo: usar `multilabel:probs` como preetiquetado para acelerar la anotación manual de nuevas imágenes, con umbrales por etiqueta ajustados según el coste de falsos positivos.
- Evaluación de pipelines de visión médica: sirve como línea base reproducible (encoder ViT-L/16 congelado + sonda lineal) contra la que comparar encoders alternativos o estrategias de fine-tuning completo.
- Detección de múltiples hallazgos simultáneos: al ser multilabel, una misma imagen puede recibir varias etiquetas activas, útil en pacientes con comorbilidad retiniana.
- Experimentación con arquitecturas ViT en dominio médico: el código de carga (`tysirai.load("hf://tysirai/ViT-L-IN21k-RFMiD@v1")`) y la receta `probe/1` permiten replicar el flujo con otros datasets o encoders.
- Docencia y validación metodológica: ejemplo didáctico de sonda lineal sobre características congeladas, con protocolo de evaluación y métricas AUROC documentadas.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| RFMiD test split (protocolo `retina/rfmid@v1`) | AUROC medio | 0,880 (IC 95 %: 0,855 a 0,908) |

No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, AUROC por etiqueta, F1, precisión/recall) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El backbone es un ViT-Large a 224x224, lo que en la práctica sitúa la inferencia en el rango de pocos GB en fp16, pero no hay dato confirmado en la ficha.
- GPU recomendadas: no disponible.
- Cabeza en GPU de consumo: no disponible (no se declara).
- Opciones de despliegue: carga mediante la librería `tysirai` (`tysirai.load("hf://tysirai/ViT-L-IN21k-RFMiD@v1")`); el encoder se obtiene de timm (`vit_large_patch16_224.augreg_in21k_ft_in1k`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imágenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Backbone | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ViT-L-IN21k-RFMiD (este) | Clasificación multilabel RFMiD (28 etiquetas) | ViT-Large/16 @224 | No disponible | No aplica | Apache-2.0 | Hugging Face (encoder referenciado en timm) |
| timm/vit_large_patch16_224.augreg_in21k_ft_in1k | Clasificación ImageNet-1k (1000 clases) | ViT-Large/16 @224 | No disponible en la información | No aplica | Apache-2.0 | Hugging Face (timm) |
| Modelos específicos de retina | Clasificación de patologías retinianas | No disponible | No disponible | No aplica | No disponible | No disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Uso exclusivamente de investigación; el propio autor indica "not for diagnosis". No debe emplearse en decisiones clínicas.
- Riesgo de alucinación en el sentido de falsos positivos y falsos negativos en etiquetas de patología; no se documentan métricas por etiqueta ni calibración.
- Entrenado con solo 1.920 imágenes de RFMiD; posible sobreajuste a la distribución de ese conjunto y baja generalización a otras poblaciones, cámaras o protocolos de captura.
- El encoder está congelado: la cabeza lineal no puede adaptar representaciones específicas de retina más allá de lo aprendido en ImageNet.
- El repositorio no contiene los pesos del encoder; la inferencia depende de la disponibilidad del repositorio de timm en el commit `0930ab33` y de la verificación SHA-256.
- Restricciones de licencia: código y pesos Apache-2.0, pero los datos de entrenamiento están sujetos a los términos de acceso de ImageNet y a CC-BY-4.0 (RFMiD); conviene revisar esas condiciones para usos derivados.
- No se declaran idiomas ni capacidades fuera de la clasificación de imágenes; no es un modelo generativo ni conversacional.
- El recuento de parámetros del repositorio no está verificado y el tamaño del repo es 0,0 GB, coherente con que solo se aloja la cabeza lineal.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/ViT-L-IN21k-RFMiD
- Encoder externo (timm): https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k
- Commit del encoder: https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k/resolve/0930ab3308b84cb2ae091a4a80703c459412a4c7/model.safetensors
- Código original de ViT: https://github.com/google-research/vision_transformer
- Paper de referencia: Steiner et al., *How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers*, TMLR 2022
