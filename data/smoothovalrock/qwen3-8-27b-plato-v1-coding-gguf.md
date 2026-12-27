# smoothovalrock/Qwen3.8-27B-Plato-v1-Coding-GGUF

## Resumen

Qwen3.8-27B-Plato-v1-Coding-GGUF es una cuantizacion en formato GGUF del modelo Qwen3.8-27B (27.320.697.856 parametros), publicada por el usuario smoothovalrock bajo el proyecto platos-key. El modelo esta orientado a generacion de codigo, razonamiento y uso de herramientas, y se distribuye con variantes cuantizadas en formato UnSloth Dynamic (UD) para su ejecucion en llama.cpp, Ollama y LM Studio.

La publicacion incluye tres cuantizaciones principales (Q4_K_M, IQ4_XS y Q3_K_XL), un proyector multimodal en F16 (mmproj) para tareas de imagen y texto, y un LoRA de rango 2 opcional que actua como conmutador de moderacion. Segun la model card, el modelo mantiene los resultados de codigo del modelo base cuantizado de referencia (13/16 en la bateria combinada de codigo) sin perdida de velocidad de decodificacion.

Su relevancia actual radica en que ofrece una via de despliegue local de un modelo de 27B con capacidades de razonamiento, tool calling y vision en hardware de consumo de gama alta (16-24 GB de VRAM), con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; no se detalla en la informacion proporcionada) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa -c 32768) |
| Tipos de cuantizacion | UD-Q4_K_M (15,43 GiB), UD-IQ4_XS (13,37 GiB), UD-Q3_K_XL (12,24 GiB); proyector mmproj en F16; LoRA de rango 2 (11,27 MiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible; el repo es exclusivamente GGUF) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Qwen3.8-27B ni sobre su proceso de entrenamiento (composicion del dataset, numero de tokens, uso de RLHF o DPO) en la informacion proporcionada. La model card tampoco documenta innovaciones tecnicas del modelo base.

Lo que si se detalla es el proceso de cuantizacion: las variantes GGUF se generan con la metodologia UnSloth Dynamic (prefijo UD) y, segun los tags, con calibracion mediante imatrix. La publicacion anade un archivo LoRA (`Qwen3.8-27B-Plato-v1-Heretic-Toggle-LoRA.gguf`, 11,27 MiB, rango 2) que, segun la model card, permite activar mediante `--lora` un modo "uncensored" de forma opcional, sin necesidad de una segunda copia completa de los pesos. Tambien se incluye un proyector multimodal F16 (`mmproj-F16.gguf`, 0,86 GiB) para el pipeline image-text-to-text.

## Capacidades

- Generacion de texto y razonamiento, segun los tags del modelo (`reasoning`, `conversational`).
- Generacion de codigo: la model card reporta resultados en una bateria de 16 tareas de codigo (6 de herramientas poliglotas y paralelas ATEM, 10 de algoritmos dificiles).
- Uso de herramientas y function calling (`tool-use`), incluyendo llamadas paralelas segun la evaluacion reportada.
- Capacidades multimodales de imagen y texto mediante el proyector `mmproj-F16.gguf`.
- Modo conversacional multi-turno.
- Conmutador opcional de moderacion mediante LoRA de rango 2.
- No se documenta soporte de audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistente de programacion en local: el modelo puede integrarse en editores o terminales mediante llama-server u Ollama para autocompletado, explicacion y refactorizacion de codigo, con la ventaja de ejecutarse en una GPU de 16-24 GB sin enviar codigo propietario a servicios externos.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y llamadas paralelas permite invocar herramientas de compilacion, tests o linters dentro de flujos automatizados.
- Analisis de capturas y diagramas: el proyector multimodal permite extraer texto o describir diagramas de arquitectura e imagenes de interfaz en tareas de documentacion tecnica.
- Automatizacion de agentes multi-paso: las capacidades de razonamiento y uso de herramientas permiten construir agentes que planifican y ejecutan llamadas encadenadas.
- Chat conversacional de proposito general: su naturaleza conversacional y la cuantizacion Q4_K_M (15,43 GiB) permiten desplegarlo como asistente local en un Mac de 24-32 GB o en una GPU de 20-24 GB.
- Evaluacion e investigacion de cuantizaciones: la disponibilidad de tres niveles de cuantizacion y un LoRA conmutador permite estudiar el impacto de la cuantizacion y de la moderacion sobre el rendimiento en codigo.

## Benchmarks y rendimiento

La model card incluye una comparativa propia entre el modelo base cuantizado de referencia y esta version:

| Modelo | Herramientas ATEM (6) | Algoritmos dificiles (10) | Codigo combinado (16) | Velocidad de decodificacion (RX 7900 XTX) |
|---|---|---|---|---|
| `unsloth/Qwen3.8-27B-UD-Q4_K_M` | 5/6 (7.146 tok) | 8/10 (19.591 tok) | 13/16 | 43,28 tok/s |
| `Plato-v1-Coding-UD-Q4_K_M` | 5/6 (7.938 tok) | 8/10 (19.098 tok) | 13/16 | 43,28 tok/s |
| `Plato-v1-Heretic` (version sin moderacion) | 5/6 | 8/10 | 13/16 | 90,6% / 100,0% de cumplimiento (segun el autor) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son autoevaluaciones del autor de la publicacion.

## Requisitos de hardware

- VRAM estimada para inferencia (segun la model card):
  - Q4_K_M (15,43 GiB): 20-24 GB de VRAM, o Mac de 24-32 GB.
  - IQ4_XS (13,37 GiB): 16-20 GB de VRAM.
  - Q3_K_XL (12,24 GiB): 16 GB de VRAM para contextos largos.
  - Añadir ~0,86 GiB si se usa el proyector de vision mmproj.
- GPU recomendadas: la model card menciona una RX 7900 XTX (43,28 tok/s en Q4_K_M). Por tamano de pesos cabria en RTX 4090 (24 GB) con Q4_K_M, y en GPUs de 16 GB con Q3_K_XL o IQ4_XS; no se confirma en la informacion proporcionada.
- Opciones de despliegue: Ollama (`ollama run hf.co/...`), LM Studio (`lms get`), llama-server (con `-c 32768 -ngl 999 -fa on --jinja`), y llama.cpp en general. Tambien etiquetado como compatible con endpoints.
- Latencia y throughput: 43,28 tok/s de decodificacion en RX 7900 XTX con Q4_K_M, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Plato-v1-Coding-GGUF | 27,32B | no disponible | 13/16 en codigo combinado (autor) | Apache 2.0 | GGUF en Hugging Face |
| unsloth/Qwen3.8-27B-UD-Q4_K_M | 27,32B (base) | no disponible | 13/16 en codigo combinado (autor) | Apache 2.0 (heredada) | GGUF en Hugging Face |
| Qwen3.8-27B-Plato-v1-Heretic-Uncensored-GGUF | 27,32B | no disponible | 13/16; 90,6% / 100,0% de cumplimiento | Apache 2.0 | GGUF en Hugging Face |

No se dispone de datos sobre otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni tasas de alucinacion; en un modelo de 27B cuantizado a Q3/Q4 cabe esperar degradacion en tareas de precision numerica, no medida en la informacion disponible.
- Los resultados de benchmarks son autoevaluaciones del autor con muestras de 16 tareas y no han sido verificados de forma independiente.
- La cuantizacion Q3_K_XL (12,24 GiB) reduce la precision de los pesos; para codigo sensible a la exactitud conviene preferir Q4_K_M cuando la VRAM lo permita.
- El LoRA "Heretic Toggle" modifica el comportamiento de moderacion del modelo; su uso en produccion puede incumplir politicas de contenido exigidas por la organizacion.
- La licencia Apache 2.0 permite uso comercial, pero la informacion no detalla si el LoRA o las cuantizaciones derivadas anaden condiciones adicionales; conviene revisar el repositorio.
- No se documentan idiomas soportados; la model card esta en ingles y no se confirma el rendimiento en castellano.
- El contexto efectivo no esta documentado; el ejemplo de llama-server usa 32768 tokens, pero no se confirma como maximo nativo.
- El repositorio tiene 0 likes y 1683 descargas, con validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Qwen3.8-27B-Plato-v1-Coding-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Version sin moderacion (Heretic): https://huggingface.co/smoothovalrock/Qwen3.8-27B-Plato-v1-Heretic-Uncensored-GGUF
- Repositorio GitHub (platos-key): https://github.com/Clifford-Swartz/platos-key
- Substack del autor: https://smoothovalrock.substack.com
- X del autor: https://x.com/SmoothOvalRock
- Coleccion Qwen3.8-27B: https://huggingface.co/collections/smoothovalrock/plato-qwen38-27b-surgical-heretic-and-coding-ggufs-6b3060a94ee68ab241728e3c
