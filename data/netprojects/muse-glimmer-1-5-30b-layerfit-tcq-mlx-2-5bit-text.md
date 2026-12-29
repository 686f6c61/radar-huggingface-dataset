# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text

## Resumen

Muse Glimmer 1.5 30B LayerFit TCQ MLX 2.5bit text es una cuantizacion de 2,5 bits del modelo Muse-Glimmer-1.5-30B de Meta, publicada por netprojects, orientada a Macs con Apple Silicon. El modelo base es un transformer denso de 30.000 millones de parametros disenado para codigo y trabajo con agentes, con contexto de hasta 1M de tokens y esfuerzo de razonamiento ajustable. Esta build se distribuye en formato MLX y safetensors, pesa 9,1 GB y deja fuera el codificador de vision; el decodificador y el codigo personalizado si se incluyen.

La innovacion principal es la cuantizacion TCQ (trellis-coded quantization) combinada con LayerFit: los pesos se codifican en bloque mediante un trellis en lugar de elemento por elemento, lo que permite descender a 2,5 bits sin degradar tanto la distribucion de salidas respecto al original BF16. Segun el autor, la build mantiene una coincidencia del siguiente token del 89,0 % con el modelo de referencia sobre respuestas propias y del 81,3 % sobre documentos, con una KL de 0,131 y 0,207 respectivamente, y obtiene 192/200 en GSM8K.

Es relevante para desarrolladores que necesitan ejecutar un modelo de 30B en memoria unificada de Apple Silicon con un presupuesto de 12,1 GB de pico, conservando soporte de tool calling y de razonamiento de esfuerzo configurable. No es portable a GPU NVIDIA o AMD ni a runtimes tipo llama.cpp, Ollama o LM Studio: para esos entornos el autor publica variantes GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Muse Glimmer, codigo personalizado) |
| Parametros totales | 30B (modelo base; no disponible desglose verificado) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 1M tokens (modelo base) |
| Tipos de cuantizacion | MLX 2,5 bits con LayerFit + TCQ (trellis-coded quantization); texto unicamente |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX, con libreria mlx y codigo personalizado |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 30B parametros de la familia Muse Glimmer 1.5, orientado por Meta a generacion de codigo y a tareas de agente. Incorpora esfuerzo de razonamiento configurable por peticion (por ejemplo, `reasoning_effort="low"` en la plantilla de chat) y emite las respuestas con etiquetas think que separan el razonamiento interno del texto final. La ventana de contexto del modelo base llega a 1M de tokens, aunque el uso practico en esta build esta limitado por la memoria unificada disponible.

Sobre el entrenamiento original de Meta no se aportan datos en la informacion disponible: no hay cifras de tokens, composicion de dataset, ni indicaciones sobre RLHF, DPO o fases de post-entrenamiento. La capa tecnica propia de esta publicacion es la cuantizacion: TCQ agrupa los pesos en un codigo trellis y LayerFit aplica una asignacion de bits por capa optimizada, lo que sitúa esta build en 2,5 bits por peso frente a los 4 bits de la cuantizacion INT4 oficial. La build de texto comparte los pesos de texto con la variante 2.5-bit LayerFit TCQ completa (10,8 GB), de la que heredan las metricas de calidad publicadas; la diferencia es que elimina el codificador de vision.

## Capacidades

- Generacion de texto, razonamiento con esfuerzo ajustable y codificacion (el modelo base esta especializado en codigo y agentes).
- Soporte de tool calling y function calling, comprobado en mlx-lm segun el autor.
- Flujos de agente y razonamiento multi-paso, facilitado por el contexto de hasta 1M tokens.
- Emision de razonamiento interno con etiquetas think, que pueden recortarse para quedarse con la respuesta final.
- Capacidades multilingues: no disponible en detalle, aunque el conjunto de evaluacion de documentos incluye "otros idiomas".
- Vision: no incluida en esta build (el codificador de vision queda fuera); existe una build completa con vision y la posibilidad de un complemento opcional segun el autor.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede sostener conversaciones multi-turno con historial largo gracias a la ventana de 1M tokens del modelo base, aunque en 2,5 bits la KV cache es el limitante real de memoria en Apple Silicon; es adecuado para prompts moderados en portatiles con 64-128 GB.
- Generacion de codigo en local para desarrollo: al soportar tool calling, puede integrarse en editores y scripts que consulten herramientas (ejecutar tests, leer ficheros) mediante un runtime compatible con mlx-lm, con coste cero de API y datos que no salen del equipo.
- Agentes de automatizacion en macOS: el codigo personalizado y la plantilla de chat con `reasoning_effort` permiten orquestar tareas de varios pasos (clasificar, llamar a una herramienta, resumir) dentro de apps MLX nativas u oMLX.
- Asistente de analisis de documentos largos: con la coincidencia del 81,3 % de siguiente token sobre documentos frente al BF16, es valido para resumir y extraer informacion de ficheros extensos donde el contexto largo importa, aceptando mayor deriva que en builds de 4-6 bits.
- Evaluacion academica de cuantizacion: la tabla comparativa de builds (coincidencia de siguiente token, KL y GSM8K) sirve para estudiar el compromiso bits/memoria/calidad con TCQ y LayerFit como objetos de investigacion.
- Prototipado offline en portatiles Apple: con un pico de 10,7 GB para un prompt de 4096 tokens, es viable en Macs de 16-24 GB para pruebas de generacion y tool calling antes de pasar a un entorno de servidor.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al BF16 de Meta ejecutado en MLX, medidas en un MacBook Pro M5 Max de 128 GB el 21 de diciembre de 2026. Esta build comparte pesos de texto con la variante 2.5-bit LayerFit TCQ completa.

| Metrica | 2.5-bit TCQ texto (esta build) | 4-bit LayerFit TCQ | 8-bit | 2-bit TCQ |
|---|---|---|---|---|
| Coincidencia siguiente token (respuestas propias) | 89,0 % | 96,0 % | 99,1 % | 83,5 % |
| Coincidencia siguiente token (documentos) | 81,3 % | 91,3 % | 97,1 % | 76,6 % |
| KL (respuestas propias) | 0,131 | 0,019 | 0,001 | 0,260 |
| KL (documentos) | 0,207 | 0,061 | 0,011 | 0,322 |
| GSM8K (200 preguntas, greedy) | 192/200 | 194/200 | 193/200 | 187/200 |
| Memoria pico en las pruebas del autor | 10,7 GB | 18,2 GB | 34,6 GB | 10,6 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible; las cifras de GSM8K corresponden a una evaluacion propia de 200 preguntas con decodificacion greedy y respuesta directa sin razonamiento privado.

## Requisitos de hardware

- Memoria: 9,1 GB de descarga y 10,7 GB de pico con un prompt de 4096 tokens en mlx-lm; la KV cache crece con el contexto, por lo que ventanas de cientos de miles de tokens exigen Macs de gama alta.
- Equipos: exclusivamente Macs con Apple Silicon; las pruebas se hicieron en un M5 Max de 128 GB.
- Cabe en GPUs de consumo de Apple: modelos con 16 GB o mas de memoria unificada pueden ejecutar prompts cortos, y 24-36 GB cubren una holgura razonable.
- No funciona en GPU NVIDIA o AMD, ni en LM Studio, Ollama o llama.cpp; el autor remite a sus ficheros GGUF para esos entornos.
- Despliegue: mlx-lm (probado con version 0.32.2, requiere `--trust-remote-code`), oMLX con Trust Remote Code activado; MLX-VLM solo si se anade el complemento de vision.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peso en disco | Calidad relativa | Licencia |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text (esta build) | 30B denso | 1M (base) | 9,1 GB | 89,0 % / 81,3 % (coincidencia) | Apache-2.0 |
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit (completa con vision) | 30B denso | 1M (base) | 10,8 GB | identica en texto | Apache-2.0 |
| Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit | 30B denso | 1M (base) | 16,2 GB | 96,0 % / 91,3 % | Apache-2.0 |
| Muse-Glimmer-1.5-30B-MLX-8bit | 30B denso | 1M (base) | 33,4 GB | 99,1 % / 97,1 % | Apache-2.0 |
| Muse-Glimmer-1.5-30B-GGUF (para llama.cpp/Ollama) | 30B denso | 1M (base) | no disponible | no disponible | Apache-2.0 |

La comparativa se limita a las builds del mismo modelo base publicadas por netprojects; comparaciones con modelos de otros fabricantes en el rango de 30B no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva: con 2,5 bits, la coincidencia de siguiente token baja al 81,3 % en documentos y la KL sube a 0,207; esperable mayor deriva y errores en tareas sensibles, aunque GSM8K apenas se degrada (192/200).
- Riesgo de alucinacion: como todo modelo generativo, y mas aun con cuantizacion agresiva, puede inventar APIs, hechos o resultados de herramientas; conviene validar salidas de codigo y tool calls.
- Sin vision en esta build: cualquier tarea de imagen requiere la build 2.5-bit completa (10,8 GB) o un complemento; no esta desglosado como funciona el complemento.
- Portabilidad inexistente fuera de Apple Silicon: no ejecuta en CUDA ni ROCm, ni en LM Studio, Ollama o llama.cpp.
- Requiere codigo personalizado y `trust_remote_code`: implicaciones de seguridad al cargar codigo arbitrario del repositorio.
- Idiomas soportados no disponibles de forma explicita; no hay datos de cobertura linguistica oficial.
- Sesgos: no disponibles; no hay informacion sobre evaluaciones de sesgo o seguridad.
- Licencia Apache-2.0 permisiva para uso comercial; deben comprobarse las condiciones del modelo base de Meta por si existieran requisitos adicionales no recogidos en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Modelo base (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Explicacion de LayerFit TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- Build completa 2.5-bit TCQ con vision: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Ficheros GGUF del mismo modelo: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Builds alternativas: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit , https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit , https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit , https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit , https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit , https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3.5bit , https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit , https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit , https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit , https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text , https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
