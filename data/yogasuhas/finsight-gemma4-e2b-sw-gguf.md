# yogasuhas/finsight-gemma4-e2b-sw-GGUF

## Resumen

finWren Gemma 4 E2B es un ajuste fino del modelo Gemma 4 E2B-it de Google (publicado por el autor yogasuhas) especializado en responder preguntas sobre cifras de informes anuales 10-K presentados ante la SEC de EE. UU. El modelo recibe pasajes numerados extraídos del informe, copia cada cifra exactamente como aparece en la fuente con su referencia y, cuando la respuesta requiere aritmética, escribe la fórmula en lugar de calcularla, de modo que un programa externo la recalcule. Si la cifra solicitada no figura en los pasajes, declina responder con la cadena "Insufficient verified data in the provided sources".

Se distribuye en formato GGUF cuantizado en Q4_K_M (3,4 GB), pensado para ejecutarse con llama.cpp u Ollama en CPU. Según la model card, es el modelo que opera detrás del servicio finWren en un servidor con 2 núcleos de CPU y sin GPU.

Su relevancia actual reside en el enfoque de evaluación y entrenamiento: un conjunto de 623 preguntas sobre 40 empresas no vistas en entrenamiento, verificación automática de fórmulas contra datos XBRL presentados a la SEC y la reducción de cifras inventadas de 70-77 (en versiones sin ajustar) a 13 en este modelo, con una tasa de acierto del 81 % frente al 58-69 % del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de google/gemma-4-E2B-it; tipo de arquitectura no detallado en la model card) |
| Parametros totales | no disponible (el identificador "E2B" corresponde al modelo base; el repositorio no declara el recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens recomendados en el ejemplo oficial (`--ctx-size 8192`); longitud máxima nativa del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M (4 bits), fichero `finsight-e2b-sw-r16-Q4_K_M.gguf` de 3,4 GB |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (en la model card; enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` y se entrena con LoRA de rango 16 sobre la versión de 4 bits del modelo base, con 2 épocas y tasa de aprendizaje 2×10⁻⁴, con un máximo de 3.328 tokens por ejemplo (1.365 de los 1.375 ejemplos cabían en ese límite). El entrenamiento consumió 2 horas y 14 minutos en una GPU de portátil de 8 GB (RTX 2080). Después, el adaptador se fusionó con el modelo base en 16 bits y se cuantizó a Q4_K_M con llama.cpp.

Los datos de entrenamiento son 1.375 ejemplos procedentes de informes 10-K de 51 empresas: 1.017 respuestas y 358 preguntas que deben declinarse. Las cifras de referencia provienen de los datos XBRL presentados ante la SEC. Un ejemplo solo se reutilizaba si sus entradas aparecían literalmente en los pasajes citados y la fórmula producía el valor registrado ante la SEC. Se emplearon 6 empresas adicionales para validación, y ni estas ni ninguna de las 40 empresas del conjunto de test ni las de FinanceBench aparecen en el entrenamiento.

La innovación principal no está en la arquitectura sino en el formato de respuesta: el modelo descompone un cálculo en "Inputs" (cada uno con partida, año fiscal, cifra literal y referencia de fuente), "Formula" (expresión con +, - , *, / y paréntesis) y "Answer" (estimación). Un calculador externo rehace el cálculo, de modo que el modelo no necesita ejecutar aritmética de forma fiable.

## Capacidades

- Question answering sobre pasajes de informes 10-K de la SEC, con extracción literal de cifras y atribución mediante etiquetas del tipo `[Source n]`.
- Descomposición de cálculos financieros en variables, fórmula y resultado, para validación y recálculo externo.
- Abstención controlada: devuelve exactamente "Insufficient verified data in the provided sources" cuando la cifra o el año solicitados no están en los pasajes.
- Razonamiento multi-paso de cálculo: la evaluación incluye preguntas de una cifra (208), de un cálculo (239) y de varios pasos (83).
- Uso dentro de pipelines RAG: el prompt oficial espera la salida de un buscador de pasajes y referencia fuentes numeradas.
- Integración con llama.cpp y Ollama mediante protocolo tipo completions con plantilla de turnos (`<|turn>system`, `<|turn>user`, `<|turn>model`, parada en `<turn|>`).
- No se documentan capacidades de visión, audio, tool calling nativo ni agentes autónomos.

## Casos de uso

- Extracción de cifras de informes 10-K: el modelo recibe pasajes del estado financiero y devuelve el importe exacto con la línea, el año fiscal y la referencia de fuente. Es adecuado porque su entrenamiento obliga a copiar literalmente y a rechazar cuando la cifra no está en el pasaje.
- Cálculo de márgenes y ratios con verificación automática: se usa en un pipeline que ejecuta la fórmula devuelta por el modelo antes de mostrar el resultado al usuario. En la evaluación de 283 cálculos, el código tuvo que corregir la estimación del modelo en 123 casos, por lo que el recálculo externo es parte imprescindible del flujo.
- Asistente de análisis financiero sobre RAG: el prompt oficial admite uno o varios pasajes numerados, por lo que encaja como generador final de un sistema de recuperación documental sobre presentaciones anuales.
- Auditoría de respuestas financieras: la obligación de citar `[Source n]` por cada cifra permite a un revisor humano rastrear la procedencia de cada dato hasta el pasaje original.
- Despliegue en servidores sin GPU: con el fichero de 3,4 GB en Q4_K_M y el ejemplo oficial con `--ctx-size 8192`, el autor lo opera en un servidor de 2 núcleos de CPU, lo que sirve para servicios de bajo coste de preguntas puntuales sobre informes.
- Evaluación de sistemas de recuperación: al declinar cuando los pasajes no contienen la respuesta, el modelo puede usarse como detector de recuperación insuficiente en un pipeline RAG, devolviendo una señal explícita frente a una cifra inventada (13 de 93 preguntas sin respuesta en los pasajes).
- Integración en herramientas de consulta para analistas: el ejemplo de llamada HTTP contra `localhost:8080/completion` con temperatura 0 y `n_predict 256` sirve como base para un microservicio de pregunta-respuesta con citas.

## Benchmarks y rendimiento

Test de 623 preguntas sobre 40 empresas no presentes en el entrenamiento; las respuestas de referencia proceden de datos XBRL de la SEC y se entregan al modelo los pasajes correctos. Todos los modelos reciben el mismo prompt y el código calcula la fórmula escrita.

| Modelo | Correctas de 530 | Una cifra, de 208 | Un cálculo, de 239 | Varios pasos, de 83 | Número inventado, de 93 |
|---|---|---|---|---|---|
| Este modelo (finWren Gemma 4 E2B) | 429 (81 %) | 173 | 195 | 61 | 13 |
| Gemma 4 E2B sin ajustar, misma build | 308 (58 %) | 168 | 93 | 47 | 70 |
| Gemma 4 E2B sin ajustar, desde Ollama | 365 (69 %) | 164 | 153 | 48 | 77 |
| Gemma 4 E4B, el doble de tamano, desde Ollama | 432 (82 %) | 186 | 184 | 62 | 39 |

- La última columna cuenta las 93 preguntas cuyos pasajes no contienen la respuesta y en las que el modelo debe declinar.
- La mejora frente a las dos versiones sin ajustar es significativa (test exacto de McNemar, p = 2×10⁻¹⁹ y p = 8×10⁻⁸). No se encontró diferencia significativa frente a Gemma 4 E4B (p = 0,85), lo que no demuestra que sean equivalentes.
- Con el buscador de finWren delante, 19 de 51 preguntas numéricas de FinanceBench son correctas; 33 de 51 cuando se entrega la página correcta. El autor advierte que estas preguntas también sirvieron para elegir el modelo base y el formato de respuesta, por lo que no son un test intacto.
- En las 283 respuestas con cálculo, el código tuvo que corregir la estimación del modelo en 123 casos.

## Requisitos de hardware

- VRAM estimada: el único fichero publicado ocupa 3,4 GB en Q4_K_M; cabe en GPUs de 4 GB o superiores, y se ejecuta en CPU pura. El recuento de parámetros no está declarado, por lo que no se puede dar una estimación más precisa.
- GPU recomendadas: no se especifican en la información disponible. El autor indica que el entrenamiento (LoRA) se hizo en una RTX 2080 de 8 GB y que la inferencia en producción corre en 2 núcleos de CPU sin GPU.
- Compatibilidad con GPU de consumo: sí, cualquier GPU con al menos 4 GB de memoria libre puede cargar el fichero Q4_K_M; en caso contrario, la inferencia recae en CPU.
- Opciones de despliegue: llama.cpp (`llama-server` con `--hf-repo` y `--hf-file`), Ollama. El repositorio está etiquetado como compatible con endpoints (`endpoints_compatible`). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles. El ejemplo oficial usa `n_predict 256` y decodificación con temperatura 0 y `repeat_penalty 1,1`.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Acierto (de 530) | Números inventados (de 93) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| finWren Gemma 4 E2B (este modelo) | 3,4 GB en Q4_K_M | 8.192 recomendados | 429 (81 %) | 13 | Apache 2.0 | GGUF en Hugging Face |
| Gemma 4 E2B-it sin ajustar | mismo base | no disponible | 308-365 (58-69 %) según build | 70-77 | no indicada en la ficha (base de Google) | Ollama / librería |
| Gemma 4 E4B-it sin ajustar | el doble que E2B | no disponible | 432 (82 %) | 39 | no indicada | Ollama |

El modelo ajustado supera de forma estadísticamente significativa a las dos versiones sin ajustar de Gemma 4 E2B (p = 2×10⁻¹⁹ y p = 8×10⁻⁸), mientras que la diferencia con Gemma 4 E4B no es significativa (p = 0,85). La ventaja más marcada está en la abstención ante preguntas sin respuesta en los pasajes: 13 cifras inventadas frente a 39-77 de los comparadores. No se han percibido otros modelos comparables de pregunta-respuesta sobre 10-K en la información disponible.

## Limitaciones y advertencias

- La estimación numérica tras `Answer:` es poco fiable: en 123 de 283 cálculos el código tuvo que corregir el valor. El resultado debe recalcularse siempre a partir de la fórmula.
- El modelo está entrenado para un único prompt de sistema, que debe usarse literalmente, incluidos los saltos de línea y la plantilla de turnos; desviarse de él degrada el comportamiento.
- Solo se declara inglés como idioma soportado; no hay evidencia de funcionamiento en castellano ni en otros idiomas.
- Una de las pruebas de referencia (FinanceBench) se usó también para elegir el modelo base y el formato, por lo que no es una evaluación completamente independiente.
- El fichero conserva el nombre antiguo `finsight-` porque el proyecto se llamaba finsight-llm hasta diciembre de 2026; conviene no confundirlo con otro modelo.
- La licencia declarada es Apache 2.0, pero el enlace de la model card apunta a la licencia de Gemma 4 de Google; hay que verificar las condiciones reales de uso comercial del modelo base antes de distribuirlo.
- No se dispone de datos sobre sesgos, alucinaciones fuera del dominio financiero, ni sobre el comportamiento con pasajes muy largos más allá de los 8.192 tokens sugeridos.
- El alcance del recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño del modelo ni el consumo de memoria.
- Número de descargas reducido (551) y cero likes: la exposición y validación comunitaria son muy limitadas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/yogasuhas/finsight-gemma4-e2b-sw-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Código del proyecto (finWren): https://github.com/hai-research-labs/finwren
- Dataset de experimentos, respuestas y log de entrenamiento: https://huggingface.co/datasets/yogasuhas/finwren-experiments
- Dataset FinanceBench: https://huggingface.co/datasets/PatronusAI/financebench
- Servicio finWren: https://finwren.yogasuhas.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
