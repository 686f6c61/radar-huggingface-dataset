# radomski-dev/critterboard-european-insects

## Resumen

Critterboard European Insects es un clasificador de imágenes basado en ViT-S/16 (Vision Transformer Small, patch 16) con 22 millones de parámetros, desarrollado por Krzysztof Radomski (radomski-dev) como componente del proyecto Critterboard, una aplicación móvil de código abierto de colección de insectos. El modelo identifica 1.004 especies de insectos y arácnidos europeos (930 insectos y 74 arañas y otros arácnidos), etiquetadas en latín, a partir de fotografías cuadradas de 256×256 píxeles.

El modelo se entrenó mediante fine-tuning del checkpoint AugReg de Google ViT-S/16 sobre 248.378 fotografías de iNaturalist con licencias CC0 o CC BY 4.0. Su rasgo diferencial es la optimización para inferencia en dispositivo (on-device): se distribuye en formato ExecuTorch con cuantización int8 dinámica de 24 MB, lo que permite clasificar insectos sin conexión en iOS y Android. La aplicación está prevista para el primer trimestre de 2027.

Su relevancia actual radica en la combinación de un modelo compacto (22 M de parámetros), licencia Apache 2.0 con uso comercial permitido y un pipeline de exportación a ExecuTorch listo para producción móvil, algo poco habitual en modelos de biodiversidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer Small (ViT-S/16), patch 16, entrada 256×256 |
| Parametros totales | 22.075.244 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imágenes, no de texto) |
| Tipos de cuantizacion | fp32 (ExecuTorch) e int8 dinámico (XNNPACK quantizer) |
| Idiomas soportados | no aplica (etiquetas en latín; sin capacidades de texto) |
| Licencia | Apache 2.0 (con atribución obligatoria vía NOTICE) |
| Formato de pesos | safetensors (timm), ExecuTorch `.pte` (fp32 e int8 dinámico) |
| Numero de clases | 1.004 especies (930 insectos, 74 arácnidos) |
| Tamano del repositorio | 0,2 GB |
| Modelo base | timm/vit_small_patch16_224.augreg_in21k_ft_in1k |

## Arquitectura y entrenamiento

El modelo parte de ViT-S/16 AugReg de Google, un transformer de visión con 22 M de parámetros preentrenado en ImageNet-21k y ajustado en ImageNet-1k. El fine-tuning se realizó en varias etapas sobre 248.378 fotografías de iNaturalist filtradas por licencia (CC0 o CC BY 4.0). Tras las etapas iniciales, se añadieron dos épocas adicionales a 256 píxeles en las que la mitad de las imágenes se pegaron en tamaño reducido sobre fondos de plantas CC0 y se degradaron con desenfoque, ruido y compresión JPEG, para simular recortes de fotos de móvil.

El impacto de este último paso es medible: la versión anterior sin aumento de datos móvil obtenía 82,8 % de top-1 en fotos limpias pero solo 22,6 % en insectos pequeños recortados; la versión final alcanza 81,7 % en limpias y 46,0 % en insectos pequeños recortados. No se empleó RLHF ni DPO (no aplica a clasificación). El pipeline de exportación a ExecuTorch usa XNNPACK y se realizó con `executorch==1.0.1`.

## Capacidades

- Clasificación de imágenes en 1.004 clases de especies europeas (insectos y arácnidos), con etiquetas en latín.
- Salida de logits crudos y probabilidades vía softmax; el autor recomienda usar top-k (por ejemplo top-3) para interpretar la confianza.
- Inferencia en dispositivo (on-device) sin conexión mediante ExecuTorch, con versión int8 dinámica de 24 MB.
- Integración directa con `timm` para inferencia en servidor o escritorio vía safetensors.
- Compatibilidad con el pipeline `image-classification` de Hugging Face.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto (es un clasificador de imágenes puro).
- No dispone de clase "desconocido": siempre asigna una de las 1.004 etiquetas.

## Casos de uso

- Identificación de insectos en aplicaciones móviles offline: el modelo en formato ExecuTorch int8 (24 MB) permite clasificar una foto recortada en el propio teléfono sin conexión, adecuado para apps de campo o educativas en zonas sin cobertura.
- Videojuegos de colección y gamificación educativa: el proyecto Critterboard lo usa para nombrar el insecto fotografiado y desbloquear la especie en la colección, con latencia baja gracias a la inferencia local.
- Ciencia ciudadana y pre-etiquetado de observaciones: puede usarse como primer filtro para sugerir especies en plataformas de biodiversidad antes de la verificación humana, reduciendo el trabajo manual de etiquetado.
- Educación ambiental y guías de campo interactivas: integrado en apps de senderismo o jardinería para identificar fauna cercana a partir de fotos recortadas por el usuario.
- Monitorización agrícola y de plagas a pequeña escala: clasificación de insectos capturados en trampas fotográficas en cultivos europeos, siempre con revisión humana dado el riesgo de confusión entre especies similares.
- Procesamiento por lotes en servidor de archivos fotográficos de iNaturalist: usando safetensors con `timm` en GPU, se pueden clasificar miles de imágenes para construir índices de biodiversidad o datasets etiquetados.
- Investigación en visión por computador: modelo base ligero y con licencia permisiva para experimentos de fine-tuning en taxones o regiones específicas.

## Benchmarks y rendimiento

| Prueba | Top-1 | Top-3 |
|---|---|---|
| Fotos limpias de iNaturalist nunca vistas (17.626) | 81,7 % | 92,3 % |
| Foto simulada de móvil, insecto grande, recortado | 81,2 % | 90,0 % |
| Foto simulada de móvil, insecto grande, posición desconocida | 78,4 % | 89,0 % |
| Foto simulada de móvil, insecto pequeño, recortado | 46,0 % | 59,6 % |
| Foto simulada de móvil, insecto pequeño, posición desconocida | 33,8 % | 44,0 % |

Las fotos simuladas son 500 imágenes de prueba (una por especie) pegadas sobre fondos de plantas, generadas con el mismo generador usado en entrenamiento, por lo que los números son optimistas. El archivo int8 obtiene 81,7 % / 92,4 % en fotos limpias (prácticamente idéntico al fp32). No hay evaluación sobre un conjunto etiquetado de fotos reales de móvil. Nota del autor: 6.969 de las 24.595 fotos de prueba se usaron en la primera etapa de entrenamiento; excluyéndolas, el resultado limpio sería 82,4 % / 92,7 %.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 88 MB de pesos más activaciones; cabe holgadamente en cualquier GPU con 1 GB o más.
- Versión int8 dinámica: 24 MB de pesos, apta para dispositivos móviles y CPU.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o profesional (A100, H100) para inferencia por lotes; para on-device, NPU/CPU de iOS y Android vía ExecuTorch.
- Cabe en GPU consumer sin problema; incluso en CPU moderna la inferencia de una imagen es del orden de decenas de milisegundos (no se publican cifras exactas de latencia ni throughput).
- Opciones de despliegue: `timm` + PyTorch (servidor), ExecuTorch con XNNPACK (móvil), y exportación a otros runtimes no documentada en la información disponible.
- No se han publicado datos de latencia ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Clases | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Critterboard European Insects (este) | 22 M | 1.004 especies europeas | 256×256 | Apache 2.0 | Hugging Face + ExecuTorch |
| timm/vit_small_patch16_224.augreg_in21k_ft_in1k (base) | 22 M | 1.000 clases ImageNet | 224×224 | Apache 2.0 | Hugging Face |
| Otros clasificadores de insectos en HF | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con el modelo base es la más directa: misma arquitectura y tamaño, pero el base clasifica objetos genéricos de ImageNet mientras que este está especializado en 1.004 especies europeas. No se dispone de información sobre modelos comparables específicos de identificación de insectos en la documentación proporcionada.

## Limitaciones y advertencias

- Siempre devuelve una etiqueta: no existe clase "desconocido", por lo que una especie fuera de la lista o una foto sin insecto recibe igualmente un nombre; hay que tratar puntuaciones bajas como "no sé".
- Confusión entre especies parecidas: pulgones pequeños, hormigas *Lasius*, arañas domésticas, mariposas blancas y avispas *Vespula*.
- Clases raras con pocos datos: mosca de la fruta, chinche de cama, pulgón verde del melocotonero y hormiga faraón.
- Modelo geográficamente limitado a Europa; fuera de esa región los resultados no son fiables.
- No debe usarse para decisiones de seguridad (peligrosidad de una picadura, tratamiento médico).
- Una identificación no es un registro verificado; revisar antes de añadir a bases de datos de biodiversidad.
- Requiere recortar la imagen en cuadrado alrededor del insecto; en fotos completas de móvil con insectos pequeños el rendimiento cae drásticamente (33,8 % top-1 en el peor caso).
- Licencia Apache 2.0 con uso comercial permitido, pero con dos advertencias: los pesos base de Google se entrenaron en ImageNet, cuyos términos limitan el uso a investigación no comercial, y las licencias de fotos de iNaturalist las declara el usuario, por lo que puede haber imágenes mal etiquetadas.
- Es obligatorio conservar `NOTICE` y mostrar la atribución indicada por el autor al usar o redistribuir el modelo o derivados.

## Enlaces

- Hugging Face: https://huggingface.co/radomski-dev/critterboard-european-insects
- Repositorio de código y model card completa: https://github.com/krzysztofradomski/critterboard/tree/main/training/vision
- Aplicación Critterboard: https://critterboard.app
- Modelo base: https://huggingface.co/timm/vit_small_patch16_224.augreg_in21k_ft_in1k
