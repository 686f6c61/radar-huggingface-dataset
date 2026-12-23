# tysirai/DINOv2-ViT-L

## Resumen

`tysirai/DINOv2-ViT-L` es un modelo de extracción de características visuales publicado por TysirAI como modelo "hosted" para la tarea `medical/retina/embedding`. No se trata de un modelo entrenado desde cero para retina, sino de un envoltorio (grafo de inferencia) sobre el checkpoint ViT-L/14 de DINOv2 de Meta AI, entrenado de forma auto-supervisada sobre el dataset LVD-142M de imágenes naturales. El modelo recibe un lote de imágenes y devuelve un tensor de características de dimensión 1.024 por imagen, correspondiente al token de clase tras la última normalización.

Su relevancia es metodológica: la propia model card lo describe como una línea base que no ha visto ninguna imagen de retina, pensada para cuantificar cuánto aporta el preentrenamiento específico en retina de otros codificadores del mismo catálogo. Es, por tanto, una referencia de comparación más que un modelo clínico. Los pesos no se copian en el repositorio: el grafo carga el checkpoint original de `timm/vit_large_patch14_dinov2.lvd142m` en un commit fijado, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/14), patch size 14, DINOv2 |
| Parametros totales | no disponible en la ficha (ViT-L de DINOv2, del orden de 3,0 x 10^8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada de imagen 224 x 224 con interpolación desde 518 x 518 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no publicos |
| Formato de pesos | safetensors (cargados desde el repositorio externo de timm) |

## Arquitectura y entrenamiento

El modelo es un ViT-L/14 de la familia DINOv2 (Oquab et al., TMLR 2024), entrenado de forma auto-supervisada sobre LVD-142M, un conjunto de 142 millones de imágenes naturales curado por Meta AI. No hay fine-tuning supervisado ni RLHF: el objetivo de entrenamiento es la combinación de pérdidas de destilación auto-supervisada características de DINOv2 (DINO + iBOT + pérdida de dispersión de características).

El envoltorio de TysirAI no modifica los pesos. En cada llamada, `timm` interpola dinámicamente (`dynamic_img_size`) la incrustación posicional de 518 x 518 al tamaño de entrada de 224 x 224, y la salida `features` es el token de clase tras la última normalización, con 1.024 dimensiones. La model card reporta una fidelidad de 0,0e+00 frente al checkpoint original de `timm` con el mismo transform, medida sobre 8 imágenes sintéticas de 256 x 320; la tabla de fidelidad fija `atol = 0.001` y `rtol = 0` para `features`.

## Capacidades

- Extracción de embeddings visuales: entrada `images` (tipo `image`), salida `features` de forma `Tensor(B, F)` con F = 1.024.
- Representaciones de propósito general para imágenes naturales, útiles como base congelada para clasificación lineal, recuperación por similitud y clustering.
- Procesamiento por lotes (`B` imágenes por llamada).
- No incluye cabeza de clasificación, segmentación ni detección: solo características.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Línea base en evaluación de codificadores de retina: usar este modelo como referencia "sin exposición a retina" y comparar sus embeddings con los de codificadores preentrenados en retina sobre el mismo conjunto de imágenes de fondo de ojo, midiendo la ganancia en tareas descendentes.
- Recuperación de imágenes médicas por similitud: indexar los vectores de 1.024 dimensiones en un motor vectorial (FAISS, pgvector) para búsqueda de casos visualmente parecidos en un archivo histórico.
- Clustering no supervisado de imágenes de fondo de ojo: agrupar estudios por similitud de representación para explorar subpoblaciones antes de etiquetar.
- Clasificación lineal con pocas etiquetas: entrenar una regresión logística sobre los embeddings congelados para tareas auxiliares de control de calidad (por ejemplo, detectar imágenes desenfocadas o mal encuadradas).
- Detección de deriva de dominio en pipelines de datos: comparar la distribución de embeddings de imágenes nuevas frente a una referencia para detectar cambios de equipo o de protocolo de captura.
- Validación de infraestructura de inferencia: al ser un envoltorio determinista con fidelidad verificada frente al checkpoint de `timm`, sirve para comprobar que el pipeline de carga de pesos y preprocesado reproduce resultados conocidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es la fidelidad numérica frente al checkpoint original de `timm` (diferencia de 0,0e+00 en 8 imágenes sintéticas de 256 x 320, con `atol = 0.001` y `rtol = 0`).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: del orden de 1,2 GB para pesos (ViT-L de DINOv2, ~3 x 10^8 parámetros) más activaciones; en fp16/bf16, aproximadamente la mitad.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para lotes pequeños; A100, H100 o L40S para lotes grandes y extracción masiva.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060 12 GB, RTX 4070, RTX 4090, con margen amplio para lotes moderados.
- Opciones de despliegue: el paquete `tysirai` (`tysirai.load("hf://tysirai/DINOv2-ViT-L@v1")`) es la vía documentada; al cargar pesos de `timm`, también es posible servir el checkpoint original con `timm` + PyTorch, TorchScript o exportación a ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/DINOv2-ViT-L | no disponible en la ficha (ViT-L) | Imagen 224 x 224 (interpolada desde 518 x 518) | Embeddings de retina (línea base sin retina) | Apache-2.0 | Hugging Face, vía `tysirai` |
| timm/vit_large_patch14_dinov2.lvd142m | ViT-L/14 | Imagen, `dynamic_img_size` | Embeddings visuales generales | Apache-2.0 | Hugging Face (checkpoint de origen) |
| DINOv2 ViT-B/14 | ViT-B/14 | Imagen | Embeddings visuales generales | Apache-2.0 | Hugging Face / `facebookresearch/dinov2` |
| DINOv2 ViT-g/14 | ViT-g/14 | Imagen | Embeddings visuales generales | Apache-2.0 | Hugging Face / `facebookresearch/dinov2` |

## Limitaciones y advertencias

- Uso exclusivamente de investigación; la model card indica explícitamente que no es apta para diagnóstico.
- No ha visto imágenes de retina durante el preentrenamiento: su rendimiento en tareas clínicas de retina será inferior al de codificadores preentrenados en ese dominio.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de interpretar los embeddings como si tuvieran significado clínico; son representaciones genéricas de imagen natural.
- Los datos de entrenamiento (LVD-142M) no son públicos, por lo que no se puede auditar su composición ni sus sesgos.
- Sin cabeza de clasificación ni calibración: cualquier uso predictivo requiere entrenar una cabeza supervisada y validarla.
- La licencia Apache-2.0 cubre código y pesos, pero no los datos de entrenamiento, cuyo estatus es "not public".
- Los pesos no residen en el repositorio: la inferencia depende de la disponibilidad del checkpoint de `timm` en el commit fijado.
- El repositorio figura con 0 descargas y 0 likes y tamaño 0.0 GB, lo que refleja que solo contiene el grafo y la tarjeta, no los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L
- Checkpoint de origen (timm): https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Commit fijado de los pesos: https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m/resolve/4741e1cafbf45415e77074bb0cb42dba76c8684a/model.safetensors
- Código original de DINOv2: https://github.com/facebookresearch/dinov2
- Paper: Oquab et al., DINOv2: Learning Robust Visual Features without Supervision, TMLR 2024
