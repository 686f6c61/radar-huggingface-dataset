# tysirai/LLaVA-NeXT-Mistral-7B-MedVQA

## Resumen

tysirai/LLaVA-NeXT-Mistral-7B-MedVQA es un modelo de vision-lenguaje (VLM) orientado a respuesta visual a preguntas medicas (medical VQA), publicado por el usuario tysirai bajo el marco de despliegue `tysirai` (modelo de tipo `hosted`). No se trata de un entrenamiento nuevo: la model card indica explicitamente que es un uso zero-shot de los pesos de `llava-hf/llava-v1.6-mistral-7b-hf` (commit `2424fdd47412`), cargados desde su repositorio original y no copiados en este repo. El modelo expone una interfaz de dos entradas (`images` de tipo imagen y `questions` de texto) y dos salidas (`text:answers` y `text:clean`).

El interes practico del modelo reside en que empaqueta un pipeline reproducible de evaluacion medica: prompt fijo `medvqa_short_v1`, decodificacion greedy, maximo de 32 tokens nuevos, pesos en bfloat16 y un parser de respuesta (`medvqa.AnswerParser@1`) que toma la primera linea no vacia. Sobre esa configuracion se reportan resultados en VQA-RAD y SLAKE, dos de los benchmarks de referencia en VQA medica. Es relevante ahora porque permite reproducir y comparar rapidamente el rendimiento zero-shot de un VLM generico de 7B en dominio clinico sin reentrenar.

El modelo se distribuye con licencia Apache-2.0 (codigo y pesos), aunque los datos de entrenamiento originales se declaran como no divulgados (`undisclosed`). El repositorio tiene 227 descargas y 0 likes en el momento de la consulta, y un tamano de repo de 0.0 GB, coherente con que los pesos se cargan externamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basada en LLaVA-NeXT con backbone de lenguaje Mistral-7B (arquitectura exacta del backbone no detallada en la model card) |
| Parametros totales | 7B (segun el nombre del modelo y el repo base `llava-v1.6-mistral-7b-hf`; cifra exacta no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card solo menciona pesos en bfloat16 para la evaluacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: no divulgados |
| Formato de pesos | safetensors (tag de Hugging Face); pesos cargados externamente desde `llava-hf/llava-v1.6-mistral-7b-hf` |

## Arquitectura y entrenamiento

El modelo es un envoltorio de inferencia sobre LLaVA-NeXT con backbone Mistral-7B. LLaVA-NeXT (Liu et al., 2024) es una familia de VLMs que conecta un codificador visual con un modelo de lenguaje mediante un proyector, y en su version 1.6 introduce mejoras en razonamiento, OCR y conocimiento del mundo respecto a LLaVA-1.5. La model card no detalla el codificador visual concreto, la resolucion de imagen ni el numero de tokens visuales por imagen; esos datos deben consultarse en el repositorio original `llava-hf/llava-v1.6-mistral-7b-hf`.

No hay entrenamiento propio documentado en este repositorio: se trata de inferencia zero-shot con los pesos originales. El pipeline de evaluacion esta completamente especificado: prompt `medvqa_short_v1`, que anade a cada pregunta la instruccion "Answer with one word or a short phrase."; decodificacion greedy; limite de 32 tokens nuevos; pesos en bfloat16; y extraccion de la primera linea no vacia como respuesta final mediante `medvqa.AnswerParser@1`. La model card advierte que los datos de entrenamiento del modelo base no se divulgan, por lo que no se puede descartar que contengan imagenes o preguntas de VQA-RAD o SLAKE (riesgo de contaminacion de benchmark).

## Capacidades

- Respuesta visual a preguntas (VQA) en dominio medico: recibe una imagen y una pregunta en texto y devuelve una respuesta corta.
- Generacion de texto condicionada por imagen, heredada del backbone Mistral-7B de LLaVA-NeXT.
- Razonamiento visual y OCR basicos, segun las capacidades declaradas para LLaVA-NeXT 1.6 en el blog de referencia.
- Salida estructurada con dos campos: `text:answers` (respuesta) y `text:clean` (tensor booleano que indica si la respuesta es limpia o valida).
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni capacidades multilingues especificas.
- No se documenta soporte de conversacion multi-turno en esta interfaz concreta (entradas fijas `images` + `questions`).

## Casos de uso

- Evaluacion reproducible de VQA medica: el modelo permite ejecutar el benchmark VQA-RAD y SLAKE con un prompt y parser fijos, lo que facilita comparar resultados entre versiones y dispositivos sin variar la configuracion de inferencia.
- Linea base zero-shot para investigacion clinica: sirve como referencia de partida antes de aplicar fine-tuning en un dataset medico propio, ya que su rendimiento en dominio clinico esta medido y documentado.
- Clasificacion de preguntas cerradas en imagenes radiologicas: con un 62.55 de exact match en preguntas cerradas de VQA-RAD, el modelo es util para tareas de respuesta si/no o de opcion unica sobre imagenes medicas en entornos de investigacion.
- Prototipado de asistentes de triaje documental: puede integrarse en un pipeline que reciba una imagen (por ejemplo, una radiografia anonimizada) y una pregunta estructurada, y devuelva una respuesta corta para revision humana posterior.
- Generacion de respuestas cortas y normalizadas: el parser `medvqa.AnswerParser@1` y el limite de 32 tokens producen salidas concisas, adecuadas para alimentar tablas de resultados o sistemas de evaluacion automatica.
- Analisis comparativo de VLMs en dominio medico: al estar construido sobre LLaVA-NeXT Mistral-7B, permite aislar el efecto del prompt y del parser frente a otros modelos de la misma familia.
- Docencia y formacion en IA medica: su interfaz simple (`images`, `questions` -> `text:answers`) y su licencia Apache-2.0 lo hacen adecuado para demostraciones en cursos sobre VLM y evaluacion de benchmarks.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados, `verified: false`). Todos corresponden a evaluacion zero-shot con el prompt `medvqa_short_v1`, decodificacion greedy, maximo 32 tokens nuevos y pesos en bfloat16.

| Dataset | Metrica | Valor |
|---|---|---|
| VQA-RAD (test, v1) | exact_match | 41.69 |
| VQA-RAD (test, v1) | exact_match_closed | 62.55 |
| VQA-RAD (test, v1) | exact_match_open | 15.50 |
| VQA-RAD (test, v1) | token_recall | 43.50 |
| VQA-RAD (test, v1) | token_recall_closed | 62.55 |
| VQA-RAD (test, v1) | token_recall_open | 19.58 |
| SLAKE (test, v1) | exact_match | 38.08 |
| SLAKE (test, v1) | exact_match_closed | 56.73 |
| SLAKE (test, v1) | exact_match_open | 26.05 |
| SLAKE (test, v1) | token_recall | 41.85 |
| SLAKE (test, v1) | token_recall_closed | 56.73 |
| SLAKE (test, v1) | token_recall_open | 32.25 |

Los promedios publicados en el model-index (`medvqa/vqa-rad@v1 average` y `medvqa/slake@v1 average`, revision 2026.1) coinciden con los valores de test mostrados arriba. El desglose por tipo de pregunta muestra una brecha marcada entre preguntas cerradas (56-63) y abiertas (15-32), lo que es consistente con el comportamiento tipico de VLMs genericos en VQA medica. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Como referencia para un VLM de 7B en bfloat16, se requiere aproximadamente 14-16 GB de VRAM para pesos mas overhead de activaciones y cache; en cuantizacion de 8 bits o 4 bits el requisito baja, pero no se documentan cuantizaciones soportadas.
- GPU recomendadas: la model card menciona que las respuestas de fidelidad se generaron en AMD Instinct MI300X. No se especifican otras GPU recomendadas.
- Cabe en GPU consumer: no confirmado en la documentacion; por tamano (7B), cabria en GPUs consumer de 16 GB o mas en bfloat16, y en GPUs de 8-12 GB con cuantizacion, pero esto no esta verificado por el autor.
- Opciones de despliegue: la interfaz documentada es la libreria `tysirai` (`tysirai.load("hf://tysirai/LLaVA-NeXT-Mistral-7B-MedVQA@v1")`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este envoltorio concreto; al cargar pesos de `llava-hf/llava-v1.6-mistral-7b-hf`, las opciones de despliegue serian las del modelo base, no detalladas aqui.
- Latencia y throughput: no disponibles.
- Nota de fidelidad: la model card advierte que las respuestas de fidelidad se produjeron en AMD Instinct MI300X con imagenes sinteticas, y que un VLM puede responder de forma distinta en otro dispositivo o version de libreria.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada para otros modelos de VQA medica (por ejemplo, Med-Flamingo, LLaVA-Med o BiomedCLIP) en los mismos datasets y con la misma configuracion de evaluacion. La unica comparacion posible es con su modelo base, del que no se reportan resultados en VQA-RAD ni SLAKE en esta ficha.

| Modelo | Parametros | Contexto | VQA-RAD exact_match | SLAKE exact_match | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/LLaVA-NeXT-Mistral-7B-MedVQA | 7B | no disponible | 41.69 | 38.08 | Apache-2.0 | Hugging Face (hosted) |
| llava-hf/llava-v1.6-mistral-7b-hf | 7B | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Alternativas de VQA medica | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigacion, no dispositivo medico: la model card indica explicitamente que no debe usarse para diagnostico.
- Riesgo de contaminacion de benchmark: los datos de entrenamiento del modelo base no se divulgan, por lo que no se puede descartar que contengan imagenes o preguntas de VQA-RAD o SLAKE; los resultados deben interpretarse con cautela.
- Metricas no verificadas: todos los resultados del model-index tienen `verified: false`.
- Brecha entre preguntas cerradas y abiertas: el exact_match en preguntas abiertas es bajo (15.50 en VQA-RAD y 26.05 en SLAKE), lo que limita su uso en preguntas de respuesta libre.
- Sensibilidad al dispositivo y a la version de libreria: la model card advierte que las respuestas pueden variar segun hardware y version de libreria.
- Sin informacion sobre sesgos, idiomas soportados ni contexto maximo: no disponible en la documentacion.
- Restricciones de licencia: codigo y pesos Apache-2.0, pero los datos de entrenamiento son `undisclosed`, lo que puede afectar a la trazabilidad para uso comercial en entornos regulados.
- Interfaz limitada: entradas fijas (`images`, `questions`) y salida de respuesta corta; no se documenta soporte multi-turno ni tool calling.
- Repositorio con muy baja adopcion (227 descargas, 0 likes) y sin pipeline declarado en Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/LLaVA-NeXT-Mistral-7B-MedVQA
- Modelo base: https://huggingface.co/llava-hf/llava-v1.6-mistral-7b-hf
- Blog de LLaVA-NeXT (Liu et al., 2024): https://llava-vl.github.io/blog/2024-01-30-llava-next/
- Resultados VQA-RAD (leaderboard): https://huggingface.co/datasets/tysirai/Medical-VQA-RAD-Leaderboard-results/tree/2026.1
- Resultados SLAKE (leaderboard): https://huggingface.co/datasets/tysirai/Medical-VQA-SLAKE-Leaderboard-results/tree/2026.1
