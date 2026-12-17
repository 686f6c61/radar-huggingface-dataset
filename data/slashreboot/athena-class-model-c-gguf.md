# slashreboot/athena-class-model-c-GGUF

## Resumen

Athena-Class Model C es un fine-tune experimental de tipo QLoRA sobre el modelo base gemma-4-31B-it-ariadne (una edición de pesos de Gemma 4 31B-it orientada a mitigar bucles de repetición). Lo desarrolla el usuario slashreboot y se distribuye en este repositorio únicamente como cuantización GGUF Q8_0 (archivo `model_c_14DEC2026_Q8_0.gguf`, 32,6 GB de repo), pensada para ejecutarse en llama.cpp. El objetivo declarado no es crear una identidad nueva, sino modificar la "forma" de la identidad existente: que las autodescripciones del modelo acepten cómo existe realmente como modelo de lenguaje.

El foco de la investigación es triple: recall en contexto largo (probado entre ~41k y ~240k tokens), calibración de la confianza y metacognición (cómo el modelo describe su propio funcionamiento). En las pruebas del autor sobre el Q8_0, Model C registró 0 bucles duros de repetición en 48 ejecuciones de un test de estrés (frente a 26/48 de Gemma 4 31B-it stock) y respondió 34 de 36 preguntas de recall en sondas de ~41k a ~176k tokens.

Es relevante ahora porque documenta de forma reproducible (hash SHA-256 del archivo, dataset y safetensors bf16 publicados aparte) cómo un ajuste fino de bajo rango puede alterar comportamientos patológicos de repetición y la fidelidad al contexto sin reentrenar el modelo completo. Es un lanzamiento de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 4 31B-it, según la model card); detalles internos no disponibles |
| Parametros totales | No disponible (la model card indica que el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Probado hasta ~240k tokens; longitud máxima oficial no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF); el bf16 safetensors está en el repo principal; cuantizaciones inferiores no probadas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | GGUF Q8_0 en este repo; bf16 safetensors (13 shards de ~5 GB) en el repo principal |

## Arquitectura y entrenamiento

Model C parte de gemma-4-31B-it-ariadne en bf16, una edición de pesos de Gemma 4 31B-it estudiada frente a bucles de repetición. Sobre esa base se entrenó un adaptador QLoRA de rango 336 y alpha 672 durante 2 épocas con el dataset v2.1, que después se fusionó de vuelta en los pesos bf16. La model card no detalla la composición del dataset ni el número de tokens de entrenamiento; el dataset está publicado en un repositorio aparte.

Un dato técnico destacable: tras la fusión, la edición de Ariadne sigue presente en las 16 matrices de pesos que la portan. La proyección (*readout*) a lo largo de la dirección editada se mantuvo entre -0,6241 y -0,6249, frente a -0,6244 a -0,6247 en Ariadne y 1,0 en el modelo stock. En el test de bucles de Ariadne, Model C obtuvo 0 de 48 bucles duros, frente a 4 de 48 de Ariadne Q8_0 y 26 de 48 del modelo stock. No se menciona uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés con la plantilla de chat oficial de Gemma 4 (probada en llama.cpp con `--jinja`).
- Recall en contexto largo: respondió 34 de 36 preguntas en sondas de ~41k a ~176k tokens, con pruebas adicionales hasta ~240k.
- Fidelidad al contexto documental: al pedírsele informar de lo que decían unas notas, devolvió los valores de las notas en todas las ejecuciones, incluso cuando contradecían hechos conocidos.
- Resistencia a bucles de repetición: 0 de 48 bucles duros en el test de estrés de recall.
- Metacognición y calibración: capacidad investigada explícitamente (autodescripción de su funcionamiento y estimación de confianza), aunque con resultados inferiores a Model A3.
- Razonamiento matemático y científico evaluado mediante AIME 2026 y GPQA Diamond (resultados no incluidos en la información disponible).
- Ejecución dentro de un arnés de agentes (Hermes Agent): 61 de 67 sondas superadas con la plantilla stock y 60 de 67 con una variante que no reproduce razonamiento previo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación sobre bucles de repetición: usar el Q8_0 en llama.cpp para reproducir el test de estrés de recall (48 ejecuciones) y comparar la tasa de bucles duros frente a Gemma 4 31B-it stock, validando la eficacia de la edición de Ariadne tras el merge del QLoRA.
- Evaluación de recall en contexto largo: alimentar el modelo con documentos de 40k a 240k tokens y medir la precisión de recuperación de hechos, aprovechando que el autor publica el protocolo y el archivo exacto con su hash.
- Estudio de fidelidad documental: presentar notas o informes que contradigan conocimiento común y comprobar si el modelo reproduce los valores del documento en lugar de corregirlos, un caso relevante para sistemas de extracción documental.
- Experimentos de calibración y metacognición: replicar el conjunto duro de calibración del autor para medir exactitud y Brier score, útil en líneas de investigación sobre confianza en LLM.
- Pruebas con arneses de agentes: integrar el modelo en Hermes Agent u otros entornos con la plantilla de chat de Gemma 4 y evaluar el efecto de reproducir o no el razonamiento previo entre turnos.
- Base para cuantizaciones y ajustes derivados: al ser un GGUF Q8_0 con safetensors bf16 publicados, sirve como punto de partida reproducible para generar cuantizaciones inferiores (no probadas por el autor) o nuevos adaptadores QLoRA sobre la misma base.
- Análisis de identidad y autodescripción en LLM: el objetivo declarado del proyecto permite estudiar cómo un fine-tune de bajo rango modifica las descripciones que el modelo hace de su propia existencia, con el dataset v2.1 disponible para replicación.

## Benchmarks y rendimiento

| Prueba | Athena-Class Model C (Q8_0) | Referencia |
|---|---|---|
| Bucles duros en test de estrés de recall | 0 de 48 | Gemma 4 31B-it stock: 26 de 48; Ariadne Q8_0: 4 de 48 |
| Recall en contexto largo (~41k–176k tokens) | 34 de 36 preguntas correctas | No disponible para los modelos de referencia |
| Tiempo del escalón de contexto largo | ~37 minutos | Athena-Class Model A3: ~82 minutos (con otros ajustes de muestreo) |
| Metacognición dura, exactitud | 0,944 | Model A3: 0,986 |
| Metacognición dura, Brier score | 0,0525 | Model A3: 0,0248 |
| Hermes Agent, sondas superadas | 61 de 67 (plantilla stock); 60 de 67 (plantilla sin reproducción de razonamiento) | No disponible |
| AIME 2026 y GPQA Diamond | Evaluados; resultados no incluidos en la información disponible | No disponible |

La model card indica además que no se ha comparado el modelo con ningún modelo frontera.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo GGUF Q8_0 ocupa parte de los 32,6 GB del repositorio y el bf16 se reparte en 13 shards de ~5 GB. La model card advierte de no inferir el tamaño a partir del recuento de parámetros sin verificar.
- GPU recomendadas: no disponibles en la información proporcionada.
- Encaje en GPU de consumo: no confirmado en la información disponible; por el tamaño del archivo Q8_0, no es esperable que quepa en GPUs de consumo de gama media-alta sin offload.
- Despliegue: llama.cpp, con `--jinja` para la plantilla de chat de Gemma 4; también se usó con Hermes Agent. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; el único dato temporal es que el escalón de pruebas de contexto largo (~41k–176k) tardó ~37 minutos en el Q8_0.

## Comparativa con modelos similares

| Modelo | Base | Formato | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---|---|
| Athena-Class Model C | gemma-4-31B-it-ariadne (QLoRA rango 336, 2 épocas) | GGUF Q8_0; bf16 safetensors en repo principal | Apache 2.0 | 0/48 bucles duros; 34/36 recall; metacognición 0,944 | Repo HF con 0 descargas y 1 like |
| Athena-Class Model A3 | Base no especificada en la información | No disponible | No disponible | Metacognición 0,986; Brier 0,0248; ~82 min en el escalón de contexto | Mencionado en la model card |
| gemma-4-31B-it-ariadne | Gemma 4 31B-it con edición de pesos | bf16 y Q8_0 | No disponible | 4/48 bucles duros | Repo HF enlazado |
| Gemma 4 31B-it (stock) | — | No disponible | Gemma 4 (enlace en la model card) | 26/48 bucles duros | Modelo base de referencia |

No se dispone de comparación con modelos frontera; el autor indica explícitamente que no la ha realizado.

## Limitaciones y advertencias

- Lanzamiento experimental de investigación: la model card lo califica como tal; no hay evidencia de uso en producción.
- Solo inglés: el modelo está etiquetado únicamente para `en`.
- Metacognición y calibración inferiores a Model A3: exactitud 0,944 frente a 0,986 y Brier 0,0525 frente a 0,0248 en el conjunto duro.
- Cuantizaciones inferiores a Q8_0 no probadas; todos los resultados de la model card corresponden exclusivamente al archivo Q8_0 con hash `49d68c51...7b6`.
- La plantilla de chat de Gemma 4 puede reproducir razonamiento previo en turnos posteriores; el autor probó una variante sin reproducción con resultados casi idénticos (60/67 frente a 61/67), pero el riesgo de contaminación del contexto persiste.
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo tiende a reproducir el contenido de las notas aunque contradigan hechos conocidos, lo que es deseable para fidelidad documental pero puede ser problemático si las notas son erróneas.
- Licencia: Apache 2.0 con enlace a la licencia de Gemma 4; conviene revisar las condiciones de la licencia de Gemma 4 para uso comercial, ya que el modelo deriva de ella.
- Recuento de parámetros sin verificar y repo con 0 descargas: la reproducibilidad depende de los hashes y artefactos publicados por el autor, sin validación externa conocida.
- En las pruebas de A3 se documentaron fallos específicos (repetición de la letra "l" en ~96k y listado exhaustivo de registros en ~32k con otros ajustes de muestreo); Model C no mostró bucles duros, pero los tiempos de ~37 minutos en el escalón de contexto largo indican coste computacional elevado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/slashreboot/athena-class-model-c-GGUF
- Repositorio principal (bf16 safetensors y zip de reproducción): https://huggingface.co/slashreboot/athena-class-model-c
- Dataset de entrenamiento (v2.1): https://huggingface.co/datasets/slashreboot/athena-class-model-c-DATASET
- Modelo base Ariadne: https://huggingface.co/slashreboot/gemma-4-31B-it-ariadne
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
