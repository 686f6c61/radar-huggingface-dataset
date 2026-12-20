# NiceThoughtsRanch/ltx25-uncensored-video-vae

## Resumen

`NiceThoughtsRanch/ltx25-uncensored-video-vae` es un artefacto de tipo VAE (autoencoder variacional) para vídeo, no un modelo de lenguaje. Según la model card, se trata del VAE de vídeo del conjunto «LTX-2.5 uncensored», que pertenece a la familia LTX-2.5. El repositorio tiene un tamaño de 1,5 GB y contiene un único archivo `ltx25_uncensored_video_vae.safetensors` de 1 472 223 346 bytes.

El artefacto es un espejo (mirror) subido por el usuario NiceThoughtsRanch el 20 de diciembre de 2026 desde lo que el autor denomina «banco de preservación de ComfyUI», con el archivo byte a byte idéntico al original archivado (sha256 `847e14ca7f3355debca0cea4eaa24ac0fbcdf0061da054ac89ca638a869ddba3`). Está etiquetado con `comfyui` y `preservation-mirror`, lo que indica que su uso previsto es la carga en ComfyUI como componente VAE dentro de un pipeline de generación de vídeo.

No se dispone de información sobre arquitectura interna, parámetros, contexto, idiomas ni benchmarks. La licencia es «other», concretamente la LTX-2.x Community License Agreement, cuyo texto está incrustado en los metadatos del propio archivo safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE de video (autoencoder); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other (LTX-2.x Community License Agreement, incrustada en metadatos) |
| Formato de pesos | safetensors (1 472 223 346 bytes, sha256 847e14ca7f3355debca0cea4eaa24ac0fbcdf0061da054ac89ca638a869ddba3) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del VAE: no se indica número de capas, dimensiones latentes, factor de compresión temporal o espacial, ni detalles del entrenamiento (tokens, dataset, objetivos de pérdida). El único dato estructural es que se trata del componente VAE de la familia LTX-2.5 para vídeo, empaquetado en un archivo safetensors de aproximadamente 1,47 GB.

El artefacto se presenta como espejo de preservación de un archivo alojado previamente en un banco de ComfyUI, con verificación por hash sha256. No consta información sobre procesos de ajuste (RLHF, DPO u otros), ni sobre innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Codificación y decodificación latente de vídeo dentro de un pipeline de generación de vídeo (función propia de un VAE).
- Integración con ComfyUI, según las etiquetas `comfyui` y `preservation-mirror`.
- No es un modelo de lenguaje: no genera texto, no razona, no escribe código ni resuelve matemáticas.
- No consta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No consta capacidad multilingüe ni modo de pensamiento.
- No consta soporte de visión, audio ni otras modalidades más allá del vídeo.

## Casos de uso

- Generación de vídeo en ComfyUI: cargar el archivo en el nodo de VAE de un flujo de trabajo de LTX-2.5 para codificar y decodificar latentes de vídeo. Es adecuado porque el artefacto está etiquetado explícitamente para ComfyUI y pertenece a la familia LTX-2.5.
- Reconstrucción de vídeo a partir de latentes: usar el decodificador del VAE para convertir representaciones latentes en fotogramas, dentro de un pipeline de difusión de vídeo.
- Archivado y preservación: el hash sha256 y la ruta de banco documentada permiten verificar la integridad del artefacto en un repositorio de preservación.
- Reproducción de flujos existentes: al ser un espejo byte a byte idéntico al original, permite reproducir resultados de un pipeline de ComfyUI que dependa de este VAE concreto.
- Sustitución de VAE en pipelines de la familia LTX-2.5: si un flujo requiere el VAE «uncensored» del conjunto LTX-2.5, este archivo cubre esa función.
- Auditoría de licencia: el texto de la LTX-2.x Community License Agreement está incrustado en los metadatos del safetensors, lo que permite consultar los términos directamente desde el archivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del archivo: 1,47 GB en safetensors; la VRAM necesaria para cargarlo es del orden de esa cifra más el overhead del pipeline de vídeo, aunque no se proporciona una estimación oficial.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del archivo es compatible con GPUs de consumo de gama media-alta, pero no consta confirmación.
- Opciones de despliegue: ComfyUI (según las etiquetas del repositorio); no consta soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a un VAE de vídeo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, otros VAE de vídeo de la familia LTX-2.x podrían ser alternativas, pero no constan datos de parámetros, contexto, rendimiento ni licencia para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ltx25-uncensored-video-vae | no disponible | no aplica | no disponible | other (LTX-2.x Community License) | Hugging Face |
| Alternativas LTX-2.x | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con métricas de MMLU, HumanEval, GSM8K ni similares.
- La model card no documenta arquitectura, parámetros, cuantizaciones ni requisitos de hardware; cualquier uso en producción requiere inspección directa del safetensors y de los metadatos.
- La licencia es «other» (LTX-2.x Community License Agreement); es obligatorio leer el texto incrustado en los metadatos antes de cualquier uso comercial, ya que puede imponer restricciones no reflejadas en la ficha.
- El artefacto es un espejo de terceros (NiceThoughtsRanch), no una publicación oficial del desarrollador original de LTX; la procedencia depende de la verificación por hash sha256 indicada.
- El calificativo «uncensored» sugiere que el conjunto del que forma parte puede generar contenido sin filtros; no consta información sobre salvaguardas ni sobre riesgos asociados.
- No consta información sobre sesgos, alucinación ni limitaciones de idioma, al no tratarse de un modelo generativo de texto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso o validación.

## Enlaces

- Hugging Face: https://huggingface.co/NiceThoughtsRanch/ltx25-uncensored-video-vae
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
