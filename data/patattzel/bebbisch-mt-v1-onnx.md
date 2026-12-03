# patattzel/bebbisch-mt-v1-onnx

## Resumen

bebbisch-mt-v1-onnx es un modelo de traducción automática neuronal especializado en el par de lenguas alemán estándar (Hochdeutsch) y baseldütsch (dialecto alemánico de Basilea, Suiza), desarrollado por el autor independiente patattzel para el proyecto Bebbisch.ch. El modelo se deriva de google/byt5-small, un encoder-decoder byte-level de la familia T5, y se distribuye exclusivamente en formato ONNX cuantizado a INT8 para su ejecución local, tanto en Node.js sobre CPU como en navegador mediante WebGPU/WASM a través de la librería transformers.js.

La relevancia del modelo radica en su enfoque de despliegue completamente local y en su especialización en una variante lingüística de bajos recursos como el baseldütsch, que rara vez recibe cobertura en modelos multilingües generalistas. El modelo soporta tres direcciones de traducción mediante prefijos de tarea: alemán a baseldütsch moderno, alemán a baseldütsch tradicional y baseldütsch a alemán estándar suizo.

Con un tamaño de repositorio de 0,5 GB y pesos ONNX de 523,4 MB, el modelo está pensado para integrarse en aplicaciones web y servicios ligeros sin depender de infraestructura GPU dedicada, lo que lo hace adecuado para proyectos comunitarios y de preservación lingüística.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder byte-level (ByT5) |
| Parametros totales | no disponible (modelo base google/byt5-small) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (ONNX quantized) |
| Idiomas soportados | de (alemán estándar), gsw (baseldütsch / alemánico) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (encoder_model_quantized.onnx, decoder_model_merged_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo se basa en google/byt5-small, un encoder-decoder de la familia T5 que opera directamente sobre bytes UTF-8 en lugar de tokens subword. Esta elección es especialmente adecuada para dialectos con ortografía no estandarizada como el baseldütsch, ya que elimina la dependencia de un vocabulario subword que podría no cubrir las variantes ortográficas del dialecto. El modelo se ha afinado sobre un corpus comunitario de Bebbisch.ch y fuentes abiertas bajo licencia CC BY-SA 4.0.

El entrenamiento se organiza mediante prefijos de tarea que condicionan la dirección y el registro de la traducción: `<de2bs_mod>` para alemán a baseldütsch moderno, `<de2bs_trad>` para alemán a baseldütsch tradicional y `<bs2de>` para baseldütsch a alemán estándar suizo (sin la letra ß, usando siempre ss). No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Traducción de texto alemán estándar a baseldütsch moderno mediante el prefijo `<de2bs_mod>`.
- Traducción de texto alemán estándar a baseldütsch tradicional mediante el prefijo `<de2bs_trad>`.
- Traducción de baseldütsch a alemán estándar suizo mediante el prefijo `<bs2de>`, con normalización ortográfica (ss en lugar de ß).
- Ejecución local en Node.js sobre CPU mediante @huggingface/transformers y onnxruntime-node.
- Ejecución en navegador mediante WebGPU o WASM con transformers.js.
- Manejo de texto a nivel de bytes, lo que permite procesar ortografías dialectales no normalizadas.
- No se ha documentado soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Preservación y difusión del patrimonio lingüístico de Basilea: el modelo permite generar versiones en baseldütsch moderno y tradicional de textos en alemán estándar, útil para proyectos culturales, museos y publicaciones divulgativas que quieran ofrecer contenido bilingüe.
- Traducción integrada en sitios web comunitarios: al ejecutarse en navegador mediante transformers.js y WebGPU/WASM, puede incorporarse directamente en una web para traducir contenido de forma local sin enviar texto a servidores externos, preservando la privacidad.
- Aplicaciones de mensajería y redes sociales locales: permite a hablantes de alemán estándar comunicarse con hablantes de baseldütsch mediante traducción automática en el dispositivo, sin depender de servicios en la nube.
- Generación de subtítulos y transcripciones dialectales: combinado con un sistema de reconocimiento de voz, el modelo puede traducir transcripciones en baseldütsch a alemán estándar para su publicación o archivado.
- Herramientas educativas para el aprendizaje del dialecto: el modelo puede servir como apoyo en materiales didácticos que comparen el alemán estándar con el baseldütsch moderno y tradicional, mostrando diferencias de registro.
- Procesamiento por lotes en servidores ligeros: gracias a su cuantización INT8 y formato ONNX, puede desplegarse en contenedores sin GPU para traducir grandes volúmenes de texto de forma económica, por ejemplo en la digitalización de archivos históricos o corpus lingüísticos.
- Integración en pipelines de publicación: el modelo puede automatizar la generación de versiones dialectales de artículos o comunicados en medios locales, reduciendo el trabajo manual de revisión.

## Benchmarks y rendimiento

Resultados del benchmark held-out publicado por el autor (160 frases no vistas, ejecución en CPU):

| Direccion / modo | Casos | Exacto % | chrF medio | Formas prohibidas |
|---|---:|---:|---:|---:|
| de→bs:modern | 60 | 31,7 % | 83,39 | 0 |
| de→bs:traditional | 60 | 18,3 % | 77,52 | 0 |
| bs→de | 40 | 7,5 % | 71,70 | 5 |
| Total | 160 | 20,6 % | 78,26 | 5 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo CPU; en WebGPU el modelo INT8 de 523,4 MB requiere aproximadamente 0,5-1 GB de memoria de GPU, dependiendo del runtime y del tamaño de los buffers intermedios.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU para ejecución en navegador; para servidor no se requiere GPU si se usa onnxruntime-node en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna con WebGPU; también funciona en CPU sin GPU.
- Opciones de despliegue: @huggingface/transformers con onnxruntime-node (Node.js), transformers.js en navegador con WebGPU o WASM, y configuración mediante variables de entorno en Cloudron (LOCAL_ONNX_MODEL, LOCAL_ONNX_ARCH=byt5, LOCAL_ONNX_DTYPE=q8, BROWSER_ONNX_MODEL).
- Latencia y throughput estimados: no disponibles; el autor solo indica que el benchmark se ejecutó en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| patattzel/bebbisch-mt-v1-onnx | no disponible (byt5-small) | no disponible | de, gsw | apache-2.0 | ONNX INT8 |
| google/byt5-small | ~300 M (estimado, no confirmado en la informacion) | no disponible | multilingüe (byte-level) | apache-2.0 | safetensors, ONNX |
| Helsinki-NLP/opus-mt-de-* | ~77 M (familia MarianMT) | no disponible | pares específicos de, entre otros | apache-2.0 / cc-by-4.0 según variante | safetensors, PyTorch |

La comparación con modelos genéricos de traducción es limitada porque bebbisch-mt-v1-onnx está especializado en un dialecto concreto y no se han publicado evaluaciones frente a alternativas. Los datos de parámetros de google/byt5-small y Helsinki-NLP son aproximados y no proceden de la información proporcionada, por lo que deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- El rendimiento en la dirección bs→de es notablemente inferior (7,5 % de coincidencia exacta, 5 formas prohibidas), lo que sugiere que no es fiable para producción sin revisión humana en esa dirección.
- La tasa de coincidencia exacta global es del 20,6 %, lo que indica que la mayoría de las traducciones requieren post-edición.
- El modelo está especializado en un dialecto concreto (baseldütsch) y no debe esperarse que generalice a otros dialectos alemánicos.
- No se dispone de información sobre sesgos, datos de entrenamiento detallados ni evaluación de alucinaciones; al ser un modelo de traducción, el riesgo principal es la generación de formas léxicas incorrectas o inventadas.
- La licencia apache-2.0 permite uso comercial, pero los datos de entrenamiento proceden de un corpus comunitario bajo CC BY-SA 4.0, lo que puede imponer obligaciones de atribución o compartir igual sobre los datos derivados; conviene verificar la compatibilidad antes de un uso comercial.
- El modelo solo se distribuye en ONNX cuantizado INT8; no hay pesos en safetensors ni versiones sin cuantizar en el repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validación externa de la comunidad.
- La longitud de contexto no está documentada, lo que limita la planificación para entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patattzel/bebbisch-mt-v1-onnx
- Modelo base: https://huggingface.co/google/byt5-small
- Proyecto Bebbisch.ch: https://bebbisch.ch
- Librería transformers.js: https://github.com/huggingface/transformers.js
- Runtime onnxruntime-node: https://github.com/microsoft/onnxruntime
