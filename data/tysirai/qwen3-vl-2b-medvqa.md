# tysirai/Qwen3-VL-2B-MedVQA

## Resumen
`tysirai/Qwen3-VL-2B-MedVQA` es un modelo alojado (hosted) publicado por TysirAI que expone una interfaz específica para preguntas y respuestas visuales en el ámbito médico (medical VQA). No entrena pesos nuevos: envuelve el modelo base `Qwen/Qwen3-VL-2B-Instruct` de Qwen (commit `89644892e4d85e24eaac8bacfd4f463576704203`) y lo expone con un contrato de entrada/salida fijo (imagen + pregunta → respuesta de texto y flag de limpieza), cargando los pesos desde su repositorio original.

La propuesta es relevante porque reduce la fricción de integrar un VLM médico en pipelines: en lugar de gestionar prompts, decodificación y parseo de respuestas, el modelo define un `Prompt medvqa_short_v1` (pregunta seguida de "Answer with one word or a short phrase."), decodificación greedy, bfloat16 y un máximo de 32 tokens nuevos, con un parser (`medvqa.AnswerParser@1`) que devuelve la primera línea no vacía como respuesta.

El modelo se presenta como una pieza de investigación, no como dispositivo médico, y su uso previsto es la evaluación y el prototipado de sistemas de VQA clínica, no el diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basada en Qwen3-VL-2B-Instruct (transformer multimodal; detalles internos no disponibles en la ficha) |
| Parametros totales | 2B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la ficha indica bfloat16 para la inferencia de referencia) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento no revelados |
| Formato de pesos | safetensors (los pesos se cargan desde `Qwen/Qwen3-VL-2B-Instruct`, no se copian en este repo) |

## Arquitectura y entrenamiento
El modelo no entrena desde cero: es un envoltorio hosted sobre `Qwen/Qwen3-VL-2B-Instruct`, un VLM de 2B parámetros de la familia Qwen3-VL descrita en el informe técnico de Bai et al. (arXiv:2511.21631, 2025). La arquitectura subyacente es la del modelo base (transformer multimodal con codificador visual y decodificador de lenguaje), aunque la ficha no detalla capas, atención ni resolución de imagen.

No hay información sobre datos de entrenamiento propios: la model card declara explícitamente que los datos de entrenamiento no se revelan y que se desconoce si el modelo base contiene imágenes o preguntas de VQA-RAD o SLAKE. La inferencia de referencia se ejecutó en AMD Instinct MI300X con imágenes sintéticas, bfloat16, decodificación greedy y un límite de 32 tokens nuevos, y la ficha advierte de que un VLM puede responder de forma distinta en otro dispositivo o versión de librería.

## Capacidades
- Respuesta a preguntas visuales médicas en formato corto (una palabra o frase breve).
- Interfaz fija con dos entradas (`images`, `questions`) y dos salidas (`text:answers`, `text:clean`).
- Parser de respuesta (`medvqa.AnswerParser@1`) que extrae la primera línea no vacía.
- Flag booleano `text.clean` por elemento del batch para filtrar respuestas vacías o mal formadas.
- Capacidades multimodales heredadas del modelo base Qwen3-VL-2B-Instruct (visión + lenguaje).
- Soporte de tool calling, agentes, modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso
- Evaluación de sistemas de VQA clínica: el modelo sirve como línea base reproducible para medir exactitud en conjuntos como VQA-RAD o SLAKE, con la ventaja de que el prompt, la decodificación y el parseo están fijados.
- Prototipado de asistentes de lectura de imagen médica: permite integrar un VLM de 2B parámetros en demos de pregunta-respuesta sobre radiografías o imágenes sintéticas sin montar un pipeline propio.
- Filtrado de respuestas en producción: el flag `text:clean` permite descartar automáticamente salidas vacías o anómalas antes de mostrarlas a un usuario.
- Investigación comparativa de prompts: al estar fijado el prompt `medvqa_short_v1`, se puede aislar el efecto del modelo base frente a otras variantes del mismo tamaño.
- Docencia y formación en IA médica: sirve para ilustrar las limitaciones de los VLM en dominio clínico y la necesidad de validación humana.
- Integración en pipelines de datos: el contrato de entrada/salida (imagen + pregunta → texto + booleano) facilita el procesamiento por lotes de conjuntos de evaluación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la ficha; para un VLM de 2B parámetros en bfloat16 se puede esperar del orden de 4-6 GB de pesos, más el coste del codificador visual y de las activaciones, aunque no se aporta una cifra oficial.
- GPU recomendadas: la inferencia de referencia se ejecutó en AMD Instinct MI300X; no se especifican otras GPU.
- GPU de consumo: no confirmado; por tamaño (2B) es plausible que quepa en GPU de consumo con cuantización, pero no hay dato oficial.
- Opciones de despliegue: la ficha solo documenta la carga mediante la librería `tysirai` (`tysirai.load("hf://tysirai/Qwen3-VL-2B-MedVQA@v1")`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Qwen3-VL-2B-MedVQA | 2B | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face (hosted, 0 descargas) |
| Qwen/Qwen3-VL-2B-Instruct | 2B | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face (modelo base) |
| Otros VLM médicos de 2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa más directa es con el propio modelo base `Qwen/Qwen3-VL-2B-Instruct`: comparten pesos y licencia, y la diferencia es el envoltorio de tarea (prompt fijo, parser y flag de limpieza). No se dispone de datos de benchmarks para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias
- Modelo de investigación, no dispositivo médico: la ficha advierte explícitamente de que no debe usarse para diagnóstico.
- Datos de entrenamiento no revelados: se desconoce si el modelo base contiene imágenes o preguntas de VQA-RAD o SLAKE, lo que impide descartar contaminación en evaluaciones.
- Riesgo de alucinación: como todo VLM, puede generar respuestas plausibles pero incorrectas; el flag `text:clean` solo detecta respuestas vacías o mal formadas, no errores clínicos.
- Fidelidad dependiente del entorno: las respuestas de referencia se obtuvieron en AMD Instinct MI300X con imágenes sintéticas; el comportamiento puede variar en otra GPU o versión de librería.
- Licencia: Apache-2.0 para código y pesos, pero los datos de entrenamiento quedan fuera de esa declaración ("undisclosed").
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia comunitaria de uso ni validación independiente.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano.
- Longitud de contexto no disponible: no se puede planificar el uso con prompts largos o múltiples imágenes.

## Enlaces
- Hugging Face: https://huggingface.co/tysirai/Qwen3-VL-2B-MedVQA
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Paper: Bai et al., Qwen3-VL Technical Report, arXiv:2511.21631 (2025): https://arxiv.org/abs/2511.21631
