# target4860/VisTrekCoder-4B

## Resumen

VisTrekCoder-4B es un modelo multimodal de generacion y edicion de codigo para artefactos visuales, desarrollado por el usuario de Hugging Face target4860. Se trata de un ajuste fino supervisado (SFT) del modelo base Qwen3.5-4B, entrenado sobre el dataset VisTrek-180K, que recibe instrucciones en ingles, imagenes de referencia opcionales y el codigo fuente de iteraciones anteriores, y devuelve un archivo fuente completo (por ejemplo HTML, SVG o JavaScript) que puede ser revisado en turnos posteriores.

El modelo resuelve el problema del codigo visual iterativo: en lugar de generar fragmentos aislados, mantiene un bucle de edicion multi-turno donde el resultado de cada turno se realimenta como entrada del siguiente. Con 4.539.265.536 parametros en BF16 (9,08 GB en dos shards safetensors), esta pensado para ejecutarse en una sola GPU mediante vLLM, y forma parte de una familia junto a variantes de 9B y 27B, ademas del benchmark VisTrekBench y el dataset VisTrek-180K.

Su relevancia actual reside en que cubre una tarea poco servida por los modelos generalistas: la generacion de visualizaciones interactivas y editables con coherencia entre turnos, con licencia Apache 2.0 y soporte de pipeline `image-text-to-text` en Transformers y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B), pipeline image-text-to-text; detalles internos no disponibles |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de vLLM configura `max_model_len=16384` |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache 2.0 (los datos de entrenamiento y materiales del benchmark tienen terminos separados) |
| Formato de pesos | Safetensors, 2 shards, 9,08 GB en BF16 |

## Arquitectura y entrenamiento

VisTrekCoder-4B es un fine-tuning por supervisado (SFT) de Qwen3.5-4B, un modelo de arquitectura transformer con capacidad multimodal de entrada imagen-texto. La model card no detalla la arquitectura interna del backbone (numero de capas, dimensiones, mecanismo de atencion ni vision encoder), por lo que esos datos no estan disponibles. El modelo procesa tokens de imagen mediante los marcadores especiales `vision_start`, `image_pad` y `vision_end` intercalados en el contenido del usuario.

El entrenamiento se realizo sobre el dataset VisTrek-180K, orientado a generacion y edicion de programas visuales en multiples turnos. No se especifican el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO; la model card solo indica que los pesos fueron modificados mediante supervisado (SFT). La salida del modelo es siempre un archivo fuente completo, sin bloques Markdown ni explicaciones, disenado para que el turno siguiente pueda recibirlo como contexto de edicion. El prompt de ejemplo incluye etiquetas think vacias en el turno del asistente, lo que sugiere soporte para modo de razonamiento del modelo base, aunque no se documenta su uso.

## Capacidades

- Generacion de codigo para artefactos visuales: graficos SVG, graficos interactivos, paginas HTML y visualizaciones con tooltips, colores y ordenaciones.
- Edicion de codigo multi-turno: recibe las peticiones anteriores y el ultimo codigo fuente para revisar el resultado preservando requisitos previos.
- Entrada multimodal: acepta imagenes de referencia opcionales junto a la instruccion de texto.
- Generacion de archivo completo: devuelve un unico archivo fuente (por ejemplo `/app/submission.html`) listo para evaluar.
- Modo conversacional con formato de chat estilo Qwen (`im_start`/`im_end`) y etiquetas think.
- Compatibilidad con vLLM (incluido `tensor_parallel_size` y `multi_modal_data`) y con Transformers.
- Endpoints compatibles segun los tags del Hub.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Capacidades de agentes y razonamiento multi-paso: no disponible (el flujo es iterativo por turnos, pero no se declara soporte de agentes).
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Generacion de graficos interactivos para dashboards: el modelo genera un HTML con SVG o JavaScript a partir de una peticion en lenguaje natural; es adecuado porque devuelve el archivo completo y permite iterar sobre el mismo sin reescribir el prompt desde cero.
- Edicion iterativa de visualizaciones: el usuario pide cambiar la ordenacion, los colores o los tooltips y el modelo recibe el historial de peticiones y el ultimo codigo fuente, de modo que conserva los requisitos previos.
- Replicacion de disenos a partir de imagenes de referencia: con una captura o mockup como imagen de entrada, el modelo puede generar el codigo visual correspondiente; util para prototipado rapido de interfaces y graficos.
- Prototipado de componentes web en un pipeline de CI: como la salida es un archivo fuente unico y determinista con `temperature=0`, se puede integrar en un paso automatizado que genera artefactos y los valida en un entorno aislado.
- Generacion de graficos para informes y documentacion tecnica: el modelo produce visualizaciones autocontenidas a partir de datos en texto, reduciendo la dependencia de librerias externas en el resultado.
- Investigacion sobre edicion de codigo multimodal: el checkpoint, el dataset VisTrek-180K y el benchmark VisTrekBench sirven como base para experimentos de evaluacion y reproduction.
- Asistencia en el bucle de desarrollo de visualizaciones: el desarrollador envia el codigo actual y una peticion de cambio, y el modelo devuelve la nueva version completa, evitando aplicar manualmente diffs.

## Benchmarks y rendimiento

La model card referencia resultados del benchmark VisTrekBench mediante dos imagenes (Table 3 para tareas centradas en texto y Table 4 para tareas centradas en vision) alojadas en el dataset VisTrekBench-Harbor. Esas tablas no estan transcritas en el texto disponible, por lo que no se dispone de cifras numericas legibles.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan 9,08 GB; con `max_model_len=16384` y margen para cache KV y buffers de imagen se estima un requisito en torno a 12-16 GB en BF16 (estimacion propia, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; el ejemplo oficial usa una GPU con `tensor_parallel_size=1` y `max_model_len=16384`, por lo que cualquier GPU con 16 GB o mas deberia cubrir el caso base.
- Cabe en consumer GPU: si, previsiblemente en RTX 4090 (24 GB) y tarjetas de 16 GB o superiores; no confirmado por el autor.
- Opciones de despliegue: vLLM (documentado con ejemplo de codigo), Transformers; no se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VisTrekCoder-4B | 4,54 B | no disponible (ejemplo a 16K) | Apache 2.0 | Hugging Face | Ajuste fino de Qwen3.5-4B para codigo visual iterativo |
| VisTrekCoder-9B | no disponible | no disponible | no disponible | Hugging Face (mismo autor) | Variante de 9B de la misma familia |
| VisTrekCoder-27B | no disponible | no disponible | no disponible | Hugging Face (mismo autor) | Variante de 27B de la misma familia |
| Qwen/Qwen3.5-4B | no disponible | no disponible | no disponible | Hugging Face | Modelo base a partir del cual se ha ajustado VisTrekCoder-4B |

No se han proporcionado datos comparativos de rendimiento frente a modelos de terceros en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor.
- Riesgo de alucinacion: al generar codigo fuente completo sin ejecutarlo, el modelo puede producir programas que no renderizan o que no cumplen la peticion; la model card recomienda ejecutar los programas en un entorno aislado y comprobar el resultado tras cada edicion.
- Idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta demostrado.
- Ambito: el modelo esta especializado en codigo visual y de edicion multi-turno; su comportamiento en tareas de codigo general o razonamiento no se documenta.
- Licencia: los pesos son Apache 2.0, pero los datos de entrenamiento y los materiales del benchmark tienen terminos separados que hay que revisar antes de uso comercial.
- Ejecucion de codigo: el modelo no incluye sandbox; la ejecucion de la salida es responsabilidad del usuario y requiere aislamiento.
- Seguridad de prompts: los ejemplos usan tokens especiales y un formato de chat concreto; insertar contenido no confiable en el historial puede afectar a la salida.
- Sin datos de contexto: la longitud de contexto real del checkpoint no esta declarada; el valor de 16384 del ejemplo de vLLM es una configuracion de despliegue, no una especificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/target4860/VisTrekCoder-4B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset VisTrek-180K: https://huggingface.co/datasets/target4860/VisTrek-180K
- Benchmark VisTrekBench-Harbor: https://huggingface.co/datasets/target4860/VisTrekBench-Harbor
- Variante de 9B: https://huggingface.co/target4860/VisTrekCoder-9B
- Variante de 27B: https://huggingface.co/target4860/VisTrekCoder-27B
- Licencia: https://huggingface.co/target4860/VisTrekCoder-4B/blob/main/LICENSE
