# Xylolabs/granite-4.2-8b-MLX-4bit

## Resumen

Granite-4.2-8b-MLX-4bit es una cuantizacion de 4 bits del modelo ibm-granite/granite-4.2-8b, publicada por Xylolabs y optimizada para ejecucion en Apple Silicon mediante la libreria MLX. El modelo base pertenece a la familia Granite 4.2 de IBM, disenada para generacion de texto, conversacion y tareas de razonamiento, y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Esta version concreta no es un modelo nuevo: es un artefacto de pesos cuantizados que reproduce el comportamiento del original en un espacio de memoria mucho menor.

La relevancia de esta ficha radica en que permite ejecutar un modelo de aproximadamente 8.790 millones de parametros en equipos Apple con memoria unificada de 16 GB, algo inviable con los pesos en BF16. La cuantizacion emplea una estrategia mixta de 4, 6 y 8 bits con calibracion Hessian OBS y grupos de 64 elementos, manteniendo normas, escalas y sesgos en BF16. El repositorio ocupa 6,5 GB y se distribuye en formato safetensors compatible con MLX.

El modelo esta pensado para desarrolladores que trabajan en macOS y necesitan inferencia local de un LLM de tamano medio sin depender de GPU dedicadas. No se dispone de informacion sobre los idiomas soportados ni sobre el proceso de entrenamiento del modelo base en la documentacion proporcionada, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Granite 4.2; detalles no disponibles) |
| Parametros totales | 8.791.592.960 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit mixta (4/6/8-bit, affine, grupo 64, normas/escalas/sesgos en BF16); existe variante 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de aproximadamente 8.790 millones de parametros. La model card de esta cuantizacion no detalla la arquitectura interna del original (numero de capas, dimension oculta, tipo de atencion, presencia de componentes MoE o hibridos), por lo que esos datos deben consultarse en la model card de ibm-granite/granite-4.2-8b. Tampoco se especifica el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion reside en el proceso de cuantizacion. Se aplica una cuantizacion mixta con precisiones de 4, 6 y 8 bits segun la sensibilidad de cada capa, calibrada mediante el metodo Hessian OBS (Optimal Brain Surgeon) con grupos de 64 elementos. Las normas, escalas y sesgos se mantienen en BF16 para preservar la estabilidad numerica. El autor reporta una divergencia KL media de 0,081666 frente a la referencia BF16 en WikiText-2, con una tasa de coincidencia top-1 del 90,02%, y de 0,044837 con 91,72% top-1 en prosa reservada. La variante 8-bit del mismo autor alcanza 0,009481 de KL y 97,12% top-1 en WikiText-2.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun la pipeline declarada (text-generation) y la naturaleza del modelo base.
- Razonamiento y tareas de conocimiento general, heredadas del modelo Granite 4.2 original.
- Generacion de codigo y matematicas: capacidad esperable en la familia Granite, aunque no se documenta explicitamente en esta model card.
- Tool calling y function calling: no confirmado en la informacion disponible para esta cuantizacion; debe verificarse en la model card del modelo base.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles para esta variante.

## Casos de uso

- Inferencia local en MacBook Air o Mac mini de 16 GB: el modelo cabe con contexto de 32K, lo que permite asistentes de texto y chat sin conexion a servicios en la nube, con la ventaja de privacidad y coste cero por token.
- Prototipado rapido en macOS: desarrolladores que necesitan validar prompts, cadenas de razonamiento o formatos de salida antes de desplegar en servidores pueden usar `mlx_lm.generate` como banco de pruebas.
- Generacion de documentacion tecnica y resumenes: con 32K de contexto se pueden procesar articulos, informes o ficheros de codigo extensos en una sola pasada.
- Asistentes de escritorio integrados en aplicaciones nativas de Apple Silicon: la libreria MLX permite incrustar el modelo en apps macOS sin depender de CUDA ni de APIs externas.
- Educacion e investigacion: util para experimentos de cuantizacion y evaluacion de degradacion de calidad, ya que el autor publica metricas KL y top-1 frente a BF16.
- Evaluacion comparativa de tecnicas de cuantizacion: sirve como referencia 4-bit frente a la variante 8-bit del mismo autor para medir el compromiso entre tamano (6,55 GB frente a 9,34 GB) y fidelidad.
- Procesamiento por lotes en equipos de sobremesa Mac Studio: con 64 GB o mas de memoria unificada se pueden ejecutar varias instancias o contextos largos de forma concurrente.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion respecto al modelo BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K u otros).

| Metrica | MLX 4-bit OBS | MLX 8-bit |
|---|---:|---:|
| Tamano | 6,55 GB | 9,34 GB |
| WikiText-2 KL | 0,081666 | 0,009481 |
| WikiText-2 top-1 | 90,02% | 97,12% |
| Held-out KL | 0,044837 | 0,004258 |
| Held-out top-1 | 91,72% | 97,50% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 6,5 GB de pesos mas overhead de contexto; la model card indica que cabe en 16 GB de memoria unificada con contexto de 32K.
- Equipos validados por el autor: MacBook Air, Mac mini, MacBook Pro (16, 24, 36, 48, 64 GB), Mac Studio (64, 128, 256 GB), todos con contexto de 32K.
- GPU dedicadas: no aplica; el formato MLX esta pensado para Apple Silicon. Para CUDA seria necesario convertir los pesos o usar la version original en safetensors/BF16 o GGUF del modelo base.
- Cabe en GPU de consumo: no en el formato MLX; en formato GGUF del modelo base seria viable en GPUs con 8-12 GB de VRAM, aunque esa variante no la publica este autor.
- Despliegue: `mlx_lm.generate` (CLI) y la libreria MLX para integracion en Python. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta publicacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/granite-4.2-8b-MLX-4bit | 8,79B | 32K | 4-bit mixta MLX | Apache 2.0 | Hugging Face, 73 descargas |
| Xylolabs/granite-4.2-8b-MLX-8bit | 8,79B | 32K | 8-bit MLX | Apache 2.0 | Hugging Face |
| ibm-granite/granite-4.2-8b (base) | 8,79B | no disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo frente a alternativas de otros fabricantes; la comparativa se limita a las variantes del mismo modelo base publicadas por el autor.

## Limitaciones y advertencias

- La cuantizacion 4-bit introduce degradacion medible: 90,02% de coincidencia top-1 en WikiText-2 implica que aproximadamente 1 de cada 10 tokens predichos difiere del modelo BF16, lo que puede afectar a tareas sensibles a la precision.
- Sesgos conocidos: no documentados en la informacion disponible; deben evaluarse en la model card del modelo base.
- Riesgo de alucinacion: inherente a los LLM de esta escala; no se han publicado evaluaciones especificas para esta variante.
- Idiomas soportados: no disponibles, lo que impide garantizar calidad multilingue en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican clausulas adicionales.
- Dependencia de plataforma: el formato MLX solo es utilizable en Apple Silicon; no es portable a CUDA sin conversion.
- Soporte de tool calling y agentes no confirmado para esta variante; verificar en el modelo base antes de disenar flujos agenticos.
- Repositorio con muy baja adopcion (73 descargas, 0 likes) y creado recientemente; no hay evidencia de comunidad que valide su comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-4bit
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-4bit/blob/main/BENCHMARKS.md
