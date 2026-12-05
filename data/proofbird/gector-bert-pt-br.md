# proofbird/gector-bert-pt-br

## Resumen

`gector-bert-pt-br` es un modelo de corrección gramatical (GEC) para portugués de Brasil desarrollado por Proofbird, el equipo detrás de la aplicación de asistencia de escritura proofbird.app. Se trata de un etiquetador de secuencias de estilo GECToR construido sobre el encoder BERTimbau (`neuralmind/bert-base-portuguese-cased`) y exportado a ONNX en fp32 para ejecutarse en CPU, lo que lo hace apto para inferencia en dispositivo (on-device) sin GPU ni clave de API.

El modelo no reescribe texto: para cada token predice una etiqueta de edición (mantener, borrar, reemplazar, añadir, cambiar mayúsculas, cambiar forma verbal, restaurar acento) y aplica las ediciones iterando hasta cinco veces. Esta aproximación conservadora limita la paráfrasis y hace que las sugerencias sean auditables a nivel de carácter, algo relevante para un corrector que debe mostrar subrayados y reemplazos puntuales.

Su relevancia actual radica en que ofrece corrección gramatical local, sin conexión y con licencia Apache 2.0, sobre un idioma con relativamente pocos modelos GEC abiertos de calidad. La versión 2.0.0 (receta de noviembre de 2026) añade un corpus oral a Wikipedia y pares de entrenamiento dirigidos, con foco en errores aislados por frase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT) con cabeza de etiquetado de ediciones (GECToR) |
| Parametros totales | no disponible (base BERTimbau base, ~110 M en el encoder; total exacto no indicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (export publicado en ONNX fp32) |
| Idiomas soportados | Portugues (variante de Brasil) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp32); modelo base en safetensors via BERTimbau |

## Arquitectura y entrenamiento

El modelo sigue el paradigma GECToR: un encoder BERT (`neuralmind/bert-base-portuguese-cased`, licencia MIT) al que se añaden una cabeza de etiquetado con 1 556 etiquetas de edición y una cabeza de detección de errores. En inferencia, el texto se tokeniza, se predicen etiquetas por token, se aplican las ediciones y se vuelve a etiquetar la frase resultante hasta cinco iteraciones. No genera texto libre, solo ediciones locales.

El entrenamiento es exclusivamente sintético sobre 3 250 000 frases de tres fuentes: 1 500 000 de Wikipedia en portugués (filtradas por marcadores de variante brasileña), 1 500 000 de discursos del pleno de la Cámara de Diputados de Brasil (2015 a finales de 2024, registro oral y argumentativo) y 250 000 de Tatoeba. Las frases con ortografía anterior al acuerdo de 1990 se excluyeron para aprender una única dirección (ortografía antigua a nueva). La corrupción se hizo con reglas manuscritas de errores del portugués, mayoritariamente un error por frase independientemente de su longitud, dejando cerca del 10 % de frases limpias para que el modelo aprenda a no tocar texto correcto. Las reglas de adjetivos y verbos usan una lista de palabras construida del corpus, de modo que cada "error" inyectado es una forma real del portugués.

## Capacidades

- Corrección de concordancia sujeto-verbo, incluso con sujeto nominal (`As crianças brinca` → `brincam`).
- Concordancia de género y número en artículos, adjetivos y participios.
- Corrección de género de artículo (`um casa` → `uma casa`).
- Resolución de contracciones (`de o` → `do`, `em a` → `na`).
- Corrección de crase (`Vou a praia` → `à praia`).
- Restauración de acentos y diacríticos (`esta cansada` → `está cansada`, `Voce` → `Você`).
- Corrección de plurales de sustantivos en `-ão` (`informaçãos` → `informações`).
- Eliminación de palabras duplicadas (`Me passa o o sal` → `o sal`).
- Capitalización al inicio de frase.
- Detección de errores en frases largas (40 o más palabras) con sensibilidad similar a frases cortas.
- Salida con posiciones de carácter (`start`, `length`), texto original y reemplazo, apta para interfaces de subrayado.
- No soporta tool calling, agentes ni multimodalidad; es un corrector especializado.
- No reescribe ni parafrasea: solo propone ediciones locales.

## Casos de uso

- Asistente de escritura en el navegador o en el editor: el modelo corre en CPU vía ONNX Runtime y devuelve sugerencias con posición de carácter, lo que permite subrayar y ofrecer el reemplazo sin enviar el texto a un servidor.
- Corrección en aplicaciones móviles o de escritorio sin conexión: al no requerir GPU ni API, se puede empaquetar en un cliente local para procesar texto del usuario en el propio dispositivo, con las ventajas de privacidad que ello implica.
- Preprocesado de corpus en portugués de Brasil: limpiar concordancias, acentos y contracciones en textos recolectados antes de tareas de NLP posteriores (búsqueda, clasificación, extracción).
- Revisión de textos administrativos o legislativos: el entrenamiento con discursos de la Cámara de Diputados lo hace adecuado para registros formales y frases largas con errores aislados de concordancia o crase.
- Integración en pipelines de CI de documentación: ejecutar el corrector sobre ficheros Markdown o documentación técnica en portugués de Brasil para detectar errores de concordancia y acentuación antes de publicar.
- Filtrado de calidad en plataformas de contenido generado por usuarios: marcar automáticamente publicaciones con errores gramaticales evidentes y sugerir correcciones sin reescribir el texto del autor.
- Herramienta de apoyo a la enseñanza de portugués: mostrar al estudiante la edición concreta (original y reemplazo) en lugar de una reescritura, lo que facilita explicar la regla gramatical subyacente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo se distribuye en ONNX fp32 y está diseñado para ejecutarse en CPU con ONNX Runtime, sin GPU.
- VRAM: no aplica en el caso de uso previsto; en GPU, el encoder BERT base en fp32 ocupa del orden de cientos de MB, aunque el autor no publica cifras.
- GPU recomendadas: no disponibles; el diseño apunta a CPU y a dispositivo.
- GPU de consumo: no es necesario; el modelo cabe holgadamente en cualquier equipo moderno al ejecutarse en CPU.
- Despliegue: ONNX Runtime (vía `quickstart.py`), con dependencias `onnxruntime`, `tokenizers` y `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.
- Tamaño del repositorio: 0,9 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| proofbird/gector-bert-pt-br | no disponible (BERT base) | no disponible | GECToR sobre BERTimbau, ONNX fp32, on-device | Apache 2.0 | Hugging Face |
| Modelos GEC para portugués de Europa | no disponible | no disponible | Modelo propio entrenado con texto europeo (mencionado en la model card) | no disponible | no disponible |
| Correctores comerciales en la nube (p. ej. asistentes de escritura) | no disponible | no disponible | Servicio alojado, no inspeccionable | Propietaria | SaaS |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas abiertas comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre portugués de Brasil; deja intacta la ortografía y el uso de portugués de Europa (`facto`, `equipa`, `autocarro`, `está a trabalhar`) en lugar de convertirlos.
- Entrenamiento exclusivamente sintético: los errores inyectados siguen reglas manuscritas y pueden no cubrir la distribución real de errores humanos.
- El modelo propone solo ediciones locales y no parafrasea; no corrige problemas de estilo, estructura discursiva ni coherencia global.
- Riesgo de falsos positivos en texto correcto, aunque se entrenó con un 10 % de frases limpias para mitigarlo.
- No se han publicado métricas de precisión, recall ni benchmarks, por lo que la calidad debe validarse en el dominio de uso concreto.
- No se documenta la longitud máxima de contexto soportada, lo que limita planificar su uso con documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base BERTimbau es MIT y conviene conservar los avisos correspondientes.
- El repositorio ocupa 0,9 GB, lo que puede ser relevante para despliegues en dispositivos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/proofbird/gector-bert-pt-br
- Versión fijada v2.0.0: https://huggingface.co/proofbird/gector-bert-pt-br/tree/v2.0.0
- Aplicación Proofbird: https://proofbird.app
- Modelo base BERTimbau: https://huggingface.co/neuralmind/bert-base-portuguese-cased
- Dataset Wikipedia en portugués: https://huggingface.co/datasets/wikimedia/wikipedia
- Datos abiertos de la Cámara dos Deputados: https://dadosabertos.camara.leg.br
- Tatoeba: https://tatoeba.org
- Quickstart en Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/proofbird/gector-bert-pt-br/blob/main/quickstart.ipynb
