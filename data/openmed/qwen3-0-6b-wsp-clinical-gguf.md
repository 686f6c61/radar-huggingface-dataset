# OpenMed/Qwen3-0.6B-WSP-Clinical-GGUF

## Resumen

OpenMed/Qwen3-0.6B-WSP-Clinical-GGUF es la version cuantizada en formato GGUF de OpenMed/Qwen3-0.6B-WSP-Clinical, un modelo derivado de Qwen/Qwen3-0.6B (Apache-2.0) al que OpenMed aplico una edicion de pesos ("weight-space programming") sin entrenamiento adicional. La edicion modifica las proyecciones de salida de cinco cabezas de atencion en cuatro capas (capa 20 cabezas 10 y 11, capa 21 cabeza 9, capa 23 cabeza 5, capa 24 cabeza 10); el resto de pesos es identico al Qwen3-0.6B original. El objetivo es corregir un fallo concreto del modelo base: en preguntas de examen clinico con formato de opcion multiple, Qwen3-0.6B tiende a copiar el marcador literal del enunciado en lugar de emitir la letra de la respuesta.

El modelo tiene 751.632.384 parametros y se distribuye en tres ficheros GGUF (Q4_K_M de 484 MB, Q8_0 de 805 MB y F16 de 1,51 GB) para su uso con llama.cpp y aplicaciones compatibles. Segun la model card, el fichero Q4_K_M obtiene 451 aciertos de 1.273 preguntas (35,4%) en el conjunto de test completo MedQA-USMLE, frente a 477 (37,5%) de los pesos BF16 de origen y 194 (15,2%) de Qwen3-0.6B sin editar. Es relevante como ejemplo reproducible de edicion de pesos aplicada a un modelo pequeno y como base de investigacion en evaluacion clinica, no como modelo para uso clinico real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-0.6B con edicion de pesos en 5 cabezas de atencion) |
| Parametros totales | 751.632.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-server usa `-c 16384` |
| Tipos de cuantizacion | Q4_K_M, Q8_0, F16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 2,8 GB |
| Modelo base | OpenMed/Qwen3-0.6B-WSP-Clinical (a su vez edicion de Qwen/Qwen3-0.6B) |
| Libreria | gguf (llama.cpp) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only de 0,6B parametros. Sobre esos pesos, OpenMed aplico una edicion directa en el espacio de pesos (weight-space programming) sin entrenamiento: se modificaron las proyecciones de salida de cinco cabezas de atencion repartidas en cuatro capas (capa 20, cabezas 10 y 11; capa 21, cabeza 9; capa 23, cabeza 5; capa 24, cabeza 10). Todos los demas pesos permanecen iguales a los de Qwen3-0.6B. La edicion busca que el modelo emita la letra de respuesta en preguntas de opcion multiple en lugar de copiar el marcador literal del enunciado.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO, ya que la edicion no implica entrenamiento. La model card indica que la edicion se verifico leyendo de nuevo las cabezas editadas en cada uno de los ficheros GGUF publicados, confirmando que el cambio sobrevive a la cuantizacion. El modelo produce primero un razonamiento (etiquetas think) y despues la respuesta; en llama-server el razonamiento se devuelve en `reasoning_content` y la respuesta en `content`.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento previo (etiquetas think) y respuesta final.
- Resolucion de preguntas clinicas de opcion multiple en formato MedQA-USMLE, emitiendo la letra de respuesta en una linea `Answer: X`.
- Razonamiento de multiples pasos dentro de la respuesta antes de concluir.
- Compatibilidad con el formato conversacional y la plantilla de chat de Qwen3 mediante `--jinja` en llama.cpp.
- Integracion con API compatible con OpenAI a traves de llama-server.
- No se documentan capacidades de tool calling, function calling, vision, audio ni agentes en la informacion disponible.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.

## Casos de uso

- Investigacion en edicion de pesos: el modelo sirve como caso reproducible para estudiar como una modificacion localizada en cinco cabezas de atencion altera el comportamiento de un modelo de 0,6B sin reentrenamiento, comparando los pesos editados con Qwen3-0.6B original.
- Evaluacion de modelos en dominios clinicos: permite reproducir el benchmark MedQA-USMLE con llama.cpp y comparar el efecto de la edicion frente a los pesos BF16 de origen y frente al modelo base sin editar.
- Experimentos de cuantizacion: al publicarse en Q4_K_M, Q8_0 y F16, permite medir como la cuantizacion afecta a la persistencia de una edicion de pesos concreta (la model card verifica que las cabezas editadas se conservan en cada fichero).
- Desarrollo de pipelines locales de bajo coste: con 484 MB en Q4_K_M, puede ejecutarse en CPU o en GPU consumer para pruebas de integracion de llama.cpp con API compatible con OpenAI antes de escalar a modelos mayores.
- Docencia y formacion en evaluacion de LLM: sirve para ilustrar el fenomeno de copia de marcadores en preguntas de opcion multiple y como una edicion dirigida lo corrige parcialmente (de 768 copias del marcador en Qwen3-0.6B a 1 en el fichero Q4_K_M).
- Pruebas de formato de salida y plantillas de chat: util para validar el manejo de `reasoning_content` y `content` en llama-server y en clientes compatibles con la API de OpenAI.

## Benchmarks y rendimiento

Resultados en el conjunto de test completo MedQA-USMLE 4 opciones (1.273 preguntas, GBaker/MedQA-USMLE-4-options), segun la model card:

| Pesos | Aciertos | Copias del marcador literal | Sin linea de respuesta gradable | Corte por limite de tokens |
|---|---:|---:|---:|---:|
| qwen3-0.6b-wsp-clinical-q4_k_m.gguf (esta ejecucion) | 451 (35,4%) | 1 | 2 (0,2%) | 0 |
| WSP Clinical, pesos BF16 de origen (model card de origen) | 477 (37,5%) | 0 | 0,2% | 0 |
| Qwen3-0.6B sin editar (model card de origen) | 194 (15,2%) | 768 | 60,4% | 0 |

Condiciones de la ejecucion con Q4_K_M: llama-server con `--jinja -c 16384 --temp 0.6 --top-p 0.95 --top-k 20 --presence-penalty 1.5`, 8 peticiones en paralelo, una respuesta muestreada por pregunta (semilla 0) y un maximo de 11.500 tokens nuevos. Las ejecuciones de la model card de origen usaron vLLM y hasta 32.768 tokens nuevos. La propia model card advierte que estos resultados deben leerse como evidencia de que el efecto de la edicion sobrevive en el fichero mas pequeno, no como una puntuacion nueva.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para Q4_K_M (484 MB de pesos), 0,8 GB para Q8_0 (805 MB) y 1,5 GB para F16 (1,51 GB), mas la memoria de la cache KV segun la longitud de contexto configurada (el ejemplo usa 16.384 tokens).
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM libre es suficiente para Q4_K_M; no se requieren GPU de datacenter (A100, H100) para este tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: llama.cpp (llama-server con API compatible con OpenAI, `--jinja`), y aplicaciones construidas sobre llama.cpp; Ollama, vLLM y TGI no se mencionan en la informacion disponible para este fichero GGUF.
- Latencia y throughput estimados: no disponible. La model card indica que la ejecucion de evaluacion se hizo con 8 peticiones en paralelo, pero no publica cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MedQA-USMLE (4 opciones) | Licencia | Formato |
|---|---|---|---|---|---|
| OpenMed/Qwen3-0.6B-WSP-Clinical-GGUF (Q4_K_M) | 751.632.384 | no disponible (ejemplo con 16.384) | 451/1.273 (35,4%) | Apache-2.0 | GGUF |
| OpenMed/Qwen3-0.6B-WSP-Clinical (BF16) | 751.632.384 | no disponible | 477/1.273 (37,5%) | Apache-2.0 | safetensors (no confirmado en la informacion) |
| Qwen/Qwen3-0.6B | 751.632.384 | no disponible | 194/1.273 (15,2%) | Apache-2.0 | no disponible |

La comparativa se limita a las tres variantes de la misma familia Qwen3-0.6B para las que la model card aporta resultados. No se dispone de datos de otros modelos clinicos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Uso previsto exclusivamente para investigacion en edicion de modelos y evaluacion; la model card indica explicitamente que no es apto para uso clinico.
- Solo soporta ingles; no hay informacion sobre otros idiomas.
- Riesgo de alucinacion inherente a un modelo de 0,6B parametros; la puntuacion de 35,4% en MedQA-USMLE implica que aproximadamente dos de cada tres respuestas son incorrectas.
- La edicion de pesos es muy localizada (cinco cabezas de atencion); su efecto puede no generalizar fuera del formato de examen para el que se diseno (preguntas de opcion multiple con linea final `Answer: X`).
- La evaluacion con Q4_K_M uso una sola muestra por pregunta (semilla 0) y un limite de 11.500 tokens, frente a los 32.768 de la evaluacion de origen, por lo que la comparacion entre ficheros no es estrictamente equivalente.
- La cuantizacion Q4_K_M reduce la puntuacion respecto a los pesos BF16 (35,4% frente a 37,5%); para maximizar fidelidad a los pesos de origen conviene usar Q8_0 o F16.
- Aunque la licencia es Apache-2.0, la model card restringe el uso previsto a investigacion y evaluacion; cualquier uso en produccion clinica requeriria validacion adicional no cubierta por la documentacion.
- El modelo no documenta soporte de tool calling, agentes ni capacidades multimodales, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMed/Qwen3-0.6B-WSP-Clinical-GGUF
- Modelo base (pesos de origen): https://huggingface.co/OpenMed/Qwen3-0.6B-WSP-Clinical
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3-0.6B
- Organizacion OpenMed en Hugging Face: https://huggingface.co/OpenMed
- OpenMed SDK en GitHub: https://github.com/maziyarpanahi/openmed
- OpenMed en X: https://x.com/OpenMed_AI
- Conjunto de evaluacion MedQA-USMLE 4 opciones: https://huggingface.co/datasets/GBaker/MedQA-USMLE-4-options
