# nicolasramos/MiniCPM-o-5_5-MLX-8bit

## Resumen

MiniCPM-o 5.5 MLX 8-bit es una conversión cuantizada a 8 bits, en formato MLX, del modelo omni-modal openbmb/MiniCPM-o 5.5 (revisión `22e33b1e`), un MoE de 35B parámetros totales con 3B activos que cubre texto, visión, audio y habla full-duplex. La conversión la publica Nicolás Ramos el 1 de enero de 2027 y está pensada para ejecutarse en Apple Silicon mediante `mlx-vlm`, no en GPUs NVIDIA.

El objetivo del repositorio es ofrecer una versión de menor huella de memoria (38,56 GB) del modelo base para equipos Mac, manteniendo el tower de visión, el encoder de audio Whisper, el stack TTS, los embeddings y las normas en BF16, y cuantizando únicamente los pesos del modelo de lenguaje. El adaptador incluido acepta texto, imágenes y audio grabado, y genera texto; la salida de voz y el modo dúplex no forman parte del adaptador MLX.

Es relevante porque permite probar localmente un modelo omni-modal de arquitectura MoE de última generación en hardware de consumo de Apple, sin depender de servidores remotos, aunque con las limitaciones propias de una conversión comunitaria y de un adaptador todavía inmaduro (oMLX no lo soporta a fecha de publicación).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer, omni-modal (texto, visión, audio) |
| Parametros totales | 35B (según model card: 35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | 8-bit affine, group size 64 (solo pesos del LM; visión, Whisper, TTS, embeddings y norms en BF16) |
| Idiomas soportados | No disponible (smoke test en español e inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parámetros totales con 3B activos, diseñado para procesar entradas multimodales (texto, imagen, audio) y generar respuestas. Incluye un tower de visión, un encoder de audio basado en Whisper y un stack TTS para salida de voz, además de soporte para interacción full-duplex (según la model card oficial). La conversión a MLX cuantiza con cuantización afín de grupo 64 únicamente las capas 2D del modelo de lenguaje (expertos MoE enrutados, pesos 2D restantes y pesos del router), dejando el resto de componentes en BF16.

No se dispone en la información proporcionada de detalles sobre el corpus de entrenamiento (número de tokens, composición, uso de RLHF o DPO) ni sobre innovaciones técnicas concretas del entrenamiento. Se sabe que el modelo soporta un modo "thinking" opcional (las etiquetas think pueden desactivarse en el chat template con `enable_thinking=False`). El adaptador MLX fue desarrollado por Jiyong Youn (hletrd) en Xylolabs Inc. y se publica junto a una wheel (`minicpmo55_mlx-0.1.0`) para `mlx-vlm==0.8.6`.

## Capacidades

- Generación de texto en modo conversacional multi-turno.
- Comprensión de imágenes (image-text-to-text) mediante el tower de visión en BF16.
- Comprensión de audio grabado mediante el encoder Whisper.
- Razonamiento y matemáticas (destaca en AIME, MATH-500 y GSM8K según la model card oficial).
- Generación de código (HumanEval, MBPP, LiveCodeBench).
- Soporte de tool calling y agentes (BFCL V4, tau2-Bench).
- Capacidades multilingües (MMMLU, MMLU-ProX).
- Modo "thinking" opcional mediante etiquetas think, desactivable en el chat template.
- Capacidad omni-modal completa en el modelo base (TTS y full-duplex), pero **no** en este adaptador MLX, que solo produce texto.

## Casos de uso

- Asistente local en Mac para desarrolladores: carga el modelo con `mlx-vlm` y permite consultas de texto, imagen o audio sin conexión, aprovechando la cuantización 8-bit para reducir el consumo de memoria en Apple Silicon.
- Análisis de capturas y diagramas: introducir una imagen (por ejemplo, una captura de error o un diagrama de arquitectura) y pedir una explicación técnica o un plan de depuración.
- Transcripción y resumen de audio grabado: pasar un fichero de voz al modelo para obtener un resumen estructurado o una acción derivada.
- Generación de código asistida offline: usar el modelo como copiloto local en editores o scripts, con soporte de tool calling para integrarlo en flujos de trabajo con herramientas.
- Automatización de agentes: emplear BFCL V4 y tau2-Bench para construir agentes multi-paso que llaman a funciones externas (APIs, ficheros) sin salir del equipo.
- Prototipado de aplicaciones multimodales: validar ideas de producto (chat con imagen y audio) antes de migrar a una infraestructura de servidor o a la versión BF16 del modelo base.
- Evaluación comparativa de cuantizaciones: usar esta build 8-bit junto a las builds 4-bit y BF16 del mismo adaptador para medir el impacto de la cuantización en calidad y velocidad en Apple Silicon.

## Benchmarks y rendimiento

Los datos proceden de la model card oficial del modelo base (modo instruct). No hay benchmarks específicos de esta conversión MLX 8-bit en la información disponible.

| Tarea | Benchmark | MiniCPM-o 5.5 | MiniCPM-V 4.7 35B-A3B | Qwen3.5-Omni-Flash | Gemini 3.5 Flash-Lite |
|---|---|---:|---:|---:|---:|
| Conocimiento | CMMLU | 89,6 | 90,1 | 86,2 | 82,5 |
| Conocimiento | MMLU | 91,0 | 91,5 | 89,2 | 91,7 |
| Conocimiento | MMLU-Pro | 82,8 | 83,3 | 79,9 | 83,8 |
| Conocimiento | MMLU-Redux | 92,4 | 92,8 | 90,0 | 92,8 |
| Conocimiento | C-Eval | 92,0 | 91,2 | 86,0 | 88,9 |
| Conocimiento | SuperGPQA | 60,0 | 61,2 | 54,9 | 62,8 |
| Instrucciones | IFEval (PLS) | 89,7 | 88,0 | 85,2 | 86,7 |
| Instrucciones | IFBench (PLL) | 46,7 | 39,7 | 38,4 | 39,3 |
| Razonamiento | BBH | 90,4 | 90,8 | 82,2 | 91,3 |
| Razonamiento | GPQA Diamond | 76,1 | 75,3 | 76,4 | 75,7 |
| Matemáticas | AIME 2025 | 70,8 | 66,5 | 56,5 | 44,6 |
| Matemáticas | AIME 2026 | 75,0 | 78,1 | 59,0 | 59,2 |
| Matemáticas | MATH-500 | 98,4 | 96,8 | 94,2 | 95,2 |
| Matemáticas | GSM8K | 96,4 | 96,8 | 96,1 | 96,7 |
| Código | HumanEval | 93,3 | 94,5 | 90,2 | 97,0 |
| Código | MBPP | 87,9 | 86,8 | 82,5 | 88,3 |
| Código | LiveCodeBench v6 | 57,0 | 58,3 | 56,6 | 56,8 |
| Multilingüe | MMMLU | 77,2 | 77,9 | 81,4 | 76,2 |
| Multilingüe | MMLU-ProX | 53,6 | 65,5 | 49,1 | 75,3 |
| Tool use y agentes | BFCL V4 | 63,8 | 60,1 | 55,3 | 55,9 |
| Tool use y agentes | tau2-Bench | 78,2 | 84,7 | 78,0 | 46,4 |
| **AVG** |  | **79,1** | **79,5** | **74,6** | **75,6** |

Full-duplex (model card oficial): Omni-StreamingEval 76,6; FDB v1.5 86,4; FDB v3 60,0. La model card oficial también reporta tablas de visión (AVG 70,7), omni-modal (AVG 56,2) y audio/speech.

## Requisitos de hardware

- **Hardware obligatorio**: Apple Silicon (mlx-vlm solo corre en Mac con chip Apple). No se ha probado en GPU NVIDIA ni en CPU genérica.
- **Tamaño en disco**: 38,56 GB de pesos en 8-bit. El consumo en memoria al cargar es del orden del tamaño del repo más overhead de activaciones; no se han publicado cifras exactas de VRAM unificada en la información disponible.
- **GPU/equipos recomendados**: Mac con memoria unificada ≥ 64 GB (Mac Studio, MacBook Pro M3/M4 Max o Ultra). En equipos de 32 GB la carga puede resultar ajustada o fallar; no se ha verificado.
- **Compatibilidad con GPU de consumo**: no aplica en el sentido habitual (RTX 4090, etc.); el repositorio es exclusivamente MLX.
- **Software**: `mlx-vlm==0.8.6` y la wheel `minicpmo55_mlx-0.1.0-py3-none-any.whl` incluidas en `adapter/`. Smoke test realizado con `mlx 0.33.0`.
- **Opciones de despliegue**: `mlx-vlm` (ruta oficial documentada). oMLX no soporta todavía la arquitectura MiniCPM-o 5.5 a fecha 2027-01-01.
- **Latencia y throughput**: no disponibles. El autor solo reporta que las tres builds (4-bit, 8-bit y BF16 del adaptador) responden coherentemente en español tras el smoke test.

## Comparativa con modelos similares

| Modelo | Params (total / activos) | Contexto | Rendimiento AVG (tabla anterior) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-o 5.5 MLX 8-bit (este) | 35B / 3B | No disponible | 79,1 (base oficial) | Apache-2.0 | Hugging Face (comunidad, MLX) |
| MiniCPM-V 4.7 35B-A3B | 35B / 3B | No disponible | 79,5 | No disponible en la información | Hugging Face (oficial) |
| Qwen3.5-Omni-Flash | No disponible | No disponible | 74,6 | No disponible en la información | API / Hugging Face (no especificado) |
| Gemini 3.5 Flash-Lite | Propietario | No disponible | 75,6 | Propietaria | API de Google |

Comparado con el modelo base openbmb/MiniCPM-o 5.5 en BF16, esta build 8-bit reduce el tamaño a 38,56 GB conservando solo el LM cuantizado; no hay datos publicados de caída de calidad por la cuantización 8-bit en la información disponible.

## Limitaciones y advertencias

- **Sin salida de voz ni full-duplex**: el adaptador MLX convierte el modelo a texto únicamente; el stack TTS y los modos full-duplex del modelo base no son operativos en esta ruta.
- **Exclusivo Apple Silicon**: requiere `mlx-vlm` y hardware Apple; no se ha validado en CUDA, ROCm ni CPU genérica.
- **oMLX no soportado**: a fecha 2027-01-01 oMLX fija una versión más antigua de `mlx-vlm` y no reconoce la arquitectura MiniCPM-o 5.5.
- **Conversión comunitaria**: el repositorio lo publica un usuario individual (nicolasramos) sobre el trabajo de Xylolabs; no es una publicación oficial de OpenBMB. No se han publicado validaciones exhaustivas de calidad frente al BF16.
- **Riesgo de alucinación**: como cualquier LLM, el modelo puede inventar contenido; no hay datos específicos de tasas de alucinación para esta build.
- **Sesgos**: no se documentan sesgos conocidos en la información proporcionada; se recomienda evaluar antes de uso en producción.
- **Idiomas**: la model card base no especifica lista de idiomas; el smoke test cubre español e inglés, pero no hay garantía de calidad en otros idiomas sin validación.
- **Contexto**: la longitud de contexto no está indicada en la información disponible; no asumir ventanas grandes en producción sin verificar.
- **Licencia**: Apache-2.0 permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio y las atribuciones a Xylolabs y al modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nicolasramos/MiniCPM-o-5_5-MLX-8bit
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-5_5
- Adaptador MLX de referencia (Xylolabs): https://huggingface.co/Xylolabs/MiniCPM-o-5_5-MLX-4bit
