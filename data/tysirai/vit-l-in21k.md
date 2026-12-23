# tysirai/ViT-L-IN21k

## Resumen

`tysirai/ViT-L-IN21k` es un modelo de extracción de características visuales publicado por TysirAI en Hugging Face, empaquetado como modelo "hosted" bajo la librería `tysirai` con la tarea declarada `medical/retina/embedding`. No es un modelo entrenado desde cero: es un envoltorio (wrapper) sobre el checkpoint supervisado de Vision Transformer ViT-L/16 de `timm` (`vit_large_patch16_224.augreg_in21k_ft_in1k`), entrenado con AugReg sobre ImageNet-21k y afinado después en ImageNet-1k, al que se le ha eliminado la cabeza clasificadora para exponer únicamente el vector de características de 1.024 dimensiones (token de clase tras la última normalización).

Su relevancia es metodológica: el autor lo presenta explícitamente como línea base ("baseline") que no ha visto ninguna imagen de retina, pensada para medir cuánto aporta el preentrenamiento específico en retina de otros encoders del mismo catálogo. La inferencia se realiza cargando los pesos externos desde el repositorio de `timm` en el commit `0930ab3308b84cb2ae091a4a80703c459412a4c7`, sin copiar los pesos al repositorio propio (tamaño del repo: 0,0 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16, patch 16, resolución 224) |
| Parametros totales | no disponible (el checkpoint de referencia ViT-L/16 de timm ronda los 300 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen, sin ventana de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento sujetos a los terminos de acceso de ImageNet |
| Formato de pesos | safetensors (referenciados externamente desde `timm/vit_large_patch16_224.augreg_in21k_ft_in1k`) |

## Arquitectura y entrenamiento

El modelo subyacente es un Vision Transformer grande con parches de 16x16 y resolución de entrada de 224x224 (ViT-L/16). La arquitectura sigue el diseño original de ViT: división de la imagen en parches, proyección lineal, encoder de transformer con atención completa y token de clase `[CLS]` como agregador global. En esta ficha se elimina la cabeza de clasificación de ImageNet y se devuelve el token de clase tras la última capa de normalización, un tensor de forma `(B, 1024)`.

El entrenamiento corresponde al pipeline de AugReg descrito por Steiner et al. ("How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers", TMLR 2022): preentrenamiento supervisado en ImageNet-21k con aumentos de datos y regularización, seguido de ajuste fino en ImageNet-1k. No hay información sobre RLHF, DPO ni entrenamiento adicional en imágenes de retina. La fidelidad declarada frente al checkpoint original de `timm` (con `pretrained=True` y la misma transformación) es de 0,0e+00 sobre 8 imágenes sintéticas de 256x320, con tolerancias de comparación `atol=0.001` y `rtol=0` para la salida `features`.

## Capacidades

- Extracción de embeddings visuales de 1.024 dimensiones por imagen (token de clase tras la última normalización).
- Procesamiento de imágenes naturales en color, con la transformación estándar de ViT-L/16 a 224x224.
- Uso como backbone congelado para tareas descendentes: clasificación, recuperación por similitud, clustering y búsqueda de imágenes.
- Interfaz mínima: entrada `images` de tipo imagen, salida `features` de tipo `Tensor(B, F)`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye cabeza de clasificación ni etiquetas de salida: solo características.
- Carga mediante `tysirai.load("hf://tysirai/ViT-L-IN21k@v1")`.

## Casos de uso

- Línea base en investigación de retina: el modelo permite cuantificar el delta de rendimiento que aportan encoders preentrenados específicamente en imágenes de fondo de ojo, al no haber visto nunca una imagen de retina.
- Recuperación de imágenes por similitud: los embeddings de 1.024 dimensiones sirven para construir índices vectoriales (FAISS, Milvus) y buscar imágenes visualmente parecidas en un corpus, por ejemplo para duplicados o curaduría de datasets.
- Clustering no supervisado de imágenes: agrupar un conjunto de imágenes naturales o clínicas por similitud de características antes de etiquetarlas manualmente.
- Extracción de características para clasificadores lineales: entrenar una regresión logística o un MLP ligero sobre los embeddings congelados para tareas de clasificación con pocas etiquetas.
- Evaluación de pipelines de embeddings: servir como referencia reproducible (fidelidad 0,0e+00 frente a `timm`) para validar que una infraestructura de extracción de características produce salidas correctas.
- Detección de deriva o calidad de datos: comparar la distribución de embeddings de un lote nuevo frente a la de referencia para detectar imágenes fuera de dominio.
- Prototipado rápido de búsqueda visual: integrar el modelo en una demo que indexe un catálogo de imágenes y devuelva los vecinos más cercanos en tiempo de consulta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la fidelidad numérica frente al checkpoint original de `timm` (diferencia 0,0e+00 sobre 8 imágenes sintéticas de 256x320, con `atol=0.001` y `rtol=0`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Para un ViT-L/16 en fp32 se puede esperar del orden de 1,2 GB de pesos más activaciones; en fp16/bf16 aproximadamente la mitad. Estas cifras son estimaciones generales de la arquitectura, no datos publicados por el autor.
- GPU recomendadas: no disponible. Por tamaño, el modelo es apto para GPU de consumo con al menos 4-8 GB de VRAM en precisión reducida, y para A100/H100 en despliegues por lotes.
- Cabe en GPU de consumo: previsiblemente sí (gama RTX 3060 en adelante), aunque el dato no está confirmado en la información disponible.
- Opciones de despliegue: la interfaz documentada es la librería `tysirai` (`tysirai.load("hf://tysirai/ViT-L-IN21k@v1")`). Al cargar pesos externos de `timm`, también sería posible usar `timm` directamente con `vit_large_patch16_224.augreg_in21k_ft_in1k` y descartar la cabeza; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/ViT-L-IN21k | no disponible (ViT-L/16) | imagen 224x224, salida 1.024 dims | sin benchmarks publicados; fidelidad 0,0e+00 frente a timm | Apache-2.0 | Hugging Face (wrapper sobre timm) |
| timm/vit_large_patch16_224.augreg_in21k_ft_in1k | no disponible (ViT-L/16) | imagen 224x224, clasificación ImageNet-1k | checkpoint original de referencia | Apache-2.0 | Hugging Face (timm) |
| Otros encoders de retina del catálogo TysirAI | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

La comparación directa más relevante es con el checkpoint original de `timm`: este modelo es funcionalmente idéntico salvo por la eliminación de la cabeza clasificadora y la exposición del token de clase como vector de características.

## Limitaciones y advertencias

- Uso exclusivamente de investigación; el autor indica explícitamente que no es apto para diagnóstico.
- Sesgos conocidos: no disponible. Al estar entrenado en ImageNet-21k/1k (imágenes naturales), hereda los sesgos de dominio de ese dataset y no está adaptado a imágenes médicas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden no ser informativos para dominios muy alejados de ImageNet (por ejemplo, retina), que es precisamente el propósito de esta línea base.
- Limitaciones de contexto o idioma: no aplica; es un modelo de visión sin entrada de texto.
- Restricciones de licencia: código y pesos bajo Apache-2.0, pero los datos de entrenamiento están sujetos a los términos de acceso de ImageNet, lo que puede condicionar el uso comercial derivado.
- Los pesos no se copian en el repositorio: la carga depende de la disponibilidad del repositorio externo de `timm` en el commit `0930ab3308b84cb2ae091a4a80703c459412a4c7`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- La salida es un vector de características sin normalización L2 documentada; para búsqueda por similitud conviene normalizar explícitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ViT-L-IN21k
- Checkpoint original de timm: https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k
- Pesos originales (safetensors): https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k/resolve/0930ab3308b84cb2ae091a4a80703c459412a4c7/model.safetensors
- Código original de Vision Transformer: https://github.com/google-research/vision_transformer
- Paper de referencia: Steiner et al., "How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers", TMLR 2022
