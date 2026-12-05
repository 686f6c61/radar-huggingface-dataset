# Xylolabs/gemma-4-31B-it-MLX-6bit

## Resumen

Gemma 4 31B IT MLX 6-bit es una cuantizacion de los pesos de `google/gemma-4-31B-it`, el modelo insignia denso de la familia Gemma 4 de Google DeepMind, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria `mlx-lm`. El modelo base es un transformer denso de 30.697 millones de parametros, multimodal en origen (texto e imagen) y con soporte de hasta 256K tokens de contexto, disenado para tareas de generacion de texto, razonamiento, codigo y agentes. Esta version concreta omite la torre de vision y conserva unicamente los pesos de texto, por lo que es un build estrictamente text-only.

La relevancia de esta ficha reside en que permite ejecutar un modelo de 31B en equipos de consumo con memoria unificada: el archivo de 6 bits ocupa 24.943 GB y, segun el autor, cabe en un Mac Studio M5 Max de 48 GB con una ventana de contexto util de 96K tokens. Frente a la cuantizacion de 4 bits del mismo autor (17.974 GB), este build de 6 bits (6,48 bits por peso) reduce la divergencia KL respecto a los pesos BF16 de 0,061549 a 0,007726 y eleva la coincidencia top-1 del 92,135% al 97,676%, manteniendo las 7/7 respuestas correctas en el conjunto de evaluacion del autor.

La licencia declarada es Apache 2.0, heredada del modelo base de Google. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 5 de diciembre de 2026, por lo que se trata de un artefacto reciente y practicamente sin validacion independiente por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4; sin mezcla de expertos en esta variante) |
| Parametros totales | 30.697.345.280 (~30,7B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256K en el modelo base; 96K practicos segun el autor en este build de 6 bits (128K-256K en el build de 8 bits) |
| Tipos de cuantizacion | 6-bit affine con `group_size=64`, escalas y sesgos en bfloat16; 6,48 bits por peso; full-Hessian OBS con reconstruccion por bloques |
| Idiomas soportados | no disponible en la model card de esta cuantizacion; el modelo base declara mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx-lm==0.32.2`) |

Detalle de precision por clase de tensor segun la model card:

| Clase de tensor | Precision |
|---|---|
| `embed_tokens` (LM head atada) | 6-bit affine |
| `self_attn.{q,k,v,o}_proj` (60 capas; 50 en `v_proj`) | 6-bit affine |
| `mlp.{gate,up,down}_proj` (60 capas) | 6-bit affine |
| Normas y parametros no cuantizados | bfloat16 |
| Torre de vision | omitida (build text-only para `mlx-lm`) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 de Google DeepMind, que combina variantes densas y de mezcla de expertos. Esta variante de 31B es densa, con 60 capas de atencion y un bloque MLP por capa, segun se deduce de la tabla de clases de tensor de la model card. Gemma 4 incorpora modos de razonamiento configurables (thinking modes), soporte nativo del rol `system` en la plantilla de chat, capacidades multimodales (texto, imagen con soporte de relacion de aspecto y resolucion variable, video y audio en los modelos E2B, E4B y 12B) y function calling nativo. La model card del modelo base cita un informe tecnico en arXiv (2607.02770) para los detalles de entrenamiento.

La cuantizacion la realiza Xylolabs sobre los pesos BF16 del modelo base (commit `@842da3794eaa`) mediante full-Hessian OBS (Optimal Brain Surgeon) con reconstruccion por bloques, aplicando 6 bits affine con grupo de 64 y escalas en bfloat16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF o DPO en la informacion proporcionada. El autor publica una comparativa de calidad frente a los builds de 8, 4 y 3 bits, medida como divergencia KL y coincidencia top-1 contra los pesos BF16 usando conversaciones en ingles y coreano con la plantilla de chat del modelo.

## Capacidades

- Generacion de texto conversacional y de un solo turno, con soporte de la plantilla de chat del modelo base.
- Razonamiento con modos de pensamiento configurables (etiquetas think), heredado del modelo base.
- Generacion de codigo y matematicas, con mejoras declaradas por Google en benchmarks de codigo para la familia Gemma 4.
- Function calling y tool calling nativo, orientado a agentes autonomos.
- Soporte nativo del rol `system` para prompts de sistema estructurados.
- Capacidades multilingues heredadas del modelo base (mas de 140 idiomas), aunque la model card de esta cuantizacion no detalla la lista.
- Capacidad multimodal de imagen, video y audio: no disponible en este build, ya que la torre de vision se ha omitido y el paquete es text-only.

## Casos de uso

- Asistente conversacional local en Mac: con 24,9 GB de pesos y una ventana practica de 96K tokens en un Mac Studio de 48 GB, el modelo puede mantener conversaciones multi-turno largas sin salir del equipo, lo que resulta adecuado para entornos con requisitos de privacidad.
- Generacion de codigo en el editor: al ser un modelo de 31B con soporte de tool calling, puede integrarse en asistentes de codigo que consulten documentacion o ejecuten herramientas, con la ventaja de ejecutarse en local y sin coste por token.
- Automatizacion de agentes multi-paso: el soporte nativo de function calling y del rol `system` permite construir pipelines donde el modelo planifica, invoca herramientas y sintetiza resultados, con contexto suficiente para arrastrar el estado de la tarea.
- Procesamiento de documentos largos: la ventana de 96K tokens permite resumir, extraer entidades o responder preguntas sobre contratos, informes o transcripciones extensas en una sola pasada.
- Prototipado e investigacion en Apple Silicon: al ser un build MLX con benchmarks de divergencia KL publicados, sirve para estudiar el impacto de la cuantizacion en la calidad de un modelo de 31B sin necesidad de GPU dedicada.
- Atencion al cliente en local para pymes: un modelo de este tamano con contexto largo y multilingue puede gestionar conversaciones de soporte en varios idiomas desplegado en un unico equipo Apple, evitando costes recurrentes de API.
- Evaluacion comparativa de cuantizaciones: los archivos de 3, 4, 6 y 8 bits del mismo autor permiten medir el compromiso entre memoria, latencia y fidelidad respecto a BF16 en el mismo hardware.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). El autor proporciona metricas de fidelidad de la cuantizacion frente a los pesos BF16 del mismo modelo, medidas con conversaciones en ingles y coreano sobre la plantilla de chat:

| Cuantizacion | Tamano | KL de plantilla de chat | Top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|
| MLX 8-bit | 32,617 GB | 0,003032 | 98,360% | 7/7 |
| MLX 6-bit (esta ficha) | 24,943 GB | 0,007726 | 97,676% | 7/7 |
| MLX 4-bit | 17,974 GB | 0,061549 | 92,135% | 7/7 |
| MLX 3-bit | 14,726 GB | 0,215754 | 84,779% | 7/7 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 24,943 GB solo para los pesos en 6 bits; se necesita memoria adicional para el KV cache, que crece con el contexto. El autor situa este build en un Mac Studio M5 Max de 40 nucleos de GPU con 48 GB de memoria unificada y 96K tokens de contexto.
- GPU recomendadas: Apple Silicon con memoria unificada. El autor cita explicitamente Mac Studio M5 Max (32 y 40 nucleos de GPU) y Mac Studio M5 Max/Ultra para el build de 8 bits. No se mencionan GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: no hay soporte declarado para GPU de consumo tipo RTX 4090 (24 GB), ya que los pesos solos ocupan 24,9 GB. En Apple Silicon, el build de 3 bits (14,7 GB) esta pensado para Macs de 24 GB y el de 4 bits (18,0 GB) para equipos de 36 GB.
- Opciones de despliegue: `mlx-lm==0.32.2` mediante `mlx_lm.generate` y `mlx_lm.chat`. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---:|---|---|---|
| Xylolabs gemma-4-31B-it MLX 6-bit | 30,7B | 96K practicos (256K en el base) | MLX safetensors, 6-bit | Apache 2.0 | Text-only, sin torre de vision |
| Xylolabs gemma-4-31B-it MLX 8-bit | 30,7B | 128K-256K | MLX safetensors, 8-bit | Apache 2.0 | Mayor fidelidad (KL 0,003032), 32,6 GB |
| Xylolabs gemma-4-31B-it MLX 4-bit | 30,7B | 73K | MLX safetensors, 4-bit | Apache 2.0 | 18,0 GB, KL 0,061549 |
| google/gemma-4-31B-it (base) | 30,7B | 256K | safetensors BF16, multimodal | Apache 2.0 | Referencia de calidad; incluye vision |

No se dispone de datos de benchmarks estandar que permitan comparar esta cuantizacion con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- Build text-only: la torre de vision se ha omitido, por lo que no puede procesar imagenes, video ni audio aunque el modelo base sea multimodal.
- Sin validacion independiente: el repositorio tiene 0 descargas y 0 likes, y los benchmarks de calidad los publica el propio autor de la cuantizacion, no un tercero.
- Perdida de fidelidad respecto a BF16: la divergencia KL de 0,007726 y la coincidencia top-1 del 97,676% implican que aproximadamente un 2,3% de las predicciones top-1 difieren del modelo en bfloat16; en tareas sensibles a la precision conviene validar contra el modelo base.
- Contexto reducido en la practica: aunque el modelo base soporta 256K, el autor limita este build a 96K tokens en el hardware de referencia por el coste del KV cache.
- Idiomas: la model card de esta cuantizacion no detalla los idiomas soportados; la evaluacion de calidad se hizo solo con conversaciones en ingles y coreano, por lo que el comportamiento en castellano no esta verificado por el autor.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en esta cuantizacion.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base de Google y el archivo `NOTICE` del repositorio.
- Dependencia de herramienta: requiere `mlx-lm==0.32.2` y hardware Apple Silicon; no hay pesos GGUF ni compatibilidad declarada con otros runtimes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Build MLX 8-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-8bit
- Build MLX 4-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-4bit
- Build MLX 3-bit: https://huggingface.co/Xylolabs/gemma-4-31B-it-MLX-3bit
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv 2607.02770): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma de Google DeepMind: https://deepmind.google/models/gemma/
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
