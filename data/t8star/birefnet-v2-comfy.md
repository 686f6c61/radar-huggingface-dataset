# t8star/Birefnet-V2-Comfy

## Resumen

BiRefNet V2 es un modelo de segmentación de imagen orientado a la eliminación de fondo y la extracción de primer plano (foreground segmentation). Desarrollado originalmente por ZhengPeng7, se distribuye aquí como un repositorio espejo mantenido por el usuario t8star, empaquetado específicamente para su uso con nodos de ComfyUI. El repositorio aglutina los pesos oficiales del autor, los pesos empaquetados por Comfy-Org y los checkpoints de entrenamiento publicados en el Model Zoo del proyecto original.

El modelo resuelve el problema de separar un sujeto (persona, objeto, animal) del fondo con alta precisión en los bordes, algo crítico en flujos de trabajo de edición de imagen, generación con difusión y composición. La familia BiRefNet V2 ofrece variantes especializadas según el tipo de tarea: DIS5K para segmentación dicotómica de alta calidad, COD para objetos camuflados, HRSOD para objetivos salientes en alta resolución, y una variante Lite para previsualización rápida.

Este repositorio concreto no contiene pesos nuevos ni un modelo entrenado por t8star: es una distribución de conveniencia que reúne distintos checkpoints bajo una estructura de directorios pensada para integrarse en ComfyUI. La relevancia actual radica en su utilidad práctica como componente de segmentación dentro de pipelines de generación y edición de imagen, y en la disponibilidad de variantes que cubren desde inferencia ligera hasta modelos de 7B parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentación de imagen basado en BiRefNet V2; se desconoce el backbone exacto en la información proporcionada) |
| Parametros totales | no disponible (existe una variante de 7B en el Model Zoo del autor; el resto de tamaños no se detalla) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | BF16 (versión Comfy-Org); el resto sin especificar |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | DINOv3 (license_name: dinov3), con enlace a LICENSE-DINOv3.md |
| Formato de pesos | safetensors (versiones author y comfy) y checkpoints PyTorch (release) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de su pertenencia a la familia BiRefNet V2, un linaje de modelos de segmentación de imagen. El repositorio distribuye tres conjuntos de pesos: los cuatro safetensors originales del autor (DIS5K, COD, HRSOD y Lite DIS5K), cuatro safetensors en BF16 empaquetados por Comfy-Org, y nueve checkpoints PyTorch del Model Zoo del autor que incluyen las variantes DIS5K S+, B, L, H+ y 7B, además de COD y HRSOD.

No se proporcionan en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o ajuste por preferencias (poco habituales en segmentación). La existencia de variantes especializadas (COD para objetos camuflados, HRSOD para alta resolución) sugiere entrenamiento específico por dominio. El tamaño del repositorio es de 22,5 GB, coherente con la inclusión de checkpoints de 7B junto al resto de variantes.

## Capacidades

- Segmentación de primer plano y eliminación de fondo en imágenes.
- Segmentación dicotómica de alta calidad mediante la variante DIS5K.
- Detección de objetos camuflados mediante la variante COD.
- Segmentación de objetivos salientes en alta resolución mediante HRSOD.
- Previsualización rápida con la variante Lite.
- Integración nativa con ComfyUI mediante nodos dedicados (Comfyui-Birefnet-V2-T8).
- Generación de máscaras de segmentación utilizables en pipelines de edición e imagen generativa.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa ni procesamiento de texto o audio (no aplica).

## Casos de uso

- Eliminación de fondo en producción fotográfica: usar la variante DIS5K para recortar sujetos con bordes finos (pelo, pelaje, transparencias) y generar PNG con canal alfa para catálogos de e-commerce.
- Composición en pipelines de difusión: integrar el nodo de ComfyUI antes o después de un modelo de generación para enmascarar regiones y aplicar inpainting o outpainting solo sobre el fondo.
- Segmentación de objetos camuflados en imagen científica o de vigilancia: emplear la variante COD cuando el sujeto se confunde con el entorno y los modelos genéricos fallan.
- Procesado de imágenes de alta resolución: usar HRSOD para recortar objetivos salientes en fotografías de gran tamaño sin perder detalle en los bordes.
- Previsualización interactiva en estudio: cargar la variante Lite para iterar rápidamente sobre máscaras antes de lanzar el modelo completo, reduciendo el coste de GPU en la fase de ajuste.
- Automatización de lotes en ComfyUI: encadenar el nodo de segmentación con otros nodos para procesar carpetas de imágenes y generar máscaras de forma desatendida.
- Extracción de primer plano para realidad aumentada o vídeo: generar máscaras por fotograma y componer sobre nuevos fondos en tiempo de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; la model card indica que el consumo depende de la resolución de entrada y de la precisión. La variante de 7B pesa aproximadamente 13,5 GB en disco.
- GPU recomendadas: no especificadas en la información disponible. Por el tamaño de la variante 7B, se requerirían GPUs con memoria suficiente para alojar los pesos más las activaciones a la resolución de trabajo.
- ¿Cabe en GPU de consumo? La variante Lite está pensada para previsualización rápida y es la candidata más probable para GPUs de consumo; el resto de variantes, y en particular la de 7B, probablemente no quepan en GPUs de gama media sin cuantización adicional (no documentada).
- Opciones de despliegue: ComfyUI mediante el nodo Comfyui-Birefnet-V2-T8; descarga de pesos con `hf download`; checkpoints PyTorch para uso directo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BiRefNet V2 (este repo) | no disponible (variante 7B en Model Zoo) | no aplica | no disponible | DINOv3 | Hugging Face (espejo de t8star) |
| BiRefNet V1 | no disponible | no aplica | no disponible | no disponible | Hugging Face (ZhengPeng7) |
| Otros modelos de eliminación de fondo | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativos en la información proporcionada para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Este repositorio es un espejo de conveniencia: no contiene un modelo entrenado por t8star ni aporta mejoras sobre los pesos originales del autor.
- La licencia DINOv3 puede imponer restricciones al uso comercial; es imprescindible revisar LICENSE-DINOv3.md antes de desplegar en producción.
- No se documentan sesgos específicos, pero como modelo de segmentación puede fallar en dominios poco representados en sus datos de entrenamiento (objetos raros, iluminación extrema, fondos complejos).
- Riesgo de máscaras imprecisas en bordes con transparencias o movimiento; conviene validar con la variante adecuada (COD, HRSOD, DIS5K) según el caso.
- El tamaño del repositorio (22,5 GB) implica descargas pesadas; se recomienda bajar solo la variante necesaria.
- La información sobre arquitectura, parámetros y requisitos de hardware es escasa; no se deben asumir cifras no publicadas.
- No aplica soporte multilingüe ni de texto; es exclusivamente un modelo de imagen.

## Enlaces

- Hugging Face del repositorio: https://huggingface.co/t8star/Birefnet-V2-Comfy
- Repositorio original BiRefNet V2: https://github.com/ZhengPeng7/BiRefNet-V2
- Nodo ComfyUI de T8: https://github.com/T8mars/Comfyui-Birefnet-V2-T8
- Pesos DIS5K: https://huggingface.co/ZhengPeng7/BiRefNet-V2-DIS5K
- Pesos COD: https://huggingface.co/ZhengPeng7/BiRefNet-V2-COD
- Pesos HRSOD: https://huggingface.co/ZhengPeng7/BiRefNet-V2-HRSOD
- Pesos Lite DIS5K: https://huggingface.co/ZhengPeng7/BiRefNet-V2_lite-DIS5K
- Pesos empaquetados por Comfy-Org: https://huggingface.co/Comfy-Org/BiRefNet-v2
- Licencia DINOv3: https://huggingface.co/t8star/Birefnet-V2-Comfy/blob/main/LICENSE-DINOv3.md
