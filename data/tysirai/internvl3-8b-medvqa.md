# tysirai/InternVL3-8B-MedVQA

## Resumen

InternVL3-8B-MedVQA es un modelo de vision-lenguaje (VLM) publicado por el usuario tysirai en Hugging Face, orientado especificamente a la tarea de respuesta visual a preguntas en el ambito medico (medical VQA). No es un entrenamiento nuevo: se trata de un paquete de inferencia en zero-shot que envuelve los pesos originales de OpenGVLab/InternVL3-8B-hf (commit 259a3b64a146) y define una interfaz concreta (imagen + pregunta como entrada, respuesta de texto como salida) junto con un prompt fijo y un parser de respuesta.

El modelo base es InternVL3-8B, un VLM de 8.000 millones de parametros desarrollado por OpenGVLab y descrito en el paper arXiv:2504.10479 (Zhu et al., 2025). La variante MedVQA anade una capa de evaluacion reproducible sobre los conjuntos de datos VQA-RAD y SLAKE, con metricas de exact match y token recall desglosadas en preguntas abiertas y cerradas. Su relevancia actual radica en que ofrece un punto de partida ligero y desplegable para investigacion en VQA medica sin necesidad de reentrenar, aunque con limitaciones claras de licencia y de uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en InternVL3-8B (transformer multimodal) |
| Parametros totales | 8.000 millones (heredados de InternVL3-8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se cargan en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Codigo: Apache-2.0; pesos: other (Qwen license); datos de entrenamiento: undisclosed |
| Formato de pesos | safetensors (cargados desde OpenGVLab/InternVL3-8B-hf) |

## Arquitectura y entrenamiento

El modelo envuelve los pesos de InternVL3-8B-hf, un VLM multimodal de 8.000 millones de parametros que combina un codificador visual con un modelo de lenguaje de la familia Qwen. InternVL3 se presenta en el paper arXiv:2504.10479 como una familia de modelos multimodales open-source con recetas avanzadas de entrenamiento y test-time. El paquete MedVQA no aporta entrenamiento adicional: es un uso zero-shot del modelo base sobre tareas de VQA medica.

La interfaz definida por tysirai recibe imagenes y preguntas, aplica el prompt `medvqa_short_v1` (cada imagen se pregunta con la instruccion "Answer with one word or a short phrase."), usa decodificacion greedy con un maximo de 32 tokens nuevos y pesos en bfloat16, y extrae la primera linea no vacia como respuesta mediante el parser `medvqa.AnswerParser@1`. Los datos de entrenamiento del modelo base no estan divulgados, por lo que no se puede confirmar si incluyen imagenes o preguntas de VQA-RAD o SLAKE.

## Capacidades

- Respuesta visual a preguntas (VQA) sobre imagenes medicas en modo zero-shot.
- Generacion de respuestas cortas (una palabra o frase breve) mediante prompt fijo y decodificacion greedy.
- Evaluacion reproducible con metricas de exact match y token recall, desglosadas en preguntas abiertas y cerradas.
- Interfaz programatica via `tysirai.load("hf://tysirai/InternVL3-8B-MedVQA@v1")` con entradas `images` y `questions` y salidas `text:answers` y `text:clean`.
- Capacidades multimodales generales heredadas de InternVL3-8B (vision y lenguaje), aunque la ficha no detalla tool calling, agentes ni modo de razonamiento.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion comparativa de VLM en VQA medica: el modelo permite reproducir las metricas declaradas sobre VQA-RAD y SLAKE con un prompt y parser fijos, util para comparar variantes de modelos en un leaderboard interno.
- Investigacion en razonamiento visual sobre radiologia: con imagenes de radiografias y preguntas cerradas, el modelo alcanza un exact match cerrado de 77,69 en VQA-RAD, adecuado para estudios exploratorios de percepcion visual.
- Prototipado de asistentes de consulta sobre imagenes medicas en entornos de laboratorio: la interfaz imagen+pregunta permite integrar el modelo en notebooks o scripts de investigacion sin infraestructura adicional.
- Generacion de lineas base (baselines) para articulos: al ser zero-shot y con pesos publicos, sirve como referencia reproducible frente a modelos afinados especificamente en datos medicos.
- Analisis de brecha abierto/cerrado: las metricas separadas (exact match abierto 24,5 frente a cerrado 77,69 en VQA-RAD) permiten estudiar donde falla el modelo en preguntas de respuesta libre frente a preguntas de si/no o seleccion.
- Validacion de pipelines de inferencia multimodal: el paquete define slots de entrada y salida y un parser de respuesta, util para probar integraciones de VLM en frameworks propios antes de pasar a modelos afinados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre los conjuntos de evaluacion:

| Dataset | Metrica | Valor |
|---|---|---|
| VQA-RAD (test) | exact_match | 54,1 |
| VQA-RAD (test) | exact_match_closed | 77,69 |
| VQA-RAD (test) | exact_match_open | 24,5 |
| VQA-RAD (test) | token_recall | 59,2 |
| VQA-RAD (test) | token_recall_closed | 77,69 |
| VQA-RAD (test) | token_recall_open | 35,99 |
| SLAKE (test) | exact_match | 66,16 |
| SLAKE (test) | exact_match_closed | 82,93 |
| SLAKE (test) | exact_match_open | 55,35 |
| SLAKE (test) | token_recall | 70,07 |
| SLAKE (test) | token_recall_closed | 82,93 |
| SLAKE (test) | token_recall_open | 61,78 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano del modelo base (8.000 millones de parametros en bfloat16) se situa en el orden de 16 GB o mas, aunque el dato no esta confirmado en la ficha.
- GPU recomendadas: no disponible; la ficha menciona que las respuestas de fidelidad se generaron en AMD Instinct MI300X con imagenes sinteticas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la libreria `tysirai` con `tysirai.load("hf://tysirai/InternVL3-8B-MedVQA@v1")`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. El modelo se apoya en InternVL3-8B-hf de OpenGVLab como base, pero no se ofrecen resultados de otros VLM medicos (por ejemplo, variantes afinadas de LLaVA-Med o Med-Flamingo) que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Modelo de investigacion, no un dispositivo medico: la propia ficha advierte de que no debe usarse para diagnostico.
- Datos de entrenamiento no divulgados: no se puede confirmar si el modelo base contiene imagenes o preguntas de VQA-RAD o SLAKE, lo que introduce riesgo de contaminacion en las metricas declaradas.
- Metricas no verificadas: todos los resultados del model-index figuran con `verified: false`.
- Rendimiento bajo en preguntas abiertas: exact match abierto de 24,5 en VQA-RAD y 55,35 en SLAKE, muy inferior al rendimiento en preguntas cerradas.
- Licencia de pesos restrictiva: "other (Qwen license)" para los pesos, lo que condiciona el uso comercial; el codigo es Apache-2.0 pero los datos de entrenamiento son undisclosed.
- Sensibilidad al dispositivo y a la version de libreria: la fidelidad se evaluo en AMD Instinct MI300X con imagenes sinteticas; un VLM puede responder de forma distinta en otro hardware o version.
- Idiomas soportados no documentados, lo que limita su uso fuera del ingles sin validacion previa.
- Longitud de contexto no disponible, relevante para conversaciones multi-turno o imagenes con mucho texto asociado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/InternVL3-8B-MedVQA
- Pesos originales: https://huggingface.co/OpenGVLab/InternVL3-8B-hf
- Paper InternVL3: https://arxiv.org/abs/2504.10479
- Resultados VQA-RAD: https://huggingface.co/datasets/tysirai/Medical-VQA-RAD-Leaderboard-results/tree/2026.1
- Resultados SLAKE: https://huggingface.co/datasets/tysirai/Medical-VQA-SLAKE-Leaderboard-results/tree/2026.1
