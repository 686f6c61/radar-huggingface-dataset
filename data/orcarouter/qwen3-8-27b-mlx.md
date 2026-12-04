# orcarouter/Qwen3.8-27B-MLX

## Resumen

Qwen3.8-27B-MLX es una compilación en formato MLX del modelo oficial Qwen/Qwen3.8-27B, publicada por orcarouter para su ejecución nativa en Apple Silicon. Se trata de un modelo denso de 27.356.728.560 parámetros (27,36 mil millones) con arquitectura híbrida de atención (Gated DeltaNet lineal combinada con atención completa), modalidad nativa visión-lenguaje y una cabeza MTP (multi-token prediction) para decodificación especulativa. El problema que resuelve es la ausencia de builds optimizados para Mac: el repositorio ofrece tres precisiones cuantizadas (4, 6 y 8 bits, cuantización afín) empaquetadas en subcarpetas, con la variante de 4 bits replicada en la raíz del repositorio para que cargue directamente en LM Studio.

La relevancia práctica está en que permite ejecutar un modelo multimodal de 27B con tool calling y modo de razonamiento controlable en hardware de consumo de Apple, con requisitos de memoria que van desde 24 GB de RAM unificada para la variante de 4 bits hasta 32-64 GB para la de 8 bits. La torre de visión, las capas de normalización y las convoluciones se mantienen en BF16, y solo se cuantizan los pesos lineales del modelo de lenguaje, incluidos `embed_tokens` y `lm_head`.

El modelo base está publicado bajo licencia Apache 2.0 y soporta inglés y chino. El repositorio acumula 612 descargas y 27 likes desde su creación en agosto de 2026, con última actualización en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: Gated DeltaNet (atención lineal) + atención completa, con cabeza MTP y torre de visión |
| Parametros totales | 27.356.728.560 (27,36 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (una fuente externa menciona 262K para una variante derivada, no confirmado para este build) |
| Tipos de cuantizacion | 4 bits (group size 64), 6 bits (group size 32), 8 bits (group size 32), afín; torre de visión, norms y convoluciones en BF16; drafter MTP en BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (librería `mlx`), con subcarpetas `8-bit/`, `6-bit/`, `4-bit/` y `mtp/` |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida de atención que combina capas de Gated DeltaNet (atención lineal con estado recurrente) con capas de atención completa, un patrón habitual para reducir el coste computacional y de memoria en contextos largos manteniendo la calidad de recuperación de la atención cuadrática. Incluye además una cabeza MTP (multi-token prediction) que actúa como drafter para decodificación especulativa, lo que permite generar varios tokens por paso de verificación y mejorar el throughput en inferencia. La torre de visión está integrada de forma nativa, lo que convierte al modelo en un sistema imagen-texto-a-texto de extremo a extremo.

Esta compilación concreta no reentrena el modelo: es una cuantización post-entrenamiento del checkpoint oficial. El autor reporta mediciones de divergencia KL y acuerdo Top-1 frente a la referencia BF16 sobre wikitext-2 con 1024 tokens, ejecutadas con el backend MLX CUDA. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento controlable (thinking control).
- Razonamiento multi-paso y resolución de problemas.
- Generación y edición de código.
- Matemáticas y cálculo simbólico a nivel de modelo de propósito general.
- Visión: entrada de imágenes junto con texto (pipeline image-text-to-text), con torre de visión preservada en BF16.
- Tool calling y function calling.
- Uso como agente con llamadas a herramientas encadenadas.
- Decodificación especulativa mediante el drafter MTP incluido en la subcarpeta `mtp/`.
- Capacidades multilingües limitadas a inglés y chino.

## Casos de uso

- Asistente de desarrollo en local para Mac: el build de 4 bits (~16 GB) cabe en un Mac con 24 GB de memoria unificada, lo que permite tener un asistente de código con tool calling funcionando sin conexión ni coste por token.
- Automatización de análisis de capturas y documentos: al ser un modelo visión-lenguaje nativo, se le puede pasar una imagen de una interfaz, un gráfico o un formulario y pedirle extracción estructurada o descripción razonada en el mismo turno.
- Agentes de escritorio con acceso a herramientas: la combinación de function calling y razonamiento multi-paso permite construir agentes que consulten APIs locales, ejecuten scripts y verifiquen resultados dentro de un bucle.
- Procesamiento por lotes en estaciones de trabajo Apple: con la variante de 8 bits (~31 GB) y el drafter MTP se puede aumentar el throughput en tareas de clasificación, resumen o extracción sobre grandes volúmenes de texto en un Mac Studio.
- Prototipado de pipelines multimodales antes de pasar a producción: el mismo checkpoint cuantizado sirve para validar prompts y flujos con imágenes en local y luego migrar a la API de OrcaRouter sin cambiar de familia de modelo.
- Atención al cliente bilingüe inglés-chino: el soporte nativo de ambos idiomas permite gestionar conversaciones multi-turno en los dos mercados sin modelos separados.
- Investigación en eficiencia de inferencia: la disponibilidad de tres precisiones con métricas de KLD y acuerdo Top-1 publicadas facilita estudios de compromiso calidad-memoria en Apple Silicon.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros). Lo que sí se reporta son métricas de fidelidad de la cuantización frente a la referencia BF16, medidas sobre wikitext-2 con 1024 tokens en el backend MLX CUDA:

| Precision | KLD medio | KLD p95 | Acuerdo Top-1 | Tamano | RAM minima en Mac |
|---|---:|---:|---:|---:|---|
| 8 bits | 0,00068 | 0,00233 | 98,34 % | ~31 GB | 32–64 GB |
| 6 bits | 0,00216 | 0,00795 | 96,97 % | ~24 GB | 32 GB |
| 4 bits | 0,02824 | 0,10857 | 92,68 % | ~16 GB | 24 GB |
| mtp (drafter) | — | — | — | ~0,9 GB | — |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- RAM unificada estimada: 24 GB para la variante de 4 bits, 32 GB para la de 6 bits, 32-64 GB para la de 8 bits, más ~0,9 GB adicionales si se carga el drafter MTP.
- Hardware objetivo: Apple Silicon (serie M). El formato MLX no está pensado para GPU NVIDIA o AMD en esta distribución.
- No cabe en GPUs de consumo tipo RTX 4090 en su formato nativo MLX; para esas GPU habría que recurrir al checkpoint original en safetensors y a otro runtime.
- Opciones de despliegue: MLX (`mlx-lm`), LM Studio (la raíz del repositorio resuelve a la variante de 4 bits y carga directamente), y la API gestionada de OrcaRouter para el modelo base.
- Latencia y throughput: no disponibles en la información proporcionada. El drafter MTP está pensado para mejorar la velocidad de decodificación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato para Apple Silicon |
|---|---|---|---|---|---|
| Qwen3.8-27B-MLX (este) | 27,36B denso | No disponible | Texto + visión | Apache 2.0 | MLX 4/6/8 bits + MTP |
| Qwen/Qwen3.8-27B (base) | 27,36B denso | No disponible | Texto + visión | Apache 2.0 | Safetensors BF16 |
| orcarouter/Qwen3.8-27B-Uncensored | 27B (derivado) | 262K según la fuente | Texto + visión + tool calling | No disponible en la información | Distribución vía Ollama |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes. La diferencia principal entre el modelo base y este build es el formato y la cuantización, no la arquitectura.

## Limitaciones y advertencias

- Solo soporta inglés y chino de forma nativa; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La cuantización de 4 bits pierde aproximadamente un 7,3 % de acuerdo Top-1 frente a BF16 y presenta una KLD p95 de 0,10857, lo que puede notarse en tareas de razonamiento largo o generación de código sensible a tokens exactos.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a servidores x86 con GPU NVIDIA sin reconvertir.
- Riesgo de alucinación inherente a los modelos de lenguaje de esta escala; no se publican evaluaciones de factualidad en la información disponible.
- No se documentan sesgos conocidos del modelo base en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del checkpoint base Qwen/Qwen3.8-27B por si hubiera términos adicionales del autor original.
- La model card incluye promociones de productos del autor (OrcaPod, OrcaCyber) que no forman parte del modelo y no deben interpretarse como especificaciones técnicas.
- El contexto máximo no está confirmado para este build; planificar despliegues con margen y validar empíricamente antes de asumir ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/orcarouter/Qwen3.8-27B-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Ficha del modelo en OrcaRouter: https://www.orcarouter.ai/models/qwen/qwen3.8-27b
- Catálogo de modelos de OrcaRouter: https://www.orcarouter.ai/models
- Sitio web de OrcaRouter: https://www.orcarouter.ai/
- Documentación de OrcaRouter: https://docs.orcarouter.ai/introduction
- Obtención de API key: https://docs.orcarouter.ai/getting-started/get-api-key
- GitHub del autor: https://github.com/Continuum-AI-Corp
- Variante no censurada en Ollama: https://ollama.com/orcarouter/Qwen3.8-27B-Uncensored
- Discord: https://discord.gg/yAh6Tex6kx
- X: https://x.com/OrcaRouter
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
