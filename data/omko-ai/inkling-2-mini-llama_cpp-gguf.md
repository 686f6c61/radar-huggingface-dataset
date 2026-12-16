# omko-ai/Inkling-2-Mini-llama_cpp-GGUF

## Resumen

Inkling-2-Mini-llama_cpp-GGUF es una coleccion de builds cuantizados en formato GGUF del modelo Inkling-2-Mini, un modelo de razonamiento de 26.070.385.152 parametros (~26B) desarrollado por Thinking Machines Lab. La ficha corresponde al repositorio de cuantizaciones publicado por omko-ai, disenado para ejecutarse en llama.cpp estandar (build b12672 o posterior) sobre GPU o CPU.

El modelo base es multimodal (texto e imagen) y esta orientado a tareas de razonamiento complejo: matematicas de competicion, ciencia, programacion y analisis visual. El repositorio incluye tres builds de pesos (IQ2_XXS de 10,1 GB, Q2_K de 9,1 GB y Q3_K_M de 14,5 GB) mas un codificador de imagen `mmproj-Inkling-2-Mini-Q8_0.gguf` de 0,35 GB, lo que permite desplegar el modelo completo en equipos de consumo con 10-16 GB de VRAM o memoria unificada.

La relevancia actual radica en que comprime un modelo de 26B con capacidad de razonamiento a un tamano de 9-14,5 GB manteniendo entre el 77,5% y el 85,2% de la precision media del modelo original (86,9%) en seis benchmarks de razonamiento, con ventana de contexto de hasta 1.048.576 tokens y licencia OOML.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer; cuantizacion GGUF para llama.cpp) |
| Parametros totales | 26.070.385.152 (~26B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (maximo del modelo; se recomienda fijar `-c 65536` en llama.cpp) |
| Tipos de cuantizacion | IQ2_XXS (10,1 GB), Q2_K (9,1 GB), Q3_K_M (14,5 GB); mmproj Q8_0 (0,35 GB) |
| Idiomas soportados | no disponible |
| Licencia | OOML (Other Open Model License, `license: other`) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Inkling-2-Mini en la informacion proporcionada. Los metadatos indican que se trata de un modelo de 26.070.385.152 parametros con capacidad de entrada de texto e imagen, y que el modelo original ocupa 20,2 GB en su formato de publicacion (probablemente pesos de precision superior a 8 bits). La cuantizacion se ha realizado con la receta "Omko Fit v1", que produce builds GGUF compatibles con llama.cpp estandar y con el codificador de imagen `mmproj` de ggml-org sin modificaciones.

El modelo base se describe como un "reasoning model" de 26B parametros. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o aprendizaje por refuerzo. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o attention lineal. La cuantizacion Omko Fit v1 prioriza la precision en bits bajos: segun la tabla del autor, el build IQ2_XXS (10,1 GB) alcanza un 83,5% de precision media frente al 86,9% del modelo original, superando a builds comparables de otros autores con tamanos similares (bartowski IQ2_XXS 81,4%, AtomicChat AD-IQ2_XXS 76,4%, ISTA IQ3_XXS 81,4%).

## Capacidades

- Generacion de texto y razonamiento multi-paso, orientado a problemas de matematicas de competicion (AIME 2025, HMMT February 2025 y 2026) y ciencia (GPQA Diamond, MMLU-Pro).
- Generacion de codigo evaluada en LiveCodeBench v6.
- Entrada de imagenes: el repositorio incluye el codificador `mmproj-Inkling-2-Mini-Q8_0.gguf`, y `llama-server` acepta imagenes. Rendimiento medido con IQ2_XXS: MMMU-Pro 66,0% (original 70,0%) y ChartQA 81,0% (original 84,0%).
- Conversacion multi-turno (tag `conversational` en los metadatos).
- Compatible con endpoints y API compatible con OpenAI a traves de `llama-server`.
- No se especifica soporte de tool calling, function calling ni modo thinking en la informacion disponible, aunque el modelo base se describe como "reasoning model".
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento matematico asistido: el modelo mantiene un 83,5% de precision media con IQ2_XXS en benchmarks como AIME 2025 y HMMT, por lo que es adecuado para tutoria o resolucion asistida de problemas de competicion en entornos sin GPU de datacenter.
- Analisis de graficos y documentos con imagenes: con el codificador mmproj Q8_0 y ChartQA al 81,0%, puede extraer datos de graficos y tablas en flujos de extraccion documental ejecutados en local.
- Generacion de codigo en entornos de desarrollo local: el modelo se evalua en LiveCodeBench v6 y puede integrarse en asistentes de IDE que corren sobre llama.cpp en estaciones de trabajo con 10-16 GB de VRAM.
- Despliegue en equipos de consumo: los builds de 9,1-10,1 GB caben en un Mac mini con Apple M5 Pro de 48 GB (39,6 tok/s con IQ2_XXS a 8K de contexto) o en GPUs consumer de 12-16 GB, permitiendo inferencia privada sin conexion.
- Procesamiento de contexto largo: con hasta 1.048.576 tokens de ventana (y 11,1 GB de memoria a 32K con cache KV de 8 bits), es util para resumen y analisis de documentos extensos o repositorios de codigo.
- Servicio de chat con API compatible con OpenAI: mediante `llama-server` se expone un endpoint HTTP local que puede sustituir a APIs en la nube para prototipos o entornos con requisitos de privacidad.
- Evaluacion comparativa de cuantizaciones: el repositorio publica tablas de precision frente a tamano para nueve builds, lo que lo convierte en referencia practica para elegir cuantizacion segun presupuesto de memoria.

## Benchmarks y rendimiento

Precision media en seis benchmarks (GPQA Diamond, MMLU-Pro, AIME 2025, HMMT February 2025, HMMT February 2026 y LiveCodeBench v6), segun la tabla del autor:

| Build | Tamano (GB) | Precision media |
|---|---:|---:|
| AtomicChat AD-IQ2_M | 8,7 | 72,7% |
| Omko Q2_K | 9,1 | 77,5% |
| Unsloth UD-Q2_K_XL | 9,1 | 75,7% |
| Omko IQ2_XXS | 10,1 | 83,5% |
| bartowski IQ2_XXS | 10,3 | 81,4% |
| AtomicChat AD-IQ2_XXS | 10,4 | 76,4% |
| ISTA IQ3_XXS | 10,6 | 81,4% |
| Omko Q3_K_M | 14,5 | 85,2% |
| bartowski Q3_K_M | 14,5 | 82,8% |
| Original model | 20,2 | 86,9% |

Benchmarks multimodales con Omko IQ2_XXS:

| Benchmark | IQ2_XXS | Original |
|---|---:|---:|
| MMMU-Pro | 66,0% | 70,0% |
| ChartQA | 81,0% | 84,0% |

Velocidad de generacion en llama.cpp estandar (tokens/s al inicio de chat / con 8.192 tokens de contexto):

| Maquina | Omko IQ2_XXS | Omko Q2_K |
|---|---:|---:|
| Mac mini, Apple M5 Pro 48 GB (Metal) | 39,6 / 36,4 | 37,9 / 34,9 |
| NVIDIA H200 (CUDA) | 78,8 | no disponible |
| Intel Arc B390, Panther Lake (Vulkan) | no disponible | 12,8 |

Memoria a 32.768 tokens de contexto con cache KV de 8 bits (medida en Mac): 11,1 GB con IQ2_XXS y 10,1 GB con Q2_K.

## Requisitos de hardware

- VRAM/memoria estimada: 9,1 GB (Q2_K), 10,1 GB (IQ2_XXS) y 14,5 GB (Q3_K_M) para los pesos; a 32K de contexto con cache KV de 8 bits, 10,1-11,1 GB medidos en Mac.
- GPU recomendadas: NVIDIA H200 (78,8 tok/s con IQ2_XXS), Apple M5 Pro 48 GB (39,6 tok/s con IQ2_XXS), Intel Arc B390 Panther Lake (12,8 tok/s con Q2_K via Vulkan).
- Cabe en GPU consumer: si, con 12-16 GB de VRAM para los builds Q2_K e IQ2_XXS; Q3_K_M requiere al menos 16 GB.
- Opciones de despliegue: llama.cpp build b12672 o posterior (b12723 recomendado), con `llama-cli`, `llama-server` (API compatible con OpenAI y chat web en localhost:8080) y `llama-bench`. Tambien existe un build especifico para Intel Panther Lake con `omko` en el repo `omko-ai/Inkling-2-Mini-PTL-OV`.
- Latencia y throughput: ver tabla de velocidad; se recomienda fijar `-c 65536` porque sin esta opcion llama.cpp dimensiona el contexto al maximo de 1.048.576 tokens, y usar `-ub 64` para mantener pequeno el buffer de computo. Ajustes de muestreo recomendados: `--temp 1.0 --top-p 1.0 --top-k 0 --min-p 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media (6 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini (original) | ~26B | hasta 1.048.576 | 86,9% | OOML | Hugging Face |
| Omko IQ2_XXS (esta build) | ~26B cuantizado | hasta 1.048.576 | 83,5% | OOML | Hugging Face |
| Omko Q3_K_M | ~26B cuantizado | hasta 1.048.576 | 85,2% | OOML | Hugging Face |
| bartowski IQ2_XXS | ~26B cuantizado | hasta 1.048.576 | 81,4% | OOML | Hugging Face |
| Unsloth UD-Q2_K_XL | ~26B cuantizado | hasta 1.048.576 | 75,7% | OOML | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada; la comparativa se limita a builds del mismo modelo base.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision: IQ2_XXS pierde 3,4 puntos de media frente al original (83,5% vs 86,9%) y MMMU-Pro cae 4 puntos (66,0% vs 70,0%). Q3_K_M reduce la perdida a 1,7 puntos.
- Los builds de 2 bits (IQ2_XXS, Q2_K) pueden degradar tareas de razonamiento largo o generacion de codigo en produccion; conviene validar con evaluaciones propias.
- Riesgo de alucinacion inherente a modelos de razonamiento; no se han publicado tasas de alucinacion en la informacion disponible.
- Licencia OOML (`license: other`): es necesario revisar el archivo LICENSE del repositorio antes de uso comercial; no se detallan restricciones en la informacion proporcionada.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue fuera del ingles sin evaluacion previa.
- Requiere llama.cpp build b12672 o posterior; versiones antiguas pueden no cargar los tensores cuantizados.
- Sin `-c 65536`, llama.cpp reserva memoria para el contexto maximo de 1.048.576 tokens, lo que puede agotar la memoria del equipo.
- El codificador de imagen (`mmproj`) es de ggml-org y no ha sido modificado por el autor de la cuantizacion; el rendimiento multimodal depende de su compatibilidad con la version de llama.cpp.
- No se especifica soporte de tool calling ni de modo thinking en la informacion disponible; verificar en la model card del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Inkling-2-Mini-llama_cpp-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Build para Intel Panther Lake: https://huggingface.co/omko-ai/Inkling-2-Mini-PTL-OV
- Receta de cuantizacion (Omko Fit v1): https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- llama.cpp releases (b12723): https://github.com/ggml-org/llama.cpp/releases/tag/b12723
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Thinking Machines Lab en Hugging Face: https://huggingface.co/thinkingmach
