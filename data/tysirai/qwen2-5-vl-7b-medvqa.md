# tysirai/Qwen2.5-VL-7B-MedVQA

## Resumen

`tysirai/Qwen2.5-VL-7B-MedVQA` es un modelo alojado (hosted) publicado por TysirAI que envuelve los pesos de `Qwen/Qwen2.5-VL-7B-Instruct` (commit `cc594898137f`) para la tarea de respuesta visual a preguntas en el ambito medico (medical VQA). No se trata de un ajuste fino propio: la model card indica explicitamente que es un uso zero-shot del modelo base de Qwen, y que los pesos se cargan desde el repositorio original en lugar de copiarse en este repositorio.

El modelo recibe como entrada una imagen y una pregunta en texto, y devuelve una respuesta textual corta junto con una bandera booleana de limpieza (`text.clean`). El prompt interno `medvqa_short_v1` anade la instruccion "Answer with one word or a short phrase.", usa decodificacion greedy, un maximo de 32 tokens nuevos y pesos en bfloat16; la respuesta se extrae como la primera linea no vacia.

Su relevancia es limitada pero concreta: sirve como referencia reproducible para evaluar el comportamiento zero-shot de Qwen2.5-VL-7B en VQA medica, con una interfaz tipada (imagen + texto como entrada, texto y booleano como salida) y con un contrato de fidelidad declarado. El repositorio tiene 0 GB de tamano, 0 descargas y 0 likes en el momento de la consulta, y la libreria declarada es `tysirai`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (VLM) basado en Qwen2.5-VL-7B-Instruct; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | No disponible en la ficha; el nombre del modelo indica 7B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; la ejecucion de referencia usa bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (codigo, pesos); datos de entrenamiento: undisclosed |
| Formato de pesos | No se copian pesos en el repo; se cargan desde `Qwen/Qwen2.5-VL-7B-Instruct` (safetensors segun los tags) |

## Arquitectura y entrenamiento

La ficha no describe la arquitectura interna del modelo base. Se sabe que `tysirai/Qwen2.5-VL-7B-MedVQA` es un envoltorio de inferencia sobre `Qwen/Qwen2.5-VL-7B-Instruct`, referenciado al paper "Qwen2.5-VL Technical Report" (Bai et al., arXiv:2502.13923, 2025). El grafo carga los pesos externos desde el repositorio de Qwen en el commit `cc594898137f460bfe9f0759e9844b3ce807cfb5`, con licencia Apache-2.0.

No hay entrenamiento adicional documentado para la tarea medica: se trata de uso zero-shot. Los datos de entrenamiento del modelo base figuran como "undisclosed", por lo que no se puede confirmar si contienen imagenes o preguntas de conjuntos como VQA-RAD o SLAKE. La configuracion de inferencia es greedy decoding, maximo de 32 tokens nuevos, bfloat16, y un parser de respuesta (`medvqa.AnswerParser@1`) que toma la primera linea no vacia.

## Capacidades

- Respuesta visual a preguntas (VQA) en dominio medico: recibe imagen y pregunta, devuelve respuesta corta.
- Salida estructurada: `text:answers` (texto) y `text:clean` (tensor booleano por lote).
- Procesamiento por lotes: los slots de entrada y salida declaran dimension de lote `B`.
- Restriccion de formato de respuesta mediante prompt: una palabra o frase corta.
- Decodificacion determinista (greedy) con limite de 32 tokens nuevos.
- Capacidades generales de Qwen2.5-VL-7B-Instruct (razonamiento visual, OCR, etc.): no verificadas en esta ficha, ya que la model card solo documenta la tarea medical/vqa.
- Soporte de tool calling, agentes, modo thinking, audio o vision avanzada: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion comparativa zero-shot de VQA medica: el modelo permite medir el comportamiento de Qwen2.5-VL-7B-Instruct sobre preguntas medicas sin ajuste fino, usando un prompt fijo y decodificacion greedy para reducir varianza entre ejecuciones.
- Banco de pruebas de robustez por dispositivo: la model card advierte que las respuestas de fidelidad se generaron en AMD Instinct MI300X con imagenes sinteticas; el modelo sirve para comparar si un VLM responde igual en otra GPU o version de libreria.
- Clasificacion rapida de respuestas limpias: la salida `text.clean` permite filtrar respuestas vacias o mal formadas antes de agregarlas en un pipeline de evaluacion.
- Prototipado de interfaz imagen-pregunta: la API `tysirai.load("hf://tysirai/Qwen2.5-VL-7B-MedVQA@v1")` con slots tipados facilita integrar un VQA medico en un notebook o servicio de investigacion.
- Analisis de sensibilidad a prompts: al fijar `medvqa_short_v1` y un parser concreto, se puede variar el prompt y medir el impacto en la tasa de respuestas validas.
- Investigacion sobre sesgos y alucinacion en VQA medica: el modelo sirve como linea base para estudiar respuestas erroneas en imagenes sinteticas o de dominio clinico, siempre en contexto de investigacion y no de diagnostico.
- Reproducibilidad de linaje de pesos: al fijar el commit `cc594898137f`, se puede auditar que version exacta de Qwen2.5-VL-7B-Instruct se esta evaluando.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo incluye una tabla de fidelidad (no de rendimiento) con tolerancias para la salida `text:answers`:

| Output | atol | rtol |
|---|---|---|
| `text:answers` | 0 | 0 |

Esta tabla indica que la salida debe coincidir exactamente con la de referencia, no que exista una metrica de calidad como accuracy en VQA-RAD o SLAKE.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base se etiqueta como 7B y la ejecucion de referencia usa bfloat16.
- GPU recomendadas: la model card menciona AMD Instinct MI300X como dispositivo donde se generaron las respuestas de fidelidad; no se indican otras GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la unica via documentada es la libreria `tysirai` con `tysirai.load("hf://tysirai/Qwen2.5-VL-7B-MedVQA@v1")`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota de reproducibilidad: la model card advierte que un VLM puede responder de forma distinta en otro dispositivo o version de libreria, por lo que las tolerancias de fidelidad son sensibles al entorno.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la informacion proporcionada, por lo que la comparativa se limita a aspectos estructurales frente al modelo base y a la ausencia de alternativas documentadas.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Qwen2.5-VL-7B-MedVQA | 7B (segun nombre) | No disponible | medical/vqa (zero-shot) | Apache-2.0 (pesos y codigo) | Repo hosted, 0 descargas |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B (segun nombre) | No disponible | VLM general | Apache-2.0 | Repo publico de Qwen, commit `cc594898137f` |
| Alternativas de VQA medica | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un dispositivo medico: la model card indica explicitamente que es un modelo de investigacion y que no debe usarse para diagnostico.
- Uso zero-shot: no hay ajuste fino documentado para VQA medica; el rendimiento depende del modelo base Qwen2.5-VL-7B-Instruct.
- Datos de entrenamiento no divulgados: no se sabe si el modelo base contiene imagenes o preguntas de VQA-RAD o SLAKE, lo que impide descartar contaminacion en evaluaciones.
- Riesgo de alucinacion: inherente a un VLM zero-shot en dominio clinico; no se aportan metricas de error ni de calibracion.
- Sensibilidad al entorno: las respuestas de fidelidad se obtuvieron en AMD Instinct MI300X con imagenes sinteticas; otro dispositivo o version de libreria puede producir respuestas distintas.
- Salida restringida: maximo de 32 tokens nuevos y respuesta de una palabra o frase corta; no apta para respuestas largas o explicativas.
- Decodificacion greedy: no se documenta muestreo ni temperatura; la diversidad de respuestas es nula por diseno.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Repositorio con 0 descargas y 0 likes y sin pesos copiados (0.0 GB): la disponibilidad depende por completo del repositorio externo de Qwen en el commit fijado.
- Licencia de datos de entrenamiento "undisclosed": la licencia Apache-2.0 cubre codigo y pesos, pero no aclara los derechos sobre los datos.
- Longitud de contexto no disponible: no se puede planificar el uso con imagenes de alta resolucion o conversaciones multi-turno largas.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/Qwen2.5-VL-7B-MedVQA
- Pesos originales: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Commit de pesos: `cc594898137f460bfe9f0759e9844b3ce807cfb5`
- Paper: Bai et al., Qwen2.5-VL Technical Report, arXiv:2502.13923, 2025 (https://arxiv.org/abs/2502.13923)
