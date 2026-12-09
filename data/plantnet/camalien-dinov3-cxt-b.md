# PlantNet/Camalien-DINOv3-CXT-B

## Resumen

Camalien-DINOv3-CXT-B es un modelo de visión por computador desarrollado por PlantNet (el equipo detrás de la aplicación de identificación de plantas Pl@ntNet) para la identificación multietiqueta de especies vegetales en imágenes de carretera. Se trata de un modelo especializado, no de un modelo generativo de lenguaje: su tarea es clasificar qué especies aparecen en una imagen de vegetación viaria, incluyendo la detección de especies invasoras.

El modelo se construye sobre DINOv3, la familia de modelos de visión auto-supervisados de Meta, según indica su nombre y su licencia (dinov3-license). El sufijo "CXT-B" sugiere una variante de tamaño base con contexto extendido, aunque la model card no detalla la arquitectura interna ni el número de parámetros. El repositorio ocupa 2,7 GB, un tamaño coherente con pesos de un backbone de visión de escala media.

Es relevante por su nicho concreto: la monitorización de vegetación en márgenes de carretera y la detección temprana de especies invasoras, un caso de uso con aplicación directa en gestión de infraestructuras y conservación. La información pública disponible es muy limitada: la model card solo contiene metadatos de licencia y etiquetas, sin especificaciones técnicas, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en DINOv3 (vision transformer auto-supervisado); detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen; las etiquetas de especie no se documentan por idioma) |
| Licencia | dinov3-license (licencia de Meta para DINOv3; uso comercial sujeto a sus términos) |
| Formato de pesos | no disponible (repo de 2,7 GB; presumiblemente safetensors, sin confirmar) |

## Arquitectura y entrenamiento

La model card no proporciona información sobre la arquitectura interna más allá de la referencia a DINOv3 en el nombre del modelo. DINOv3 es una familia de vision transformers entrenados de forma auto-supervisada por Meta, conocidos por producir representaciones visuales de propósito general que se adaptan bien a tareas downstream mediante fine-tuning o cabezas de clasificación. En este caso, el modelo parece ser un fine-tuning de un backbone DINOv3 para una tarea de clasificación multietiqueta sobre imágenes de carretera.

No se dispone de datos sobre el volumen de entrenamiento, la composición del dataset, el número de especies cubiertas, si hubo aumento de datos o si se aplicaron técnicas de balanceo para clases raras (relevante en detección de invasoras). Tampoco se documentan innovaciones técnicas específicas más allá de las propias de DINOv3.

## Capacidades

- Clasificación multietiqueta de especies vegetales: una misma imagen puede contener varias especies y el modelo devuelve etiquetas múltiples.
- Identificación sobre imágenes de carretera (roadside imagery): dominio visual específico de vegetación viaria.
- Detección de especies invasoras: una de las etiquetas declaradas del modelo.
- Extracción de características visuales: al derivar de DINOv3, es plausible su uso como backbone para tareas relacionadas, aunque no está documentado.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no aplica; las etiquetas de especie no se documentan en ningún idioma concreto.

## Casos de uso

- Monitorización de márgenes de carretera: procesar imágenes de cámaras de tráfico o vehículos de inspección para inventariar la vegetación presente y detectar cambios estacionales o colonizaciones.
- Detección temprana de especies invasoras: analizar imágenes de rutas de inspección para alertar de la presencia de especies exóticas antes de que se expandan, gracias a la naturaleza multietiqueta del modelo.
- Gestión de desbroce y mantenimiento viario: clasificar tramos de carretera según la vegetación detectada para priorizar labores de mantenimiento.
- Inventario de biodiversidad en infraestructuras lineales: construir registros georreferenciados de especies a partir de imágenes capturadas por flotas de vehículos.
- Investigación en ecología de carreteras: analizar grandes volúmenes de imágenes para estudiar la distribución de especies en corredores viarios.
- Validación de datos de ciencia ciudadana: usar el modelo como clasificador auxiliar para verificar o priorizar observaciones de Pl@ntNet en entornos viarios.
- Preprocesado en pipelines de visión: emplear las representaciones del backbone DINOv3 como extractor de características para tareas de segmentación o detección posteriores, si el formato de pesos lo permite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; un backbone de visión de escala base con pesos en el rango de los 2,7 GB del repo requiere del orden de 3-6 GB en FP16, pero es una estimación no confirmada.
- GPU recomendadas: no documentadas; por tamaño, una GPU consumer moderna (RTX 3060 en adelante) podría ser suficiente, sin confirmación del autor.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repo, pero no verificado.
- Opciones de despliegue: no documentadas; al ser un modelo de visión, sería desplegable con PyTorch/TorchScript o exportable a ONNX, sin instrucciones del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa. Como referencias de categoría:

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Camalien-DINOv3-CXT-B | Clasificación multietiqueta de flora viaria | no disponible | no aplica | dinov3-license | Hugging Face (36 descargas) |
| DINOv3 (Meta) | Backbone visual auto-supervisado | múltiples tamaños | no aplica | dinov3-license | Hugging Face / Meta |
| Pl@ntNet (API) | Identificación de plantas | no disponible | no aplica | servicio propietario | API y apps |

La comparación con Pl@ntNet como servicio no es directa: este modelo es un componente especializado en imágenes de carretera, mientras que Pl@ntNet es una plataforma de identificación generalista.

## Limitaciones y advertencias

- Documentación mínima: la model card no incluye arquitectura, datos de entrenamiento, métricas ni instrucciones de uso; evaluar su calidad en producción requiere pruebas propias.
- Dominio restringido: entrenado para imágenes de carretera; su rendimiento fuera de ese dominio (fotos de jardín, herbario, macro) es desconocido.
- Riesgo de sesgo geográfico y florístico: sin datos sobre la procedencia de las imágenes de entrenamiento, no se puede saber qué regiones o floras cubre.
- Alucinación en sentido clasificatorio: como todo clasificador, puede asignar especies plausibles pero incorrectas, especialmente en imágenes de baja calidad o especies visualmente similares; no debe usarse como única fuente en decisiones de gestión sin revisión humana.
- Licencia: la dinov3-license de Meta impone condiciones adicionales al uso comercial; es imprescindible revisar sus términos antes de desplegar el modelo en productos.
- Idiomas: no aplica, pero las etiquetas de salida no están documentadas y podrían estar solo en una lengua.
- Madurez: 36 descargas y 2 likes indican un modelo recién publicado y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PlantNet/Camalien-DINOv3-CXT-B
- Licencia DINOv3: https://ai.meta.com/resources/models-and-libraries/dinov3-license/
- Pl@ntNet: https://plantnet.org/
- Pl@ntNet identify: https://identify.plantnet.org/
- Documentación de Pl@ntNet: https://docs.plantnet.org/fr/get-started/
