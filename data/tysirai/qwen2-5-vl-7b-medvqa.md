# tysirai/Qwen2.5-VL-7B-MedVQA

## Resumen

tysirai/Qwen2.5-VL-7B-MedVQA es una variante de inferencia cero-shot (zero-shot) del modelo multimodal Qwen2.5-VL-7B-Instruct, publicada por TysirAI para la tarea de respuesta visual a preguntas en el ambito medico (medical VQA). No se trata de un modelo reentrenado con datos clinicos: el grafo carga los pesos originales de Qwen/Qwen2.5-VL-7B-Instruct (commit `cc594898137f`) desde su repositorio de Hugging Face y aplica un prompt y un parser de respuesta especificos para VQA medica.

El modelo resuelve el problema de obtener respuestas cortas y evaluables a preguntas sobre imagenes medicas (radiografias, cortes de resonancia, etc.), con una interfaz tipada (`images`, `questions` a la salida `text:answers` y `text:clean`). Su relevancia radica en que permite reproducir una evaluacion estandarizada sobre los conjuntos VQA-RAD y SLAKE con un pipeline abierto (Apache-2.0), lo que facilita la comparacion de modelos de vision-lenguaje en el dominio biomedico.

El modelo base tiene aproximadamente 7.000 millones de parametros, es un modelo de vision-lenguaje (VLM) con arquitectura transformer y ventana de contexto humana no especificada en la informacion disponible. El repositorio en Hugging Face apenas ocupa 0,0 GB porque no duplica los pesos: apunta a los externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision-lenguaje (VLM), derivado de Qwen2.5-VL-7B-Instruct |
| Parametros totales | 7B (según nombre del modelo; no detallado en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos externos se cargan en bfloat16 en los runs documentados) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos; datos de entrenamiento no divulgados) |
| Formato de pesos | safetensors (referenciados externamente desde Qwen/Qwen2.5-VL-7B-Instruct) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-VL-7B-Instruct, un modelo de vision-lenguaje del equipo Qwen presentado en el informe tecnico de Bai et al. (arXiv:2502.13923, 2025). El modelo procesa imagenes junto con texto y genera respuestas textuales; en esta variante se emplea en modo zero-shot sin ajuste fino sobre datos medicos, cargando los pesos originales en bfloat16.

El procedimiento de evaluacion especifica un prompt `medvqa_short_v1`: a cada imagen se le formula su pregunta seguida de "Answer with one word or a short phrase.", decodificacion greedy, maximo de 32 tokens nuevos, y se extrae como respuesta la primera linea no vacia (`medvqa.AnswerParser@1`). Los datos de entrenamiento del modelo base no han sido divulgados (`undisclosed`); no se especifica RLHF, DPO ni otra etapa de alineamiento en la informacion proporcionada.

## Capacidades

- Respuesta visual a preguntas (VQA) sobre imagenes medicas: el modelo responde a preguntas cortas sobre una imagen y devuelve una anotacion limpia.
- Generacion de texto a partir de imagenes y texto combinado (interfaz multimodal de entrada: `images` y `questions`).
- Respuestas orientadas a evaluacion: parser de primera linea no vacia que facilita el calculo de exact match y token recall.
- Uso en modo zero-shot sin ajuste adicional sobre el dominio medico.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Modo de pensamiento (etiquetas think): no descrito en la informacion disponible.

## Casos de uso

- Evaluacion comparativa de modelos VQA medicos: usar el pipeline `medvqa_short_v1` y el parser de respuesta para reproducir las puntuaciones de VQA-RAD y SLAKE y compararlas con otros VLM bajo el mismo protocolo.
- Triage de radiografias en investigacion: plantear preguntas binarias tipo "Is there a pleural effusion?" sobre radiografias de torax y obtener respuestas cortas que sirvan como senal preliminar para revision clinica, sin constituir diagnostico.
- Generacion de descripciones breves en conjuntos anotados: producir respuestas de una linea para preguntas cerradas (si/no) y abiertas (localizacion, patologia) que alimenten tablas de resultados.
- Prototipado de asistentes de soporte a la lectura de imagenes en entornos de laboratorio: gracias a la interfaz tipada (`images`, `questions`), se integra en notebooks y scripts de investigacion sin infraestructura compleja.
- Filtro de calidad en estudios retrospectivos: pasar grandes lotes de imagenes con preguntas estandarizadas y analizar la distribucion de respuestas limpias para detectar casos que requieran revision humana.
- Investigacion sobre sesgos y robustez de VLM en salud: comparar el comportamiento zero-shot del modelo base en preguntas abiertas frente a cerradas, dado que las puntuaciones de VQA-RAD y SLAKE separan ambos tipos.
- Documentacion y monitorizacion de pipelines: registrar la salida `text:clean` (booleano) para marcar respuestas vacias o malformadas durante la ejecucion.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (sin verificacion independiente, `verified: false`), tomados del model-index de la model card.

| Dataset | Metrica | Valor |
|---|---|---|
| VQA-RAD (test) | exact_match | 54,55 |
| VQA-RAD (test) | exact_match_closed | 73,31 |
| VQA-RAD (test) | exact_match_open | 31,00 |
| VQA-RAD (test) | token_recall | 57,77 |
| VQA-RAD (test) | token_recall_closed | 73,31 |
| VQA-RAD (test) | token_recall_open | 38,28 |
| SLAKE (test) | exact_match | 48,92 |
| SLAKE (test) | exact_match_closed | 72,84 |
| SLAKE (test) | exact_match_open | 33,49 |
| SLAKE (test) | token_recall | 51,16 |
| SLAKE (test) | token_recall_closed | 72,84 |
| SLAKE (test) | token_recall_open | 37,18 |

Las medias de `medvqa/vqa-rad@v1 average` y `medvqa/slake@v1 average` coinciden con los valores anteriores (54,55 y 48,92 en exact_match, respectivamente).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion; para un modelo de 7B en bfloat16 el orden de magnitud habitual ronda los 14-16 GB de pesos mas memoria de activacion y cache de vision.
- GPU recomendadas: no disponibles en la informacion; la ficha no enumera modelos de GPU concretos.
- Cabe en GPU de consumo: no disponible en la informacion.
- Opciones de despliegue: la interfaz expuesta es la libreria `tysirai` con `tysirai.load("hf://tysirai/Qwen2.5-VL-7B-MedVQA@v1")`; soporte para vLLM, llama.cpp, Ollama o TGI no disponible en la informacion.
- Latencia y throughput: no disponibles en la informacion. La configuracion documentada usa decodificacion greedy y un maximo de 32 tokens nuevos por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| tysirai/Qwen2.5-VL-7B-MedVQA | 7B | no disponible | Apache-2.0 | VQA-RAD EM 54,55; SLAKE EM 48,92; zero-shot, sin reentrenamiento |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | no disponible | Apache-2.0 | Modelo base, pesos originales referenciados por esta ficha |
| Otros modelos medical VQA | no disponible | no disponible | no disponible | Sin datos de comparacion en la informacion proporcionada |

Como el modelo es una envoltura zero-shot del modelo base, su rendimiento principal queda determinado por Qwen2.5-VL-7B-Instruct; la ficha no proporciona metricas de terceros para una comparativa cuantitativa.

## Limitaciones y advertencias

- No es un modelo entrenado con datos clinicos: se trata de uso zero-shot del modelo base; la card indica explicitamente que el ejemplo software no constituye un diagnostico.
- Riesgo de alucinacion relevante en el dominio medico: las respuestas de una linea pueden ser plausibles pero incorrectas; cualquier uso asistencial exige supervision profesional.
- Las metricas declaradas no estan verificadas (`verified: false`) y provienen de un tablero del propio publicador (TysirAI), no de una evaluacion independiente.
- Sesgos conocidos: no disponibles en la informacion; al derivar del modelo base, hereda los sesgos de los datos de entrenamiento de Qwen2.5-VL, que no han sido divulgados.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache-2.0 para codigo y pesos, que permite uso comercial, pero los datos de entrenamiento del modelo base estan marcados como `undisclosed`, lo que limita la trazabilidad y el cumplimiento regulatorio en entornos sanitarios.
- El repositorio no contiene los pesos (0,0 GB); la inferencia depende de la disponibilidad y del commit fijado `cc594898137f` del repositorio Qwen/Qwen2.5-VL-7B-Instruct.
- El prompt y el parser fijan el formato de salida (una palabra o frase corta, maximo 32 tokens); respuestas mas largas o explicativas no estan soportadas en este pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Qwen2.5-VL-7B-MedVQA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Paper: Bai et al., Qwen2.5-VL Technical Report, arXiv:2502.13923 (https://arxiv.org/abs/2502.13923)
- Dataset de resultados VQA-RAD: https://huggingface.co/datasets/tysirai/Medical-VQA-RAD-Leaderboard-results/tree/2026.1
- Dataset de resultados SLAKE: https://huggingface.co/datasets/tysirai/Medical-VQA-SLAKE-Leaderboard-results/tree/2026.1
- Ejemplo de imagen: https://github.com/tysirai/examples/blob/samples-v1/samples/cxr/chest-pa.jpg
- README de ejemplos y licencias: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
