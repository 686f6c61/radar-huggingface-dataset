# tysirai/Qwen2.5-VL-7B-MedVQA

## Resumen

`tysirai/Qwen2.5-VL-7B-MedVQA` es un modelo alojado (hosted) publicado por TysirAI en Hugging Face que aplica el modelo vision-language Qwen2.5-VL-7B-Instruct de Alibaba en modo zero-shot a la tarea de respuesta a preguntas visuales sobre imagenes medicas (medical VQA). No se trata de un ajuste fino con pesos propios: el repositorio declara 0.0 GB y carga los pesos originales desde `Qwen/Qwen2.5-VL-7B-Instruct` (commit `cc594898137f`) en tiempo de ejecucion, sin copiarlos.

El interes practico del modelo es que ofrece una interfaz estandarizada (entrada de imagen y texto, salida de respuestas y una marca de limpieza) junto con evaluaciones publicadas en los conjuntos de referencia VQA-RAD y SLAKE, lo que permite comparar rapidamente el rendimiento zero-shot de un VLM generalista de 7B en dominios clinicos sin necesidad de entrenar nada.

La arquitectura subyacente es la de Qwen2.5-VL-7B, un transformer multimodal de 7.000 millones de parametros con codificador visual y contexto largo, pero los datos concretos de arquitectura, contexto y cuantizacion no se detallan en la ficha del repositorio y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basado en Qwen2.5-VL-7B-Instruct (transformer multimodal con codificador visual); detalles de capas y atencion no disponibles |
| Parametros totales | 7B (segun el nombre del modelo y los pesos originales Qwen2.5-VL-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; la evaluacion de fidelidad se realizo en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no revelados |
| Formato de pesos | safetensors (los pesos se cargan desde el repositorio externo Qwen/Qwen2.5-VL-7B-Instruct, commit `cc594898137f460bfe9f0759e9844b3ce807cfb5`) |

## Arquitectura y entrenamiento

El modelo no entrena pesos nuevos: es un envoltorio de inferencia zero-shot sobre `Qwen/Qwen2.5-VL-7B-Instruct`, un vision-language model de 7B parametros desarrollado por el equipo Qwen de Alibaba y descrito en el informe tecnico "Qwen2.5-VL Technical Report" (arXiv:2502.13923, 2025). El repositorio declara explicitamente que los pesos se cargan desde la fuente original en el commit indicado y no se copian en el propio repositorio.

El protocolo de evaluacion esta documentado en la model card: prompt `medvqa_short_v1`, que presenta cada imagen junto a su pregunta y la instruccion "Answer with one word or a short phrase"; decodificacion greedy con un maximo de 32 tokens nuevos, pesos en bfloat16 y un parser (`medvqa.AnswerParser@1`) que toma como respuesta la primera linea no vacia. Los datos de entrenamiento del modelo base no se revelan, por lo que no se puede confirmar si los pesos han visto imagenes o preguntas de VQA-RAD o SLAKE. Las pruebas de fidelidad se ejecutaron en AMD Instinct MI300X con imagenes sinteticas.

## Capacidades

- Respuesta a preguntas visuales sobre imagenes medicas en modalidad zero-shot (entrada: imagen y pregunta en texto; salida: respuesta corta).
- Generacion de texto corto y controlado: el prompt fuerza respuestas de una palabra o frase breve, con limite de 32 tokens nuevos.
- Interfaz programatica estandarizada mediante la libreria `tysirai`, con salidas `text:answers` y `text:clean` (tensor booleano de limpieza de la respuesta).
- Capacidades generales heredadas del modelo base Qwen2.5-VL-7B-Instruct (vision, texto, razonamiento multimodal), aunque la ficha no las documenta de forma especifica.
- Soporte de tool calling, agentes, modo thinking y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion comparativa de VLMs en dominios clinicos: el modelo permite obtener metricas zero-shot sobre VQA-RAD y SLAKE con un protocolo fijo (prompt `medvqa_short_v1`, greedy, 32 tokens) y comparar directamente con otros modelos del leaderboard de TysirAI.
- Prototipado de asistentes de lectura de imagenes radiologicas: dado el rendimiento en preguntas cerradas (exact_match_closed de 73,31 en VQA-RAD), es util para experimentos academicos sobre clasificacion y respuesta breve a partir de imagenes medicas.
- Investigacion en procesamiento de lenguaje natural clinico: sirve como linea base zero-shot para estudiar la brecha entre preguntas abiertas y cerradas en VQA medica, con una diferencia de 73,31 frente a 31,00 en exact match.
- Validacion de pipelines de inferencia multimodal: la interfaz `tysirai.load` con entradas `images` y `questions` y salidas tipadas facilita integrar el modelo en cuadernos y scripts de evaluacion reproducibles.
- Analisis de robustez y fidelidad: las pruebas de fidelidad sobre imagenes sinteticas en MI300X permiten estudiar la variabilidad de respuestas de un VLM segun dispositivo y version de libreria.
- Docencia y formacion en IA medica: como ejemplo documentado de envoltorio zero-shot sobre un VLM abierto con licencia Apache-2.0 y metricas publicadas, sin necesidad de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Dataset | Metrica | Valor |
|---|---|---|
| VQA-RAD (test, v1) | exact_match | 54,55 |
| VQA-RAD (test, v1) | exact_match_closed | 73,31 |
| VQA-RAD (test, v1) | exact_match_open | 31,00 |
| VQA-RAD (test, v1) | token_recall | 57,77 |
| VQA-RAD (test, v1) | token_recall_closed | 73,31 |
| VQA-RAD (test, v1) | token_recall_open | 38,28 |
| SLAKE (test, v1) | exact_match | 48,92 |
| SLAKE (test, v1) | exact_match_closed | 72,84 |
| SLAKE (test, v1) | exact_match_open | 33,49 |
| SLAKE (test, v1) | token_recall | 51,16 |
| SLAKE (test, v1) | token_recall_closed | 72,84 |
| SLAKE (test, v1) | token_recall_open | 37,18 |

Las medias agregadas (`medvqa/vqa-rad@v1 average` y `medvqa/slake@v1 average`, revision 2026.1) coinciden con los valores anteriores. Las ejecuciones proceden de los tableros "TysirAI medvqa-vqa-rad board 2026.1" (run `7bcec5fdb5df4dfa`) y "TysirAI medvqa-slake board 2026.1" (run `39f1ba19461330ae`). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 14-16 GB para un modelo de 7B parametros, mas el coste del codificador visual y de las imagenes de entrada; no se proporciona una cifra oficial.
- GPU recomendadas: AMD Instinct MI300X es la plataforma usada en las pruebas de fidelidad del autor. Para el modelo base de 7B son adecuadas GPU con 16-24 GB o mas (A100, H100, L40S, RTX 4090).
- Cabe en GPU de consumo: si, en tarjetas con al menos 16 GB de VRAM en bfloat16; con cuantizacion a 8 o 4 bits cabria en GPUs de 8-12 GB, aunque el repositorio no documenta cuantizaciones soportadas.
- Opciones de despliegue: la via documentada es la libreria `tysirai` (`tysirai.load("hf://tysirai/Qwen2.5-VL-7B-MedVQA@v1")`). Para el modelo base Qwen2.5-VL-7B-Instruct son habituales vLLM, TGI, llama.cpp y Ollama, pero no se confirma compatibilidad especifica en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel estructural:

| Modelo | Parametros | Contexto | Benchmarks VQA-RAD / SLAKE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Qwen2.5-VL-7B-MedVQA | 7B | no disponible | exact_match 54,55 / 48,92 (declarados por el autor) | Apache-2.0 | Hugging Face (envoltorio hosted) |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigacion, no un dispositivo medico: la propia model card advierte que no debe usarse para diagnostico.
- No es un ajuste fino: es uso zero-shot del modelo base, por lo que su rendimiento en VQA medica depende por completo de Qwen2.5-VL-7B-Instruct y del prompt fijado.
- Los datos de entrenamiento del modelo base no se revelan, asi que no se puede descartar contaminacion con imagenes o preguntas de VQA-RAD o SLAKE.
- Riesgo de alucinacion: como todo VLM, puede generar respuestas plausibles pero incorrectas, especialmente en preguntas abiertas (exact_match_open de 31,00 en VQA-RAD y 33,49 en SLAKE).
- El rendimiento puede variar segun dispositivo y version de libreria; las pruebas de fidelidad se hicieron en MI300X con imagenes sinteticas.
- Las metricas publicadas estan marcadas como no verificadas (`verified: false`) y proceden de ejecuciones del propio autor.
- Licencia Apache-2.0 para codigo y pesos; los datos de entrenamiento tienen licencia no revelada.
- Idiomas soportados y longitud de contexto no documentados en el repositorio.
- El repositorio tiene un tamano de 0.0 GB: la inferencia requiere descargar los pesos desde el repositorio externo de Qwen.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/tysirai/Qwen2.5-VL-7B-MedVQA
- Pesos originales: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct (commit `cc594898137f460bfe9f0759e9844b3ce807cfb5`)
- Paper: Bai et al., Qwen2.5-VL Technical Report, arXiv:2502.13923 (2025): https://arxiv.org/abs/2502.13923
- Resultados VQA-RAD: https://huggingface.co/datasets/tysirai/Medical-VQA-RAD-Leaderboard-results/tree/2026.1
- Resultados SLAKE: https://huggingface.co/datasets/tysirai/Medical-VQA-SLAKE-Leaderboard-results/tree/2026.1
