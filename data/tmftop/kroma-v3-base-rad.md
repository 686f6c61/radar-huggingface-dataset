# tmftop/kroma-v3-base-rad

## Resumen

Kroma v3 base rad es una cuantización del modelo de difusión texto-a-imagen Lodestones/Kroma, publicada por el usuario tmftop bajo el identificador `tmftop/kroma-v3-base-rad`. El modelo se distribuye en formato Radiance (contenedor `rad`, cuantización `iq8r`), una librería y formato alternativos a los habituales safetensors/GGUF orientados a reducir el peso en disco y facilitar el despliegue de modelos de difusión de gran tamaño. El repositorio ocupa 51,1 GB.

El modelo base, Lodestones/Kroma, es un modelo de generación de imágenes a partir de texto que se distribuye bajo la licencia krea-2-community-license, lo que vincula esta cuantización a las mismas condiciones de uso. La ficha se limita a los datos verificables del repositorio: no hay información publicada sobre arquitectura interna, número de parámetros, resolución nativa ni composición del dataset de entrenamiento.

Su relevancia es acotada: se trata de una conversión de pesos de un modelo base, no de un modelo nuevo, y el repositorio no registra descargas ni interacciones. Resulta de interés únicamente para usuarios que ya trabajen con el ecosistema Radiance y quieran una versión cuantizada de Kroma, teniendo en cuenta que el acceso está restringido y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusión texto-a-imagen, según pipeline `text-to-image`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | `iq8r` (cuantización de 8 bits en formato Radiance) |
| Idiomas soportados | no disponible (los prompts se procesan mediante el codificador de texto del modelo base) |
| Licencia | krea-2-community-license |
| Formato de pesos | contenedor Radiance (`.rad`), librería `radiance` |

## Arquitectura y entrenamiento

No hay información publicada en el repositorio sobre la arquitectura interna del modelo base (tipo de backbone, mecanismo de atención, número de bloques o parámetros). El pipeline declarado es `text-to-image`, lo que sitúa al modelo en la familia de modelos de difusión para generación de imágenes condicionada por texto. Esta publicación concreta no entrena el modelo: es una cuantización del checkpoint `lodestones/Kroma` al formato Radiance con cuantización `iq8r`, presumiblemente una representación de 8 bits por peso orientada a reducir el tamaño del repositorio (51,1 GB) frente al modelo original.

Tampoco se documentan en la información disponible los datos de entrenamiento (número de imágenes, resolución, composición del dataset), el uso de RLHF/DPO ni innovaciones técnicas del modelo base. Cualquier afirmación sobre estos puntos requeriría consultar la model card de `lodestones/Kroma`, que no forma parte de los datos proporcionados.

## Capacidades

- Generación de imágenes a partir de descripciones textuales (pipeline `text-to-image`).
- Cuantización `iq8r` en formato Radiance, pensada para reducir el peso en disco y la memoria de inferencia respecto al checkpoint original.
- Compatibilidad con la librería `radiance` para carga e inferencia del contenedor `.rad`.
- El repositorio incluye la etiqueta `not-for-all-audiences`, lo que sugiere que el modelo puede generar contenido no apto para todo público.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada, audio ni modo de pensamiento; no aplican a un modelo de generación de imágenes.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Generación de ilustraciones conceptuales: el modelo puede producir imágenes a partir de descripciones textuales para bocetos de producto o narrativa visual, aprovechando la cuantización de 8 bits para reducir requisitos de memoria en máquinas de gama alta de consumo.
- Prototipado de assets para videojuegos: generación rápida de variaciones de personajes, entornos o iconos que luego se retocan manualmente, con la ventaja de un checkpoint más ligero que el original.
- Exploración creativa en estudios pequeños: equipos con una sola GPU pueden desplegar el modelo en Radiance sin necesidad de infraestructura de centro de datos, siempre que acepten la licencia krea-2-community-license.
- Creación de material para marketing: generación de fondos, composiciones y conceptos visuales para campañas, verificando previamente que el uso comercial encaja en los términos de la licencia comunitaria.
- Investigación sobre cuantización de modelos de difusión: comparar la calidad de salida del checkpoint `iq8r` frente al modelo base permite estudiar la degradación introducida por la cuantización de 8 bits en tareas texto-a-imagen.
- Pruebas de integración del ecosistema Radiance: sirve como caso de prueba para pipelines que cargan contenedores `.rad` y para medir tiempos de carga e inferencia frente a formatos como safetensors o GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas como FID, CLIP score, evaluaciones estéticas ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 51,1 GB, por lo que la carga completa del contenedor `iq8r` requeriría al menos esa cantidad de memoria si se mantiene en memoria sin offloading; con cuantización de 8 bits y descarga por capas, la huella podría ser menor, pero no hay cifras publicadas.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del repositorio, cabría esperar GPUs de 48-80 GB (A100, H100, L40S) para carga completa, aunque no está confirmado.
- GPU de consumo: no confirmado; una RTX 4090 (24 GB) probablemente requeriría offloading o carga parcial, pero no hay datos que lo verifiquen.
- Opciones de despliegue: librería `radiance` (declarada en el repositorio). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que además no están orientados a modelos de difusión de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría (por ejemplo, otros modelos texto-a-imagen cuantizados). La única referencia verificable es el propio checkpoint original `lodestones/Kroma`, del que esta publicación es una conversión de formato.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Licencia krea-2-community-license: es una licencia comunitaria con posibles restricciones para uso comercial; conviene revisar sus términos antes de desplegar el modelo en producción.
- Etiqueta `not-for-all-audiences`: el modelo puede generar contenido no apto para todo público, lo que exige filtrado y moderación en aplicaciones abiertas al usuario final.
- Cuantización `iq8r`: al tratarse de una conversión de 8 bits, es esperable cierta degradación de calidad frente al checkpoint original, aunque no se han publicado mediciones que la cuantifiquen.
- Sin datos de sesgos, alucinación visual ni limitaciones idiomáticas: la información disponible no los documenta.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, lo que reduce la validación comunitaria del artefacto.
- Dependencia de la librería `radiance`: el formato `.rad` no es estándar y limita la portabilidad frente a safetensors o GGUF.
- Sin información sobre parámetros, arquitectura ni resolución nativa: no es posible planificar con precisión los requisitos de despliegue a partir de esta ficha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tmftop/kroma-v3-base-rad
- Modelo base: https://huggingface.co/lodestones/Kroma
- Licencia krea-2-community-license: no disponible como enlace directo en la información proporcionada
