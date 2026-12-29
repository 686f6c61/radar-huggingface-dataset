# OpenMed/Qwen3-1.7B-WSP-Clinical-GGUF

## Resumen

OpenMed Qwen3-1.7B WSP Clinical GGUF es la version cuantizada en formato GGUF del modelo OpenMed/Qwen3-1.7B-WSP-Clinical, un derivado de Qwen/Qwen3-1.7B (Apache-2.0) al que OpenMed ha aplicado una edicion directa en el espacio de pesos (weight-space programming) para corregir un comportamiento problematico en preguntas de examen clinico: en lugar de devolver la letra de la respuesta correcta, el modelo original tiende a copiar el marcador de posicion del enunciado. La edicion modifica unicamente las proyecciones de salida de tres cabezas de atencion (capa 21 cabeza 9, capa 23 cabeza 5 y capa 24 cabeza 10); el resto de los pesos permanece identico a Qwen3-1.7B.

El modelo tiene 2.031.739.904 parametros y opera en ingles, con una ventana de contexto practica de 16.384 tokens, suficiente para acomodar las respuestas razonadas que genera antes de emitir una respuesta final. Combina un modo de razonamiento (etiquetas think) seguido de una respuesta en el campo `content`, lo que permite separar el trazado de razonamiento de la respuesta final en entornos compatibles con la API de OpenAI.

Su relevancia actual radica en que demuestra que una intervencion minima en pesos, sin reentrenamiento, puede corregir fallos sistematicos de formato y adherencia a instrucciones en modelos de razonamiento pequenos, y que dicha intervencion sobrevive a la cuantizacion a Q4_K_M, Q8_0 y F16. Aunque el modelo esta orientado a investigacion mitologica y evaluacion de tecnicas de edicion de modelos, la licencia Apache-2.0 y el formato GGUF facilitan su ejecucion en hardware de consumo con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3-1.7B con edicion de pesos (weight-space programming) en tres cabezas de atencion |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens recomendados (contexto de evaluacion del modelo fuente); no se especifica la longitud maxima nativa |
| Tipos de cuantizacion | GGUF en Q4_K_M (1,28 GB), Q8_0 (2,17 GB) y F16 (4,07 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp; el modelo base esta en safetensors) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer denso de Qwen3-1.7B (familia Qwen3 del equipo Qwen), compuesta por capas de atencion y bloques feed-forward estandar. Sobre ella, OpenMed no ha realizado entrenamiento adicional: la intervencion es una edicion directa en el espacio de pesos que modifica las proyecciones de salida de tres cabezas de atencion concretas (capa 21 cabeza 9, capa 23 cabeza 5, capa 24 cabeza 10). El objetivo de la edicion es que el modelo emita la letra de opcion correcta en lugar de copiar el marcador `\u003cletter>` presente en el enunciado, un fallo frecuente cuando se formulan preguntas de opcion multiple en formato de examen.

No se dispone de informacion sobre el dataset de preentrenamiento de Qwen3-1.7B en los datos proporcionados, ni sobre el volumen de tokens, la composicion del corpus o el uso de RLHF/DPO. Tampoco hay datos del proceso de edicion mas alla de las cabezas afectadas y de la verificacion de que la edicion persiste en los tres niveles de cuantizacion publicados (se leyeron las tres cabezas editadas de nuevo en cada archivo GGUF). El modelo incorpora un modo de razonamiento: genera primero con etiquetas think y devuelve el contenido de razonamiento en `reasoning_content` y la respuesta en `content` cuando se sirve con `llama-server --jinja`.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento explicito (etiquetas think) y respuesta final separada.
- Resolucion de preguntas de opcion multiple en formato de examen clinico (MedQA-USMLE, MedMCQA, subconjunto medico de MMLU).
- Edicion de pesos que corrige el fallo de copiar el marcador de posicion `\u003cletter>` en lugar de elegir una opcion.
- Generacion de razonamiento extenso antes de la respuesta: en la evaluacion del modelo fuente la respuesta mas larga a MedQA llego a 10.272 tokens.
- Ejecucion local en CPU o GPU mediante llama.cpp y las aplicaciones construidas sobre el (llama-server, llama-cli).
- Compatibilidad con la API de chat de OpenAI expuesta por llama-server (`/v1/chat/completions`).
- Capacidades adicionales como tool calling, function calling, agentes, multilingue, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion academica de tecnicas de edicion de modelos: el modelo funciona como caso de estudio reproducible de weight-space programming, ya que el autor documenta las cabezas editadas y verifica que la edicion sobrevive a la cuantizacion en los tres archivos GGUF, lo que permite comparar el comportamiento antes y despues de la intervencion.
- Investigacion sobre adherencia a formato en preguntas de examen: se puede usar para medir hasta que punto una edicion minima en pesos reduce el fallo de copiar el marcador de posicion en tareas de opcion multiple, comparando contra el Qwen3-1.7B original.
- Reproduccion de benchmarks medicos en hardware modesto: con 1,28 GB en Q4_K_M y una ventana de 16.384 tokens, se pueden ejecutar evaluaciones de MedQA-USMLE, MedMCQA y el subconjunto medico de MMLU en una maquina personal sin depender de servicios en la nube.
- Prototipado de servidores locales compatibles con OpenAI: mediante `llama-server --jinja` se levanta un endpoint que expone el razonamiento en `reasoning_content` y la respuesta en `content`, util para integrar el modelo en aplicaciones de investigacion que ya hablan el protocolo de chat de OpenAI.
- Extraccion de razonamiento como senal de entrenamiento: las trazas de razonamiento generadas antes de la respuesta final (hasta 10.272 tokens en la evaluacion del modelo fuente) pueden servir para estudiar la estructura del razonamiento en un modelo pequeno de 2.031 millones de parametros.
- Estudios de cuantizacion y fidelidad de pesos: la disponibilidad simultanea de Q4_K_M, Q8_0 y F16, con la edicion presente en los tres, permite medir el impacto de la cuantizacion en el comportamiento de las cabezas editadas.
- Demostraciones educativas de despliegue local de modelos GGUF: el modelo sirve como ejemplo practico de carga con `llama-cli` o `llama-server` y de ajuste de parametros de muestreo (temp 0,6; top-p 0,95; top-k 20; presence-penalty 1,5).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos en la informacion disponible. La model card ofrece unicamente cuatro respuestas reales del archivo Q4_K_M, con una muestra de un solo disparo por pregunta (seed 0): una pregunta de entrenamiento de MedQA-USMLE contestada con la clave B, la primera fila del conjunto de test de MedQA-USMLE contestada con A cuando la clave era B, la primera fila de la validacion de MedMCQA contestada correctamente con A, y la primera fila del subconjunto de anatomia de MMLU, cuyo resultado no aparece en la informacion proporcionada. No hay datos agregados de exactitud, MMLU, HumanEval ni GSM8K, ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 1,28 GB, el Q8_0 2,17 GB y el F16 4,07 GB; hay que anadir espacio adicional para la ventana de contexto, que el autor recomienda fijar en 16.384 tokens.
- GPU recomendadas: no especificadas por el autor; por tamano, el modelo es apto para GPUs de consumo con 4 GB o mas de VRAM en Q4_K_M y 8 GB o mas en Q8_0 o F16.
- Cabe en consumer GPU: si, en tarjetas con 4-8 GB de VRAM, asi como en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) con `--jinja` y el chat template del modelo; tambien aplicaciones construidas sobre llama.cpp; el repo incluye la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenMed/Qwen3-1.7B-WSP-Clinical-GGUF | 2.031.739.904 | 16.384 tokens recomendados | Sin datos agregados; corregido el fallo de copiar el marcador de posicion | Apache-2.0 | GGUF (Q4_K_M, Q8_0, F16) |
| OpenMed/Qwen3-1.7B-WSP-Clinical | No disponible | No disponible | No disponible | Apache-2.0 | Modelo base en safetensors (referencia de cuantizacion) |
| Qwen/Qwen3-1.7B | No disponible en la informacion | No disponible en la informacion | Modelo original, sin la edicion de las tres cabezas | Apache-2.0 | Disponible en Hugging Face |

No se dispone de modelos comparables con datos verificables en la informacion proporcionada mas alla de los anteriores.

## Limitaciones y advertencias

- Uso previsto exclusivo para investigacion sobre edicion de modelos y evaluacion; el autor indica explicitamente que no es para uso clinico.
- Solo soporta ingles; cualquier caso de uso en castellano u otros idiomas carece de soporte documentado.
- Al tratarse de un modelo de 2.031 millones de parametros, la capacidad de razonamiento y de conocimiento clinico es limitada frente a modelos mayores; la exactitud en preguntas de examen no esta cuantificada en la informacion disponible.
- Riesgo de alucinacion no evaluado en la informacion proporcionada; la generacion puede extenderse hasta mas de 10.000 tokens, lo que exige una ventana de contexto amplia (16.384 tokens recomendados).
- La edicion se aplico sobre tres cabezas concretas; no se documenta su efecto en tareas distintas de las preguntas de opcion multiple en formato de examen.
- La licencia del modelo base y del derivado es Apache-2.0, permisiva para uso comercial, pero el propio autor desaconseja su uso clinico, por lo que debe evitarse en cualquier despliegue sanitario real.
- Los datos de benchmarks son insuficientes: la model card presenta cuatro respuestas de una sola muestra, sin metricas agregadas, por lo que no se puede inferir un rendimiento fiable en produccion.
- Advertencia de seguridad: el modelo puede copiar el marcador de posicion en enunciados mal formateados; conviene aplicar la plantilla de chat exacta usada en la edicion (`--jinja` en llama-server).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMed/Qwen3-1.7B-WSP-Clinical-GGUF
- Modelo base (safetensors): https://huggingface.co/OpenMed/Qwen3-1.7B-WSP-Clinical
- Modelo origen Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Organizacion OpenMed: https://huggingface.co/OpenMed
- SDK OpenMed en GitHub: https://github.com/maziyarpanahi/openmed
- Perfil en X: https://x.com/OpenMed_AI
