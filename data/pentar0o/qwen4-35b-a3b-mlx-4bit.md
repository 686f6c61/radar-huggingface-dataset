# Pentar0o/Qwen4-35B-A3B-MLX-4bit

## Resumen

Pentar0o/Qwen4-35B-A3B-MLX-4bit es una conversión al formato MLX y cuantización a 4 bits del modelo Qwen/Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. Está pensado para ejecutarse en Apple Silicon (macOS) mediante MLX y librerías compatibles como mlx-lm o mlx-swift-lm, sin necesidad de Python en el caso de Swift. El repositorio incluye los pesos cuantizados, el tokenizer en formato estándar (`tokenizer.json`, `vocab.json`, `merges.txt` y `chat_template.jinja`) y los pesos de visión del modelo original, aunque solo se ha probado la generación de texto.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño (35B parámetros totales, 3B activos según la nomenclatura A3B) en equipos Apple con memoria unificada de 48 GB o más, algo inviable con los pesos en precisión completa. El repo ocupa 32,2 GB en disco y la model card reporta métricas de rendimiento medidas con Tohru AI Engine en un Mac Studio M5 Ultra (96 GB) y un Mac mini M4 Pro (64 GB). La licencia es Apache 2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer; pesos de visión incluidos pero no probados |
| Parametros totales | 35B (según nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base; no verificado) |
| Longitud de contexto | no disponible (la model card menciona un prompt de 45.509 tokens en pruebas, pero no declara la ventana máxima) |
| Tipos de cuantizacion | 4-bit (esta variante); el autor publica también 6-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería mlx); tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts (MoE) de tipo transformer, con 35B parámetros totales y 3B activos por token según la nomenclatura del nombre. Esta conversión no modifica la arquitectura: los pesos se convierten a MLX y se cuantizan a 4 bits con `mlx_lm convert`, sin fine-tuning ni otras modificaciones. El tokenizer se exporta a `tokenizer.json` para permitir la carga directa en Swift con mlx-swift-lm y swift-transformers.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineación. Tampoco se documentan innovaciones técnicas específicas del modelo base en la información proporcionada. Los pesos de visión del modelo original están incluidos en el repositorio, pero solo se ha validado la generación de texto con estos archivos.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y código: capacidades esperables del modelo base Qwen4, aunque no se documentan explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas no está informado).
- Capacidades especiales: pesos de visión incluidos pero no probados; no se menciona modo de razonamiento ni otras capacidades especiales.
- Compatibilidad con APIs OpenAI y Anthropic a través de Tohru AI Engine en localhost.

## Casos de uso

- Inferencia local en Apple Silicon: ejecutar un MoE de 35B parámetros en un Mac con 48 GB o más de memoria unificada, usando MLX o mlx-lm, sin depender de GPU dedicadas ni de servicios en la nube.
- Servidor local compatible con OpenAI/Anthropic: desplegar el modelo con Tohru AI Engine en `http://localhost:8090/v1` para que clientes existentes (SDKs de OpenAI, Anthropic o herramientas de terceros) consuman el modelo sin cambios de código.
- Aplicaciones Swift nativas en macOS: cargar el repositorio directamente con mlx-swift-lm y swift-transformers sin código Python, integrándolo en apps de escritorio.
- Procesamiento de prompts largos: la model card reporta lectura de un prompt de 45.509 tokens a 4.619 tokens/s en un Mac Studio M5 Ultra, lo que permite escenarios de análisis de documentos extensos o resúmenes de contexto amplio.
- Prototipado e investigación en local: evaluar el comportamiento de un modelo MoE de gran tamaño en entornos de desarrollo sin infraestructura de GPU, gracias a la cuantización 4-bit y al formato MLX.
- Generación de texto conversacional en producción ligera: con 146 tokens/s de generación en M5 Ultra y 82 tokens/s en M4 Pro, es viable para asistentes conversacionales de baja concurrencia en equipos Apple.
- Comparación de cuantizaciones: el autor publica variantes 4-bit, 6-bit y 8-bit con métricas comparadas, útil para elegir el equilibrio entre calidad y memoria en un Mac concreto.

## Benchmarks y rendimiento

La model card incluye métricas de rendimiento medidas el 16 de diciembre de 2026 con Tohru AI Engine (Swift, mlx-swift-lm) en macOS 27.3, una petición a la vez y el modelo ya en disco. La generación es la media de dos respuestas de 500 tokens con temperatura 0; la lectura de prompt corresponde a un prompt nuevo de 45.509 tokens sin caché; la huella de memoria es la reportada por macOS para el proceso del motor tras ese prompt largo.

| Modelo | Mac | Generación | Lectura de prompt | Tiempo de carga | Huella de memoria |
|---|---|---|---|---|---|
| 4-bit | Mac Studio M5 Ultra, 96 GB | 146 tokens/s | 4.619 tokens/s | 2,0 s | 32 GB |
| 6-bit | Mac Studio M5 Ultra, 96 GB | 78 tokens/s | 4.257 tokens/s | 5,1 s | 45 GB |
| 8-bit | Mac Studio M5 Ultra, 96 GB | 78 tokens/s | 4.044 tokens/s | 7,1 s | 58 GB |
| 4-bit | Mac mini M4 Pro, 64 GB | 82 tokens/s | 619 tokens/s | 6,2 s | 32 GB |
| 6-bit | Mac mini M4 Pro, 64 GB | 56 tokens/s | 579 tokens/s | 8,1 s | 45 GB |
| 8-bit | Mac mini M4 Pro, 64 GB | no ejecutado: el modelo no cabe cómodamente en 64 GB | | | |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 32 GB de huella de memoria para la variante 4-bit según la model card; el autor recomienda 48 GB o más de memoria en Mac.
- GPU recomendadas: Apple Silicon con memoria unificada. Probado en Mac Studio M5 Ultra (96 GB) y Mac mini M4 Pro (64 GB).
- Cabe en consumer GPU: no aplica en el sentido habitual; está orientado a Apple Silicon. En un Mac mini M4 Pro de 64 GB la variante 4-bit funciona (32 GB de huella) y la 6-bit también (45 GB), pero la 8-bit no cabe cómodamente.
- Opciones de despliegue: mlx-lm (Python), mlx-swift-lm con swift-transformers (Swift), Tohru AI Engine (app de Mac que expone APIs compatibles con OpenAI y Anthropic en localhost:8090).
- Latencia y throughput: 146 tokens/s de generación y 4.619 tokens/s de lectura de prompt en M5 Ultra con 4-bit; 82 tokens/s y 619 tokens/s respectivamente en M4 Pro con 4-bit.
- Nota de compatibilidad: el soporte de Qwen 4 en mlx-lm y mlx-swift-lm es reciente, por lo que se recomienda usar versiones actualizadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pentar0o/Qwen4-35B-A3B-MLX-4bit | 35B totales / 3B activos (no verificado) | no disponible | 146 tokens/s gen. (M5 Ultra, 4-bit) | Apache 2.0 | Hugging Face, formato MLX |
| Pentar0o/Qwen4-35B-A3B-MLX-6bit | 35B totales / 3B activos | no disponible | 78 tokens/s gen. (M5 Ultra) | Apache 2.0 | Hugging Face, formato MLX |
| Pentar0o/Qwen4-35B-A3B-MLX-8bit | 35B totales / 3B activos | no disponible | 78 tokens/s gen. (M5 Ultra) | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

Las tres variantes MLX comparten arquitectura y licencia; difieren en cuantización, tamaño en disco (32 GB, 45 GB y 58 GB de huella respectivamente) y throughput. El modelo base no está cuantizado y no se dispone de sus métricas en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha probado la generación de texto; los pesos de visión están incluidos pero su funcionamiento no está validado en estos archivos.
- El recuento de parámetros (35B totales / 3B activos) proviene de la nomenclatura del modelo base y no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- La longitud máxima de contexto no está declarada; aunque se probó un prompt de 45.509 tokens, no se especifica si ese es el límite o si el modelo soporta más.
- No hay información sobre idiomas soportados, sesgos, riesgo de alucinación ni técnicas de alineación del modelo base.
- La cuantización a 4 bits puede degradar la calidad respecto al modelo original; el autor no publica benchmarks de calidad comparativos entre cuantizaciones.
- El soporte de Qwen 4 en mlx-lm y mlx-swift-lm es reciente; versiones antiguas pueden no cargar el modelo correctamente.
- La variante 8-bit no cabe cómodamente en un Mac de 64 GB según la model card.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo `LICENSE` del repositorio y las condiciones del modelo base.
- El repositorio tiene pocas descargas (60) y ningún like en el momento de la consulta, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pentar0o/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 6-bit: https://huggingface.co/Pentar0o/Qwen4-35B-A3B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Pentar0o/Qwen4-35B-A3B-MLX-8bit
- MLX: https://github.com/ml-explore/mlx
- mlx-swift-lm: https://github.com/ml-explore/mlx-swift-lm
- Tohru AI Engine: https://r0o.wtf/tohru-engine/
