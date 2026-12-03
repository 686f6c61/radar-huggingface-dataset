# Xylolabs/gemma-4-12B-it-MLX-4bit

## Resumen

Gemma 4 12B IT es un modelo de lenguaje multimodal desarrollado por Google DeepMind, publicado como parte de la familia Gemma 4 de pesos abiertos. Esta ficha concreta corresponde a la conversion a formato MLX con cuantizacion de 4 bits realizada por Xylolabs, pensada para su ejecucion en Apple Silicon mediante la libreria `mlx-lm`. El modelo base es la variante instruction-tuned de 12 mil millones de parametros, que en su forma original procesa texto, imagen, video y audio de forma nativa sin encoders separados.

La version aqui descrita elimina las torres de vision y audio durante la conversion, por lo que unicamente conserva los pesos de texto. Con 11.907.350.272 parametros y un peso de repositorio de 6,9 GB, esta pensada para ejecutarse en equipos con memoria unificada desde 16 GB, como un Mac mini M4, manteniendo una ventana de contexto de 32K tokens segun la guia de hardware del autor.

Su relevancia radica en que permite desplegar un modelo de la familia Gemma 4 en hardware de consumo Apple con una perdida de fidelidad medida y documentada: frente a los pesos BF16, la cuantizacion a 4 bits obtiene una divergencia KL de 1,004519 en WikiText-2 y un acuerdo top-1 del 64,735%, con una tasa de acierto de 6 sobre 7 en la comprobacion de respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (familia Gemma 4), pesos solo de texto en esta conversion |
| Parametros totales | 11.907.350.272 |
| Parametros activos | no aplica (variante densa; la familia incluye variantes MoE como 26B A4B) |
| Longitud de contexto | 32K tokens segun la guia de hardware del autor; el modelo base soporta hasta 256K |
| Tipos de cuantizacion | 4 bits (esta version); 8 bits disponible en repo hermano; GGUF en repo separado |
| Idiomas soportados | no disponible en esta ficha; el modelo base declara soporte en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx`, `quantized`) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 de Google DeepMind, que combina arquitecturas densas y de mezcla de expertos (MoE) en cinco tamanos: E2B, E4B, 12B, 26B A4B y 31B. La variante de 12B es densa y multimodal nativa: procesa texto, imagen con aspect ratio y resolucion variables, video y audio sin encoders externos, lo que la propia model card describe como enfoque "encoder-free". Incluye modos de razonamiento configurables (thinking modes) en todos los modelos de la familia.

Esta conversion concreta ha sido realizada por Xylolabs mediante cuantizacion a 4 bits de los pesos originales y exportacion al formato MLX. Durante el proceso se han omitido las torres de vision y audio, de modo que el resultado es un modelo exclusivamente de texto. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF/DPO) empleadas por Google en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato instruct, con plantilla de chat propia del modelo base.
- Razonamiento con modos de pensamiento configurables (etiquetas think), heredados del modelo base.
- Generacion de codigo y resolucion de tareas de matematicas, segun las capacidades declaradas para la familia Gemma 4.
- Capacidades multilingues del modelo base: mas de 140 idiomas (no verificadas en esta conversion).
- En esta version MLX no hay soporte de vision, audio ni video, ya que las torres correspondientes fueron eliminadas.
- No se documenta en la informacion disponible soporte explicito de tool calling ni de flujos de agentes multi-paso para esta conversion.

## Casos de uso

- Asistente conversacional local en Mac: con 6,9 GB de pesos y 32K de contexto, el modelo cabe en un Mac mini M4 de 16 GB de memoria unificada y permite mantener conversaciones largas sin conexion a servicios externos.
- Prototipado rapido en Apple Silicon: `mlx-lm` ofrece los comandos `mlx_lm.generate` y `mlx_lm.chat`, lo que facilita probar prompts y plantillas de chat antes de invertir en infraestructura mayor.
- Generacion de codigo en local para desarrolladores: integrable en editores o scripts de CLI mediante la API de `mlx-lm`, con la ventaja de no enviar codigo propietario a terceros.
- Procesamiento por lotes de texto en portatiles: tareas de resumen, reescritura o clasificacion ejecutadas sobre la GPU integrada del Mac, sin coste por token.
- Base para experimentacion con cuantizacion: el repositorio incluye mediciones de KL y top-1 frente a BF16, lo que permite evaluar el impacto de 4 bits en un pipeline propio antes de adoptarlo.
- Educacion e investigacion: al ser Apache 2.0 y ejecutable en hardware de consumo, sirve para ensenar tecnicas de cuantizacion y despliegue local de modelos de 12B.
- Evaluacion comparativa de formatos: util para contrastar el rendimiento de MLX 4 bits frente a la version 8 bits (12,652 GB) o los GGUF del mismo autor en un mismo equipo.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion frente a los pesos MLX BF16 del modelo, medidas con `mlx-lm` sobre WikiText-2 en texto sin plantilla de chat:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 12,652 GB | 0,261352 | 83,902% | 0,211011 | 88,284% | 7/7 |
| MLX 4-bit | 6,896 GB | 1,004519 | 64,735% | 0,677568 | 73,902% | 6/7 |

El autor advierte que, al tratarse de un modelo ajustado para instrucciones, sobre texto en bruto la divergencia KL es alta y las puntuaciones con plantilla de chat seguiran una tendencia similar. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: 6,9 GB de pesos en 4 bits; la guia del autor indica que funciona desde 16 GB de memoria unificada (Mac mini M4) hasta 512 GB (Mac Studio M5 Ultra).
- Equipos recomendados por el autor: Mac mini M4 de 16 o 24 GB, Mac Studio M5 Max de 36, 48, 64 o 128 GB y Mac Studio M5 Ultra de 96, 256 o 512 GB, todos con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato MLX esta disenado para Apple Silicon; para CUDA habria que usar la version GGUF o los pesos originales.
- Cabe en GPU de consumo Apple: si, en cualquier chip de la serie M con al menos 16 GB de memoria unificada.
- Despliegue: `mlx-lm` version 0.32.2 o superior, con los comandos `mlx_lm.generate` y `mlx_lm.chat`; alternativas del mismo autor en GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs/gemma-4-12B-it-MLX-4bit | 11,9B | 32K (256K en el base) | MLX 4 bits, 6,9 GB | Apache 2.0 | Solo texto; KL 1,004519 en WikiText-2 |
| Xylolabs/gemma-4-12B-it-MLX-8bit | 11,9B | 32K (256K en el base) | MLX 8 bits, 12,652 GB | Apache 2.0 | Solo texto; KL 0,261352, mejor fidelidad |
| Xylolabs/gemma-4-12B-it-GGUF | 11,9B | no disponible | GGUF | Apache 2.0 | Alternativa para llama.cpp y ecosistema no-Apple |
| google/gemma-4-12B-it | 11,9B | 256K | safetensors BF16 | Apache 2.0 | Modelo base completo con vision y audio |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros fabricantes de tamano similar.

## Limitaciones y advertencias

- La cuantizacion a 4 bits degrada notablemente la fidelidad: el acuerdo top-1 con BF16 cae al 64,735% en WikiText-2 y la KL sube a 1,004519, cuatro veces la de la version 8 bits.
- El autor advierte que sobre texto en bruto la divergencia KL es alta por tratarse de un modelo instruction-tuned; el rendimiento con plantilla de chat puede diferir y debe validarse en la tarea concreta.
- Esta conversion elimina vision y audio: no puede procesar imagenes, video ni audio aunque el modelo base si lo haga.
- El contexto practico recomendado por el autor es de 32K tokens, muy por debajo de los 256K del modelo base; no se documenta el motivo de esta limitacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de sesgo o factualidad para esta conversion.
- Solo ejecutable en Apple Silicon mediante `mlx-lm`; no es portable a CUDA sin recurrir a otros formatos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el aviso NOTICE del repositorio y los terminos del modelo base de Google.
- El repositorio tiene un uso muy bajo (43 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que carece de validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-4bit
- Version MLX 8 bits: https://huggingface.co/Xylolabs/gemma-4-12B-it-MLX-8bit
- Version GGUF: https://huggingface.co/Xylolabs/gemma-4-12B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Model card upstream (commit fijado): https://huggingface.co/google/gemma-4-12B-it/blob/43c9d014b231474fa7212dbb48a762566c2b255d/README.md
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemma-4-12B/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma de DeepMind: https://deepmind.google/models/gemma/
