# openmodelkit/LFM3-1.7B-Q4_K_M-OMK

## Resumen

LFM3-1.7B-Q4_K_M-OMK es un paquete de distribucion ("kit") publicado por openmodelkit que empaqueta el modelo LFM3-1.7B de Liquid AI en cuantizacion Q4_K_M (formato GGUF) junto con el motor de inferencia exacto con el que fue probado: llama.cpp build `b12977`, release oficial sin modificar. No es un modelo nuevo ni un reentrenamiento: es una receta reproducible de ejecucion con pesos, binario, configuracion y mediciones verificadas.

El modelo subyacente, LFM3-1.7B, es un modelo conversacional de 1.728.801.600 parametros (aproximadamente 1,73 mil millones) desarrollado por Liquid AI, orientado a ejecucion local en equipos de consumo. El kit ocupa 1,1 GB en el repositorio y esta pensado para Apple Silicon con 8 GB o mas de memoria y macOS 14 o superior.

Su relevancia practica es la reproducibilidad: fija la revision exacta de los pesos (`cd0c74c575b5`), la version del motor y los hiperparametros de muestreo (contexto 16384, repeat_penalty 1.1, temperature 0.1, top_k 50), de modo que cualquiera puede obtener las mismas cifras de rendimiento publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B) |
| Parametros totales | 1.728.801.600 (1,73 B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 16384 tokens (configuracion de la receta del kit) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el kit distribuye unicamente esta cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales del paquete: motor llama.cpp `b12977` (release oficial de ggml-org), tamano del repositorio 1,1 GB, capacidades declaradas "tools" (tool calling), pipeline no disponible, 332 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base LFM3-1.7B en la documentacion proporcionada: no se indica si es un transformer denso, un modelo hibrido con capas recurrentes o de otro tipo, ni se detallan datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO).

Lo que si documenta el kit es la configuracion de inferencia con la que fue validado: ventana de contexto de 16384 tokens, `repeat_penalty` de 1.1, `temperature` de 0.1 y `top_k` de 50, ejecutado sobre llama.cpp `b12977`. Los pesos cuantizados en Q4_K_M proceden directamente de Liquid AI (repositorio LiquidAI/LFM3-1.7B-GGUF, revision `cd0c74c575b5`), por lo que la cuantizacion no ha sido realizada por openmodelkit.

## Capacidades

- Generacion de texto conversacional multi-turno en terminal, segun la descripcion del kit ("opens a chat in the terminal").
- Tool calling / function calling: la ficha declara explicitamente la capacidad "tools".
- Ejecucion local en Apple Silicon con 8 GB o mas de memoria (macOS 14+).
- Ventana de contexto de 16384 tokens configurada en la receta, adecuada para conversaciones y documentos de longitud media.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Razonamiento avanzado, codigo, matematicas, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en macOS: el kit arranca un chat en el terminal con un solo comando (`omk run`), sin dependencias de nube, lo que lo hace adecuado para entornos con requisitos de privacidad o sin conectividad.
- Prototipado de agentes con tool calling: al declarar soporte de "tools" y fijar una receta reproducible (temperature 0.1, top_k 50), sirve como base estable para probar integraciones de function calling antes de escalar a modelos mayores.
- Evaluacion reproducible de cuantizaciones: al incluir pesos, motor y mediciones en un mismo paquete, permite comparar el rendimiento de Q4_K_M frente a otras cuantizaciones del mismo modelo sin variar el resto de variables.
- Desarrollo de aplicaciones de escritorio en Apple Silicon: con 1,4 GB de memoria pico medida en un M2 Pro de 32 GB, el modelo cabe holgadamente en equipos de 8 GB y deja margen para el resto de la aplicacion.
- Resumen y procesamiento de documentos de hasta ~16K tokens: la ventana de contexto configurada permite tareas de extraccion, resumen o clasificacion sobre textos de longitud media en local.
- Docencia y formacion en inferencia local: el kit documenta el procedimiento estandar (`omk test`, tres prompts, reinicio del motor entre cada uno, 512 tokens de salida), lo que lo convierte en un material util para ensenar medicion de throughput y latencia.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento de inferencia (no de calidad de modelo) realizadas con `omk test`:

| Maquina | Motor | Prompt 130 / 4K / 14K tokens (tok/s) | Generacion (tok/s) | Memoria pico | Fecha |
|---|---|---|---|---|---|
| Apple M2 Pro, 32 GB | llama.cpp `b12977` | 843,8 / 1222,9 / 1100,5 | 98,1 / 104,4 / 84 | 1,4 GB | 2026-12-13 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria pico medida: 1,4 GB con la cuantizacion Q4_K_M y contexto de hasta 14K tokens en un Apple M2 Pro.
- Requisito declarado por el autor: Apple Silicon, 8 GB o mas de RAM, macOS 14 o superior.
- GPU recomendadas: no se documentan GPU NVIDIA o AMD; la unica plataforma validada en la ficha es Apple Silicon (M2 Pro).
- Cabe en GPU de consumo: si, en equipos Apple Silicon desde 8 GB; no hay datos para GPU dedicadas.
- Opciones de despliegue: llama.cpp `b12977` (incluido en el kit) mediante la herramienta `omk`; al ser GGUF, es compatible en principio con el resto del ecosistema llama.cpp (Ollama, llama-cpp-python, etc.), aunque el autor solo valida la configuracion del kit.
- Throughput medido: 98,1 tok/s de generacion con prompt de 130 tokens, 104,4 tok/s con 4K y 84 tok/s con 14K; prefill de 843,8 a 1222,9 tok/s segun longitud del prompt.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad del modelo en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales verificables.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Q4_K_M-OMK (este kit) | 1,73 B | 16384 (receta) | GGUF Q4_K_M + llama.cpp b12977 | lfm1.0 | Hugging Face, 1,1 GB |
| LiquidAI/LFM3-1.7B-GGUF (modelo base del kit) | 1,73 B | no disponible | GGUF (varias cuantizaciones) | lfm1.0 | Hugging Face |
| Otras alternativas de ~1-2 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa posible con la informacion disponible es frente al repositorio GGUF original de Liquid AI: el kit anade el motor fijado, la receta de ejecucion y las mediciones, pero no modifica los pesos ni amplia las cuantizaciones disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; al ser un modelo de 1,73 B, la ficha no aporta evaluaciones de fiabilidad factual.
- Idiomas soportados: no declarados; no hay garantia documentada de calidad multilingue.
- Licencia lfm1.0 (etiquetada como "other" en el Hub): no se detallan en la informacion disponible las restricciones concretas para uso comercial; es necesario revisar el fichero LICENSE del modelo antes de desplegarlo en produccion.
- El kit solo valida Apple Silicon con macOS 14+ y llama.cpp `b12977`; el rendimiento en otras plataformas (Linux, Windows, GPU NVIDIA) no esta medido por el autor.
- La receta fija temperature 0.1 y top_k 50, valores conservadores orientados a respuestas deterministas; usos creativos requeriran ajustar estos parametros y, por tanto, se saldran de la configuracion validada.
- El contexto maximo documentado es 16384 tokens en la receta del kit; no se especifica si el modelo base soporta ventanas mayores.
- El repositorio tiene 332 descargas y 0 likes: la adopcion y el soporte de la comunidad son muy limitados en el momento de la consulta.

## Enlaces

- Hugging Face (kit): https://huggingface.co/openmodelkit/LFM3-1.7B-Q4_K_M-OMK
- Modelo base GGUF: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Revision concreta de los pesos: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF/tree/cd0c74c575b5c416f3011b5b4c298077f26ca8c2
- Repositorio Open Model Kit: https://github.com/openmodelkit/openmodelkit
- Release de llama.cpp b12977: https://github.com/ggml-org/llama.cpp/releases/tag/b12977
