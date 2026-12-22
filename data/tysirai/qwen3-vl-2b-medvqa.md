# tysirai/Qwen3-VL-2B-MedVQA

## Resumen

tysirai/Qwen3-VL-2B-MedVQA es un modelo alojado (hosted) publicado por TysirAI para la tarea de respuesta visual a preguntas en el dominio médico (medical/vqa). No se trata de un modelo entrenado desde cero, sino de un grafo de inferencia que envuelve los pesos originales de Qwen/Qwen3-VL-2B-Instruct (commit `89644892e4d8`) y los expone con una interfaz específica de pregunta-respuesta sobre imágenes médicas. Los pesos no se copian en el repositorio: se cargan en tiempo de ejecución desde el repositorio de Qwen.

El modelo resuelve el problema de formular preguntas en lenguaje natural sobre imágenes médicas (radiografías, tomografías y otras modalidades de imagen clínica) y obtener respuestas breves. Su relevancia radica en que permite evaluar de forma reproducible un VLM de 2.000 millones de parámetros en benchmarks estándar de VQA médica (VQA-RAD y SLAKE) mediante un prompt fijo (`medvqa_short_v1`), decodificación greedy y un parser de respuesta determinista.

La ficha se publica bajo licencia Apache-2.0 en código y pesos, con datos de entrenamiento no revelados. El modelo está pensado para investigación y evaluación, no como dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (vision-language model) basado en Qwen3-VL-2B-Instruct; detalles internos no disponibles |
| Parametros totales | ~2B (según el nombre del modelo base Qwen3-VL-2B-Instruct) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la evaluación se realizó en bfloat16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento no revelados |
| Formato de pesos | safetensors (los pesos se cargan desde Qwen/Qwen3-VL-2B-Instruct, no se copian en este repo) |

## Arquitectura y entrenamiento

El modelo es un envoltorio de inferencia sobre Qwen/Qwen3-VL-2B-Instruct, un VLM de la familia Qwen3-VL descrita en el informe técnico de Bai et al. (arXiv:2511.21631, 2025). No se ha realizado entrenamiento adicional ni ajuste fino específico para el dominio médico: la model card indica explícitamente "zero-shot use of Qwen/Qwen3-VL-2B-Instruct" para VQA médica. La arquitectura interna (transformer, atención, visión encoder) no se detalla en la información disponible y debe consultarse en el informe técnico de Qwen3-VL.

El pipeline de evaluación fija un prompt (`medvqa_short_v1`) en el que a cada imagen se le formula su pregunta seguida de la instrucción "Answer with one word or a short phrase.". La decodificación es greedy, con un máximo de 32 tokens nuevos, pesos en bfloat16 y un parser (`medvqa.AnswerParser@1`) que extrae la primera línea no vacía como respuesta. Los datos de entrenamiento del modelo base no se han revelado, por lo que no se puede confirmar si Qwen3-VL-2B-Instruct fue expuesto a las imágenes o preguntas de VQA-RAD o SLAKE durante su preentrenamiento.

## Capacidades

- Respuesta visual a preguntas (VQA) sobre imágenes médicas: recibe una imagen y una pregunta en texto y devuelve una respuesta corta.
- Interfaz estructurada con dos entradas (`images` de tipo image, `questions` de tipo text) y dos salidas (`text:answers` y `text:clean`, un tensor booleano que indica si la respuesta es válida).
- Evaluación determinista: prompt fijo, decodificación greedy y parser de respuesta, lo que facilita la reproducibilidad.
- Capacidades generales heredadas de Qwen3-VL-2B-Instruct (generación de texto, razonamiento, código, matemáticas, visión general): no disponibles en detalle en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Evaluación reproducible de VLM en VQA médica: el modelo permite ejecutar VQA-RAD y SLAKE con un prompt y parser fijos, lo que facilita comparar resultados entre ejecuciones y entre modelos de la misma familia.
- Investigación en dominio clínico zero-shot: sirve como línea base para medir cuánto sabe un VLM de 2B sobre imágenes médicas sin ajuste fino, antes de invertir en fine-tuning o datos propios.
- Prototipado de asistentes de triaje visual: en un entorno de investigación, se puede usar para responder preguntas cerradas (por ejemplo, "¿es una radiografía de tórax?") sobre imágenes de prueba, aprovechando su formato de respuesta corta.
- Generación de conjuntos de datos sintéticos de preguntas-respuesta: el modelo puede anotar imágenes médicas de dominio público con respuestas breves que luego se revisan manualmente para construir datasets de entrenamiento.
- Comparación de cuantizaciones y dispositivos: al ser un modelo de 2B, se puede desplegar en GPUs de consumo para estudiar cómo varía la precisión de VQA-RAD/SLAKE según la cuantización o el hardware.
- Validación de pipelines de inferencia: la salida `text:clean` (tensor booleano) permite filtrar respuestas mal formadas en un pipeline de evaluación automatizada.
- Docencia y formación: como ejemplo práctico de cómo se envuelve un VLM de Qwen3-VL con una interfaz de tarea específica y un parser determinista.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados, `verified: false`) en el model-index de la model card:

| Dataset | Metrica | Valor |
|---|---|---|
| VQA-RAD (test, v1) | exact_match | 49,89 |
| VQA-RAD (test, v1) | exact_match_closed | 72,51 |
| VQA-RAD (test, v1) | exact_match_open | 21,50 |
| VQA-RAD (test, v1) | token_recall | 53,20 |
| VQA-RAD (test, v1) | token_recall_closed | 72,51 |
| VQA-RAD (test, v1) | token_recall_open | 28,96 |
| SLAKE (test, v1) | exact_match | 48,44 |
| SLAKE (test, v1) | exact_match_closed | 75,00 |
| SLAKE (test, v1) | exact_match_open | 31,32 |
| SLAKE (test, v1) | token_recall | 53,95 |
| SLAKE (test, v1) | token_recall_closed | 75,24 |
| SLAKE (test, v1) | token_recall_open | 40,22 |

Los promedios publicados en el model-index (`medvqa/vqa-rad@v1 average` y `medvqa/slake@v1 average`, revisión 2026.1) coinciden con los valores anteriores. El autor indica que las respuestas de fidelidad se generaron en AMD Instinct MI300X con imágenes sintéticas, y que un VLM puede responder de forma distinta en otro dispositivo o versión de librería.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un VLM de ~2B en bfloat16 se estima del orden de 4-6 GB de pesos más el coste del vision encoder y del KV cache (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: la evaluación de fidelidad se realizó en AMD Instinct MI300X; no se indican GPUs concretas para inferencia.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090), aunque no está confirmado en la información disponible.
- Opciones de despliegue: la model card muestra el uso mediante la librería `tysirai` (`tysirai.load("hf://tysirai/Qwen3-VL-2B-MedVQA@v1")`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; al cargar los pesos desde Qwen/Qwen3-VL-2B-Instruct, en principio podrían aplicarse las herramientas compatibles con ese modelo base, pero no está documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VQA-RAD exact_match | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Qwen3-VL-2B-MedVQA | ~2B | no disponible | 49,89 (declarado, no verificado) | Apache-2.0 | Hugging Face (hosted) |
| Qwen/Qwen3-VL-2B-Instruct | ~2B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otros VLM médicos de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye resultados de otros modelos comparables en VQA-RAD o SLAKE, por lo que no se puede establecer una comparativa cuantitativa con alternativas. El único punto de referencia directo es Qwen/Qwen3-VL-2B-Instruct, que es el modelo base sobre el que se construye este envoltorio; no se han publicado sus métricas en estos datasets en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo zero-shot sobre un VLM general, puede heredar sesgos del modelo base y de sus datos de preentrenamiento.
- Riesgo de alucinación: presente, como en cualquier VLM; el prompt fuerza respuestas de una palabra o frase corta, lo que puede producir respuestas plausibles pero incorrectas, especialmente en preguntas abiertas (exact_match_open de 21,50 en VQA-RAD y 31,32 en SLAKE).
- Limitaciones de contexto o idioma: no disponibles; no se especifican idiomas soportados ni longitud de contexto.
- Restricciones de licencia: código y pesos bajo Apache-2.0; los datos de entrenamiento no se han revelado, por lo que no se puede confirmar si el modelo base fue expuesto a las imágenes o preguntas de VQA-RAD o SLAKE (riesgo de contaminación de benchmarks).
- Caveat para producción: es un modelo de investigación, no un dispositivo médico; la model card indica explícitamente que no debe usarse para diagnóstico.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- La fidelidad de las respuestas se validó en AMD Instinct MI300X con imágenes sintéticas; el comportamiento puede variar en otro hardware o versión de librería.
- El repositorio tiene un tamaño de 0.0 GB porque los pesos no se copian: se cargan desde Qwen/Qwen3-VL-2B-Instruct en el commit `89644892e4d85e24eaac8bacfd4f463576704203`, por lo que la disponibilidad del modelo depende de que ese repositorio siga accesible.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/Qwen3-VL-2B-MedVQA
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Paper Qwen3-VL: https://arxiv.org/abs/2511.21631
- Resultados VQA-RAD: https://huggingface.co/datasets/tysirai/Medical-VQA-RAD-Leaderboard-results/tree/2026.1
- Resultados SLAKE: https://huggingface.co/datasets/tysirai/Medical-VQA-SLAKE-Leaderboard-results/tree/2026.1
