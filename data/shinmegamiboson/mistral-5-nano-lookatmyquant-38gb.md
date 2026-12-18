# shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-38GB

## Resumen

Mistral-5-Nano-LookAtMyQuant-38GB es una cuantizacion comunitaria del modelo Mistral 5 Nano (checkpoint base `mistralai/NemoChonk-Nano-95B-A7B-Preview`), publicada por el usuario shinmegamiboson. Se trata de una arquitectura de mezcla de expertos (MoE) de 95.000 millones de parametros totales con unos 7.000 millones activos, que el autor reduce de 58,24 GB de pesos residentes a 38,38 GB (40,02 GB en disco), un 34% menos de memoria, manteniendo el funcionamiento tanto en GPU NVIDIA como en Apple Silicon.

El modelo combina 32 capas de atencion lineal con solo 8 capas de atencion dispersa de una sola cabeza, lo que reduce drasticamente la cache de inferencia: las capas lineales almacenan un estado recurrente fijo de 28,4 MB por secuencia y las dispersas guardan KV en FP8 a unos 4,6 KB por token (aproximadamente 0,67 GB por secuencia a 131.072 tokens). La cuantizacion emplea Row Trellis a 2,5-3,5 bits por peso en los expertos enrutados de 28 capas MoE y Lloyd-Max de 8 bits en el resto de proyecciones, con embeddings y proyecciones latentes en BF16.

Su relevancia radica en que permite ejecutar un modelo de razonamiento y codigo de gran tamano en hardware de consumo y en Macs con memoria unificada, con un runtime propio (`lamq`) que ofrece servidor compatible con la API de OpenAI, decodificacion especulativa opcional y streaming de expertos para entornos de 16 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con 32 capas de atencion lineal y 8 capas de atencion dispersa de una sola cabeza |
| Parametros totales | 95B (segun el checkpoint base NemoChonk-Nano-95B-A7B-Preview) |
| Parametros activos | 7B (segun el checkpoint base) |
| Longitud de contexto | 131.072 tokens (evaluado en tareas de recuperacion hasta esa longitud) |
| Tipos de cuantizacion | Row Trellis a 2,5-3,5 bits por peso (expertos enrutados), Lloyd-Max de 8 bits (atencion lineal, experto compartido, atencion dispersa, FFN denso y cabeza de salida), BF16 (embeddings y proyecciones latentes) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other` en Hugging Face) |
| Formato de pesos | Formato propietario del runtime `lamq` (no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El checkpoint base es un MoE de 95B parametros totales y 7B activos con 28 capas de mezcla de expertos. La innovacion estructural clave es la proporcion de atencion: solo 8 capas de atencion dispersa de una sola cabeza intercaladas con 32 capas de atencion lineal, lo que mantiene un coste de cache muy bajo incluso a contexto completo. Las capas lineales usan un estado recurrente fijo de 28,4 MB por secuencia; las dispersas almacenan claves y valores en FP8 nativo a unos 4,6 KB por token.

Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo. El autor aplica Row Trellis (2,5-3,5 bits por peso antes de escalas) a los expertos enrutados de las 28 capas MoE y Lloyd-Max de 8 bits al resto de matrices, manteniendo embeddings y proyecciones latentes en BF16. Ademas, las filas de embedding se leen desde disco mediante `os.pread`, de modo que la tabla de vocabulario no ocupa VRAM. El autor probo multiplicadores de escala aprendidos de cero bytes y concluyo que empeoraban los resultados en TriviaQA, recuperacion a 131.072 tokens y razonamiento a 32.768 tokens, por lo que decidio conservar las escalas originales. No se dispone de datos sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento de multiples pasos, con modo de esfuerzo de razonamiento configurable (`max` en las evaluaciones) y presupuesto de hasta 32.768 tokens.
- Codigo: evaluado en LiveCodeBench v6 con un 68,00% de acierto en la version cuantizada.
- Matematicas y ciencia: evaluado en AIME 2025 (88,33%) y GPQA Diamond (90,00%).
- Recuperacion en contexto largo: multi-needle y three-hop retrieval con 100% de acierto hasta 131.072 tokens.
- Conocimiento factual cerrado: TriviaQA con 80,50% de acierto, identico al modelo original.
- Vision: disponible mediante un encoder de imagenes separado (`Mistral-5-Nano-LookAtMyQuant-vision`) con cuatro variantes Pixtral, con resultados de ChartQA y DocVQA publicados en ese repositorio.
- Decodificacion especulativa: soportada mediante un modelo borrador opcional (`Mistral-5-Nano-LookAtMyQuant-mtp`) con la opcion `--drafter auto`.
- Servidor local compatible con la API de OpenAI (`/v1/chat/completions`) con streaming.
- Streaming de expertos de baja memoria mediante el preset `16gb`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico y cientifico en local: con 88,33% en AIME 2025 y 90,00% en GPQA Diamond, el modelo es adecuado para asistencia en problemas de competicion y analisis tecnico en estaciones de trabajo con una o dos GPU de consumo, sin depender de APIs externas.
- Generacion y revision de codigo: el 68,00% en LiveCodeBench v6 y el presupuesto de 32.768 tokens de razonamiento permiten integrarlo en pipelines de revision de parches o generacion de tests, ejecutandolo mediante el servidor compatible con OpenAI que expone `lamq serve`.
- Analisis de documentos largos y recuperacion de informacion: con un 100% de acierto en recuperacion multi-needle y three-hop hasta 131.072 tokens, es apto para extraer datos de contratos, informes o expedientes que superan la ventana de modelos de 8K-32K.
- Atencion al cliente automatizada con base de conocimiento: la combinacion de contexto largo y servidor OpenAI-compatible permite desplegar un asistente multi-turno que consulte documentacion extensa en una maquina con 40 GB de disco y memoria unificada o VRAM suficiente.
- Procesamiento de graficos y documentos escaneados: acoplando el encoder de vision Pixtral (`Mistral-5-Nano-LookAtMyQuant-vision`) se pueden resolver tareas de ChartQA y DocVQA en local, util para digitalizacion de facturas o extraccion de tablas.
- Inferencia en Apple Silicon: el runtime MLX (`pip install lookatmyquant`) permite ejecutar el modelo en Macs con memoria unificada, cubriendo escenarios de desarrollo offline o entornos donde no hay GPU NVIDIA disponible.
- Despliegue con memoria limitada: el preset `16gb` con streaming de expertos hace viable servir el modelo en equipos con 16 GB de memoria, a costa de mayor latencia por el trafico de pesos desde disco o RAM.
- Evaluacion comparativa de cuantizaciones: el modelo sirve como referencia para estudiar el impacto de Row Trellis y Lloyd-Max en tareas de razonamiento, ya que el autor publica comparativas pareadas con el checkpoint original.

## Benchmarks y rendimiento

Evaluaciones del autor sobre NVIDIA H100 y H200, comparando la cuantizacion de 38 GB con el checkpoint original de Mistral 5 Nano.

Razonamiento y codigo (240 intentos por modelo, 120 problemas, dos semillas, esfuerzo `max`, presupuesto de 32.768 tokens, temperatura 1,0, min-p 0,005):

| Modelo | Respuestas correctas | Precision global | Precision en respuestas terminadas | Respuestas truncadas |
|---|---:|---:|---:|---:|
| 38 GB | 193 | 80,42% | 96,02% | 39 |
| Original | 186 | 77,50% | 94,90% | 44 |

| Test | Intentos | Precision 38 GB | Precision original |
|---|---:|---:|---:|
| AIME 2025 | 60 | 88,33% | 81,67% |
| GPQA Diamond | 80 | 90,00% | 87,50% |
| LiveCodeBench v6 | 100 | 68,00% | 67,00% |

Resultados pareados (pares discordantes):

| Resultado pareado | Intentos | Victorias 38 GB | Victorias original | p de McNemar exacto |
|---|---:|---:|---:|---:|
| Todos los intentos | 240 | 11 | 4 | 0,118 |
| Ambos terminados | 192 | 3 | 1 | 0,625 |

Recuerdo factual y contexto largo (decodificacion greedy, esfuerzo bajo):

| Test | Preguntas | Precision 38 GB | Precision original |
|---|---:|---:|---:|
| TriviaQA | 200 | 80,50% | 80,50% |
| Encontrar multiples hechos | 12 | 100,00% | 100,00% |
| Seguir tres pistas enlazadas | 12 | 100,00% | 91,67% |
| Recuperacion a 32.768 tokens | 8 | 100,00% | 100,00% |
| Recuperacion a 65.536 tokens | 8 | 100,00% | 100,00% |
| Recuperacion a 131.072 tokens | 8 | 100,00% | 87,50% |
| Todas las tareas de recuperacion | 24 | 100,00% | 95,83% |

El autor confirma la reproduccion exacta de CUDA Graph frente a ejecucion directa en los 75 workers de razonamiento. Los resultados de ChartQA y DocVQA con cuatro encoders Pixtral estan en el repositorio del encoder de vision, junto al modelo de 32 GB.

## Requisitos de hardware

- Memoria: 38,38 GB de pesos residentes y 40,02 GB en disco (frente a 58,24 GB del original). No se indica VRAM adicional para activaciones.
- Cache de inferencia: 28,4 MB fijos por secuencia por las capas lineales, mas unos 0,67 GB por secuencia a 131.072 tokens por las capas dispersas en FP8 (algo mas con buffers CUDA mas anchos).
- GPU recomendadas: el autor evaluo en NVIDIA H100 y H200. Para ejecucion completa se necesita hardware con al menos 40 GB de memoria (A100 40/80 GB, H100, H200, RTX A6000 48 GB).
- GPU de consumo: no cabe completo en RTX 4090 (24 GB). Con el preset `16gb` y streaming de expertos puede ejecutarse en equipos con 16 GB de memoria, con mayor latencia.
- Apple Silicon: soportado mediante MLX; requiere un Mac con memoria unificada suficiente (no se especifica el minimo exacto).
- Despliegue: runtime `lamq` (`pip install lookatmyquant` para MLX, `pip install 'lookatmyquant[cuda]'` para CUDA). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-LookAtMyQuant-38GB | 95B totales / 7B activos (MoE) | 131.072 tokens | 80,42% en razonamiento y codigo; 100% en recuperacion hasta 131K | mistral-5-ecosystem-open-weight-license | Hugging Face, runtime `lamq` |
| Mistral-5-Nano original (NemoChonk-Nano-95B-A7B-Preview) | 95B totales / 7B activos (MoE) | 131.072 tokens | 77,50% en razonamiento y codigo; 95,83% en recuperacion | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Mistral-5-Nano-LookAtMyQuant-32GB | 95B totales / 7B activos (MoE) | 131.072 tokens | No disponible en esta ficha; el autor indica que supero al modelo de 38 GB en algunas pruebas | mistral-5-ecosystem-open-weight-license | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado tasas especificas; el 80,50% en TriviaQA indica un margen de error factual apreciable en conocimiento cerrado.
- Idiomas: no se especifican los idiomas soportados; el modelo base es de Mistral, pero no hay confirmacion en esta ficha.
- Licencia: `mistral-5-ecosystem-open-weight-license` (etiqueta `other`). Es necesario revisar `LICENSE.md` antes de cualquier uso comercial; no se detallan las restricciones en la informacion disponible.
- Formato de pesos propietario: solo se ejecuta con el runtime `lamq`; no hay confirmacion de exportacion a GGUF, safetensors ni compatibilidad con vLLM, llama.cpp u Ollama.
- Preset de 16 GB: el streaming de expertos reduce la memoria necesaria pero aumenta la latencia y depende de la velocidad de lectura de disco.
- Dependencia de modelos auxiliares: la decodificacion especulativa y la vision requieren descargar repositorios adicionales (`-mtp` y `-vision`).
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente y sin validacion externa independiente.
- Evaluaciones del autor: todos los benchmarks proceden del propio autor, sin replicacion por terceros; las diferencias frente al original no son estadisticamente significativas en los pares discordantes (p de McNemar 0,118 en todos los intentos).

## Enlaces

- Hugging Face: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-38GB
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo borrador (decodificacion especulativa): https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-mtp
- Encoder de vision: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-vision
- Modelo de 32 GB: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-32GB
- Licencia: `LICENSE.md` en el repositorio de Hugging Face del modelo
