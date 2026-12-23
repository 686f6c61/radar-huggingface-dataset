# Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit

## Resumen

Outlier Vision 35B-A3B (MLX 4-bit) es una cuantizacion en 4 bits para Apple Silicon de un modelo multimodal de tipo Mixture-of-Experts (MoE) derivado de Qwen/Qwen3.6-35B-A3B, publicada por Outlier-Ai. Acepta entrada de imagen y texto y genera texto, por lo que su pipeline es image-text-to-text: responde preguntas sobre imagenes, hace descripcion de contenido visual y mantiene conversaciones multimodales. El autor lo describe como un "research checkpoint" que no se distribuye en su aplicacion Outlier, y lo orienta a analisis de imagen y texto en lugar de generacion de codigo.

El modelo tiene 35.000 millones de parametros totales con aproximadamente 3.600 millones activos por token, lo que reduce el coste computacional por paso frente a un denso del mismo tamano. Esta empaquetado en formato MLX con cuantizacion de 4 bits y pesos safetensors, pensado para ejecutarse en local sobre chips de la serie M de Apple (M1 a M4) mediante Metal, sin depender de la nube. La licencia declarada es Apache 2.0, heredada del modelo base.

Su relevancia practica radica en que permite razonamiento multimodal y uso de herramientas (tool calling) en un equipo de sobremesa o portatil Apple, con soporte declarado de 13 idiomas, incluido el espanol. Al ser un artefacto de conversion, la calidad final depende del checkpoint upstream Qwen3.6-35B-A3B y de la fidelidad de la cuantizacion a 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, familia qwen3_5_moe / Qwen3.6 |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | ~3,6B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX, grupo de cuantizacion no disponible) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx / mlx-lm / mlx_vlm) |

Datos adicionales: tamano del repositorio 20,4 GB; pipeline image-text-to-text; creado el 2026-04-30 y actualizado el 2026-12-22; 61 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El modelo es una conversion a MLX 4-bit de Qwen/Qwen3.6-35B-A3B, un transformer de tipo Mixture-of-Experts con capacidad multimodal (entrada de imagen y texto). En un MoE de este tipo, cada token activa solo una fraccion de los expertos, de ahi los ~3,6B de parametros activos sobre 35B totales. La parte vision permite procesar imagenes y responder preguntas visuales (VQA), y los tags del repositorio incluyen "thinking", "reasoning" y "tool-use", lo que indica soporte de modo de razonamiento con etiquetas think y de llamada a funciones.

No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineacion. Tampoco se detallan innovaciones tecnicas especificas del checkpoint (por ejemplo, decodificacion especulativa o atencion lineal). El autor indica explicitamente que se trata de un artefacto de conversion y que los pesos subyacentes se rigen por la licencia del modelo base; las cifras que aparecen en la model card proceden de experimentos internos y no de las pruebas de release del autor.

## Capacidades

- Generacion de texto y conversacion multi-turno en modo chat e instruct.
- Razonamiento con modo de pensamiento (etiquetas think) y "reasoning".
- Entrada multimodal: imagen + texto, incluyendo image-to-text y visual question answering (VQA).
- Soporte de tool calling / function calling.
- Uso en flujos de agentes y razonamiento multi-paso (segun los tags "tool-use" y "reasoning").
- Capacidades multilingues en 13 idiomas: ingles, chino, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, arabe, vietnamita y tailandes.
- Ejecucion local y offline en Apple Silicon (sin nube), orientada a privacidad ("private-ai", "no-cloud").
- El autor senala que esta optimizado para analisis de imagen y texto, no para generacion de codigo.

## Casos de uso

- Analisis de documentos e imagenes escaneadas en local: el modelo recibe una imagen (factura, formulario, captura) y texto de instruccion, y devuelve una descripcion o extraccion en lenguaje natural. Es adecuado porque combina vision y texto en un unico paso y se ejecuta sin enviar datos a la nube.
- Asistente visual de soporte tecnico: a partir de capturas de pantalla o fotos de un dispositivo, el modelo responde preguntas del usuario en conversacion multi-turno, con soporte de tool calling para consultar APIs internas.
- Accesibilidad y descripcion de contenido: generacion de descripciones de imagenes y respuestas a preguntas sobre ellas para usuarios con discapacidad visual, ejecutandose en un Mac sin conexion.
- Clasificacion y revision de imagenes en pipelines internos: etiquetado o verificacion de contenido visual con instrucciones en espanol u otros idiomas soportados, integrable mediante mlx_vlm en scripts locales.
- Agentes locales con herramientas: uso del modo de razonamiento y function calling para orquestar tareas que combinan lectura de imagenes y llamadas a funciones (por ejemplo, extraer datos de una foto y registrarlos en un sistema).
- Prototipado de investigacion multimodal en Apple Silicon: evaluacion de un MoE de 35B con ~3,6B activos en equipos M1-M4 antes de decidir un despliegue mayor, aprovechando la cuantizacion 4-bit para reducir huella de memoria.
- Asistencia multilingue en atencion al cliente: conversaciones con imagenes adjuntas en cualquiera de los 13 idiomas declarados, con contexto de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a outlier.host/data para las cifras de los modelos que la aplicacion Outlier distribuye, pero indica que este checkpoint es de investigacion y que sus numeros proceden de experimentos internos, no de pruebas de release. No se aportan valores de MMLU, HumanEval, GSM8K ni de benchmarks de vision.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible de forma oficial. El repositorio ocupa 20,4 GB en pesos MLX 4-bit, por lo que se necesita memoria unificada suficiente para cargar esos pesos mas la cache KV y el procesador de vision; el autor no publica una cifra de memoria minima.
- GPU recomendadas: chips Apple Silicon de las series M1, M2, M3 y M4 (tags "apple-silicon", "m1" a "m4", "metal"). No hay soporte declarado para GPU NVIDIA ni CUDA en esta publicacion.
- Cabe en equipos consumer Apple: si, en Mac con memoria unificada suficiente para 20,4 GB de pesos mas overhead (MacBook Pro, Mac Studio, Mac mini); no se especifica el minimo exacto.
- Opciones de despliegue: mlx-lm (generacion de texto) y mlx_vlm (multimodal), con Metal en macOS; tambien mediante la aplicacion Outlier (instalable con `brew install --cask outlier-host/tap/outlier`). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outlier Vision 35B-A3B (MLX 4-bit) | 35B totales / ~3,6B activos | no disponible | imagen + texto | Apache 2.0 | Hugging Face (MLX) |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / ~3,6B activos | no disponible | imagen + texto | Apache 2.0 | Hugging Face |
| Outlier Core 27B (MLX 4-bit) | 27B (denso segun nomenclatura) | no disponible | texto | Apache 2.0 (heredada) | Hugging Face |
| Outlier Quick 26B (MLX 4-bit) | 26B | no disponible | texto | Apache 2.0 (heredada) | Hugging Face |

La comparativa se limita a los modelos citados en la propia model card, ya que no se dispone de datos de benchmarks ni de contexto para contrastar con alternativas externas. Frente al base Qwen3.6-35B-A3B, la diferencia es la cuantizacion 4-bit y el empaquetado MLX para Apple Silicon; frente a Core y Quick, este modelo anade vision y usa arquitectura MoE.

## Limitaciones y advertencias

- Es un "research checkpoint": el propio autor indica que no se distribuye en la aplicacion Outlier y que las cifras de la model card provienen de experimentos internos, no de pruebas de release.
- Orientado a analisis de imagen y texto; el autor recomienda otros modelos (Core o Code) para generacion de codigo.
- Cuantizacion 4-bit: introduce perdida de precision respecto al modelo base; no se documenta la degradacion medida.
- Riesgo de alucinacion inherente a los modelos generativos, sin datos publicados de tasas de error en este checkpoint.
- Longitud de contexto no disponible, lo que impide planificar tareas de contexto largo con garantias.
- Restriccion de plataforma: el formato MLX solo es utilizable en Apple Silicon; no hay pesos GGUF ni safetensors estandar para otros entornos en esta publicacion.
- Licencia Apache 2.0 heredada del modelo base; al ser un artefacto de conversion, los pesos subyacentes se rigen por la licencia de Qwen/Qwen3.6-35B-A3B.
- El repositorio incluye contenido promocional de la aplicacion Outlier y de sus planes de pago; conviene separar esa informacion de las caracteristicas tecnicas del modelo.
- Los resultados de busqueda web disponibles corresponden a servicios no relacionados (outlier.ai, app.outlier.ai, juegos de palabras), por lo que no aportan datos tecnicos verificables sobre este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Aplicacion Outlier: https://outlier.host/?utm_source=huggingface&utm_medium=modelcard
- Datos y benchmarks de los modelos distribuidos: https://outlier.host/data/?utm_source=huggingface&utm_medium=modelcard
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 3.8 27B (referencia de la model card): https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
