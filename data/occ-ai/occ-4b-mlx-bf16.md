# occ-ai/OCC-4B-MLX-bf16

## Resumen

OCC-4B-MLX-bf16 es la variante en precision BF16 y formato MLX del modelo OCC-4B, un ajuste fino (fine-tune) del modelo base Qwen3.5-4B desarrollado por occ-ai. Se trata de un modelo multimodal de tipo image-text-to-text: acepta texto e imagenes como entrada y genera texto, y esta especializado en tareas de asistente multi-turno y uso de herramientas (tool use). El repositorio contiene los pesos originales en formato MLX, pensados para ejecutarse sobre Apple Silicon mediante la libreria mlx-vlm.

El modelo cuenta con 4.539.265.536 parametros totales (aproximadamente 4,5 mil millones), lo que lo situa en la categoria de modelos compactos aptos para equipos de consumo. Su pipeline declarado es image-text-to-text y combina un codificador de vision (que se mantiene siempre en BF16) con un modelo de lenguaje que puede cuantizarse. La licencia Apache 2.0 facilita su adopcion tanto en investigacion como en productos comerciales.

La relevancia de esta ficha radica en que ofrece una via de despliegue nativa para macOS y Apple Silicon, con variantes cuantizadas de 8, 6 y 4 bits que reducen el peso del repositorio desde 9,08 GB (BF16) hasta 3,03 GB (4 bits). El modelo hereda la arquitectura y las capacidades del Qwen3.5-4B subyacente, incluyendo un modo de razonamiento opcional (thinking) que se activa mediante parametros de plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5-4B, con codificador de vision |
| Parametros totales | 4.539.265.536 (aproximadamente 4,5 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (original), 8 bits, 6 bits y 4 bits con cuantizacion afina de grupo 64; el codificador de vision permanece en BF16 en todas las variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (model*.safetensors), con tokenizer, plantilla de chat y ajustes de procesador incluidos |

## Arquitectura y entrenamiento

OCC-4B es un ajuste fino del modelo Qwen3.5-4B orientado a tareas de asistente multi-turno y uso de herramientas. La arquitectura es de tipo transformer multimodal: un codificador de vision procesa las imagenes y el modelo de lenguaje genera la respuesta de texto. El repositorio MLX conserva el codificador de vision en BF16 en todas las variantes cuantizadas, mientras que el modelo de lenguaje se cuantiza con cuantizacion afina a tamano de grupo 64 en las versiones de 8, 6 y 4 bits.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card unicamente indica que se trata de un fine-tune del Qwen3.5-4B para tareas de asistente y tool use, y remite al informe tecnico (OCC Technical Report) para mas detalles. Una innovacion destacable a nivel de uso es el modo de razonamiento opcional: la plantilla de chat admite el parametro `enable_thinking`, que devuelve el razonamiento en el campo `reasoning_content` de la respuesta.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat en modo instruct por defecto.
- Comprension de imagenes y respuesta en texto (image-text-to-text): descripcion de contenido visual, respuesta a preguntas sobre imagenes.
- Uso de herramientas (tool use / function calling), segun la descripcion del fine-tune.
- Modo de razonamiento opcional (thinking) activable por peticion mediante `chat_template_kwargs` con `enable_thinking: true`, con el razonamiento expuesto en `reasoning_content`.
- Soporte de conversaciones con mensajes multimodales que combinan imagen (URL o base64) y texto en el mismo turno.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional multi-turno en local: el modelo puede mantener dialogos con historial y alternar texto e imagenes, adecuado para prototipos de asistente personal ejecutados sobre Apple Silicon sin depender de la nube.
- Analisis de imagenes en escritorio: dado que acepta imagenes en base64 o URL mediante una API compatible con OpenAI, sirve para construir herramientas de descripcion de capturas, extraccion de informacion de documentos escaneados o accesibilidad visual.
- Agente con uso de herramientas: al estar ajustado para tool use, puede integrarse en flujos donde el modelo decide que funcion invocar (busquedas, calculos, consultas a APIs) y encadenar varios pasos.
- Razonamiento asistido con modo thinking: para tareas que requieren pasos intermedios (problemas logicos, analisis de una imagen con varias preguntas), se puede activar `enable_thinking` y consumir el campo `reasoning_content` de forma separada.
- Servicio local con API compatible con OpenAI: mediante `mlx_vlm.server` se expone en el puerto 8080 una API que permite integrar el modelo en aplicaciones existentes que ya hablan el protocolo de chat completions.
- Evaluacion e investigacion en macOS: la disponibilidad de variantes de 4, 6 y 8 bits permite comparar el impacto de la cuantizacion en calidad y velocidad sobre hardware Apple sin reentrenar.
- Prototipado rapido desde linea de comandos: `mlx_vlm.generate` permite lanzar una consulta puntual con una imagen y un prompt, util para pruebas de concepto y validacion de casos de uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio BF16 ocupa 9,08 GB en disco; en memoria se requiere espacio adicional para el estado de inferencia y el contexto. Las variantes cuantizadas reducen el peso a 5,14 GB (8 bits), 4,09 GB (6 bits) y 3,03 GB (4 bits).
- Hardware objetivo: el formato MLX esta disenado para Apple Silicon (chips de la serie M). No se indica soporte para GPU NVIDIA ni ROCm en esta variante.
- Cabe en equipos de consumo: si, en Mac con memoria unificada suficiente; la variante de 4 bits (3,03 GB de pesos) es la mas adecuada para configuraciones con menos memoria, mientras que la BF16 requiere un equipo con holgura.
- Opciones de despliegue: `mlx-vlm` version 0.8.3 o superior. El servidor `mlx_vlm.server` ofrece una API compatible con OpenAI; `mlx_vlm.generate` permite inferencia por linea de comandos. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato/plataforma |
|---|---|---|---|---|---|
| OCC-4B-MLX-bf16 | 4,54 mil millones | no disponible | Texto + imagen a texto | Apache 2.0 | MLX (Apple Silicon) |
| Qwen3.5-4B (modelo base) | aproximadamente 4 mil millones | no disponible | Texto (y variantes multimodales) | no disponible en esta ficha | safetensors, multiples frameworks |
| Alternativas de 4B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con el modelo base Qwen3.5-4B es la mas directa: OCC-4B es un fine-tune de este, por lo que comparte arquitectura y tamano, y anade el ajuste para asistente multi-turno y tool use, ademas del empaquetado especifico para MLX. No se dispone de datos de rendimiento que permitan una comparacion cuantitativa con otras alternativas.

## Limitaciones y advertencias

- No se han publicado datos de benchmarks, por lo que no es posible verificar el rendimiento real frente a modelos comparables.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en tareas de vision puede describir elementos inexistentes en la imagen.
- No se especifican los idiomas soportados ni la composicion del dataset de entrenamiento, lo que limita la evaluacion de sesgos y cobertura linguistica.
- La longitud de contexto no esta documentada; conviene validar el comportamiento en conversaciones largas antes de usarlo en produccion.
- Esta variante esta ligada al ecosistema MLX y Apple Silicon; no es portable directamente a otros backends sin conversion.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3.5-4B puede tener sus propias condiciones que conviene revisar antes de un uso comercial.
- El modo thinking debe gestionarse explicitamente en la aplicacion, ya que el razonamiento se devuelve en un campo separado (`reasoning_content`).
- Modelo con 0 descargas y 0 likes en el momento de la ficha: no hay evidencia de uso en comunidad ni validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/occ-ai/OCC-4B-MLX-bf16
- Modelo base: https://huggingface.co/occ-ai/OCC-4B
- Variante 8 bits: https://huggingface.co/occ-ai/OCC-4B-MLX-8bit
- Variante 6 bits: https://huggingface.co/occ-ai/OCC-4B-MLX-6bit
- Variante 4 bits: https://huggingface.co/occ-ai/OCC-4B-MLX-4bit
- Informe tecnico: https://github.com/optimal-cognitive-core/OCC/blob/main/OCC_Technical_Report.pdf
- Repositorio GitHub: https://github.com/optimal-cognitive-core/OCC
- Libreria mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
