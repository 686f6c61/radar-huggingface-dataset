# shadow-cann/hispark-modelzoo-swin-transformer

## Resumen

Swin-Transformer es una red neuronal de visión basada en arquitectura Transformer, publicada originalmente por Microsoft Research y redistribuida en este repositorio como espejo del catálogo de modelos de HiSilicon (HiSpark ModelZoo) para su despliegue sobre NPU de HiSilicon. El modelo resuelve el problema de coste computacional y de reutilización que presenta la aplicación directa del Transformer estándar a imágenes: en lugar de aplicar atención global sobre todos los parches, introduce bloques Swin con atención por ventanas desplazadas, lo que reduce drásticamente las interacciones entre regiones de la imagen y elimina información redundante.

La variante empaquetada aquí corresponde a Swin-Tiny con entrada de 224x224, 28,798 millones de parámetros y 9,567 GFLOPs, orientada a tareas de clasificación de imágenes. El repositorio incluye el modelo fuente en PyTorch (`swin_tiny_patch4_window7_224.pth`), exportaciones ONNX (`swin.onnx`, `swin_sim.onnx`) y modelos compilados `.om` para distintas plataformas HiSilicon (Hi3403V100 SVP_NNN, Hi3403V100 NNN y Hi3516CV610), en cuantización A8W8 y FP16. Su relevancia actual es acotada: se trata de un modelo de referencia para evaluación y aprendizaje sobre el ecosistema OpenHarmony/NPU de HiSilicon, no de un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer (Transformer jerárquico con atención por ventanas desplazadas) |
| Parametros totales | 28,798 M (28,798 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | A8W8 y FP16 (en los modelos compilados `.om`) |
| Idiomas soportados | zh (según metadatos del repositorio; el modelo procesa imágenes, no texto) |
| Licencia | no disponible en el repositorio; referencia a la licencia MIT del repositorio original de Microsoft |
| Formato de pesos | PyTorch (`.pth`), ONNX (`.onnx`) y modelo compilado HiSilicon (`.om`) |

## Arquitectura y entrenamiento

Swin-Transformer es un Transformer jerárquico para visión que sustituye la atención global por atención local dentro de ventanas (window attention) combinada con ventanas desplazadas (shifted windows) entre bloques consecutivos. Esta partición por ventanas limita las interacciones entre regiones de la imagen, reduce el coste computacional respecto a un ViT estándar y permite construir una jerarquía de representaciones multiescala mediante merging de parches. La variante incluida en este repositorio es Swin-Tiny con parche de 4x4, ventana de 7x7 y resolución de entrada 224x224.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens o imágenes vistas, ni sobre si se aplicó ajuste fino con RLHF/DPO (procedimiento no habitual en modelos de visión). Tampoco se documentan innovaciones adicionales más allá del propio bloque Swin. El modelo se distribuye como artefacto de inferencia ya entrenado, sin información de receta de entrenamiento en este repositorio.

## Capacidades

- Clasificación de imágenes a 224x224 (tarea principal declarada en los metadatos: "分类").
- Extracción de características visuales mediante representaciones jerárquicas multiescala.
- Inferencia optimizada sobre NPU de HiSilicon (Hi3403V100 SVP_NNN, Hi3403V100 NNN y Hi3516CV610) mediante modelos compilados `.om`.
- Ejecución en entornos OpenHarmony y Linux.
- Exportación a ONNX para integración en pipelines de inferencia alternativos.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales de texto.
- No se documentan capacidades multilingües más allá de la etiqueta `zh` en los metadatos del repositorio.

## Casos de uso

- Clasificación de imágenes en dispositivos embebidos con NPU HiSilicon: el modelo compilado `.om` en A8W8 permite ejecutar inferencia de clasificación a 224x224 sobre Hi3403V100 o Hi3516CV610 con bajo consumo, adecuado para cámaras inteligentes y dispositivos OpenHarmony.
- Evaluación y aprendizaje del flujo de despliegue HiSpark ModelZoo: el repositorio incluye el `.pth` original, el `.onnx` y los `.om` compilados, lo que permite reproducir el pipeline completo de conversión y comparar precisión entre FP16 y A8W8.
- Prototipado de pipelines de visión en Linux: la exportación ONNX (`swin.onnx`, `swin_sim.onnx`) permite integrar el modelo en runtimes como ONNX Runtime para validar resultados antes de compilar a NPU.
- Benchmarking de cuantización: al disponer de versiones FP16 y A8W8 del mismo modelo, sirve para medir la degradación de precisión introducida por la cuantización en tareas de clasificación.
- Base para fine-tuning en tareas de visión específicas: el checkpoint `swin_tiny_patch4_window7_224.pth` puede reutilizarse como inicialización para clasificación o detección en dominios concretos, aunque el repositorio no documenta recetas de ajuste.
- Docencia e investigación sobre arquitecturas de atención por ventanas: el modelo es una referencia compacta (28,8 M de parámetros) para estudiar el bloque Swin frente a ViT estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 28,798 M de parámetros, en FP16 el peso ocupa aproximadamente 57,6 MB y en A8W8 aproximadamente 28,8 MB, a lo que hay que sumar activaciones y buffers de inferencia.
- GPU recomendadas: no se documentan GPU de propósito general; el destino principal son NPU HiSilicon (Hi3403V100 SVP_NNN, Hi3403V100 NNN, Hi3516CV610).
- Cabe en GPU consumer: sí, por tamaño de parámetros (28,8 M) es un modelo pequeño que cabría en cualquier GPU consumer moderna, aunque no se proporcionan requisitos oficiales.
- Opciones de despliegue: modelos compilados `.om` para NPU HiSilicon; ONNX Runtime para los `.onnx`; PyTorch para el `.pth`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swin-Tiny (este repositorio) | 28,798 M | Imagen 224x224 | No disponible en el repo; referencia MIT del original | Hugging Face (espejo), HiSpark ModelZoo |
| ViT-Base (referencia) | ~86 M | Imagen 224x224 | MIT (original Google) | Amplia |
| ResNet-50 (referencia) | ~25,6 M | Imagen 224x224 | BSD/Apache (original) | Amplia |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer diferencias cuantitativas entre estas alternativas.

## Limitaciones y advertencias

- El modelo está declarado explícitamente "仅供学习" (solo para aprendizaje) en la model card; no se autoriza su uso en producción sin verificar la licencia aplicable.
- La licencia no está declarada en el repositorio; solo se enlaza la licencia MIT del repositorio original de Microsoft, por lo que conviene confirmar los términos antes de cualquier uso comercial.
- El repositorio es un espejo del catálogo de HiSilicon; la propiedad de los ficheros sigue el mapeo del portal, no la similitud de nombres.
- Es un modelo de visión: no procesa texto ni mantiene conversaciones; la etiqueta de idioma `zh` en los metadatos no implica capacidades lingüísticas.
- No se documentan sesgos, tasas de alucinación ni evaluación de robustez; al ser un clasificador de imágenes, el riesgo relevante es de clasificación errónea en dominios fuera de distribución.
- Los modelos `.om` están compilados para plataformas NPU concretas (Hi3403V100 y Hi3516CV610); no son portables a otras plataformas sin recompilación.
- No hay información sobre el dataset de entrenamiento ni sobre el rendimiento real en tareas de clasificación, lo que impide evaluar su idoneidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-swin-transformer
- Portal card (espejo): https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lcdfg3v8ts00
- Repositorio upstream (HiSpark ModelZoo): https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/classification/Swin-Transformer
- Licencia de referencia (Swin-Transformer original): https://github.com/microsoft/Swin-Transformer/blob/main/LICENSE
