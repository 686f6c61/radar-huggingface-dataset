# Pentar0o/Qwen4-35B-A3B-MLX-8bit

## Resumen

Qwen4-35B-A3B-MLX-8bit es una conversión al formato MLX del modelo Qwen/Qwen4-35B-A3B, desarrollado por el equipo Qwen de Alibaba Cloud, cuantizada a 8 bits por el usuario Pentar0o. El modelo base es una arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token, según la nomenclatura del identificador, lo que permite una inferencia eficiente al activar solo una fracción de los parámetros en cada paso.

Esta versión está pensada específicamente para Apple Silicon: los pesos se han convertido con `mlx_lm convert` y se distribuyen en formato MLX safetensors, con el tokenizer exportado a `tokenizer.json` para cargar directamente en Swift mediante `mlx-swift-lm` y `swift-transformers`, sin necesidad de código Python. El repositorio ocupa aproximadamente 59,9 GB en disco (unos 56 GB según la model card) y recomienda un Mac con 96 GB de memoria unificada o más.

Su relevancia radica en que permite ejecutar localmente un modelo MoE de 35B en hardware Apple Silicon con cuantización de 8 bits, manteniendo una calidad cercana al modelo original, y ofrece API compatibles con OpenAI y Anthropic a través de aplicaciones como Tohru AI Engine. La licencia es Apache 2.0, la misma que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), tipo `qwen4_moe` (segun tags del repositorio) |
| Parametros totales | 35B (segun el identificador del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el identificador del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); existen variantes 4-bit y 6-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`), tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura del identificador y los tags del repositorio (`qwen4_moe`, `qwen4`). Esta configuración MoE permite que cada token active solo una fracción de los expertos, reduciendo el coste computacional de inferencia respecto a un modelo denso de tamaño equivalente.

Esta versión concreta no ha sido reentrenada ni ajustada: según la model card, los pesos se han convertido a MLX y cuantizado a 8 bits con `mlx_lm convert`, y el tokenizer se ha exportado a `tokenizer.json`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original utilizó RLHF o DPO. La model card indica que los pesos de visión del modelo original están incluidos, aunque solo se ha probado la generación de texto con estos archivos.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generación de código: capacidades habituales de la familia Qwen4, aunque no se detallan en la información disponible.
- Pesos de visión incluidos en el repositorio, aunque solo la generación de texto ha sido probada según la model card.
- Soporte de cuantización de 8 bits en MLX para ejecución en Apple Silicon.
- Compatibilidad con APIs OpenAI y Anthropic a través de Tohru AI Engine (servidor local en `localhost:8090/v1`).
- Carga directa en Swift mediante `mlx-swift-lm` y `swift-transformers` sin código Python.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede ejecutarse en un Mac con 96 GB de memoria unificada mediante `mlx-lm` o Tohru AI Engine, sirviendo conversaciones multi-turno a través de una API compatible con OpenAI en `http://localhost:8090/v1`, lo que permite integrarlo con clientes existentes sin modificar el código.
- Desarrollo de aplicaciones nativas en Swift: al incluir el tokenizer en formato `tokenizer.json` y ser compatible con `mlx-swift-lm` y `swift-transformers`, puede integrarse directamente en apps macOS/iOS sin dependencias de Python, útil para asistentes embebidos en aplicaciones de escritorio.
- Prototipado de agentes y pipelines de IA en local: la exposición de una API compatible con OpenAI y Anthropic permite conectar frameworks de agentes existentes (que esperan esos formatos) contra un modelo local, útil para pruebas de concepto sin coste de API en la nube.
- Generación de texto en entornos con requisitos de privacidad: al ejecutarse íntegramente en local en Apple Silicon, los datos no salen del dispositivo, adecuado para procesamiento de documentos confidenciales o internos.
- Evaluación comparativa de cuantizaciones: el autor publica versiones de 4, 6 y 8 bits del mismo modelo, lo que permite medir el compromiso entre calidad y uso de memoria (56 GB en 8 bits frente a variantes más pequeñas) en un mismo hardware.
- Investigación sobre modelos MoE en hardware de consumo: con 3B parámetros activos por token, es un caso de estudio práctico para medir latencia y throughput de arquitecturas MoE en Apple Silicon con memoria unificada de 96 GB o más.
- Servidor de inferencia local para equipos de desarrollo: mediante Tohru AI Engine o `mlx_lm`, puede actuar como backend compartido en una red local para herramientas de desarrollo que consuman APIs compatibles con OpenAI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: la model card recomienda 96 GB o más de memoria en Mac; el tamaño en disco es de aproximadamente 56 GB (59,9 GB de tamaño del repositorio).
- Hardware objetivo: Apple Silicon (Mac con memoria unificada). No está pensado para GPU NVIDIA ni CUDA.
- Cabe en GPU consumer: no aplica en el sentido habitual; requiere un Mac con 96 GB de memoria unificada, lo que corresponde a configuraciones de gama alta de Apple Silicon (por ejemplo, Mac Studio o MacBook Pro con 96 GB o más).
- Opciones de despliegue: `mlx-lm` (Python), `mlx-swift-lm` (Swift), Tohru AI Engine (app de Mac que sirve el modelo en `localhost:8090/v1` con APIs compatibles con OpenAI y Anthropic).
- Latencia y throughput estimados: no disponible.
- Nota: la model card advierte de que el soporte de Qwen 4 en `mlx-lm` y `mlx-swift-lm` es reciente, por lo que se recomienda usar versiones actualizadas de ambas librerías.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-8bit (este) | 35B totales / 3B activos (sin verificar) | no disponible | MLX safetensors, 8 bits | Apache 2.0 | Hugging Face (Pentar0o) |
| Qwen4-35B-A3B-MLX-4bit | 35B totales / 3B activos (sin verificar) | no disponible | MLX safetensors, 4 bits | Apache 2.0 | Hugging Face (Pentar0o) |
| Qwen4-35B-A3B-MLX-6bit | 35B totales / 3B activos (sin verificar) | no disponible | MLX safetensors, 6 bits | Apache 2.0 | Hugging Face (Pentar0o) |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos (sin verificar) | no disponible | safetensors (formato original) | Apache 2.0 | Hugging Face (Qwen) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. La diferencia principal entre las tres cuantizaciones del mismo autor es el nivel de bits (4, 6 y 8), que afecta al tamaño en disco y a la memoria necesaria, con 56 GB en disco para la versión de 8 bits.

## Limitaciones y advertencias

- Solo se ha probado la generación de texto: aunque los pesos de visión están incluidos, la model card indica que las capacidades de visión no han sido verificadas con estos archivos.
- Recuento de parámetros sin verificar: el tamaño de 35B totales / 3B activos proviene del identificador del modelo y no de un recuento verificado; no debe inferirse VRAM ni tamaño de pesos a partir de él.
- Requisito de memoria elevado: 96 GB o más de memoria unificada en Mac, lo que limita su ejecución a configuraciones de gama alta de Apple Silicon.
- Soporte reciente en las librerías: la model card advierte de que el soporte de Qwen 4 en `mlx-lm` y `mlx-swift-lm` es reciente y requiere versiones actualizadas; versiones antiguas pueden fallar al cargar el modelo.
- Sin datos de benchmarks: no hay resultados publicados de MMLU, HumanEval, GSM8K ni similares en la información disponible, por lo que no se puede evaluar su calidad frente a alternativas con datos objetivos.
- Idiomas soportados no disponibles: no se especifica la cobertura multilingüe del modelo.
- Longitud de contexto no disponible: no se indica la ventana de contexto, lo que dificulta planificar casos de uso con documentos largos.
- Riesgo de alucinación y sesgos: no hay información específica sobre sesgos conocidos ni tasas de alucinación en la documentación disponible; como modelo generativo de texto, debe aplicarse validación en producción.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de la licencia (incluir aviso de copyright y licencia); el modelo original es de Alibaba Cloud.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es una conversión de terceros, no oficial del equipo Qwen, por lo que la reproducibilidad y el mantenimiento dependen del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pentar0o/Qwen4-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 4-bit: https://huggingface.co/Pentar0o/Qwen4-35B-A3B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Pentar0o/Qwen4-35B-A3B-MLX-6bit
- MLX (repositorio): https://github.com/ml-explore/mlx
- mlx-swift-lm: https://github.com/ml-explore/mlx-swift-lm
- Tohru AI Engine: https://r0o.wtf/tohru-engine/
