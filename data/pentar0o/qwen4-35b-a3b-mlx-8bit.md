# Pentar0o/Qwen4-35B-A3B-MLX-8bit

## Resumen

Qwen4-35B-A3B-MLX-8bit es una conversion al formato MLX y cuantizacion a 8 bits del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario Pentar0o. El modelo base es un transformer de tipo Mixture of Experts (MoE) desarrollado por el equipo Qwen de Alibaba Cloud, con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del nombre del modelo. Esta version esta pensada para ejecutarse en Apple silicon mediante MLX, la libreria de aprendizaje automatico de Apple, y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo de Apple (Mac Studio, Mac mini con memoria unificada) sin necesidad de GPUs dedicadas, gracias a la cuantizacion a 8 bits que reduce el peso en disco a 60 GB. El repositorio incluye los pesos cuantizados, el tokenizer en formato estandar y la plantilla de chat, de modo que la carpeta se puede cargar directamente en Swift con mlx-swift-lm o en Python con mlx-lm.

No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni los datos de entrenamiento del modelo base en la informacion proporcionada, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun la nomenclatura del modelo (qwen4_moe) |
| Parametros totales | 35.000 millones (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3.000 millones (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el autor ofrece tambien versiones de 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (biblioteca mlx); tokenizer en tokenizer.json, vocab.json, merges.txt y chat_template.jinja |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura Mixture of Experts (MoE) de tipo transformer, con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura del propio modelo. Esta ficha no dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del repositorio cuantizado no los menciona.

La conversion realizada por Pentar0o consiste en transformar los pesos originales al formato MLX y cuantizarlos a 8 bits mediante la herramienta `mlx_lm convert`, exportando el tokenizer a `tokenizer.json`. No se ha realizado ningun fine-tuning ni otra modificacion sobre el modelo base. Los pesos de vision del modelo original estan incluidos en el repositorio, aunque el autor indica que solo se ha probado la generacion de texto con estos archivos.

## Capacidades

- Generacion de texto conversacional, segun el pipeline `text-generation` y la etiqueta `conversational`.
- Razonamiento y generacion de codigo: capacidades esperables de la familia Qwen, aunque no verificadas en la informacion disponible.
- Capacidades de vision: los pesos de vision del modelo original estan incluidos, pero el autor solo ha probado generacion de texto.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Plantilla de chat incluida (`chat_template.jinja`), lo que permite el uso conversacional con el formato esperado por el modelo.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se puede servir en `localhost` mediante Tohru AI Engine, una aplicacion de Mac que expone APIs compatibles con OpenAI y Anthropic en `http://localhost:8090/v1`, lo que permite integrarlo en clientes existentes sin enviar datos a la nube.
- Generacion de texto en Apple silicon con mlx-lm: mediante `mlx_lm.generate` se puede ejecutar inferencia local en Mac Studio o Mac mini con memoria unificada suficiente, aprovechando el formato MLX optimizado para el chip de Apple.
- Prototipado de aplicaciones Swift nativas: el repositorio incluye el tokenizer en formato estandar para cargarse directamente con mlx-swift-lm y swift-transformers sin codigo Python, lo que facilita integrar el modelo en apps macOS o iOS.
- Evaluacion de modelos MoE en hardware de consumo: con 35.000 millones de parametros totales y 3.000 millones activos, el modelo permite estudiar el comportamiento de arquitecturas MoE en entornos sin GPUs dedicadas, comparando las versiones de 4, 6 y 8 bits.
- Servicio de API local para desarrollo: al exponer una API compatible con OpenAI y Anthropic, se puede usar como backend de pruebas para pipelines de desarrollo, agentes o herramientas que esperen esas interfaces.
- Procesamiento de prompts largos en Mac: el benchmark del autor muestra lectura de prompts de 45.509 tokens a 4.044 tokens/s en un Mac Studio M5 Ultra con 96 GB, lo que permite escenarios de analisis de documentos extensos en local.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento del motor Tohru AI Engine (Swift, mlx-swift-lm) en macOS 27.3, con una peticion a la vez y el modelo ya en disco. La generacion es la media de dos respuestas de 500 tokens a temperatura 0; la lectura de prompt corresponde a un prompt nuevo de 45.509 tokens sin cache; la huella de memoria es la reportada por macOS para el proceso del motor tras ese prompt largo. Se realizo una ejecucion por configuracion.

| Modelo | Mac | Generacion | Lectura de prompt | Tiempo de carga | Huella de memoria |
|---|---|---|---|---|---|
| 4-bit | Mac Studio M5 Ultra, 96 GB | 146 tokens/s | 4.619 tokens/s | 2,0 s | 32 GB |
| 6-bit | Mac Studio M5 Ultra, 96 GB | 78 tokens/s | 4.257 tokens/s | 5,1 s | 45 GB |
| 8-bit | Mac Studio M5 Ultra, 96 GB | 78 tokens/s | 4.044 tokens/s | 7,1 s | 58 GB |
| 4-bit | Mac mini M4 Pro, 64 GB | 82 tokens/s | 619 tokens/s | 6,2 s | 32 GB |
| 6-bit | Mac mini M4 Pro, 64 GB | 56 tokens/s | 579 tokens/s | 8,1 s | 45 GB |
| 8-bit | Mac mini M4 Pro, 64 GB | no ejecutado: el modelo no cabe con comodidad en 64 GB | | | |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 58 GB de huella de memoria en el proceso del motor para la version de 8 bits, segun las mediciones del autor en Mac Studio M5 Ultra con 96 GB.
- Memoria recomendada por el autor: 96 GB o mas de memoria unificada en Mac.
- GPU recomendadas: el formato MLX esta orientado a Apple silicon; el autor ha probado Mac Studio M5 Ultra (96 GB) y Mac mini M4 Pro (64 GB). No se proporcionan datos para GPUs NVIDIA o AMD.
- Compatibilidad con consumer GPU: en Mac mini M4 Pro con 64 GB la version de 8 bits no cabe con comodidad, segun el autor; las versiones de 4 y 6 bits si se ejecutaron en ese equipo (32 GB y 45 GB de huella respectivamente).
- Opciones de despliegue: mlx-lm (Python), mlx-swift-lm con swift-transformers (Swift), y Tohru AI Engine, una app de Mac que sirve el modelo en `localhost` con APIs compatibles con OpenAI y Anthropic.
- Latencia y throughput estimados: 78 tokens/s de generacion y 4.044 tokens/s de lectura de prompt en Mac Studio M5 Ultra con 96 GB para la version de 8 bits; tiempo de carga de 7,1 s. En Mac mini M4 Pro de 64 GB no se ejecuto la version de 8 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-8bit | 35B totales / 3B activos | no disponible | 78 tokens/s en Mac Studio M5 Ultra (8-bit) | Apache 2.0 | Hugging Face (MLX, 8 bits) |
| Qwen4-35B-A3B-MLX-6bit | 35B totales / 3B activos | no disponible | 78 tokens/s en Mac Studio M5 Ultra; 56 tokens/s en Mac mini M4 Pro | Apache 2.0 | Hugging Face (MLX, 6 bits) |
| Qwen4-35B-A3B-MLX-4bit | 35B totales / 3B activos | no disponible | 146 tokens/s en Mac Studio M5 Ultra; 82 tokens/s en Mac mini M4 Pro | Apache 2.0 | Hugging Face (MLX, 4 bits) |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face (formato original) |

No se dispone de datos de benchmarks de calidad ni de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce perdida de precision respecto al modelo original; el autor no publica evaluaciones de calidad que cuantifiquen esa degradacion.
- Los pesos de vision estan incluidos, pero solo se ha probado la generacion de texto con estos archivos, por lo que el uso multimodal no esta validado.
- El soporte de Qwen 4 en mlx-lm y mlx-swift-lm es reciente, segun el autor; es necesario usar versiones actualizadas de ambas librerias para evitar problemas de carga.
- La version de 8 bits requiere 96 GB o mas de memoria unificada en Mac; en equipos de 64 GB no cabe con comodidad.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion, idiomas soportados ni longitud de contexto en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo LICENSE incluido en el repositorio y la licencia del modelo base.
- El recuento de parametros del repositorio no esta verificado; no se deben inferir el tamano de los pesos ni los requisitos de VRAM a partir de el.
- El repositorio tiene 63 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pentar0o/Qwen4-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version 4-bit: https://huggingface.co/Pentar0o/Qwen4-35B-A3B-MLX-4bit
- Version 6-bit: https://huggingface.co/Pentar0o/Qwen4-35B-A3B-MLX-6bit
- MLX (libreria de Apple): https://github.com/ml-explore/mlx
- mlx-swift-lm: https://github.com/ml-explore/mlx-swift-lm
- Tohru AI Engine: https://r0o.wtf/tohru-engine/
