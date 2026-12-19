# ukisai/Swift-Qwen4-35B-A3B-MLX-8bit

## Resumen

Swift-Qwen4-35B-A3B-MLX-8bit es una cuantización de 8 bits en formato MLX (cuantización afín, group size 64) del modelo Swift Qwen4-35B-A3B de UkisAI, un derivado de Qwen4-35B-A3B orientado a razonamiento eficiente en tokens. El modelo base emplea una arquitectura MoE con atención híbrida, y esta variante está pensada para ejecutarse en hardware Apple mediante la librería MLX, con una pipeline declarada de image-text-to-text (multimodal).

Su relevancia radica en el enfoque de entrenamiento: según la model card, reduce el número de tokens de razonamiento en un 54,2 % (mediana) y un 48,2 % (media) en Terminal-Bench 2.1 respecto al modelo base, manteniendo o mejorando el rendimiento en codigo, matematicas, seguimiento de instrucciones y tareas agénticas. La cuantización a 8 bits reduce el espacio de pesos respecto a BF16, lo que facilita su despliegue en equipos con memoria unificada de Apple.

El repositorio ocupa 124,1 GB y el recuento de parámetros aparece sin verificar en la información disponible, por lo que no se infiere el tamaño efectivo de pesos ni los requisitos de VRAM a partir de él.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (según model card) |
| Parametros totales | No disponible (recuento sin verificar; nombre comercial 35B-A3B) |
| Parametros activos | No disponible (el nombre sugiere ~3B activos, dato no confirmado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit affine, group size 64 (MLX) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); el repo también incluye tags de GGUF |

## Arquitectura y entrenamiento

El modelo base es un MoE con atención híbrida según la model card. El entrenamiento de Swift Qwen4-35B-A3B combina destilación on-policy contextual (arXiv:2608.07935) con "adaptive entropy-sparing" (arXiv:2611.11901) para razonamiento eficiente. La innovación declarada consiste en identificar tokens de alta entropía asociados a sobrepensamiento patológico y penalizarlos sin recompensar directamente respuestas más cortas.

Además, se introduce destilación on-policy con módulos desacoplados adaptada a la arquitectura MoE de atención híbrida: en los bloques MoE/MLP enrutados se fuerza la reducción agresiva de tokens y se buscan ganancias en matemáticas y código, mientras que las capas de atención se anclan con KL respecto al base para preservar la precisión agéntica de largo horizonte. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think).
- Razonamiento matemático y resolución de problemas (evaluado en AIME 2026).
- Generación y edición de código (evaluado en LiveCodeBench y DeepSWE v1.1).
- Tareas agénticas y de terminal de largo horizonte (Terminal-Bench 2.1).
- Seguimiento de instrucciones.
- Capacidad multimodal image-text-to-text según la pipeline declarada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente de programación en local para macOS: el formato MLX permite ejecutar el modelo en Apple Silicon con memoria unificada, integrándolo en editores o terminales para autocompletado y refactorización con menor consumo de tokens de razonamiento.
- Agentes de terminal y automatización DevOps: su rendimiento en Terminal-Bench 2.1 y el enfoque en reducción de tokens lo hacen adecuado para bucles agénticos multi-paso donde el coste por paso importa.
- Resolución de problemas matemáticos y análisis cuantitativo: el modelo mantiene ganancias en AIME 2026 con menos tokens de pensamiento, útil en pipelines de verificación de cálculos.
- Evaluación de código en CI/CD: puede actuar como revisor automático de pull requests generando explicaciones y parches, con latencia reducida al recortar la cadena de razonamiento.
- Prototipado de aplicaciones multimodales: al declarar pipeline image-text-to-text, sirve para descripción de imágenes y preguntas sobre capturas en entornos de escritorio.
- Investigación sobre eficiencia de razonamiento: como caso de estudio reproducible de destilación on-policy y penalización de entropía, con protocolos de evaluación públicos en el repositorio de configuración de benchmarks.
- Atención al cliente con contexto conversacional: no se dispone de la longitud de contexto, por lo que su idoneidad para conversaciones multi-turno largas no puede confirmarse.

## Benchmarks y rendimiento

Resultados comparativos del modelo base Qwen4-35B-A3B frente a Swift Qwen4-35B-A3B (BF16, media de 5 semillas en evaluaciones de un turno, según la model card):

| Benchmark | Cambio reportado |
|---|---|
| Terminal-Bench 2.1 | ~+7,0 pp |
| LiveCodeBench | +7,1 pp |
| AIME 2026 | +1,3 pp |
| DeepSWE v1.1 | +1,2 pp |
| Tokens de pensamiento (Terminal-Bench 2.1) | -54,2 % mediana; -48,2 % media |

No se han publicado resultados de benchmarks específicos para esta cuantización MLX 8-bit en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible (el recuento de parámetros está sin verificar y no se infiere a partir del tamaño del repo).
- GPU recomendadas: hardware Apple Silicon con soporte MLX; modelos concretos no disponibles.
- Compatibilidad con GPU consumer NVIDIA: no confirmada para el formato MLX; el repo incluye tags de GGUF, lo que podría permitir despliegue alternativo, aunque no se detalla.
- Opciones de despliegue: librería MLX (declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-MLX-8bit | No disponible (nombre 35B-A3B) | No disponible | Apache 2.0 | Hugging Face, gated |
| Swift Qwen4-35B-A3B (base) | No disponible (nombre 35B-A3B) | No disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B | No disponible (nombre 35B-A3B) | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks de terceros ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio está marcado como gated: requiere solicitar acceso antes de la descarga.
- El recuento de parámetros no está verificado; no deben asumirse tamaños de pesos ni requisitos de memoria a partir del nombre o del tamaño del repo.
- La cuantización a 8 bits puede degradar ligeramente la precisión frente a BF16; los benchmarks publicados corresponden al modelo en BF16, no a esta variante.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación específica.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el archivo LICENSE del repositorio por si incluye condiciones adicionales.
- El formato MLX limita el despliegue a entornos Apple; para otros hardware sería necesario convertir o usar otra variante.
- No se especifica la longitud de contexto, lo que impide garantizar su comportamiento en tareas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-8bit
- Modelo base en safetensors: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web del autor: https://ukisai.com
- Página de producto: https://ukisai.com/products/swift
- Repositorio de configuraciones de benchmark: https://github.com/UkisAI/Benchmark_configs
- Paper destilación on-policy contextual: https://arxiv.org/pdf/2608.07935
- Paper adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-8bit/blob/main/LICENSE
