# tysirai/Qwen3-VL-2B-MedVQA

## Resumen

tysirai/Qwen3-VL-2B-MedVQA es un modelo alojado (hosted) publicado por TysirAI el 15 de diciembre de 2026 para la tarea de visual question answering en el ambito medico. No se trata de un modelo entrenado desde cero, sino de una configuracion de inferencia cero-shot sobre los pesos originales de Qwen/Qwen3-VL-2B-Instruct, con un prompt especifico y un parser de respuesta asociados a la tarea.

El modelo parte del backbone Qwen3-VL-2B-Instruct, un VLM de aproximadamente 2.000 millones de parametros desarrollado por el equipo Qwen, y lo envuelve en una interfaz con entradas de imagen y texto y salidas de respuestas textuales y una marca de limpieza. Resuelve preguntas sobre imagenes medicas, principalmente radiografia de torax, respondiendo con una palabra o una frase corta.

Su relevancia actual radica en que permite evaluar un VLM de ~2B de parametros en tareas de VQA medico sin reentrenamiento adicional, con licencia Apache-2.0 y publicacion de resultados en los leaderboards de VQA-RAD y SLAKE gestionados por TysirAI. El modelo lleva 786 descargas y no tiene likes al momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basado en Qwen3-VL-2B-Instruct (detalle de arquitectura interna no disponible en la informacion proporcionada) |
| Parametros totales | ~2B (derivado del nombre del modelo y del backbone; cifra exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 para los pesos en la configuracion de inferencia indicada; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no declarados (undisclosed) |
| Formato de pesos | safetensors (los pesos se cargan desde el repo Qwen/Qwen3-VL-2B-Instruct, commit 89644892e4d85e24eaac8bacfd4f463576704203) |

## Arquitectura y entrenamiento

El modelo es un envoltorio hosted de Qwen3-VL-2B-Instruct. La model card indica explicitamente que se trata de un uso cero-shot de los pesos originales de Qwen, que se cargan desde su repositorio en el commit 89644892e4d8 y no se copian en el repo de TysirAI. El tamano del repo de tysirai/Qwen3-VL-2B-MedVQA es de 0,0 GB, coherente con esta dependencia de pesos externos.

No se dispone de informacion sobre la composicion del dataset de entrenamiento (la model card declara training_data: undisclosed) ni sobre fases de RLHF o DPO. La configuracion de inferencia utilizada en la evaluacion es la siguiente: prompt medvqa_short_v1, en el que a cada imagen se le formula su pregunta seguida de la instruccion "Answer with one word or a short phrase."; decodificacion greedy; maximo de 32 tokens nuevos; pesos en bfloat16; y la respuesta se extrae como la primera linea no vacia mediante medvqa.AnswerParser@1.

## Capacidades

- Generacion de respuestas a pregunta visual directa sobre imagenes, con salida de texto corto (una palabra o frase corta).
- VQA medico cero-shot sobre radiografia de torax y otros estudios medicos presentes en VQA-RAD y SLAKE.
- Interfaz programatica con entradas images (imagen) y questions (texto) y salidas text:answers (texto) y text:clean (tensor booleano por batch indicando si la respuesta supera la limpieza/parser).
- Salida estructurada por batch: soporta B imagenes y B preguntas.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking o capacidades multimodales adicionales (audio, video) en la model card proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Evaluacion comparativa de VLMs en VQA-RAD: el modelo incluye resultados publicados sobre el split test de VQA-RAD (revision v1), lo que permite integrarlo en comparativas sobre el leaderboard TysirAI medvqa-vqa-rad 2026.1.
- Evaluacion en SLAKE: de forma analoga, los resultados publicados sobre SLAKE permiten usar el modelo como baseline frente a otros VLM medicos en ese dataset.
- Prototipado de asistentes de lectura de radiografia de torax: con el ejemplo oficial (imagen CXR PA y pregunta "Is there a pleural effusion?"), el modelo devuelve exact_match_closed del 72,51% en VQA-RAD, suficiente para validar pipelines de demostracion donde no se requiere diagnostico autonomo.
- Pipelines de investigacion con inferencia ligera: al estar construido sobre un backbone de ~2B, puede ejecutarse en GPU de consumo para generar respuestas cerradas (si/no) sobre conjuntos medicos sin depender de modelos de 70B+.
- Filtrado o clasificacion previa de preguntas medicas: usar el modelo para responder preguntas de tipo cerrado (exact_match_closed 72,51% en VQA-RAD, 75,0% en SLAKE) y marcar como dudosas las entradas donde text:clean sea falso o la respuesta sea demasiado larga para ser valida.
- Generacion de datasets de destilacion: emplear las respuestas del modelo como pseudoetiquetas de bajo coste en datos de imagen medica para inicializar un modelo propio antes de anotacion humana.
- Demostraciones en entornos educativos o de formacion: el codigo de ejemplo publico en la model card permite reproducir en pocas lineas la carga del modelo y la inferencia sobre una imagen de ejemplo (nota de la model card: la salida no constituye un diagnostico).

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, verified: false) para el run 592ffd95148aa566 (VQA-RAD) y 44231225e659154f (SLAKE), board 2026.1.

| Dataset | Metrica | Valor |
|---|---|---|
| VQA-RAD (test) | exact_match | 49,89 |
| VQA-RAD (test) | exact_match_closed | 72,51 |
| VQA-RAD (test) | exact_match_open | 21,50 |
| VQA-RAD (test) | token_recall | 53,20 |
| VQA-RAD (test) | token_recall_closed | 72,51 |
| VQA-RAD (test) | token_recall_open | 28,96 |
| SLAKE (test) | exact_match | 48,44 |
| SLAKE (test) | exact_match_closed | 75,00 |
| SLAKE (test) | exact_match_open | 31,32 |
| SLAKE (test) | token_recall | 53,95 |
| SLAKE (test) | token_recall_closed | 75,24 |
| SLAKE (test) | token_recall_open | 40,22 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; como referencia, un modelo de ~2B en bfloat16 ocuparia el orden de 4-6 GB de memoria solo en pesos, sin contar activaciones ni el codificador visual. Esta cifra es una estimacion basada en el tamano del backbone y no un dato publicado.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas de VRAM (por ejemplo RTX 3060/4060 en el limite), segun el tamano del backbone; los requisitos exactos no estan publicados.
- Opciones de despliegue: la model card solo documenta el runtime `tysirai` (carga via `tysirai.load("hf://tysirai/Qwen3-VL-2B-MedVQA@v1")`) y el acceso a los pesos originales de Qwen3-VL-2B-Instruct, con lo que los backends de despliegue habituales para Qwen3-VL pueden ser utilizables; no se indican backends soportados (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Backbone | Tamano | Contexto | Licencia | Disponibilidad | Rendimiento VQA-RAD |
|---|---|---|---|---|---|---|
| tysirai/Qwen3-VL-2B-MedVQA | Qwen3-VL-2B-Instruct | ~2B | no disponible | Apache-2.0 | Hugging Face (hosted) | exact_match 49,89; closed 72,51 |
| Qwen/Qwen3-VL-2B-Instruct | - | ~2B | no disponible | Apache-2.0 | Hugging Face | Es el backbone; sin evaluacion VQA-RAD publicada en la informacion disponible |
| Otros VLM medicos de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos de otros VLM medicos comparables en la informacion disponible, por lo que la comparativa se limita al backbone original y a la ausencia de cifras para alternativas.

## Limitaciones y advertencias

- Es un uso cero-shot de Qwen3-VL-2B-Instruct, sin entrenamiento especifico en el ambito medico declarado: el comportamiento sobre casos fuera de VQA-RAD y SLAKE puede degradarse.
- Los datos de entrenamiento del modelo base no estan declarados (undisclosed), por lo que no se puede auditar su procedencia.
- Los benchmarks son declarados por el autor (medvqa-vqa-rad board 2026.1, run 592ffd95148aa566; medvqa-slake board 2026.1, run 44231225e659154f) y figuran como `verified: false`; no han sido verificados de forma independiente.
- Rendimiento desequilibrado entre preguntas cerradas y abiertas: exact_match_closed 72,51 frente a exact_match_open 21,50 en VQA-RAD (31,32 en SLAKE). Las preguntas abiertas son un punto debil claro.
- Riesgo de alucinacion en contexto clinico: la model card advierte de que el ejemplo es software y la salida no constituye un diagnostico. El modelo no debe usarse como herramienta de decision clinica sin supervision profesional.
- Licencia Apache-2.0 para codigo y pesos; no se especifica licencia para los datos de entrenamiento. El uso comercial esta permitido por Apache-2.0, pero conviene revisar la licencia del backbone Qwen3-VL-2B-Instruct (tambien Apache-2.0 segun la model card).
- Dependencia de pesos externos: el repo hosted no distribuye los pesos (tamano 0,0 GB); la inferencia requiere acceso a Qwen/Qwen3-VL-2B-Instruct en el commit fijado, por lo que su reproducibilidad depende de la disponibilidad de ese repositorio.
- Idiomas soportados y longitud de contexto no declarados: no se puede garantizar el rendimiento multilingue ni el manejo de contextos largos.
- Dependencia del runtime `tysirai`: la interfaz documentada es especifica de esa libreria; la integracion con backends estandar no esta documentada.
- El parser de respuesta (medvqa.AnswerParser@1) impone formato de salida de una linea no vacia y hasta 32 tokens nuevos en la evaluacion; respuestas mas largas pueden truncarse o descartarse.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/Qwen3-VL-2B-MedVQA
- Backbone original: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Paper de referencia: Bai et al., Qwen3-VL Technical Report, arXiv:2511.21631 (2025)
- Leaderboard VQA-RAD: https://huggingface.co/datasets/tysirai/Medical-VQA-RAD-Leaderboard-results/tree/2026.1
- Leaderboard SLAKE: https://huggingface.co/datasets/tysirai/Medical-VQA-SLAKE-Leaderboard-results/tree/2026.1
- Ejemplos y muestra de imagen: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Imagen de ejemplo CXR PA: https://raw.githubusercontent.com/tysirai/examples/samples-v1/samples/cxr/chest-pa.jpg
