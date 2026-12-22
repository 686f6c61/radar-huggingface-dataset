# ZhengPeng7/BiRefNet-V2_lite-DIS5K

## Resumen

BiRefNet-V2_lite-DIS5K es un modelo de segmentación de imágenes de primer plano para la tarea de segmentación dicotómica de imágenes (DIS, *Dichotomous Image Segmentation*), desarrollado por ZhengPeng7 como parte del trabajo "BiRefNet-V2: Rethinking Bilateral Reference for High-Resolution Dichotomous Image Segmentation" (arXiv:2611.11272). Resuelve el problema de extraer máscaras de alta calidad de objetos con contornos muy finos y estructuras complejas, un caso habitual en eliminación de fondos y generación de máscaras.

El checkpoint utiliza un backbone DINOv3-S+ (`timm/vit_small_plus_patch16_dinov3.lvd1689m`) y se ha entrenado sobre el conjunto DIS5K-TR. Con 35,39 millones de parámetros y un repositorio de 0,4 GB, es la variante "lite" de la familia BiRefNet-V2, pensada para inferencia rápida y despliegue ligero manteniendo métricas competitivas en DIS-TE1 a DIS-TE4 y DIS-VD.

Su relevancia actual radica en que combina soporte nativo en `transformers`, exportación ONNX y compatibilidad con `transformers.js` y ComfyUI (desde la versión v0.48.0), lo que permite integrarlo tanto en servidores como en navegador o en flujos de edición de imagen sin infraestructura pesada. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiRefNet-V2 (segmentación de imagen con backbone ViT DINOv3-S+, `vit_small_plus_patch16_dinov3.lvd1689m`) |
| Parametros totales | 35.393.527 (35,39 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors y ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de imagen, sin entrada de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

BiRefNet-V2 es una red de segmentación de imagen que emplea un backbone Vision Transformer DINOv3-S+ (`vit_small_plus_patch16_dinov3.lvd1689m`, de `timm`) junto con el mecanismo de referencia bilateral que da nombre a la familia BiRefNet. El modelo produce una máscara binaria de alta resolución del objeto de interés, orientada a contornos finos y estructuras complejas propias de la segmentación dicotómica.

El checkpoint está entrenado sobre DIS5K-TR (conjunto de entrenamiento de DIS5K) y corresponde a la fila de evaluación `scale_dinov3_splus_fulltest_3--epoch_36` de los registros publicados con el checkpoint. No se detallan en la información disponible el número exacto de tokens/imágenes vistas, la composición completa del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables a un modelo de segmentación). Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Segmentación dicotómica de imágenes (DIS): extracción de máscaras de primer plano con contornos finos.
- Eliminación de fondo (*background removal*) y generación de máscaras (*mask generation*).
- Detección de objetos camuflados (COD) y detección de objetos salientes (SOD), según las etiquetas del modelo.
- Pipeline de `transformers` con `pipeline_tag: image-segmentation`.
- Exportación ONNX y soporte en `transformers.js` para inferencia en navegador.
- Integración nativa en ComfyUI desde la versión v0.48.0.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Eliminación de fondo en herramientas de edición de imagen: el modelo genera una máscara binaria del objeto principal que se puede aplicar como canal alfa; su entrenamiento en DIS5K lo hace adecuado para recortes con bordes finos (pelo, ramas, tejidos).
- Comercio electrónico y catálogos de producto: procesado por lotes de fotos de producto para obtener fondos transparentes o uniformes, aprovechando el tamaño reducido (35,39 M de parámetros) para ejecutar en CPU o GPU modesta.
- Procesado en el navegador con `transformers.js`: al disponer de exportación ONNX, se puede ejecutar la segmentación del lado del cliente en una web de edición sin enviar imágenes a un servidor.
- Flujos de trabajo en ComfyUI: nodo nativo de eliminación de fondo para pipelines de generación y posprocesado de imagen.
- Segmentación de objetos camuflados en imagen aérea o natural: útil en tareas de detección donde el objeto comparte color y textura con el fondo, gracias a las métricas reportadas en DIS-TE.
- Generación de máscaras para entrenamiento de otros modelos: producción masiva de máscaras de alta calidad a partir de imágenes sin etiquetar, usando el checkpoint como anotador automático.
- Investigación en segmentación de alta resolución: punto de partida reproducible (licencia MIT, pesos abiertos) para comparar variantes de backbone o de función de pérdida.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre los conjuntos de test de DIS5K. En todas las métricas, mayor es mejor excepto MAE y HCE.

| Test set | max F | weighted F | MAE | S-measure | mean E | HCE |
|---|---|---|---|---|---|---|
| DIS-TE1 | 0,877 | 0,842 | 0,032 | 0,899 | 0,923 | 107 |
| DIS-TE2 | 0,919 | 0,889 | 0,028 | 0,919 | 0,950 | 253 |
| DIS-TE3 | 0,929 | 0,898 | 0,028 | 0,922 | 0,955 | 516 |
| DIS-TE4 | 0,918 | 0,881 | 0,035 | 0,911 | 0,946 | 2290 |
| DIS-VD | 0,907 | 0,875 | 0,031 | 0,913 | 0,942 | 818 |

No se han publicado en la información disponible resultados comparativos con otros modelos (por ejemplo, BiRefNet v1 u otras variantes de la familia) ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 35,39 M de parámetros en precisión completa el peso ocupa aproximadamente 140 MB, por lo que el consumo en inferencia será bajo (del orden de cientos de MB a 1-2 GB según resolución de entrada y batch).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU con al menos 2 GB de VRAM es suficiente, incluidas RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna; también es viable en CPU para imágenes individuales.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime, `transformers.js` (navegador) y ComfyUI (soporte nativo desde v0.48.0). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de segmentación).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiRefNet-V2_lite-DIS5K | 35,39 M | no disponible | max F 0,877-0,929 en DIS-TE1..4; MAE 0,028-0,035 | MIT | Hugging Face, ONNX, transformers.js, ComfyUI |
| BiRefNet (v1) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Otras variantes de BiRefNet-V2 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de modelos comparables (parámetros, contexto o métricas) para construir una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre DIS5K, el rendimiento puede degradarse en dominios muy distintos (imágenes médicas, satelitales no representadas en el conjunto).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero el modelo puede producir máscaras incorrectas en objetos con baja separación respecto al fondo o con oclusiones severas; el HCE elevado en DIS-TE4 (2290) indica más errores en escenas complejas.
- Limitaciones de contexto o idioma: no aplicable (modelo de imagen sin entrada de texto); la resolución de entrada y el tamaño de la máscara de salida no se detallan.
- Restricciones de licencia: el modelo se publica bajo MIT, pero el conjunto de datos DIS5K tiene términos de uso no comerciales y prohíbe la redistribución; conviene revisar si el uso comercial del modelo entrenado con esos datos plantea restricciones adicionales.
- Caveats para producción: los resultados de benchmarks son declarados por el autor y no están verificados; el checkpoint es la variante "lite", por lo que otras variantes de la familia pueden ofrecer mayor precisión a costa de más cómputo.

## Enlaces

- Hugging Face: https://huggingface.co/ZhengPeng7/BiRefNet-V2_lite-DIS5K
- Repositorio GitHub BiRefNet-V2: https://github.com/ZhengPeng7/BiRefNet-V2
- Paper BiRefNet-V2 (arXiv:2611.11272): https://arxiv.org/pdf/2611.11272
- Paper DIS5K (ECCV 2022, arXiv:2203.03041): https://arxiv.org/abs/2203.03041
- Página del dataset DIS5K: https://xuebinqin.github.io/dis/index.html
- Términos de uso de DIS5K: https://github.com/xuebinqin/DIS/blob/main/DIS5K-Dataset-Terms-of-Use.pdf
- Demo online (Hugging Face Spaces): https://huggingface.co/spaces/ZhengPeng7/BiRefNet_demo
- Documentación ComfyUI (eliminación de fondo BiRefNet-V2): https://docs.comfy.org/tutorials/utility/remove-background-birefnet-v2
- Backbone DINOv3: https://github.com/facebookresearch/dinov3
