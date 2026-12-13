# simbo926/dsnn-krea2-resources

## Resumen

DSNN Krea 2 resources es un repositorio de Hugging Face publicado por el usuario simbo926 que actua como espejo de resiliencia para el DSNN Model Grabber. No se trata de un modelo entrenado por el autor, sino de una coleccion de ficheros de pesos redistribuidos desde otros repositorios upstream, manteniendo los nombres originales y la atribucion de cada uno.

El repositorio contiene dos ficheros en formato safetensors asociados al ecosistema Krea 2 y etiquetados como LoRA para ComfyUI: `nicegirls_krea2_000006000.safetensors` (procedente de Danrisi/NiceGirls_Krea2) y `KNP_000003000.safetensors` (procedente de randomforest/krea-2-nsfw-v4). Ambos se distribuyen bajo licencia Apache-2.0 y se orientan a la generacion de imagenes mediante LoRAs aplicados sobre modelos base Krea 2.

La relevancia de este repositorio es operativa mas que tecnica: sirve como copia de seguridad para evitar la perdida de pesos si los repositorios originales desaparecen o se restringen. No aporta arquitectura propia, datos de entrenamiento ni benchmarks, y su interes practico depende enteramente de los modelos upstream a los que referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene pesos LoRA para el ecosistema Krea 2, no una arquitectura propia) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (ficheros en safetensors de precision original) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no define ni entrena ninguna arquitectura. Se limita a alojar dos ficheros de pesos en formato safetensors etiquetados como LoRA (adaptadores de bajo rango) para ComfyUI y para el modelo Krea 2. Cada fichero conserva el nombre original y un hash SHA-256 para verificacion de integridad, y la model card indica explicitamente que los pesos no se han modificado respecto al upstream.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas de los adaptadores. Toda la informacion de entrenamiento debe consultarse en los repositorios originales Danrisi/NiceGirls_Krea2 y randomforest/krea-2-nsfw-v4, en las revisiones indicadas (`1b0fe3a9dd5653f299b85516e24392cde457858b` y `342d6b29c355ad2a93bdc5cb6e5cf53f3455cabb` respectivamente).

## Capacidades

- Distribucion de adaptadores LoRA para el ecosistema Krea 2 dentro de ComfyUI.
- Verificacion de integridad mediante hashes SHA-256 incluidos en la model card.
- Preservacion de la atribucion y de la licencia de cada fichero upstream.
- No incluye capacidades de generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No declara capacidades multilingues.
- No declara modos especiales (thinking, vision, audio).

## Casos de uso

- Espejo de resiliencia para pipelines de generacion de imagenes: el repositorio permite descargar los pesos si el repositorio original deja de estar disponible, manteniendo el mismo SHA-256 para validar que el fichero es identico al upstream.
- Despliegue en ComfyUI: los ficheros safetensors se cargan directamente como LoRAs en flujos de trabajo de ComfyUI para el modelo Krea 2, sin necesidad de conversion adicional.
- Auditoria de procedencia: los campos de atribucion (repositorio original, revision y hash) permiten trazar el origen de cada peso y verificar su licencia antes de usarlo en produccion.
- Cache local en entornos con conectividad limitada: al tratarse de un repositorio unico de 33,2 GB, puede sincronizarse una sola vez y servirse internamente a varios nodos de un cluster de generacion.
- Archivado a largo plazo: util para organizaciones que necesitan conservar una copia de los pesos con fines de reproduccion de experimentos, dado que el upstream podria cambiar o retirarse.
- Verificacion de integridad en CI: el hash SHA-256 publicado permite automatizar comprobaciones en pipelines que descargan los pesos y necesitan garantizar que no han sido alterados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base Krea 2 sobre el que se apliquen los LoRA, no del repositorio).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (etiqueta declarada en el repositorio); otras opciones no disponibles.
- Latencia y throughput estimados: no disponible.
- Espacio en disco: 33,2 GB para el repositorio completo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| simbo926/dsnn-krea2-resources | Espejo de LoRA Krea 2 | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Danrisi/NiceGirls_Krea2 | LoRA original Krea 2 | no disponible | no disponible | Apache-2.0 | Hugging Face |
| randomforest/krea-2-nsfw-v4 | LoRA original Krea 2 | no disponible | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado por el autor: es una copia de pesos de terceros, por lo que cualquier problema de calidad, sesgo o seguridad proviene de los upstream.
- Los ficheros estan orientados a generacion de imagenes y, por los nombres y repositorios de origen, incluyen contenido NSFW; no son adecuados para entornos sin filtrado ni para uso con menores.
- No se proporciona model card tecnica propia: la informacion de uso debe consultarse en los repositorios originales.
- La licencia Apache-2.0 se hereda de los upstream, pero el autor no garantiza que los terminos de uso de los modelos base Krea 2 (no incluidos en este repositorio) permitan uso comercial; debe verificarse por separado.
- Riesgo de desactualizacion: si los repositorios originales publican nuevas revisiones, este espejo quedara fijado a las revisiones indicadas y no se actualizara automaticamente.
- No se declaran idiomas, contexto ni capacidades de texto, por lo que no debe evaluarse como modelo de lenguaje.
- El tamano de 33,2 GB implica requisitos de almacenamiento y ancho de banda considerables para su descarga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/simbo926/dsnn-krea2-resources
- Upstream 1: https://huggingface.co/Danrisi/NiceGirls_Krea2
- Upstream 2: https://huggingface.co/randomforest/krea-2-nsfw-v4
