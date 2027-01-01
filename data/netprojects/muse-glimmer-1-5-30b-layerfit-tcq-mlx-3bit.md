# netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit es una compilación cuantizada a 3 bits, en formato MLX, del modelo multimodal Muse-Glimmer-1.5-30B de Meta, publicada por el usuario netprojects. El modelo base es denso, con 30 000 millones de parámetros, orientado a programación y flujos de trabajo de agentes, con un límite de contexto de 1 millón de tokens y esfuerzo de razonamiento ajustable. Esta versión reduce el peso descargable a 12,7 GB para su ejecución en equipos con Apple Silicon.

La cuantización emplea TCQ (trellis-coded quantization), que codifica los pesos de forma conjunta en lugar de elemento a elemento, combinada con el método LayerFit del autor. Según la model card, esta variante alcanza una coincidencia de siguiente token del 92,5 % frente al original en BF16 sobre respuestas propias del modelo, con una KL de 0,066, y obtiene 192/200 en GSM8K con decodificación voraz. Frente a la variante LayerFit de 3 bits sin TCQ (13,9 GB), mejora la fidelidad en 1,2 GB menos de peso.

Es relevante porque permite ejecutar localmente en Mac un modelo de 30B con visión y tool calling sin conexión a servicios en la nube, algo especialmente interesante para desarrolladores y equipos de investigación que necesitan privacidad, costes predecibles y control total sobre la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), decodificador incluido en el repo con código personalizado |
| Parametros totales | 30B (base); cuantizado a 3 bits (TCQ LayerFit) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens (según model card del modelo base) |
| Tipos de cuantizacion | 3 bits TCQ (trellis-coded quantization) con LayerFit |
| Idiomas soportados | No disponible (la model card no lista idiomas; los textos de evaluación incluyen prosa, código, matemáticas y otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, librería `mlx`) |
| Tamano del repo | 12,7 GB |
| Pipeline | image-text-to-text |
| Runtime objetivo | Apple Silicon (mlx-tcq, MLX-VLM, oMLX) |
| Descargas / likes | 656 / 5 (a 30 de diciembre de 2026) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer denso multimodal de 30B parámetros con capacidad de entrada de imagen y texto, soporte de tool calling y modo de razonamiento de esfuerzo configurable. Meta publicó el modelo base como `meta-models/Muse-Glimmer-1.5-30B`; los detalles sobre número de capas, cabezas de atención, datos de entrenamiento (tokens totales, composición del dataset, RLHF/DPO) y metodología de entrenamiento no están disponibles en la información proporcionada.

Esta publicación concreta no reentrena el modelo, sino que aplica una cuantización post-entrenamiento con dos innovaciones combinadas: LayerFit (ajuste selectivo de capas con distorsión reducida) y TCQ (trellis-coded quantization, que codifica grupos de pesos en lugar de pesos individuales para reducir la pérdida de calidad). El decodificador del modelo va incluido en el repositorio con código personalizado, por lo que la ejecución requiere `--trust-remote-code` en MLX-VLM o activar Trust Remote Code en oMLX. Para imágenes se ofrece un add-on de visión separado (`Muse-Glimmer-1.5-30B-Vision-MLX`, 1,7 GB) que se descarga bajo demanda en MLX-VLM. Las evaluaciones del cuantizado se midieron el 21 de diciembre de 2026 en un MacBook Pro con chip M5 Max y 128 GB de memoria, comparando frente al original BF16 ejecutado en MLX.

## Capacidades

- Generación de texto y razonamiento con esfuerzo de razonamiento ajustable (según model card del base).
- Programación y generación de código.
- Entrada de imagen: el modelo es image-text-to-text; la visión funciona en MLX-VLM con el add-on de visión (1,7 GB).
- Tool calling / function calling: explícitamente soportado ("tool calls work").
- Capacidades multilingües: no detalladas en la model card, aunque los tests de KL sobre documentos incluyen "other languages".
- Flujos de agentes: orientado a agentes y multi-step reasoning según la descripción del modelo base.
- Modo "thinking" con etiquetas think, controlable mediante el parámetro de esfuerzo de razonamiento del base (no descrito en detalle aquí).
- Contexto largo: hasta 1M tokens según el modelo base.

## Casos de uso

- Programación asistida en local: usar el modelo con MLX-VLM o mlx-tcq en un Mac para completar y refactorizar código sin enviar el código a servicios externos, aprovechando el contexto de 1M tokens para pegar repositorios completos o ficheros muy extensos.
- Agentes autónomos con tool calling: construir pipelines donde el modelo invoca herramientas (shell, APIs, consultas SQL) en varias pasos y con razonamiento ajustable, lo que permite balancear latencia y calidad según la tarea.
- Automatización con imágenes: clasificar capturas, transcribir interfaces o analizar diagramas con el add-on de visión de MLX-VLM (1,7 GB), útil para prototipos con privacidad local en Apple Silicon.
- Análisis de documentos largos: resúmenes y QA sobre manuales, contratos o informes extensos gracias a la ventana de 1M tokens, relevantando este build de 3 bits (14,2 GB de pico) frente a builds de mayor precisión.
- Asistente de soporte técnico localizado: conversaciones multi-turno con historial muy largo y llamadas a herramientas internas, desplegable en Mac Studio o MacBook Pro con 24 GB o más.
- Evaluación e investigación de cuantización: como caso de uso meta, usar los builds comparados en la model card (desde 2 bits a 8 bits) para medir fidelidad frente a BF16 en KL y coincidencia de siguiente token, útil a investigadores en compresión de modelos.
- Automatización de matemáticas verificado: el build mantiene 192/200 en GSM8K, suficiente para resolvers de problemas aritméticos con verificación posterior en entornos de oficina con Mac.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan este build frente a otros builds del mismo modelo y el original BF16 en MLX. Todos los datos siguientes están copiados tal cual aparecen en la model card:

| Build | Tamaño | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL (respuestas propias) | KL (documentos) | GSM8K (200 preguntas) | Pico de memoria |
|---|---|---|---|---|---|---|---|
| 8 bits | 33,4 GB | 99,1 % | 97,1 % | 0,001 | 0,011 | 193/200 | 34,6 GB |
| 6 bits LayerFit | 24,3 GB | 98,1 % | 95,4 % | 0,004 | 0,021 | 193/200 | 25,6 GB |
| 5 bits LayerFit | 20,9 GB | 97,1 % | 92,9 % | 0,009 | 0,042 | 193/200 | 22,1 GB |
| 4,5 bits LayerFit TCQ | 17,6 GB | 97,1 % | 93,1 % | 0,010 | 0,043 | 194/200 | 19,0 GB |
| 4 bits LayerFit | 17,4 GB | 94,0 % | 88,4 % | 0,037 | 0,086 | 193/200 | 18,8 GB |
| 4 bits LayerFit TCQ | 16,2 GB | 96,0 % | 91,3 % | 0,019 | 0,061 | 194/200 | 18,2 GB |
| 3,5 bits LayerFit TCQ | 14,3 GB | 94,2 % | 88,2 % | 0,036 | 0,088 | 192/200 | 16,3 GB |
| 3 bits LayerFit | 13,9 GB | 88,2 % | 80,7 % | 0,137 | 0,220 | 195/200 | 15,3 GB |
| **3 bits LayerFit TCQ (este build)** | **12,7 GB** | **92,5 %** | **85,6 %** | **0,066** | **0,129** | **192/200** | **14,2 GB** |
| 2,5 bits LayerFit TCQ | 10,8 GB | 89,0 % | 81,3 % | 0,131 | 0,207 | 192/200 | 12,1 GB |
| 2 bits LayerFit TCQ | 9,2 GB | 83,5 % | 76,6 % | 0,260 | 0,322 | 187/200 | 10,6 GB |

Notas de evaluación dadas por el autor: medición en MacBook Pro M5 Max (128 GB) el 21 de diciembre de 2026 frente a BF16 de Meta en MLX; "respuestas propias" son 5 142 tokens generados por el BF16 para 32 prompts de chat; "documentos" son 13 845 posiciones de tokens de prosa, código, matemáticas y otros idiomas no usados en la construcción del build; GSM8K con decodificación voraz y respuesta directa sin razonamiento privado. Según la model card, en QuantMark (28 de diciembre de 2026) ningún build de este tamaño o menor se sitúa más cerca del original, con KL 0,043 y 10,2 GiB de pesos de lenguaje (cifra del benchmark; se recomienda consultar la fuente).

No hay datos de benchmarks generales (MMLU, HumanEval, etc.) del modelo base en la información disponible.

## Requisitos de hardware

- VRAM/RAM unificada: la model card recomienda un Mac con Apple Silicon y 24 GB o más de memoria. En la medición del autor, el pico de memoria con este build fue de 14,2 GB (probablemente con prompts cortos y GSM8K; con contexto largo el pico crecerá).
- GPU compatibles: exclusivamente Apple Silicon (M-series/M5 Max en las pruebas). Para NVIDIA, AMD, LM Studio, Ollama o llama.cpp el autor remite a los ficheros GGUF del mismo modelo.
- ¿Cabe en GPU de consumo? En el ecosistema Apple, sí: cabe en Macs con 24 GB unificados. No aplica a RTX 4090 u otras GPU discretas para este formato MLX.
- Despliegue:
  - `mlx-tcq` (paquete del autor; instalación y comando únicos).
  - MLX-VLM con `--trust-remote-code` (incluye visión vía add-on separado).
  - oMLX con Trust Remote Code activado.
  - mlx-lm para builds text-only (no este build, que incluye visión).
- Latencia y throughput: no disponibles cifras concretas en la información proporcionada; la model card indica que este build "escribe a aproximadamente la misma velocidad" que el 3 bits LayerFit sin TCQ.

## Comparativa con modelos similares

No se dispone de comparativas con otros modelos fuera de la familia de builds de netprojects/Muse-Glimmer-1.5-30B en la información proporcionada. La comparativa interna entre builds del mismo modelo está en la tabla de la sección de benchmarks. Como referencia, el propio autor indica competición con:

| Modelo / build | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este build (3 bits LayerFit TCQ) | 30B (cuantizado 3 bits) | 1M (base) | Apache 2.0 | MLX / Apple Silicon |
| 3 bits LayerFit (sin TCQ) | 30B (3 bits) | 1M (base) | Apache 2.0 | Cualquier app MLX compatible |
| Original BF16 | 30B | 1M | Apache 2.0 | MLX / BF16 |
| Versiones GGUF | 30B (varias cuantizaciones) | 1M (base) | Apache 2.0 | LM Studio, Ollama, llama.cpp |

Otros modelos comparables de la misma categoría (30B, multimodal, Apple Silicon) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Fidelidad reducida: con KL 0,066 y coincidencia de siguiente token del 92,5 %, hay degradación medible frente al 8 bits (KL 0,001, 99,1 %) y al 4,5 bits TCQ (KL 0,010). Adecuado para prototipado y uso local, pero conviene validar en tareas críticas.
- Degradación notable en documentos: la caída es mayor en documentos (85,6 % de coincidencia, KL 0,129) que en respuestas del propio modelo, por lo que el rendimiento en QA documental será más sensible.
- Riesgo de alucinación inherente a modelos generativos; acentuado por la cuantización agresiva a 3 bits y por la decodificación voraz usada en algunas pruebas.
- Restricción de infraestructura: solo Apple Silicon (MLX). No ejecuta este repo en GPU NVIDIA/AMD sin recompresión a otro formato.
- Requiere confiar en código remoto (`--trust-remote-code` / Trust Remote Code) por incluir el decodificador personalizado en el repo, lo que implica revisar el código si se ejecuta en entornos con datos sensibles.
- Idiomas no listados oficialmente: no hay confirmación explícita de cobertura multilingüe del modelo base.
- Licencia Apache 2.0: uso comercial permitido, pero debe verificarse que las dependencias (mlx-tcq, add-on de visión) y los códigos personalizados se distribuyen de forma compatible.
- Contexto: aunque el base anuncia 1M tokens, el coste de memoria crece con el contexto; este build de 3 bits puede no ser suficiente para mantener 24 GB de memoria total con prompts extremos en Macs de gama base.
- Las cifras de QuantMark y los benchmarks propios del autor son mediciones de parte interesada; conviene contrastarlas de forma independiente antes de decisiones de producción.

## Enlaces

- Hugging Face (este build): https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Explicación de LayerFit TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- Paquete mlx-tcq: https://github.com/internet-projects/mlx-tcq
- Versiones GGUF: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Add-on de visión MLX: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- QuantMark (benchmark público): https://kindlingai.github.io/quantmark/models/muse-glimmer-30b/
