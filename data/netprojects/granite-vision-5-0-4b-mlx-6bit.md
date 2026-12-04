# netprojects/Granite-Vision-5.0-4B-MLX-6bit

## Resumen

Granite Vision 5.0 4B es un modelo multimodal de tipo image-text-to-text desarrollado por IBM, orientado especificamente a la comprension de documentos, la extraccion de tablas y la interpretacion de graficos. Esta ficha cubre la conversion a MLX en cuantizacion de 6 bits publicada por el usuario NetProjects, pensada para ejecutar el modelo en Apple Silicon con memoria unificada. El checkpoint base cuenta con 4.254.105.024 parametros y se distribuye bajo licencia Apache-2.0.

La relevancia de esta variante radica en que permite desplegar un modelo de vision de 4B en hardware de consumo de Apple con un peso de 3,97 GB y una asignacion pico medida de 5,79 GB durante la generacion sobre graficos. El autor de la conversion reporta que la cuantizacion de 6 bits iguala la salida BF16 en los ejemplos oficiales de IBM y mantiene una precision muy cercana en conjuntos de validacion propios, lo que la convierte en la opcion recomendada dentro de la familia MLX.

Conviene subrayar que se trata de un especialista en graficos y tablas, no de un pipeline completo de maquetacion de documentos, y que el propio autor advierte de la necesidad de verificar cualquier cifra extraida antes de usarla en produccion. No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni los detalles del entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia granite4_vision; transformer multimodal con proyector de vision) |
| Parametros totales | 4.254.105.024 |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afin estandar, tamano de grupo 64 (variante MLX); el autor menciona tambien 4 bits, 8 bits y BF16 en sus pruebas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria MLX), peso de 3,97 GB |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del checkpoint base mas alla de su pertenencia a la familia granite4_vision y de su naturaleza multimodal image-text-to-text, con un proyector de vision que debe emparejarse con los pesos del modelo. Esta variante concreta aplica cuantizacion afin estandar de 6 bits con tamano de grupo 64, sin recurrir a tecnicas como LayerFit, y conserva la plantilla de chat de IBM sin modificaciones byte a byte. El checkpoint upstream probado esta fijado en el repositorio de IBM indicado en la model card.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco hay informacion sobre innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La conversion mantiene el procesador, el tokenizador y la plantilla de chat originales de IBM.

## Capacidades

- Comprension de imagenes y texto conjuntamente (pipeline image-text-to-text).
- Extraccion de graficos a CSV mediante la etiqueta de prompt chart2csv.
- Extraccion de tablas a HTML mediante la etiqueta de prompt tables_html.
- Comprension de documentos con enfasis en tablas y graficos financieros o analiticos.
- Generacion conversacional multi-turno con plantilla de chat compatible con el formato de IBM.
- Capacidad de responder preguntas cortas sobre tablas (validado en el subconjunto FinTabNetQA de TableVQA-Bench).
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de series de datos de graficos de informes: se envia la imagen del grafico con la etiqueta chart2csv y el modelo devuelve una tabla CSV con los valores, adecuado para automatizar la digitalizacion de figuras en informes periodicos o financieros.
- Conversion de tablas escaneadas a HTML estructurado: con la etiqueta tables_html el modelo genera marcado HTML de la tabla, util para pipelines de ingestion documental que necesitan tablas parseables a partir de capturas o PDFs rasterizados.
- Preguntas y respuestas sobre tablas financieras: el modelo responde preguntas cortas sobre imagenes de tablas, como demuestra la validacion sobre FinTabNetQA, apropiado para asistentes de analisis de estados contables.
- Procesamiento local en Mac con memoria unificada: al ocupar 3,97 GB de pesos y medir 5,79 GB de asignacion pico en MLX, permite ejecutar extraccion de tablas y graficos en un portatil Apple sin GPU dedicada.
- Prototipado rapido de pipelines de document understanding: la integracion con mlx-vlm permite iterar sobre prompts y plantillas en local antes de escalar a infraestructura mayor.
- Verificacion asistida de cifras en revision de documentos: el modelo puede proponer una transcripcion de tablas o graficos que un revisor humano contrasta, dado que el autor advierte de la necesidad de validar los numeros extraidos.

## Benchmarks y rendimiento

Los datos disponibles son validaciones locales del autor de la conversion, no los benchmarks publicados por IBM. Se presentan tal cual, con la advertencia de que la metrica posicional penaliza maquetaciones alternativas aunque los valores coincidan.

| Prueba | BF16 | MLX 6 bits | MLX 8 bits | GGUF Q6_K de IBM |
|---|---|---|---|---|
| Ejemplos oficiales de IBM (chart a CSV y tabla a HTML) | coincidencia exacta | coincidencia exacta | no reportado | no reportado |
| 24 graficos ChartNet reservados: precision posicional media de celdas CSV | 58,5 % | 58,3 % | no reportado | no reportado |
| 24 graficos ChartNet reservados: tablas exactas | 5/24 | 4/24 | no reportado | no reportado |
| 12 imagenes FinTabNetQA (TableVQA-Bench): respuestas cortas exactas | 8/12 | 8/12 | 8/12 | 9/12 |
| Asignacion pico MLX en ejecucion sobre graficos | 9,81 GB | 5,79 GB | 6,75 GB | no aplica |

En un caso de los 24 graficos de ChartNet se alcanzo el limite de generacion tanto en BF16 como en 6 bits. El autor senala que la variante de 8 bits no mejoro la puntuacion de tablas y que la de 4 bits sufrio una caida mayor en la puntuacion posicional de graficos.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 5,79 GB de asignacion pico medida en MLX 6 bits durante la ejecucion sobre graficos; 6,75 GB para 8 bits y 9,81 GB para BF16. Son asignaciones medidas, no requisitos minimos de RAM del sistema.
- Hardware objetivo: Apple Silicon con memoria unificada; la libreria es MLX y el autor probo con mlx-vlm 0.7.11, mlx 0.32.4 y transformers 5.20.0.
- GPU NVIDIA: no disponible para esta variante MLX; para CUDA el autor remite a las variantes GGUF oficiales de IBM.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos unos 8 GB de memoria unificada disponibles, segun las mediciones citadas.
- Opciones de despliegue: MLX con mlx-vlm; para GGUF, las variantes oficiales de IBM con su proyector de vision correspondiente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| netprojects/Granite-Vision-5.0-4B-MLX-6bit | 4,25 B | no disponible | safetensors MLX, 6 bits | Apache-2.0 | Conversion para Apple Silicon; 5,79 GB pico medidos |
| ibm-granite/granite-vision-5.0-4b (BF16) | 4,25 B | no disponible | safetensors BF16 | Apache-2.0 | Checkpoint original; 9,81 GB pico medidos en la misma prueba |
| ibm-granite/granite-vision-5.0-4b-GGUF (Q6_K) | 4,25 B | no disponible | GGUF | Apache-2.0 | 9/12 en FinTabNetQA frente a 8/12 de las variantes MLX en la comparacion del autor |

## Limitaciones y advertencias

- El propio autor advierte de que el modelo es un especialista en graficos y tablas, no un pipeline completo de maquetacion de documentos.
- Riesgo de error en la extraccion de cifras: se recomienda verificar cualquier numero extraido antes de usarlo en procesos posteriores.
- La precision posicional en graficos reservados ronda el 58 %, con solo 4 de 24 tablas exactas en 6 bits; el rendimiento en tablas complejas es limitado.
- En la comparacion reducida de FinTabNetQA, la variante GGUF Q6_K de IBM supero ligeramente a las variantes MLX (9/12 frente a 8/12).
- La cuantizacion de 4 bits degrada mas la puntuacion posicional de graficos que la de 6 bits, segun el autor.
- La plantilla de chat externa puede no cargarse automaticamente en el procesador; el ejemplo la pasa de forma explicita, lo que exige cuidado en la integracion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados y limitaciones de contexto: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero requiere mantener la atribucion a IBM Granite y a NetProjects segun los terminos de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Granite-Vision-5.0-4B-MLX-6bit
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Checkpoint upstream fijado: https://huggingface.co/ibm-granite/granite-vision-5.0-4b/tree/3f336654d2c97e104c69039dbaa86aad50754069
- Variantes GGUF oficiales de IBM: https://huggingface.co/ibm-granite/granite-vision-5.0-4b-GGUF
