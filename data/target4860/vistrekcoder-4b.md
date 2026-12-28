# target4860/VisTrekCoder-4B

## Resumen

VisTrekCoder-4B es un modelo de generación de código orientado a artefactos visuales, desarrollado por el usuario target4860 y afinado a partir de Qwen/Qwen3.5-4B (4.539.265.536 parámetros). Su tarea principal es, a partir de instrucciones en lenguaje natural y opcionalmente una imagen de referencia, producir un fichero de código completo (HTML, SVG, JavaScript, gráficos interactivos, etc.) que puede iterarse en turnos posteriores: el modelo recibe el historial de peticiones y el código anterior y devuelve la versión completa actualizada, manteniendo los requisitos previos.

El modelo se apoya en el dataset de afinado VisTrek-180K y se evalúa en el VisTrekBench (concretamente VisTrekBench-Harbor), con tareas centradas en texto y centradas en visión. La ficha del Hub declara el pipeline `image-text-to-text`, lo que implica soporte de entradas multimodales imagen y texto, y está etiquetado como compatible con endpoints. Su relevancia actual radica en el uso creciente de modelos pequeños (4B) para agentes de codificación visual con edición multi-turno, donde el coste por petición y la capacidad de despliegue en un solo GPU importan.

El contexto máximo declarado en el ejemplo de uso es de 16.384 tokens (`max_model_len=16384`), y el repo ocupa 9,1 GB con pesos en safetensors y librería transformers. Los metadatos de licencia e idiomas no están disponibles en la información del Hub. Existen además variantes del mismo proyecto en 9B y 27B y un modelo hermano de evaluación, VisTrekBench-Harbor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline image-text-to-text), derivada de Qwen/Qwen3.5-4B |
| Parámetros totales | 4.539.265.536 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo oficial con vLLM) |
| Tipos de cuantización | no disponible en la model card; los pesos en safetensors permiten cuantización a otros formatos, pero no se documenta |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 9,1 GB, librería transformers) |
| Tarea declarada | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-4B (finetune) |
| Dataset de afinado | target4860/VisTrek-180K |
| Benchmark asociado | target4860/VisTrekBench-Harbor |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Qwen/Qwen3.5-4B, un modelo multimodal de la familia Qwen3.5 que combina un encoder de visión con un decoder de texto basado en transformer. La model card no detalla la arquitectura interna de Qwen3.5-4B, por lo que se indica como no disponible cualquier detalle sobre atención lineal, decodificación especulativa o técnicas de atención empleadas más allá de lo que implica el tag `qwen3_5` y el pipeline `image-text-to-text`.

El entrenamiento se realizó sobre el dataset VisTrek-180K, diseñado específicamente para la generación y edición de código de artefactos visuales, con datos multi-turno (tag `multi-turn`) donde cada respuesta es un fichero fuente completo y las ediciones posteriores conservan requisitos anteriores. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF, DPO o similares. El prompt de sistema recomendado en la model card ("Return only the complete updated source file, without Markdown fences or explanations") y el uso de las etiquetas think en el formato de plantilla (ChatML de Qwen, `<|im_start|>` / `<|im_end|>`) indican que el modelo se entrenó para seguir el formato conversacional de Qwen con modo de razonamiento. Las entradas de imagen se insertan mediante los tokens especiales de visión (`<|vision_start|><|image_pad|><|vision_end|>`) y se pasan como `multi_modal_data` en vLLM.

## Capacidades

- Generación de código para artefactos visuales: HTML, SVG, JavaScript, gráficos interactivos y visualizaciones basadas en datos, con fichero completo por respuesta.
- Edición multi-turno: ante una petición de cambio, devuelve el fuente completo actualizado conservando los requisitos anteriores (colores, tooltips, orden) si no se han sustituido explícitamente.
- Modo conversacional en formato ChatML de Qwen con soporte de etiquetas think para razonamiento explícito.
- Entrada multimodal: admite una imagen de referencia para guiar la edición o generación, mediante tokens de visión y el `multi_modal_data` de vLLM.
- Pensado para agentes de codificación: la model card describe el modelo como "visualization coding agent"; no se documenta soporte explícito de tool calling o function calling.
- Soporte de edición condicionada por instrucciones precisas sobre el resultado visual (orden, paleta, tooltips), siempre que se mantenga el historial y el fuente anterior en la petición.
- Capacidad de generación de código en un único fichero autocontenido, lo que facilita su ejecución en un entorno aislado y la verificación del resultado renderizado.
- Capacidades multilingües: no disponibles (los idiomas no están declarados en el Hub).
- No se documentan capacidades de audio, vídeo ni agentes con planificación multi-paso más allá del bucle de edición turno a turno.

## Casos de uso

- Edición interactiva de gráficos en una aplicación web: el modelo recibe la petición inicial ("dibuja un gráfico de barras SVG con A=8, B=17, C=12 y tooltips") y las peticiones posteriores ("ordena de forma descendente manteniendo color y tooltip por categoría"), devolviendo siempre el HTML completo. Es adecuado porque está entrenado para preservar requisitos entre turnos.
- Agente de codificación visual integrado en un editor: el usuario describe el artefacto que quiere y lo modifica por turnos; el modelo devuelve un único fichero sin explicaciones ni fences de Markdown, listo para escribir en disco y renderizar en un entorno aislado.
- Generación de visualizaciones bajo demanda a partir de una imagen de referencia: si el usuario aporta una captura del gráfico o pantalla deseada, el modelo puede usarla como guía mediante los tokens de visión y el soporte `multi_modal_data` de vLLM para reproducir o adaptar el diseño.
- Automatización de prototipos de dashboards y tarjetas visuales: dado que cada respuesta es un fichero HTML/SVG autocontenido, se puede integrar en pipelines que renderizan y comparan visualmente el resultado tras cada petición, con contexto de hasta 16.384 tokens para peticiones largas y fuentes extensos.
- Evaluación de modelos de código visual en entornos de investigación: el modelo forma parte de un ecosistema con VisTrek-180K y VisTrekBench-Harbor, y las variantes 4B/9B/27B permiten estudiar escalado de tamaño con el mismo entrenamiento; sirve como modelo de referencia de 4B en estudios de rendimiento por coste.
- Despliegue en entornos con recursos limitados: al ser un modelo de 4B con pesos safetensors de 9,1 GB, puede ejecutarse en una única GPU con vLLM (`tensor_parallel_size=1`) para casos de edición de visualizaciones en herramientas internas o prototipos educativos.
- Asistencia en la creación de widgets y gráficos embebidos en documentación técnica: la instrucción de devolver solo el fichero completo sin markdown simplifica el post-procesado y la integración en generadores de sitios o pipelines de CI.

## Benchmarks y rendimiento

La model card incluye dos figuras enlazadas con los resultados de VisTrekBench (Table 3, tareas centradas en texto; Table 4, tareas centradas en visión), pero los valores numéricos no están transcritos en la información disponible: solo se referencian imágenes PNG en el repositorio VisTrekBench-Harbor.

| Benchmark | Resultado de VisTrekCoder-4B | Fuente |
|---|---|---|
| VisTrekBench, tareas centradas en texto (Table 3) | no disponible en texto; figura enlazada en la model card | target4860/VisTrekBench-Harbor |
| VisTrekBench, tareas centradas en visión (Table 4) | no disponible en texto; figura enlazada en la model card | target4860/VisTrekBench-Harbor |
| MMLU, HumanEval, GSM8K y otros benchmarks de propósito general | no disponible | no publicados en la información proporcionada |

No se han publicado resultados de benchmarks numéricos en la información disponible más allá de las figuras referenciadas del VisTrekBench.

## Requisitos de hardware

- VRAM estimada: los pesos completos en safetensors suman 9,1 GB de repo para 4.539.265.536 parámetros; en punto flotante de 16 bits el modelo pesa aproximadamente 9 GB. No se documentan cuantizaciones oficiales, pero el tamaño es compatible con GPU de 16-24 GB en precisión nativa y con cuantizaciones a 8 o 4 bits en GPUs de 8-12 GB (estimación no confirmada por el autor).
- GPU recomendadas: el ejemplo oficial funciona con `tensor_parallel_size=1` en una única GPU; NVIDIA RTX 4090 (24 GB), RTX 5090, A100 40/80 GB o H100 son opciones razonables para inferencia con el contexto de 16.384 tokens. No hay datos específicos de rendimiento por GPU.
- Cabida en GPU de consumo: por tamaño de pesos (≈9 GB en fp16), es viable en RTX 3090/4090, RTX 4080/5080 de 16 GB o superiores; en GPUs de 8 GB solo con cuantización no documentada por el autor.
- Opciones de despliegue: la model card y el quick start utilizan vLLM como motor principal, con `max_model_len=16384` y soporte de `multi_modal_data` para imagen. El tag `endpoints_compatible` indica compatibilidad con endpoints del Hub. No se mencionan llama.cpp, Ollama, TGI ni otros motores.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VisTrekCoder-4B | 4.539.265.536 | 16.384 tokens (en ejemplo oficial) | Generación y edición de código de artefactos visuales, multimodal imagen-texto | no disponible | Hugging Face (target4860) |
| VisTrekCoder-9B | no disponible | no disponible | Misma tarea, variante mayor del mismo proyecto | no disponible | Hugging Face (target4860) |
| VisTrekCoder-27B | no disponible | no disponible | Misma tarea, variante mayor del mismo proyecto | no disponible | Hugging Face (target4860) |
| Qwen/Qwen3.5-4B | no disponible (modelo base de la familia Qwen3.5-4B) | no disponible | Modelo general multimodal, base del fine-tuning | no disponible en la información | Hugging Face (Qwen) |

No se aportan en la información disponible comparativas de rendimiento numérico del VisTrekCoder-4B con modelos externos de la categoría de codificación visual (por ejemplo, Qwen2.5-Coder-VL o similares); las figuras de VisTrekBench comparan posiblemente con modelos de referencia, pero los valores no se pueden transcribir sin el contenido de las imágenes.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial, redistribución o modificación; hay que consultar el repositorio antes de usarlo en producción.
- Idiomas no declarados: se desconoce qué idiomas soporta de forma fiable; el prompt de ejemplo y la tarea están en inglés.
- Ausencia de benchmarks numéricos: solo hay figuras enlazadas de VisTrekBench y no hay resultados en benchmarks estándar (HumanEval, MMLU, GSM8K), lo que dificulta evaluar su calidad general frente a alternativas.
- Riesgo de alucinación de código: aunque se recomienda ejecutar los programas en un entorno aislado y verificar el resultado renderizado tras cada edición, la card no documenta métricas de fiabilidad ni tasas de error de ejecución.
- Dependencia del historial completo: las ediciones dependen de incluir las peticiones previas y el fuente anterior en el prompt; su omisión puede perder requisitos, y el contexto de 16.384 tokens limita la longitud de historiales y ficheros acumulados.
- Formato de salida estricto: el modelo espera que se le indique devolver solo el fichero completo sin fences ni explicaciones; fuera de ese prompt de sistema puede producir explicaciones o markdown no deseado (comportamiento no verificado en la información).
- Datos de entrenamiento no auditables: no se publica composición de VisTrek-180K, ni sesgos, ni filtros de calidad o seguridad; los sesgos visuales o culturales de los datos de entrada no se documentan.
- Uso en imagen: el soporte de imagen depende de la inserción manual de tokens de visión y del `multi_modal_data` de vLLM; no se documenta compatibilidad de imagen con otros motores ni con la API de transformers directa.
- Poca tracción en el Hub: 25 descargas y 0 likes en la fecha de la ficha; el registro de mantenimiento y soporte del autor es limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/target4860/VisTrekCoder-4B
- Dataset de afinado VisTrek-180K: https://huggingface.co/datasets/target4860/VisTrek-180K
- Benchmark VisTrekBench-Harbor: https://huggingface.co/datasets/target4860/VisTrekBench-Harbor
- Figura Table 3 (tareas centradas en texto): https://huggingface.co/datasets/target4860/VisTrekBench-Harbor/resolve/main/figures/table-3.png
- Figura Table 4 (tareas centradas en visión): https://huggingface.co/datasets/target4860/VisTrekBench-Harbor/resolve/main/figures/table-4.png
- Variante 9B: https://huggingface.co/target4860/VisTrekCoder-9B
- Variante 27B: https://huggingface.co/target4860/VisTrekCoder-27B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
