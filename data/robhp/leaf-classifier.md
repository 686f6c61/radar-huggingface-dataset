# robhp/leaf-classifier

## Resumen

`robhp/leaf-classifier` es un clasificador de imágenes basado en MobileNetV2, desarrollado por el usuario robhp como material docente para el programa MK:U *AI for Strategic Impact*. El modelo se ha obtenido mediante aprendizaje por transferencia a partir de `google/mobilenet_v2_1.0_224`, ajustado sobre el conjunto de datos `AI-Lab-Makerere/beans` para distinguir tres clases de hojas de judía: `angular_leaf_spot`, `bean_rust` y `healthy`.

Se trata de un modelo pequeño (2.261.827 parámetros) con licencia MIT, orientado a la enseñanza de flujos de trabajo de clasificación de imágenes con transferencia de aprendizaje. El propio autor advierte explícitamente de que no debe utilizarse para decisiones reales sobre cultivos. Su relevancia es, por tanto, formativa y de demostración, no de producción agrícola.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MobileNetV2 (base `google/mobilenet_v2_1.0_224`) |
| Parámetros totales | 2.261.827 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantización | no disponible (se distribuye en ONNX y safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de imagen, sin componente textual) |
| Licencia | MIT |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional MobileNetV2 con factor de ancho 1.0 y resolución de entrada de 224×224 píxeles, partiendo de los pesos preentrenados `google/mobilenet_v2_1.0_224`. El ajuste se realizó mediante transferencia de aprendizaje sobre el dataset `AI-Lab-Makerere/beans`, que contiene imágenes etiquetadas de hojas de judía con tres clases: mancha angular de la hoja (`angular_leaf_spot`), roya de la judía (`bean_rust`) y hoja sana (`healthy`).

La ejecución de entrenamiento documentada es la denominada `baseline`, con 3 épocas y una tasa de aprendizaje de 0,0003. La precisión de validación reportada por el autor es de 0,985. No se documentan detalles sobre aumento de datos, función de pérdida, tamaño del lote ni composición exacta del conjunto de entrenamiento más allá del dataset de origen.

## Capacidades

- Clasificación de imágenes de hojas de judía en tres categorías: `angular_leaf_spot`, `bean_rust` y `healthy`.
- Inferencia de imagen a etiqueta mediante pipeline `image-classification`.
- Exportación en dos formatos: safetensors (para frameworks de Python como PyTorch o Transformers) y ONNX (para despliegue con ONNX Runtime).
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento ni de capacidades de visión general más allá de la clasificación entrenada.

## Casos de uso

- Docencia de transferencia de aprendizaje: el modelo sirve como ejemplo completo de ajuste fino de MobileNetV2 sobre un dataset pequeño, con una ejecución de entrenamiento reproducible (`baseline`, 3 épocas, lr 0,0003) que los estudiantes pueden replicar.
- Práctica de despliegue con ONNX Runtime: al incluir pesos en ONNX, permite demostrar el flujo de exportación y ejecución de un clasificador de imágenes en entornos ligeros o en el navegador.
- Ejercicios de evaluación de modelos: la precisión de validación de 0,985 sobre un único dataset permite discutir la diferencia entre métricas de validación y generalización real, dado que el autor advierte de que no se ha probado con fotos oscuras, borrosas, de otros cultivos o de otras regiones.
- Prototipado de interfaces de clasificación de imágenes: puede integrarse en una demo web o notebook para ilustrar el pipeline `image-classification` de Hugging Face.
- Comparación de arquitecturas ligeras: con 2,26 millones de parámetros, es un punto de referencia para comparar coste computacional y precisión frente a modelos mayores en ejercicios académicos.
- Estudio de sesgos de dataset: al estar entrenado con fotos bien iluminadas de un único dataset, sirve para analizar cómo la distribución de entrenamiento condiciona el rendimiento fuera de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es una precisión de validación de 0,985 sobre el dataset `AI-Lab-Makerere/beans`, sin comparativa con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precisión completa, dado que el modelo tiene 2.261.827 parámetros (aproximadamente 9 MB en float32) más el coste de activaciones para una imagen de 224×224.
- GPU recomendadas: cualquier GPU consumer es suficiente; el modelo cabe holgadamente en tarjetas como GTX 1650, RTX 3060 o RTX 4090, así como en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna y también en CPU.
- Opciones de despliegue: ONNX Runtime (formato ONNX incluido), PyTorch o Transformers (formato safetensors), y servidores de inferencia ligeros compatibles con ONNX.
- Latencia y throughput estimados: no disponible; no se documentan mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `robhp/leaf-classifier` | 2.261.827 | Imagen 224×224 | Precisión de validación 0,985 en `AI-Lab-Makerere/beans` | MIT | Hugging Face (safetensors y ONNX) |
| `google/mobilenet_v2_1.0_224` | ~3,5 millones (referencia de la base) | Imagen 224×224 | Clasificación ImageNet; no especializado en hojas | Apache 2.0 (según el modelo base) | Hugging Face / TensorFlow Hub |
| `AI-Lab-Makerere/beans` (dataset) | no aplica | Imágenes de hojas | Conjunto de entrenamiento y evaluación del modelo | no disponible | Hugging Face Datasets |

No se dispone de datos de benchmarks comparativos publicados para este modelo frente a alternativas especializadas en clasificación de enfermedades de hojas.

## Limitaciones y advertencias

- El autor indica explícitamente que es un modelo docente y que no debe usarse para decisiones reales sobre cultivos.
- Entrenado con fotos bien iluminadas de un único dataset; no se ha probado con fotos oscuras, borrosas, de otros cultivos ni de otras regiones.
- Riesgo de alucinación de clase: al ser un clasificador cerrado de tres clases, asignará siempre una de ellas aunque la imagen no corresponda a una hoja de judía.
- No hay información sobre sesgos demográficos, geográficos o de condiciones de captura más allá de la advertencia del autor.
- La licencia MIT permite uso comercial, pero el aviso del autor desaconseja su uso en producción agrícola.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación externa.
- No se documentan variantes cuantizadas ni métricas de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robhp/leaf-classifier
- Dataset de entrenamiento: https://huggingface.co/datasets/AI-Lab-Makerere/beans
- Modelo base: https://huggingface.co/google/mobilenet_v2_1.0_224
