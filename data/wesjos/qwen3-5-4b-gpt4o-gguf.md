# wesjos/Qwen3.5-4B-gpt4o-GGUF

## Resumen

Qwen3.5-4B-gpt4o-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo wesjos/Qwen3.5-4B-gpt4o, un ajuste fino de Qwen3.5-4B (4.205.751.296 parametros) cuyo objetivo declarado es modificar el estilo de respuesta: respuestas aproximadamente la mitad de largas, mas estructuradas (encabezados y tablas), mas decisivas ante problemas ambiguos y con un tono mas conversacional. El modelo conserva la torre de vision del original, por lo que admite entrada de imagen y texto.

El repositorio lo publica el usuario wesjos y esta pensado para ejecucion local con llama.cpp (CLI, servidor y llama-cpp-python). Incluye cuatro ficheros: tres cuantizaciones de texto (Q8_0, Q5_K_M y Q4_K_M) y un proyector multimodal F16 (mmproj) necesario solo para entrada de imagen. La licencia es Apache-2.0, heredada del modelo base Qwen/Qwen3.5-4B.

Su relevancia practica es doble: por un lado ofrece una variante de 4B con salida mas concisa y estructurada, adecuada para asistentes con formato controlado; por otro, demuestra un flujo de cuantizacion GGUF completo que mantiene capacidades multimodales en un tamano apto para GPU de consumo (2,74 GB en Q4_K_M).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.5; no se detalla en la informacion proporcionada) |
| Parametros totales | 4.205.751.296 (aprox. 4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens declarados en el modelo base; el autor recomienda arrancar en 4096-8192 en GGUF por coste de memoria |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M; proyector de vision en F16 (mmproj) |
| Idiomas soportados | ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Qwen3.5-4B en la informacion proporcionada (tipo de transformer, atencion, datos de entrenamiento, numero de tokens, composicion del dataset o si hubo RLHF/DPO). Lo que si se documenta es que wesjos/Qwen3.5-4B-gpt4o es un ajuste de estilo sobre Qwen3.5-4B: el autor describe cambios en la verbosidad (respuestas de aproximadamente la mitad de longitud sin perder contenido), en la estructura de la salida (encabezados y tablas) y en la toma de decisiones ante enunciados ambiguos (declara una suposicion en una linea en lugar de discutir varias interpretaciones).

El proceso de cuantizacion a GGUF conserva la torre de vision intacta mediante un fichero mmproj independiente en F16 (0,67 GB), lo que permite entrada de imagen con llama-mtmd-cli o con llama-server y la opcion --mmproj. El autor advierte que la cuantizacion degrada primero las builds mas pequenas, de modo que si Q4_K_M pierde matices de estructura o tono conviene subir a Q5_K_M o Q8_0. El uso correcto del estilo depende de aplicar la plantilla de chat (opcion --jinja o paso explicito del chat template).

## Capacidades

- Generacion de texto conversacional en ingles y chino, con estilo conciso y estructurado (encabezados, tablas, listas).
- Entrada multimodal imagen-texto (pipeline image-text-to-text) mediante el proyector mmproj F16.
- Salida estructurada (tag structured-output en el repositorio).
- Modo asistente conversacional multi-turno mediante plantilla de chat.
- Razonamiento y resolucion de problemas ambiguos con declaracion explicita de suposiciones.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente local en estacion de trabajo: ejecucion con llama-server y --jinja en una GPU de consumo, usando Q4_K_M (2,74 GB) o Q5_K_M (3,09 GB) para respuestas concisas con formato consistente en ingles o chino.
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con plantilla de chat y respuestas breves y estructuradas, lo que reduce la longitud de las respuestas y facilita el cumplimiento de guiones; el contexto de hasta 262.144 tokens del modelo base permite hilos largos si la memoria lo permite.
- Analisis de documentos con imagenes: con el fichero mmproj F16 y llama-mtmd-cli se pueden enviar capturas, diagramas o paginas escaneadas junto a una pregunta en texto, por ejemplo para extraer datos de una tabla o resumir una figura.
- Generacion de salida estructurada para pipelines: el tag structured-output y el estilo con encabezados y tablas encajan en tareas de extraccion de campos o generacion de informes en Markdown que luego se parsean.
- Integracion en aplicaciones Python: llama-cpp-python permite cargar el GGUF con n_gpu_layers=-1 y n_ctx configurable, util para prototipos de asistentes embebidos en herramientas internas.
- Despliegue en entornos con memoria limitada: la build Q4_K_M (2,74 GB) cabe en GPU de 8 GB de VRAM junto con el contexto, lo que permite inferencia local en portatiles con GPU dedicada.
- Evaluacion comparativa de estilos: al ser un ajuste de estilo sobre Qwen3.5-4B, sirve para comparar verbosidad, estructura y toma de decisiones frente al modelo base en tareas de resumen o Q&A.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo texto, sin contar KV cache): Q4_K_M 2,74 GB; Q5_K_M 3,09 GB; Q8_0 4,48 GB. Con entrada de imagen hay que sumar el proyector F16 de 0,67 GB.
- La KV cache crece con la longitud de contexto; el autor recomienda empezar en 4096-8192 tokens en GGUF aunque el modelo base declare 262.144.
- GPU recomendadas: no hay datos especificos en la informacion proporcionada. Por tamano de pesos, Q4_K_M y Q5_K_M caben en GPU de consumo de 8 GB o mas (por ejemplo, RTX 3060/4060 de 8 GB, RTX 4070, RTX 4090); Q8_0 requiere al menos 6-8 GB libres para pesos mas cache. Para contexto muy largo o multimodal conviene una GPU de 16-24 GB (RTX 4090, A100, H100).
- Despliegue: llama.cpp (llama-cli, llama-mtmd-cli, llama-server), llama-cpp-python. No se mencionan otros motores (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota del autor: la cuantizacion degrada primero las builds mas pequenas; si Q4_K_M pierde matices, usar Q5_K_M o Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-gpt4o-GGUF (este) | 4,2B | 262.144 declarados (recomendado 4096-8192 en GGUF) | Apache-2.0 | GGUF + mmproj F16 | Ajuste de estilo conciso y estructurado; vision via mmproj |
| Qwen3.5-4B (base) | 4,2B | 262.144 declarados | Apache-2.0 | safetensors (no confirmado en la informacion) | Modelo original sin el ajuste de estilo; respuestas mas largas y con mas matices de hedging |
| wesjos/Qwen3.5-4B-gpt4o | 4,2B | 262.144 declarados | Apache-2.0 | no disponible | Repositorio base del ajuste, con notas de estilo y ejemplos lado a lado; este repo es su version GGUF |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un ajuste de estilo sobre Qwen3.5-4B, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no se documenta; el ajuste reduce el hedging y hace que el modelo declare suposiciones en una linea, lo que puede aumentar la confianza aparente en respuestas no verificadas.
- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta documentado.
- Contexto: aunque el modelo base declara 262.144 tokens, en GGUF el coste de memoria crece con el contexto y el autor recomienda 4096-8192; usar contextos mayores exige VRAM adicional.
- Cuantizacion: Q4_K_M es la build mas pequena y la que primero pierde matices de estructura y tono; para produccion con requisitos de formato estricto conviene Q5_K_M o Q8_0.
- Plantilla de chat: el estilo depende de aplicar correctamente la plantilla (--jinja o chat template explicito); sin ella el comportamiento puede degradarse.
- Multimodal: la entrada de imagen requiere el fichero mmproj F16 adicional; usar solo el GGUF de texto desactiva la vision.
- Licencia: Apache-2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribucion; el modelo base es Qwen/Qwen3.5-4B.
- Repositorio de terceros: el publicador es un usuario individual (wesjos), no el equipo de Qwen; no hay garantias de mantenimiento ni de soporte.

## Enlaces

- Repositorio GGUF: https://huggingface.co/wesjos/Qwen3.5-4B-gpt4o-GGUF
- Repositorio base del ajuste: https://huggingface.co/wesjos/Qwen3.5-4B-gpt4o
- Imagen de demostracion: https://huggingface.co/wesjos/Qwen3.5-4B-gpt4o/resolve/main/demo.jpg
- Modelo original (referenciado en la licencia): https://huggingface.co/Qwen/Qwen3.5-4B
