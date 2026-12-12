# OpenMed/Qwen3-1.7B-WSP-Clinical-GGUF

## Resumen

OpenMed/Qwen3-1.7B-WSP-Clinical-GGUF es la version cuantizada en formato GGUF del modelo OpenMed/Qwen3-1.7B-WSP-Clinical, un ajuste por edicion de pesos (weight-space programming) sobre Qwen/Qwen3-1.7B del equipo Qwen. El modelo base parte de la arquitectura transformer densa de Qwen3 con 1.7 mil millones de parametros y ventana de contexto nativa de 32.768 tokens (extensible). La edicion modifica unicamente las proyecciones de salida de tres cabezas de atencion (capa 21 cabeza 9, capa 23 cabeza 5 y capa 24 cabeza 10), sin reentrenamiento, para corregir un comportamiento concreto: que el modelo escriba la letra de la respuesta donde el original tiende a copiar el marcador `<letter>` del enunciado del examen.

El modelo esta orientado a preguntas de opcion multiple de tipo medico (MedQA-USMLE, MedMCQA, subconjunto medico de MMLU) y produce razonamiento previo a la respuesta final. Esta pensado para investigacion sobre edicion de modelos y evaluacion, no para uso clinico. El autor, OpenMed, mantiene un catalogo de mas de 2.300 modelos abiertos para texto clinico y biomedico y un SDK en Python (openmed) para desidentificacion, NER clinico y utilidades FHIR/HL7.

La relevancia de esta ficha radica en que documenta un caso de edicion quirurgica de pesos que sobrevive a la cuantizacion: los tres ficheros GGUF (Q4_K_M, Q8_0 y F16) conservan las cabezas editadas, lo que permite ejecutar el modelo en hardware de consumo con llama.cpp y una API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), edicion de pesos en 3 cabezas de atencion |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos en Qwen3; el ejemplo de uso emplea 16.384 tokens |
| Tipos de cuantizacion | Q4_K_M, Q8_0, F16 |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer denso Qwen3 de 1.7B parametros. No hay entrenamiento adicional: la intervencion consiste en editar directamente los pesos de las proyecciones de salida de tres cabezas de atencion (capa 21 cabeza 9, capa 23 cabeza 5, capa 24 cabeza 10). El resto de pesos son identicos a Qwen/Qwen3-1.7B. El objetivo de la edicion es que el modelo emita la letra de la respuesta en el formato `Answer: <letter>` en lugar de copiar el marcador del enunciado.

El modelo conserva el modo de razonamiento de Qwen3: genera primero el razonamiento (etiquetas think) y despues la respuesta. En llama-server, el razonamiento se devuelve en el campo `reasoning_content` y la respuesta en `content`. La model card indica que la edicion sobrevive a la cuantizacion: se leyeron las tres cabezas editadas de vuelta en cada uno de los tres ficheros GGUF. Los parametros de muestreo recomendados son temperatura 0.6, top-p 0.95, top-k 20 y presence penalty 1.5.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento previo a la respuesta (etiquetas think).
- Resolucion de preguntas de opcion multiple de tipo medico en formato de examen, con salida final `Answer: <letter>`.
- Razonamiento clinico basico sobre enunciados de MedQA-USMLE, MedMCQA y subconjunto medico de MMLU.
- Generacion de texto conversacional en ingles.
- Compatible con API OpenAI a traves de llama-server (`/v1/chat/completions`).
- No se documenta soporte de tool calling, function calling, vision, audio ni capacidades de agente en la informacion disponible.

## Casos de uso

- Evaluacion de metodos de edicion de pesos: el modelo sirve como caso de estudio reproducible para medir si una edicion quirurgica de cabezas de atencion se mantiene tras cuantizacion Q4_K_M, Q8_0 y F16.
- Investigacion sobre formatos de respuesta en examenes: permite estudiar como un modelo pequeno emite la letra final en lugar de copiar el marcador del enunciado, con un prompt de examen controlado.
- Banco de pruebas de razonamiento clinico en local: ejecutable con llama.cpp en una maquina de consumo para experimentar con preguntas de MedQA, MedMCQA y MMLU sin depender de APIs externas.
- Prototipado de pipelines de evaluacion automatica: la salida estructurada `Answer: <letter>` facilita el parseo y la comparacion con la clave de respuesta en scripts de benchmark.
- Docencia y demostraciones de cuantizacion: los tres tamanos (1,28 GB, 2,17 GB y 4,07 GB) permiten ilustrar el compromiso entre tamano y fidelidad de pesos en un modelo de 1.7B.
- Integracion en herramientas compatibles con OpenAI: al exponer una API compatible, puede conectarse a clientes existentes para pruebas de integracion y comparativas de latencia en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks agregados en la informacion disponible. La model card incluye respuestas reales de cuatro preguntas ejecutadas con el fichero Q4_K_M, semilla 0 y los parametros de muestreo recomendados:

| Conjunto | Pregunta | Clave | Respuesta devuelta | Tokens totales (incluido razonamiento) |
|---|---|---|---|---|
| MedQA-USMLE train (ejemplo de la model card) | Paciente de 23 anos con mutacion homocigota CCR5 e inmunidad al VIH | B | `Answer: B` | 2.159 |
| MedQA-USMLE test, primera fila | Residente de cirugia ortopedica en tunel carpiano | B | `Answer: A` | 594 |
| MedMCQA validation, primera fila | Fibras nerviosas mielinizadas | A | `Answer: A` | 374 |
| MMLU anatomy test, primera fila | Lesion del nervio facial en el agujero estilomastoideo | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

De estas cuatro ejecuciones, dos aciertan y una falla de forma explicita; la cuarta no aparece completa en la informacion proporcionada. No se dispone de metricas agregadas de exactitud, MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB para Q4_K_M (fichero de 1,28 GB), 2,5-3 GB para Q8_0 (2,17 GB) y 4,5-5 GB para F16 (4,07 GB), dejando margen para el contexto.
- Contexto: el ejemplo de la model card usa 16.384 tokens; la longitud maxima documentada del razonamiento en la evaluacion del modelo base fue de 10.272 tokens en MedQA.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM para Q4_K_M; RTX 3060, RTX 4060, RTX 4090 y superiores son suficientes. Para F16 se recomienda al menos 6-8 GB.
- Cabe en GPU consumer: si, en todas las cuantizaciones indicadas, con holgura en Q4_K_M y Q8_0.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), y por extension las herramientas construidas sobre llama.cpp (por ejemplo, interfaces compatibles con GGUF). La model card no menciona vLLM, TGI ni Ollama de forma explicita.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenMed/Qwen3-1.7B-WSP-Clinical-GGUF | 2,03 B | 32.768 (nativo Qwen3) | Apache-2.0 | GGUF | Edicion de 3 cabezas para formato de respuesta en examenes |
| Qwen/Qwen3-1.7B | 1,7 B | 32.768 | Apache-2.0 | safetensors | Modelo base original, sin edicion |
| OpenMed/Qwen3-1.7B-WSP-Clinical | 2,03 B | 32.768 | Apache-2.0 | safetensors | Version sin cuantizar del mismo modelo editado |

La comparacion con alternativas de la misma categoria (modelos medicos de ~1-2B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No apto para uso clinico: la model card lo declara explicitamente para investigacion sobre edicion de modelos y evaluacion.
- Solo ingles: el unico idioma declarado es `en`; no se garantiza comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion: es un modelo de 1.7B con razonamiento clinico limitado; en las cuatro ejecuciones mostradas fallo al menos una pregunta de test.
- La edicion corrige el formato de respuesta, no la exactitud factual: puede emitir una letra correcta en formato pero incorrecta en contenido.
- El prompt debe respetar el formato de examen disenado (`Answer: <letter>`); fuera de ese formato el comportamiento no esta documentado.
- La cuantizacion Q4_K_M puede degradar la fidelidad de los pesos respecto a F16, aunque la model card afirma que las cabezas editadas sobreviven en los tres ficheros.
- Uso comercial permitido por Apache-2.0, pero con la advertencia de que el modelo no esta validado para decisiones clinicas.
- El repositorio tiene muy pocas descargas (9) y ningun like en el momento de la consulta, lo que indica escasa validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMed/Qwen3-1.7B-WSP-Clinical-GGUF
- Modelo base sin cuantizar: https://huggingface.co/OpenMed/Qwen3-1.7B-WSP-Clinical
- Modelo original Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Organizacion OpenMed en Hugging Face: https://huggingface.co/OpenMed
- SDK OpenMed en GitHub: https://github.com/maziyarpanahi/openmed
- OpenMed en X: https://x.com/OpenMed_AI
