# zenlm/zen-image-edit

## Resumen

Zen Image Edit (`zenlm/zen-image-edit`) es un modelo de edicion de imagen guiada por instrucciones publicado como pesos abiertos bajo el paraguas de Zen LM, un proyecto co-desarrollado por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation, una organizacion 501(c)(3). Se distribuye a traves de Hugging Face con el identificador `zenlm/zen-image-edit` y se integra en la libreria `diffusers`, con la etiqueta de pipeline `image-to-image`.

El modelo resuelve la tarea de edicion de imagenes a partir de instrucciones textuales, es decir, recibe una imagen de entrada y una indicacion en lenguaje natural y devuelve una version modificada de la imagen. Segun los metadatos del Hub, el checkpoint declarado mediante la clase `QwenImageEditPlusPipeline` de `diffusers` contiene aproximadamente 20.430.401.088 parametros (unos 20,4 mil millones) y el repositorio ocupa 57,7 GB en formato `safetensors`.

Su relevancia actual reside en que combina una licencia permisiva (Apache-2.0) con pesos abiertos y una arquitectura de difusion orientada a edicion guiada, lo que permite desplegarlo en infraestructura propia sin restricciones comerciales derivadas de la licencia. El modelo se publico el 25 de septiembre de 2025 y su repositorio se actualizo por ultima vez el 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de difusion para edicion de imagen, integrado en `diffusers` mediante `QwenImageEditPlusPipeline`) |
| Parametros totales | 20.430.401.088 (~20,4 mil millones, segun metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en `safetensors`; no se documentan variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (tamano del repositorio: 57,7 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de que se trata de un modelo de difusion para edicion de imagen guiada por instrucciones, ejecutable con la libreria `diffusers` y compatible con el pipeline `QwenImageEditPlusPipeline`. El numero de parametros declarado en los metadatos del Hub es de 20.430.401.088, lo que situa al modelo en la categoria de los modelos de difusion de gran tamano (del orden de decenas de miles de millones de parametros), coherente con un repositorio de 57,7 GB en `safetensors`.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. Tampoco se documenta si el entrenamiento parte de un modelo base preexistente ni que metodo de condicionamiento utiliza para las instrucciones de edicion.

## Capacidades

- Edicion de imagen guiada por instrucciones textuales (pipeline `image-to-image`): recibe una imagen y una indicacion en lenguaje natural y genera una imagen modificada.
- Integracion con `diffusers`: el modelo se carga mediante la clase `QwenImageEditPlusPipeline`, lo que facilita su uso en pipelines de Python existentes.
- Pesos abiertos en `safetensors`: permite descarga, inspeccion y despliegue en infraestructura propia con `hf download` o la libreria `huggingface_hub`.
- Idiomas: la model card declara unicamente ingles (`en`); no se documenta soporte multilingue de las instrucciones.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no es una capacidad declarada para este tipo de modelo).
- Capacidades especiales (modo pensamiento, vision, audio): no disponibles; la unica modalidad documentada es imagen a imagen.

## Casos de uso

- Edicion de producto en comercio electronico: dado un catalogo de imagenes de producto, aplicar cambios de fondo, iluminacion o estilo mediante instrucciones en lenguaje natural, sin necesidad de sesiones de fotografia adicionales.
- Retoque y limpieza de imagenes: eliminar objetos no deseados, corregir artefactos o ajustar color mediante indicaciones textuales, integrándose en un flujo de procesamiento por lotes con `diffusers`.
- Creacion de variaciones de diseno grafico: generar alternativas de una pieza visual (banner, portada, miniatura) a partir de una imagen base y una instruccion de estilo, para equipos de marketing que necesitan iterar rapido.
- Prototipado en estudios de diseno: explorar cambios de paleta, textura o composicion sobre un borrador antes de pasar a produccion, aprovechando la licencia Apache-2.0 que no restringe el uso comercial.
- Aumento de datos para vision por computador: generar versiones editadas de imagenes de entrenamiento (cambios de iluminacion, fondo o encuadre) para ampliar la diversidad de un dataset.
- Integracion en aplicaciones de edicion para usuarios finales: servir el modelo detras de una API que reciba una imagen y una instruccion en ingles y devuelva la imagen editada, siempre que la infraestructura disponga de GPU con suficiente VRAM.
- Investigacion en generacion visual: usar los pesos abiertos como linea base para experimentos de edicion guiada por instrucciones, comparar tecnicas de condicionamiento o fine-tuning sobre dominios especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con ~20,4 mil millones de parametros en `safetensors` (57,7 GB de repositorio), la inferencia en precision completa requiere del orden de 40-80 GB de VRAM solo para los pesos, dependiendo del formato de los tensores almacenados; no se documentan variantes en `float16`/`bfloat16` ni cuantizadas que permitan estimar con precision el consumo real.
- GPU recomendadas: no se especifican en la informacion disponible. Por el tamano del checkpoint, se requiere hardware de clase servidor (por ejemplo, A100 o H100 de 80 GB) o configuraciones multi-GPU; no se puede confirmar que quepa en GPU de consumo como la RTX 4090 (24 GB) sin cuantizacion adicional no documentada.
- Cabe en consumer GPU: no disponible; no se documenta ninguna variante cuantizada ni offloading.
- Opciones de despliegue: `diffusers` (pipeline `QwenImageEditPlusPipeline`), descarga con `hf download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables directamente a difusion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni especificaciones detalladas de modelos comparables en la informacion proporcionada que permitan una comparacion cuantitativa fiable. La unica referencia interna es la clase de pipeline `QwenImageEditPlusPipeline`, que sugiere compatibilidad con la familia de modelos de edicion de imagen de Qwen, pero no se aportan parametros ni resultados de esos modelos para comparar.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zenlm/zen-image-edit | ~20,4 mil millones | No disponible | Apache-2.0 | Hugging Face, `diffusers` |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Idiomas: la model card declara unicamente ingles (`en`); las instrucciones en otros idiomas, incluido el castellano, no estan soportadas de forma documentada.
- Sesgos conocidos: no se documentan en la informacion disponible. Los modelos de difusion entrenados con datos web suelen heredar sesgos de sus datasets, pero no hay datos especificos para este checkpoint.
- Riesgo de alucinacion: en edicion de imagen el equivalente es la generacion de contenido no solicitado o la alteracion no fiel de la imagen de entrada; no se aportan evaluaciones de fidelidad.
- Licencia: Apache-2.0, permisiva y apta para uso comercial, con obligaciones de conservar el aviso de licencia y el archivo `NOTICE` del repositorio.
- Caveat de hardware: con ~20,4 mil millones de parametros y un repositorio de 57,7 GB no hay constancia de cuantizaciones oficiales; el despliegue en produccion exige planificar VRAM de clase servidor.
- Caveat de documentacion: la model card es minima y no incluye guia de inferencia, parametros recomendados (pasos, guidance scale, resolucion) ni ejemplos de codigo; el uso requiere inferir la configuracion del pipeline `QwenImageEditPlusPipeline`.
- Escasa adopcion: 52 descargas y 2 likes en el Hub, lo que implica poca validacion comunitaria y escasas referencias independientes sobre su calidad.
- Se recomienda revisar `LICENSE` y `NOTICE` del repositorio antes de redistribuir el modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zenlm/zen-image-edit
- Archivos del repositorio: https://huggingface.co/zenlm/zen-image-edit/tree/main
- Coleccion Zen Image Edit: https://huggingface.co/collections/zenlm/zen-image-edit-guided-editing
- Sitio del proyecto Zen LM: https://zenlm.io
- Hanzo AI, Inc.: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
