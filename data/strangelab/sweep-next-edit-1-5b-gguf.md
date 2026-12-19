# strangelab/Sweep-Next-Edit-1.5B-GGUF

## Resumen

Sweep-Next-Edit-1.5B-GGUF es una cuantizacion en formato GGUF del modelo base `sweepai/sweep-next-edit-1.5B`, publicada por el usuario strangelab. Se trata de un modelo especializado en "next edit prediction": dado un contexto de codigo y un cambio reciente, predice la siguiente edicion que el desarrollador probablemente vaya a realizar. No es un modelo de chat generalista, sino un componente de autocompletado de ediciones integrado en flujos de trabajo tipo CursorTab, Neovim o Zed.

El modelo cuenta con 1.445.014.016 parametros (aproximadamente 1,5B) y se distribuye en cuantizaciones Q4_K_M (883.289.056 bytes, unos 842 MiB) y Q8_0 (1.537.269.856 bytes, unos 1,43 GiB). La motivacion principal es ofrecer prediccion de ediciones de baja latencia de forma completamente local, sin depender de servicios en la nube, con latencias medianas de 759 ms en Q4_K_M sobre Apple M4.

La licencia es Apache 2.0, lo que facilita su integracion en herramientas de desarrollo comerciales y proyectos open source. El modelo esta orientado a code completion y edit prediction, no a generacion de texto generica ni a razonamiento conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura exacta no disponible en la informacion proporcionada) |
| Parametros totales | 1.445.014.016 (~1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 |
| Idiomas soportados | No disponible (orientado a codigo fuente, independiente del idioma natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `sweepai/sweep-next-edit-1.5B` mas alla de su naturaleza transformer y su tamano de aproximadamente 1,5B de parametros. El modelo esta especializado en una tarea concreta: next edit prediction, es decir, predecir la siguiente edicion en un fichero de codigo a partir del contexto y de ediciones previas. Este tipo de modelos se entrena tipicamente con pares de cambios extraidos de commits y repositorios, aunque la composicion exacta del dataset de entrenamiento no se especifica en la informacion proporcionada.

No se dispone de datos sobre el numero de tokens de entrenamiento, si se aplico RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card se centra en resultados empiricos de latencia y calidad en tareas de edicion, no en detalles del proceso de entrenamiento. La cuantizacion GGUF permite ejecutar el modelo en CPU y en Apple Silicon mediante llama.cpp, lo que reduce los requisitos de hardware frente a los pesos originales.

## Capacidades

- Prediccion de la siguiente edicion de codigo (next edit prediction) en un fichero abierto, dado el contexto y los cambios recientes.
- Autocompletado de ediciones en editores como Neovim, Zed y entornos compatibles con CursorTab.
- Generacion de texto orientada a codigo fuente (pipeline `text-generation`).
- Ejecucion local en CPU y Apple Silicon mediante llama.cpp y Ollama, sin necesidad de GPU dedicada.
- Integracion con flujos de edicion asistida en IDE mediante servidores locales compatibles con GGUF.
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Autocompletado de ediciones en Neovim: el modelo se integra como backend local de un plugin de next edit prediction, recibiendo el buffer actual y las ultimas ediciones para sugerir la siguiente modificacion con latencias medianas de 759 ms en Q4_K_M sobre Apple M4, lo que resulta aceptable para sugerencias asincronas.
- Edicion asistida en Zed: el modelo actua como motor de prediccion de ediciones dentro de un flujo tipo CursorTab, aprovechando la cuantizacion Q4_K_M (842 MiB) para mantener el consumo de memoria bajo en portatiles.
- Refactorizacion local de codigo repetitivo: en tareas donde el desarrollador aplica cambios similares en varios sitios, el modelo puede predecir la edicion correspondiente en el siguiente punto del fichero, reduciendo el trabajo manual.
- Asistentes de codigo en entornos sin conexion: al ejecutarse con llama.cpp u Ollama, permite ofrecer sugerencias de edicion en maquinas sin acceso a APIs externas, util en entornos corporativos restringidos.
- Integracion en pipelines de revision de cambios: el modelo puede generar propuestas de edicion a partir de un diff parcial, aunque su evaluacion se ha realizado sobre edicion interactiva, no sobre revision automatica.
- Prototipado de herramientas de edicion basadas en IA: al ser un modelo pequeno y con licencia Apache 2.0, sirve como base para experimentar con tecnicas de next edit prediction en proyectos de investigacion o desarrollo interno.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas para Q4_K_M y Q8_0, lo que permite medir el compromiso entre latencia, tamano y calidad al integrar el modelo en produccion.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card se obtuvieron en Apple M4 con decodificacion estandar. Las metricas no estan verificadas (`verified: false`). Se presentan a continuacion los datos disponibles.

Evaluacion CursorTab (25 ediciones y 25 controles):

| Metrica | Q4_K_M | Q8_0 |
|---|---|---|
| Tamano del GGUF (bytes) | 883.289.056 | 1.537.269.856 |
| Latencia mediana (ms) | 759 | 1.029 |
| Latencia p90 (ms) | 1.159 | 1.581 |
| CursorTab score | 0,33 | 0,33 |
| deltaChrF | 42,6 | 43,5 |
| Ediciones exactas (de 25) | 3 | 3 |
| Sugerencias no deseadas (de 25) | 3 | 3 |

Evaluacion con cambios cercanos emparejados (20 fragmentos de commits publicos y 20 controles completados):

| Metrica | Q4_K_M | Q8_0 |
|---|---|---|
| Latencia mediana (ms) | 2.435 | 3.102 |
| Latencia p90 (ms) | 3.434 | 4.777 |
| CursorTab score | 0,60 | 0,61 |
| deltaChrF | 70,4 | 71,6 |
| Ediciones exactas (de 20) | 13 | 14 |
| Sugerencias no deseadas (de 20) | 0 | 0 |
| Cambios adicionales (de 20) | 2 | 1 |

Evaluacion CursorTab con cache de ngramas (`cursortab-eval-lookup`, 25 ediciones y 25 controles):

| Metrica | Q4_K_M | Q8_0 |
|---|---|---|
| Latencia mediana (ms) | 669 | 937 |
| Latencia p90 (ms) | 1.225 | 2.577 |
| CursorTab score | 0,33 | 0,33 |
| deltaChrF | 42,6 | 43,5 |
| Ediciones exactas (de 25) | 3 | 3 |
| Sugerencias no deseadas (de 25) | 3 | 3 |

Evaluacion con cambios cercanos emparejados y cache de ngramas (`paired-nearby-changes-lookup`, 20 fragmentos y 20 controles):

| Metrica | Q4_K_M | Q8_0 |
|---|---|---|
| Latencia mediana (ms) | 2.319 | 1.715 |
| Latencia p90 (ms) | 3.424 | 3.994 |
| CursorTab score | 0,60 | no disponible en el fragmento recibido |
| deltaChrF | 70,4 | no disponible en el fragmento recibido |
| Ediciones exactas (de 20) | 13 | no disponible en el fragmento recibido |
| Sugerencias no deseadas (de 20) | 0 | no disponible en el fragmento recibido |
| Cambios adicionales (de 20) | 2 | no disponible en el fragmento recibido |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores corresponden exclusivamente a evaluaciones de next edit prediction declaradas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en Q4_K_M (842 MiB de pesos) y aproximadamente 1,5 GB en Q8_0 (1,43 GiB de pesos), mas el overhead de contexto y del runtime de llama.cpp.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM puede alojar el modelo en Q4_K_M; no se requieren A100, H100 ni GPUs de centro de datos. El modelo esta pensado para ejecucion en CPU y Apple Silicon.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1650, RTX 3050, RTX 4060, RTX 4090, etc.) y tambien en Apple M1/M2/M3/M4 mediante Metal.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF. Los tags del repositorio mencionan explicitamente `llama.cpp`, `ollama`, `zed` y `neovim`.
- Latencia y throughput estimados: segun los datos del autor en Apple M4, la latencia mediana de edicion es de 759 ms en Q4_K_M y 1.029 ms en Q8_0 para la evaluacion CursorTab; en cambios cercanos emparejados sube a 2.435 ms (Q4_K_M) y 3.102 ms (Q8_0). Con cache de ngramas, la latencia mediana en CursorTab baja a 669 ms (Q4_K_M) y 937 ms (Q8_0). No se proporcionan cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos de next edit prediction en la informacion proporcionada. Como referencia estructural, se comparan aspectos basicos con alternativas de tamano similar orientadas a codigo:

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Formato |
|---|---|---|---|---|---|
| Sweep-Next-Edit-1.5B-GGUF | ~1,5B | No disponible | Next edit prediction | Apache 2.0 | GGUF |
| Qwen2.5-Coder-1.5B | ~1,5B | No disponible en esta ficha | Code completion y generacion | Apache 2.0 | Safetensors, GGUF |
| StarCoder2-3B | ~3B | No disponible en esta ficha | Code completion | BigCode OpenRAIL-M | Safetensors, GGUF |

La comparativa de rendimiento frente a estos modelos no esta disponible en la informacion proporcionada, ya que las metricas publicadas del modelo se limitan a tareas de next edit prediction y no a benchmarks estandar de generacion de codigo.

## Limitaciones y advertencias

- El modelo esta especializado en next edit prediction; no debe esperarse un rendimiento competitivo en generacion de texto general, chat, razonamiento o matematicas.
- Las metricas de calidad publicadas muestran un CursorTab score de 0,33 en la evaluacion CursorTab (25 ediciones) y de 0,60 en cambios cercanos emparejados, con solo 3 ediciones exactas de 25 en el primer conjunto. La tasa de acierto exacto es baja en escenarios de edicion general.
- Se registran 3 sugerencias no deseadas de 25 en la evaluacion CursorTab, lo que implica un riesgo no trivial de sugerencias incorrectas en produccion.
- Los resultados estan declarados por el autor y marcados como no verificados (`verified: false`); deben tratarse como indicativos.
- La longitud de contexto no esta documentada, lo que limita la planificacion de integraciones que requieran ventanas largas.
- No se dispone de informacion sobre sesgos, composicion del dataset de entrenamiento ni idiomas naturales soportados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `sweepai/sweep-next-edit-1.5B` debe verificarse por si impone condiciones adicionales no reflejadas en esta ficha.
- El modelo no incluye mecanismos documentados de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para flujos agenticos sin adaptaciones.
- La latencia p90 en cambios cercanos emparejados alcanza 3.434 ms en Q4_K_M y 4.777 ms en Q8_0, lo que puede resultar perceptible en interfaces interactivas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/Sweep-Next-Edit-1.5B-GGUF
- Modelo base: https://huggingface.co/sweepai/sweep-next-edit-1.5B
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios de codigo o demos.
