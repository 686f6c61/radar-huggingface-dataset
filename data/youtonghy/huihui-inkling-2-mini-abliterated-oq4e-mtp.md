# youtonghy/Huihui-Inkling-2-Mini-abliterated-oQ4e-mtp

## Resumen

Huihui-Inkling-2-Mini-abliterated-oQ4e-mtp es una conversión cuantizada en formato MLX `oQ4e` (mixed-precision de 4 bits con asignación de bits guiada por datos) del modelo `huihui-ai/Huihui-Inkling-2-Mini-abliterated`, que a su vez es una versión "abliterated" del modelo multimodal `thinkingmachines/Inkling-2-Mini`. El modelo base es un transformer MoE disperso y "looped" de 26.400 millones de parámetros totales con aproximadamente 3.400 millones de parámetros activos por token, desarrollado por Thinking Machines Lab y publicado bajo licencia Apache 2.0. La conversión la firma el usuario `youtonghy` y está pensada específicamente para ejecutarse en Apple Silicon mediante el runtime oMLX.

La pieza diferencial de esta conversión es que preserva intactos dos componentes que normalmente se degradan al cuantizar: el codificador visual BF16 (`vision_tower.*`) y el borrador especulativo nativo DSpark Multi-Token Prediction (`mtp.safetensors`), un drafter de 3 capas con `block_size=8` y `markov_rank=256`. La cuantización se aplica solo al modelo de lenguaje, con asignación de precisión mixta (8 bits en embeddings, cabeza de salida y proyecciones de atención; 4 bits en los expertos enrutados). El resultado es un paquete de 16,9 GB con licencia Apache 2.0, orientado a inferencia local acelerada en Mac con memoria unificada.

Es relevante ahora porque combina tres tendencias técnicas: cuantización de precisión mixta guiada por sensibilidad por capa, decodificación especulativa sin pérdida matemática y despliegue de modelos MoE multimodales en hardware de consumo Apple. No obstante, la "abliteración" del checkpoint fuente reduce los rechazos de seguridad, lo que tiene implicaciones directas para su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso y "looped" (`Inkling2LoopForConditionalGeneration`), 24 capas físicas con capas núcleo 6–17 repetidas 3 veces (48 visitas de capa por token), 128 expertos por capa con top-8 activos, torre de visión `inkling2_vision` |
| Parametros totales | 26.388.646.400 (26,4 B) |
| Parametros activos | ~3,4 B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX `oQ4e` mixed-precision (nominal ~4,74 bpw / efectivo ~4,779 bpw en el LM), `group_size=64`, escalas en BF16; expertos enrutados en NVFP4 nativo (`group_size=16`) en capas 0–19 y Affine 4-bit en capas 20–23; visión y MTP en BF16 sin cuantizar |
| Idiomas soportados | no disponible (el corpus de calibración es `oqe_code_multilingual`, pero no se declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con `mtp.safetensors` separado; repo de 16,9 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con una innovación estructural: el "looping". De las 24 capas físicas, las capas núcleo 6 a 17 se recorren tres veces por token, lo que da 48 visitas de capa efectivas con solo 24 conjuntos de pesos. Cada capa enruta a 128 expertos con top-8 activo, lo que explica la relación entre 26,4 B parámetros totales y ~3,4 B activos. El modelo es multimodal (pipeline `image-text-to-text`) gracias a la torre de visión `inkling2_vision`, y se acompaña de un borrador especulativo nativo DSpark MTP: una red RNN-Markov de 3 capas con `block_size=8`, `markov_rank=256` y `target_layer_ids=[5, 23, 41, 48]`.

Sobre el entrenamiento original del modelo base no se ofrece información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF/DPO). Lo que sí se detalla es el proceso de la versión abliterated: `huihui-ai` modificó únicamente los pesos no-expertos de las capas 8 a 12, dejando intactos los expertos enrutados del MoE para preservar la geometría de estados ocultos y vocabulario, y manteniendo la compatibilidad con el drafter DSpark nativo. La conversión a `oQ4e` se hizo con oMLX v0.8.5 (`omlx.oq.quantize_oq_streaming`) y calibración con el corpus `oqe_code_multilingual` (`seq_length=512`, `micro_batch_size=4`), escalada a 388 muestras y 4.656 pasadas de capa para alcanzar el 100% de cobertura de expertos enrutados (1024/1024, con percentil 5 de activación en 3.165,4). Se recogieron y aplicaron las 65/65 entradas de imatrix.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline declarado `conversational`).
- Comprensión de imagen y texto combinados (`image-text-to-text`), con codificador visual BF16 sin degradar.
- Razonamiento y generación de código: el corpus de calibración es específicamente de código multilingüe.
- Decodificación especulativa acelerada mediante el drafter DSpark MTP incluido, matemáticamente sin pérdida respecto a la salida del modelo objetivo.
- Capacidades multilingües: no declaradas explícitamente; el corpus de calibración sugiere cobertura de código en varios lenguajes, pero no se especifica la lista de idiomas naturales.
- Modo "sin censura" heredado de la abliteración: el modelo tiende a no rechazar peticiones que el modelo original rechazaría.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Inferencia local multimodal en Mac: el paquete está diseñado para Apple Silicon con memoria unificada (probado en un M5 Pro de 64 GB). Se usaría con oMLX para consultas imagen-texto sin enviar datos a la nube, algo relevante para flujos con material sensible.
- Asistencia de código en local: dado que el corpus de calibración es de código multilingüe y el modelo conserva embeddings y cabecera en 8 bits, es adecuado para autocompletado y explicación de código en un portátil o estación Mac, sin depender de API externa.
- Prototipado de agentes con decodificación rápida: el drafter DSpark permite generar bloques de tokens especulativos y verificarlos en paralelo, lo que reduce la latencia en bucles de agente donde se encadenan muchas llamadas cortas.
- Investigación sobre cuantización: el repo documenta con detalle la asignación de bits por componente y la sensibilidad por capa, por lo que sirve como caso de estudio reproducible para quien investigue mixed-precision en MoE.
- Procesamiento de documentos con imagen: al conservar la torre de visión en BF16, es apto para tareas de extracción de información de capturas, formularios o diagramas en un entorno controlado.
- Evaluación de seguridad y red-teaming: su naturaleza abliterated lo convierte en una herramienta útil para estudiar cómo se comporta un modelo sin rechazos y para calibrar filtros externos, siempre en un entorno aislado.
- Generación de contenido sin restricciones de estilo: para aplicaciones creativas donde el modelo base rechazaría peticiones legítimas por sobrerreacción de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona pruebas locales en un Apple M5 Pro con 64 GB de memoria unificada, oMLX v0.8.5, `temperature=0.0` y `max_tokens=1024`, pero el dato de throughput queda truncado en el texto proporcionado, por lo que no se puede citar una cifra fiable.

## Requisitos de hardware

- Almacenamiento: el repo ocupa 16,9 GB; se necesita ese espacio libre más margen para la caché de MLX.
- Memoria: el paquete está pensado para Apple Silicon con memoria unificada; la prueba documentada se hizo en un M5 Pro con 64 GB. No se especifica el mínimo, pero por el tamaño del repo y la naturaleza MoE conviene disponer de al menos 32 GB de memoria unificada.
- GPU: no aplica a CUDA; el formato es MLX y requiere Apple Silicon (series M). No hay soporte declarado para A100, H100 ni RTX 4090 en este repo.
- Despliegue: runtime oMLX (v0.8.5 o superior), que incluye el soporte `inkling2_loop` y DSpark Lightning MTP. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles con cifras completas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Huihui-Inkling-2-Mini-abliterated-oQ4e-mtp | 26,4 B totales / ~3,4 B activos | no disponible | Apache 2.0 | MLX / oMLX | Cuantizado 4-bit mixto, visión y MTP en BF16, abliterated |
| huihui-ai/Huihui-Inkling-2-Mini-abliterated | 26,4 B totales / ~3,4 B activos | no disponible | Apache 2.0 | safetensors (BF16) | Checkpoint fuente sin cuantizar, abliterated |
| thinkingmachines/Inkling-2-Mini | 26,4 B totales / ~3,4 B activos | no disponible | Apache 2.0 | safetensors | Modelo original con salvaguardas intactas |

No se dispone de datos de benchmarks para comparar el rendimiento relativo entre estas variantes.

## Limitaciones y advertencias

- La abliteración reduce los rechazos de seguridad del modelo original; puede generar contenido sensible, ofensivo o inseguro. La propia model card lo advierte explícitamente.
- La abliteración se aplicó solo a los pesos no-expertos de las capas 8 a 12; el efecto sobre el comportamiento de seguridad puede ser parcial e impredecible según la consulta.
- Riesgo de alucinación: no cuantificado en la información disponible, pero es un riesgo inherente a los modelos generativos y no hay evaluación publicada.
- Solo funciona en Apple Silicon con MLX y oMLX; no es portable a CUDA ni a otros runtimes sin reconversión.
- La cuantización 4-bit de los expertos en capas 20–23 (convertidos desde BF16) puede introducir una pérdida de calidad mayor que en las capas 0–19, que conservan los pesos NVFP4 nativos.
- No se declara la lista de idiomas soportados ni la longitud de contexto, lo que impide garantizar su comportamiento en casos de contexto largo o lenguas distintas del inglés.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo abliterated en producción conlleva responsabilidad legal y reputacional sobre el contenido generado.
- El número de descargas (74) y la ausencia de likes sugieren una adopción muy limitada; no hay validación comunitaria extensa del comportamiento del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/youtonghy/Huihui-Inkling-2-Mini-abliterated-oQ4e-mtp
- Modelo base abliterated: https://huggingface.co/huihui-ai/Huihui-Inkling-2-Mini-abliterated
- Modelo fundacional original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime oMLX: https://github.com/jundot/omlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
