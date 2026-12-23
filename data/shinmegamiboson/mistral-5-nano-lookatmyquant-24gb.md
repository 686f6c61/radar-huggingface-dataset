# shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-24GB

## Resumen

Mistral-5-Nano-LookAtMyQuant-24GB es una cuantizacion agresiva del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario shinmegamiboson. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 95.000 millones de parametros totales y 7.000 millones de parametros activos, disenado para ejecutarse en una unica GPU de 24 GiB o en Apple Silicon mediante el runtime LookAtMyQuant (lamq).

La relevancia de esta ficha radica en que demuestra que un modelo MoE de 95B puede comprimirse hasta un tamano de descarga de 25,68 GB manteniendo una precision competitiva: 76,25 % de acierto global en la bateria de evaluacion frente al 77,50 % del modelo original en BF16, con una diferencia no estadisticamente significativa (p = 0,6636 en McNemar exacto). El autor reporta 22,67 GiB de pico en una H100, 46,15 tokens/s en un Apple M5 Max con streaming de expertos desde disco y 67,41 tokens/s con todos los expertos residentes.

La cuantizacion combina tecnicas heterogeneas: Row Trellis con precision por experto (suelo de 1,75 bits por peso) para los 14.336 expertos enrutados, cuantizacion Lloyd-Max de 6 bits para atencion lineal, atencion dispersa y cabeza de salida, cuantizacion afin nativa de 4 bits en grupos de 64 para expertos compartidos y capas densas, y BF16 para proyecciones latentes, normalizacion, routers y embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con atencion lineal y atencion dispersa; derivada de NemoChonk-Nano-95B-A7B-Preview |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (7B) |
| Longitud de contexto | 131.072 tokens (verificado en tareas de recuperacion long-context) |
| Tipos de cuantizacion | Row Trellis (1,75-2,5 bits/peso por experto), Lloyd-Max 6 bits, afin 4 bits en grupos de 64, BF16 para capas sensibles |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | Pesos propietarios del runtime LookAtMyQuant (lamq); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con 95B de parametros totales y 7B activos por token, distribuidos en 28 capas con 512 expertos por capa (14.336 expertos enrutados en total). Incorpora atencion lineal, atencion dispersa, expertos compartidos y capas feed-forward densas. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO al modelo base.

La innovacion principal de esta version es el esquema de cuantizacion heterogenea implementado por LookAtMyQuant. Row Trellis asigna a cada experto su propia precision con un suelo de 1,75 bits por peso: de los 14.336 expertos, 12.001 quedan a 1,75 bits, 855 a 2,0 bits, 563 a 2,25 bits y 917 a 2,5 bits. Las proyecciones latentes, normalizacion, routers y embeddings conservan BF16, y los sesgos y escalas de los routers permanecen en FP32. El runtime lee filas individuales de la tabla de embeddings (1,61 GB) desde disco, reduciendo el peso residente a 24,03 GB con `--preset all`. El modelo admite un modelo borrador opcional para decodificacion especulativa (`--drafter auto`) y un codificador de imagen Pixtral opcional (`--vision auto`).

## Capacidades

- Generacion de texto y razonamiento de multiples pasos con modo de razonamiento extendido (la evaluacion usa "maximum reasoning effort" con limite de 32.768 tokens).
- Generacion de codigo, evaluada en LiveCodeBench v6 con 65 de 100 intentos correctos y 65 de 70 envios completados aprobados.
- Matematicas y razonamiento cientifico: AIME 2025 (85,0 %) y GPQA Diamond (83,8 %).
- Recuperacion de contexto largo: 100 % en tareas de retrieval a 32.768, 65.536 y 131.072 tokens.
- Capacidades de vision opcionales mediante el codificador Pixtral externo (Mistral-5-Nano-LookAtMyQuant-vision), evaluado en ChartQA y DocVQA con 30-31 aciertos de 50.
- Servidor compatible con la API de OpenAI (`lamq serve`) con streaming SSE y endpoint `/v1/chat/completions`.
- Decodificacion especulativa opcional con modelo borrador separado (Mistral-5-Nano-LookAtMyQuant-mtp).
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo con GPU de 24 GiB: el modelo cabe completo en una unica GPU de 24 GiB (22,67 GiB de pico en H100), lo que permite desplegar un MoE de 95B en hardware de gama profesional sin cluster.
- Despliegue en Apple Silicon con memoria unificada limitada: con `--preset 24gb_mac` y streaming de expertos desde SSD, el proceso consume 16,21 GB de pico y alcanza 46,15 tokens/s en un M5 Max, adecuado para asistentes de codigo locales en portatiles de gama alta.
- Analisis de documentos extensos: la ventana de 131.072 tokens y el 100 % de acierto en tareas de retrieval long-context permiten procesar informes, contratos o bases de codigo completas con preguntas de multiples saltos.
- Razonamiento matematico y cientifico asistido: con 85,0 % en AIME 2025 y 83,8 % en GPQA Diamond, es viable como asistente de resolucion de problemas tecnicos en entornos de investigacion con requisitos de privacidad (ejecucion local sin salida a la nube).
- Generacion y revision de codigo en pipelines de desarrollo: 65 % en LiveCodeBench v6 y 96,7 % de coincidencia con el modelo de 32 GB en los intentos completados por ambos lo hacen utilizable para autocompletado y revision de parches en entornos con GPU unica.
- Servidor interno compatible con OpenAI: `lamq serve` expone `/v1/chat/completions` con streaming, lo que permite sustituir llamadas a APIs externas por un endpoint local sin reescribir el codigo cliente.
- Analisis de graficos y documentos escaneados: con el codificador Pixtral opcional, obtiene 30-31 de 50 en ChartQA y DocVQA, suficiente para extraccion de datos de graficas e informes en flujos internos.
- Evaluacion comparativa de cuantizaciones: el modelo sirve como referencia para medir el impacto de la cuantizacion extrema (1,75-2,5 bits) frente al original BF16 en tareas de razonamiento, codigo y retrieval.

## Benchmarks y rendimiento

Evaluacion con 120 problemas de razonamiento y codigo, dos semillas aleatorias y esfuerzo maximo de razonamiento (240 intentos por modelo; los intentos que alcanzan el limite de 32.768 tokens sin terminar cuentan como fallo).

| Test | Intentos | 24 GB correctos | 24 GB precision | 32 GB correctos | 38 GB correctos | Original correctos |
|---|---:|---:|---:|---:|---:|---:|
| Razonamiento y codigo | 240 | 183 | 76,25 % | 195 | 193 | 186 |
| AIME 2025 | 60 | 51 | 85,0 % | 56 | 53 | 49 |
| GPQA Diamond | 80 | 67 | 83,8 % | 74 | 72 | 70 |
| LiveCodeBench v6 | 100 | 65 | 65,0 % | 65 | 68 | 67 |
| TriviaQA | 200 | 148 | 74,0 % | 154 | 161 | 161 |
| Long-context retrieval | 24 | 24 | 100,0 % | 23 | 24 | 23 |

Precision global: 76,25 % (24 GB), 77,50 % (original), 80,42 % (38 GB) y 81,25 % (32 GB). La diferencia entre el modelo de 24 GB y el original no es estadisticamente significativa (McNemar exacto, p = 0,6636). En TriviaQA a libro cerrado, el original obtiene 80,5 % frente al 74,0 % del modelo de 24 GB.

Vision (25 preguntas ChartQA y 25 DocVQA, mismas preguntas que el original con Pixtral BF16, que obtuvo 32/50):

| Precision de Pixtral | Aciertos con 24 GB |
|---|---:|
| BF16 | 30/50 |
| 5,5 bits por peso | 30/50 |
| 4,0 bits por peso | 30/50 |
| 2,5 bits por peso | 31/50 |

Velocidad de decodificacion en Apple M5 Max (128 GB), en tokens/s:

| Preset | Cache (GB) | Cold | Warm | Memoria pico (GB) | Aciertos de cache | SSD (MB/token) |
|---|---:|---:|---:|---:|---:|---:|
| 24gb_mac | 12,5 | 45,73 | 46,15 | 16,21 | 97,91 % | 10,38 |
| 16gb | 9,5 | 38,08 | 40,11 | 13,28 | 93,55 % | 32,39 |
| 12gb | 6,5 | 35,34 | 36,10 | 10,26 | 87,47 % | 63,26 |

Con todos los expertos residentes en un M5 Max: 67,41 tokens/s en la primera pasada y 21,38 tokens/s en la segunda, con 24,44 GB de pico.

## Requisitos de hardware

- VRAM estimada: 22,67 GiB de pico en una H100 con `--preset all`; 24,03 GB de pesos residentes (el token embedding de 1,61 GB se lee por filas desde disco).
- Presets de memoria disponibles: `all` (24 GB), `16gb`, `12gb` y `24gb_mac` (streaming de expertos desde SSD con cache configurable via `--cache-gb`).
- GPU recomendadas: H100 (medicion reportada); cualquier GPU NVIDIA con al menos 24 GiB para el preset completo. Los presets de 16 GB y 12 GB hacen streaming de expertos desde memoria de host.
- Apple Silicon: Apple M5 Max con 128 GB de memoria unificada; con streaming y cache de 12,5 GB el pico baja a 16,21 GB, por lo que es viable en equipos con 24-32 GB de memoria unificada con cache reducida.
- Opciones de despliegue: runtime LookAtMyQuant (`lamq`, version 0.8.8 o superior) con `lamq generate`, `lamq chat` y `lamq serve` (servidor compatible con OpenAI). Instalacion via `pip install lookatmyquant` (Apple Silicon) o `pip install 'lookatmyquant[cuda]'` (NVIDIA CUDA). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 46,15 tokens/s en M5 Max con preset `24gb_mac` (cache 12,5 GB); 67,41 tokens/s con todos los expertos residentes en MLX; 36,10 tokens/s con preset `12gb`. No se reporta throughput para H100.

## Comparativa con modelos similares

La informacion disponible solo permite comparar variantes de cuantizacion del mismo modelo base.

| Variante | Descarga | Precision global | AIME 2025 | GPQA Diamond | LiveCodeBench v6 | Licencia |
|---|---:|---:|---:|---:|---:|---|
| 24 GB (esta ficha) | 25,68 GB | 76,25 % | 85,0 % | 83,8 % | 65,0 % | mistral-5-ecosystem-open-weight-license |
| 32 GB | no disponible | 81,25 % | no disponible | no disponible | no disponible | no disponible |
| 38 GB | no disponible | 80,42 % | no disponible | no disponible | no disponible | no disponible |
| Original (BF16) | no disponible | 77,50 % | no disponible | no disponible | no disponible | mistral-5-ecosystem-open-weight-license |

Comparativa con modelos de otras familias: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de conocimiento factual a libro cerrado: TriviaQA cae de 80,5 % (original) a 74,0 % en el modelo de 24 GB. Con los hechos en el prompt, el rendimiento en retrieval es identico al original.
- La cuantizacion extrema (1,75 bits por peso en 12.001 de los 14.336 expertos) puede degradar tareas no evaluadas; los benchmarks publicados cubren razonamiento, codigo, matematicas, retrieval y vision, pero no tool calling ni agentes.
- El modelo requiere un runtime propietario (LookAtMyQuant 0.8.8 o superior); no hay pesos en safetensors ni GGUF, lo que limita la portabilidad a otros motores de inferencia.
- Los presets de 16 GB y 12 GB hacen streaming de expertos desde memoria de host o disco, con mayor consumo de ancho de banda (hasta 63,26 MB/token en el preset de 12 GB) y latencia dependiente del almacenamiento.
- La licencia mistral-5-ecosystem-open-weight-license es "other": no se detallan en la informacion disponible las restricciones concretas para uso comercial, por lo que debe revisarse el archivo LICENSE.md antes de un despliegue en produccion.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingue.
- El modelo base es un "Preview" (NemoChonk-Nano-95B-A7B-Preview), lo que implica que puede no ser una version final estable.
- Riesgo de alucinacion: no se han publicado tasas especificas; la caida en TriviaQA sugiere mayor propension a errores factuales sin contexto.
- La evaluacion de vision usa un codificador Pixtral externo opcional; sin el, el modelo no procesa imagenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-24GB
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo borrador (decodificacion especulativa): https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-mtp
- Codificador de imagen: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-vision
- Licencia: LICENSE.md en el repositorio del modelo
- Runtime LookAtMyQuant: disponible en PyPI como `lookatmyquant` (version 0.8.8 o superior)
