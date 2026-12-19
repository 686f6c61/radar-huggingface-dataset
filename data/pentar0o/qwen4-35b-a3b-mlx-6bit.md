# Pentar0o/Qwen4-35B-A3B-MLX-6bit

## Resumen

Pentar0o/Qwen4-35B-A3B-MLX-6bit es una cuantizacion a 6 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. Esta version, publicada por Pentar0o, convierte los pesos del modelo base al formato MLX para su ejecucion en Apple Silicon (chips M-series) mediante mlx-lm y mlx-swift-lm, sin reentrenamiento ni modificaciones mas alla de la cuantizacion y la exportacion del tokenizer a formato `tokenizer.json`.

El modelo base es un transformer MoE (Mixture of Experts) de tipo Qwen, con 35B parametros totales y aproximadamente 3B activos por token segun la nomenclatura A3B. La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de gran tamano en hardware Apple de consumo o semi-profesional (Mac mini M4 Pro con 64 GB, Mac Studio M5 Ultra con 96 GB) con velocidades de generacion de 56-78 tokens/s, algo impracticable con el modelo en precision completa o en cuantizaciones de mayor tamano.

El repositorio ocupa 46 GB en disco, incluye pesos cuantizados a 6 bits, tokenizer estandar y plantilla de chat, y esta distribuido bajo licencia Apache 2.0. Se recomienda un Mac con 64 GB de memoria unificada o mas para una ejecucion comoda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo Qwen4), pesos en formato MLX |
| Parametros totales | 35B (segun nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | ~3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible (el benchmark usa prompts de 45.509 tokens) |
| Tipos de cuantizacion | 6 bits (existen variantes 4-bit y 8-bit del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX, con `tokenizer.json`, `vocab.json`, `merges.txt` y `chat_template.jinja` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts: 35B parametros totales de los cuales aproximadamente 3B se activan por token, lo que reduce el coste computacional por inferencia manteniendo la capacidad de un modelo de mayor tamano. Esta version concreta no introduce cambios arquitectonicos: es una conversion directa de los pesos del modelo base a MLX y su cuantizacion a 6 bits mediante `mlx_lm convert`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones tecnicas especificas del modelo base en la informacion proporcionada. La model card indica que los pesos de vision del modelo original estan incluidos en el repositorio, pero que solo se ha probado la generacion de texto con estos archivos.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo (capacidades inferidas de la familia Qwen4; no verificadas en la model card).
- Soporte de contexto largo: el benchmark del autor emplea un prompt de 45.509 tokens, lo que evidencia manejo de ventanas extensas.
- Pesos de vision incluidos en el repositorio, aunque la model card indica que solo se ha probado la generacion de texto.
- Compatibilidad con el ecosistema MLX: `mlx-lm` (Python) y `mlx-swift-lm` con `swift-transformers` (Swift, sin Python).
- Servido mediante API compatible con OpenAI y Anthropic a traves de Tohru AI Engine en `http://localhost:8090/v1`.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac para desarrolladores: el modelo se ejecuta integramente en Apple Silicon con 64 GB de memoria unificada, permitiendo privacidad total de datos sin salida a la nube, a 56-78 tokens/s en generacion.
- Procesamiento de documentos largos: la ventana de contexto de al menos 45.509 tokens (demostrada en el benchmark) permite analizar contratos, informes o bases de codigo extensas en una sola pasada, con lectura de prompt a 579-4.257 tokens/s segun el chip.
- Generacion de codigo en local: integrable en editores o pipelines mediante la API compatible con OpenAI que expone Tohru AI Engine en `localhost:8090`, evitando enviar codigo propietario a servicios externos.
- Prototipado de agentes conversacionales: la plantilla de chat (`chat_template.jinja`) y el formato conversacional permiten montar asistentes multi-turno sin infraestructura de servidor dedicada.
- Evaluacion de modelos MoE en investigacion: al ser una cuantizacion 6-bit de un MoE de 35B/3B activos, sirve para estudiar el impacto de la cuantizacion en calidad y latencia comparando con las variantes 4-bit y 8-bit del mismo autor.
- Despliegue en estaciones de trabajo sin GPU dedicada: en entornos donde no hay acceso a NVIDIA, un Mac Studio M5 Ultra con 96 GB ofrece 78 tokens/s de generacion y 4.257 tokens/s de lectura de prompt con este modelo.
- Aplicaciones Swift nativas: la exportacion del tokenizer a `tokenizer.json` y la compatibilidad con `mlx-swift-lm` permiten integrar el modelo en apps macOS/iOS escritas en Swift sin dependencias de Python.

## Benchmarks y rendimiento

Datos medidos por el autor el 16 de diciembre de 2026 con Tohru AI Engine (Swift, mlx-swift-lm), macOS 27.3, una peticion a la vez, modelo ya en disco:

| Modelo | Mac | Generacion | Lectura de prompt | Tiempo de carga | Memoria |
|---|---|---|---|---|---|
| 4-bit | Mac Studio M5 Ultra, 96 GB | 146 tokens/s | 4.619 tokens/s | 2,0 s | 32 GB |
| 6-bit | Mac Studio M5 Ultra, 96 GB | 78 tokens/s | 4.257 tokens/s | 5,1 s | 45 GB |
| 8-bit | Mac Studio M5 Ultra, 96 GB | 78 tokens/s | 4.044 tokens/s | 7,1 s | 58 GB |
| 4-bit | Mac mini M4 Pro, 64 GB | 82 tokens/s | 619 tokens/s | 6,2 s | 32 GB |
| 6-bit | Mac mini M4 Pro, 64 GB | 56 tokens/s | 579 tokens/s | 8,1 s | 45 GB |
| 8-bit | Mac mini M4 Pro, 64 GB | no ejecutado: no cabe comodamente en 64 GB | - | - | - |

Notas metodologicas del autor: generacion promediada sobre dos respuestas de 500 tokens (temperatura 0); lectura de prompt con un prompt nuevo de 45.509 tokens sin cache; huella de memoria segun macOS para el proceso del motor tras ese prompt largo; una ejecucion por configuracion.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 45 GB de huella en ejecucion para la variante 6-bit (segun el benchmark del autor), 32 GB para 4-bit y 58 GB para 8-bit.
- Memoria recomendada por el autor: 64 GB o mas de memoria unificada en Mac.
- GPU/hardware recomendado: Mac Studio M5 Ultra con 96 GB (78 tokens/s de generacion, 4.257 tokens/s de lectura de prompt); Mac mini M4 Pro con 64 GB (56 tokens/s de generacion, 579 tokens/s de lectura de prompt).
- Cabe en consumer GPU: no aplica directamente, ya que el formato MLX esta orientado a Apple Silicon. No hay datos de ejecucion en GPU NVIDIA o AMD.
- Opciones de despliegue: `mlx-lm` (Python) con `mlx_lm.generate --model Pentar0o/Qwen4-35B-A3B-MLX-6bit`; `mlx-swift-lm` con `swift-transformers` (Swift); Tohru AI Engine (app macOS que sirve API compatible con OpenAI y Anthropic en `http://localhost:8090/v1`).
- Latencia y throughput: ver tabla de benchmarks; el tiempo de carga es de 5,1 s en M5 Ultra y 8,1 s en M4 Pro para la variante 6-bit.
- Nota: el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el; los datos de memoria anteriores proceden de la medicion del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pentar0o/Qwen4-35B-A3B-MLX-6bit | 35B totales / ~3B activos (no verificado) | no disponible (>=45.509 tokens demostrados) | 78 tokens/s gen. y 4.257 tokens/s lectura en M5 Ultra 96 GB | Apache 2.0 | Hugging Face, formato MLX |
| Pentar0o/Qwen4-35B-A3B-MLX-4bit | 35B totales / ~3B activos (no verificado) | no disponible | 146 tokens/s gen. y 4.619 tokens/s lectura en M5 Ultra 96 GB; 32 GB de memoria | Apache 2.0 | Hugging Face, formato MLX |
| Pentar0o/Qwen4-35B-A3B-MLX-8bit | 35B totales / ~3B activos (no verificado) | no disponible | 78 tokens/s gen. y 4.044 tokens/s lectura en M5 Ultra 96 GB; 58 GB de memoria | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / ~3B activos (no verificado) | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de calidad para comparar frente a otros modelos MoE de tamano similar (por ejemplo, de otras familias), por lo que la comparativa se limita a las variantes de cuantizacion del mismo modelo.

## Limitaciones y advertencias

- Solo se ha probado la generacion de texto: los pesos de vision estan incluidos en el repositorio, pero la model card advierte explicitamente de que no se han validado.
- El soporte de Qwen 4 en `mlx-lm` y `mlx-swift-lm` es reciente; es necesario usar versiones actualizadas de ambas librerias.
- La variante 8-bit no cabe comodamente en un Mac de 64 GB, segun el propio autor.
- El modelo esta orientado exclusivamente a Apple Silicon (formato MLX); no es directamente ejecutable en GPU NVIDIA/AMD sin conversion adicional.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados en la documentacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo `LICENSE` del repositorio y la licencia del modelo base.
- El recuento de parametros no esta verificado por Hugging Face; los datos de tamano y memoria deben tomarse de las mediciones del autor, no inferirse del recuento.
- Los benchmarks publicados son de rendimiento (tokens/s, memoria, carga), no de calidad; no hay evidencia en la informacion disponible sobre la degradacion de calidad introducida por la cuantizacion a 6 bits.
- Repositorio con muy poca traccion (76 descargas, 0 likes en el momento de la consulta), lo que implica poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pentar0o/Qwen4-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4-bit: https://huggingface.co/Pentar0o/Qwen4-35B-A3B-MLX-4bit
- Variante 8-bit: https://huggingface.co/Pentar0o/Qwen4-35B-A3B-MLX-8bit
- MLX (repositorio): https://github.com/ml-explore/mlx
- mlx-swift-lm: https://github.com/ml-explore/mlx-swift-lm
- Tohru AI Engine: https://r0o.wtf/tohru-engine/
