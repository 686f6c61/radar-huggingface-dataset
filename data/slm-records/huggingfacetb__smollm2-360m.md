# SLM-Records/HuggingFaceTB__SmolLM2-360M

## Resumen

SmolLM2-360M es un modelo de lenguaje compacto de 361,8 millones de parámetros desarrollado por Hugging Face TB (HuggingFaceTB) como parte de la familia SmolLM2, que también incluye variantes de 135M y 1,7B. Es un transformer decoder preentrenado con 4 billones de tokens y diseñado para ejecutarse en dispositivos con recursos limitados, desde CPU hasta GPUs de consumo. El repositorio analizado (SLM-Records/HuggingFaceTB__SmolLM2-360M) es una réplica del checkpoint base original, sin la versión instruct.

El modelo aborda el problema de disponer de capacidades de generación de texto, razonamiento básico y conocimiento general en un tamaño que permita inferencia local con huella de memoria inferior a 1 GB en precisión completa. Su relevancia radica en que la familia SmolLM2 reporta mejoras sustanciales frente a SmolLM1 en seguimiento de instrucciones, conocimiento y razonamiento, con resultados competitivos frente a Qwen2.5-0.5B en tareas de conocimiento y sentido común.

La versión publicada en este repositorio es el modelo base, no el instruct, y está orientada exclusivamente al inglés. La arquitectura es un transformer decoder estándar con pesos en safetensors y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder |
| Parametros totales | 361.821.120 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el repo ocupa 0,7 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SmolLM2-360M emplea una arquitectura transformer decoder convencional. El preentrenamiento se realizó con 4 billones de tokens en precisión bfloat16, utilizando una combinación diversa de datasets: FineWeb-Edu, DCLM, The Stack y nuevos conjuntos filtrados curados por el equipo, además de otros datasets pendientes de publicación. El entrenamiento se llevó a cabo con el framework nanotron sobre 128 GPUs H100.

La model card describe que la versión instruct de la familia se desarrolló mediante supervised fine-tuning (SFT) con datasets públicos y propios, seguido de Direct Preference Optimization (DPO) usando UltraFeedback. La versión instruct incorpora además capacidades de reescritura de texto, resumen y function calling gracias a datasets de Argilla como Synth-APIGen-v0.1. Sin embargo, el repositorio analizado contiene el checkpoint base preentrenado, no la variante instruct, por lo que estas capacidades de post-entrenamiento no están disponibles en esta copia concreta.

## Capacidades

- Generación de texto autoregresiva en inglés.
- Razonamiento básico y respuesta a preguntas de conocimiento general (evaluado en MMLU, TriviaQA, CommonsenseQA).
- Sentido común y comprensión de lenguaje (HellaSwag, PIQA, ARC, OpenBookQA, Winogrande).
- Aritmética elemental limitada (GSM8K 5-shot: 3,2 en el modelo base).
- No dispone de tool calling ni function calling en esta versión base; esas capacidades se asocian a la variante instruct.
- No dispone de modo de razonamiento explícito ni capacidades multimodales (visión, audio).
- Soporte multilingüe limitado al inglés; la model card advierte que el modelo comprende y genera principalmente en inglés.

## Casos de uso

- Prototipado rápido de pipelines de generación de texto en local: al ocupar menos de 1 GB en precisión completa (723,56 MB según la model card), permite iterar sobre prompts y tokenizadores en un portátil sin GPU dedicada.
- Autocompletado y sugerencia de texto en editores o formularios: su tamaño reducido permite inferencia de baja latencia en CPU para completar frases cortas en inglés.
- Filtrado y clasificación ligera de texto: puede usarse como modelo base para tareas de puntuación de perplejidad o generación condicionada en pipelines de curación de datos.
- Educación e investigación sobre modelos de lenguaje: sirve como banco de pruebas para estudiar escalado, tokenización o técnicas de ajuste fino con recursos muy limitados.
- Generación de texto en entornos edge o dispositivos embebidos: su huella de memoria inferior a 1 GB lo hace apto para despliegues con restricciones de VRAM o RAM.
- Base para fine-tuning específico de dominio: al ser un checkpoint base con licencia Apache 2.0, puede ajustarse con SFT en tareas concretas en inglés sin restricciones comerciales.
- Evaluación comparativa de técnicas de cuantización: su tamaño permite medir el impacto de cuantizaciones de 8 y 4 bits en calidad y latencia sin necesidad de infraestructura grande.

## Benchmarks y rendimiento

Resultados del modelo base preentrenado (zero-shot salvo indicación), según la model card:

| Metrica | SmolLM2-360M | Qwen2.5-0.5B | SmolLM-360M |
|---|---:|---:|---:|
| HellaSwag | 54,5 | 51,2 | 51,8 |
| ARC (media) | 53,0 | 45,4 | 50,1 |
| PIQA | 71,7 | 69,9 | 71,6 |
| MMLU (cloze) | 35,8 | 33,7 | 34,4 |
| CommonsenseQA | 38,0 | 31,6 | 35,3 |
| TriviaQA | 16,9 | 4,3 | 9,1 |
| Winogrande | 52,5 | 54,1 | 52,8 |
| OpenBookQA | 37,4 | 37,4 | 37,2 |
| GSM8K (5-shot) | 3,2 | 33,4 | 1,6 |

Resultados de la variante instruct (no incluida en este repositorio, a título comparativo):

| Metrica | SmolLM2-360M-Instruct | Qwen2.5-0.5B-Instruct | SmolLM-360M-Instruct |
|---|---:|---:|---:|
| IFEval (media prompt/inst) | 41,0 | 31,6 | 19,8 |
| MT-Bench | 3,66 | 4,16 | 3,37 |
| HellaSwag | 52,1 | 48,0 | 47,9 |
| ARC (media) | 43,7 | 37,3 | 38,8 |
| PIQA | 70,8 | 67,2 | 69,4 |
| MMLU (cloze) | 32,8 | 31,7 | 30,6 |
| BBH (3-shot) | 27,3 | 30,7 | 24,4 |
| GSM8K (5-shot) | 7,43 | 26,8 | 1,36 |

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 724 MB en precisión completa (bfloat16), según la huella de memoria reportada en la model card (723,56 MB). Con cuantización a 8 o 4 bits, la huella se reduciría por debajo de 400 MB, aunque no se publican cifras oficiales de cuantización.
- GPU recomendadas: cualquier GPU con más de 1 GB de memoria, incluidas GTX 1050 Ti, RTX 3060, RTX 4090, A100 y H100; el modelo no requiere hardware de datacenter.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna, y también en CPU.
- Opciones de despliegue: transformers (soporte nativo, según la model card), text-generation-inference (tag de la librería), endpoints compatibles, y previsiblemente llama.cpp, Ollama y vLLM por ser un transformer decoder estándar en safetensors, aunque no se confirma en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento clave (base) |
|---|---|---|---|---|
| SmolLM2-360M | 361,8M | no disponible | Apache 2.0 | MMLU 35,8; HellaSwag 54,5; GSM8K 3,2 |
| Qwen2.5-0.5B | 0,5B (aprox.) | no disponible | no disponible en esta ficha | MMLU 33,7; HellaSwag 51,2; GSM8K 33,4 |
| SmolLM-360M | 360M (aprox.) | no disponible | no disponible en esta ficha | MMLU 34,4; HellaSwag 51,8; GSM8K 1,6 |

SmolLM2-360M supera a Qwen2.5-0.5B en conocimiento y sentido común (MMLU, ARC, TriviaQA, CommonsenseQA) pese a tener menos parámetros, pero queda muy por detrás en aritmética (GSM8K 3,2 frente a 33,4). Frente a SmolLM-360M, la mejora es consistente en casi todas las métricas de conocimiento y comprensión.

## Limitaciones y advertencias

- El modelo es un checkpoint base, no ajustado a instrucciones: no sigue instrucciones de forma fiable ni mantiene formato conversacional.
- Solo comprende y genera inglés de forma fiable; el rendimiento en otros idiomas no está garantizado.
- La model card advierte de posibles sesgos heredados de los datos de entrenamiento y de riesgo de alucinación: el contenido generado puede no ser factualmente preciso ni lógicamente coherente.
- Rendimiento aritmético muy limitado (GSM8K 3,2 en base), por lo que no es adecuado para tareas matemáticas sin herramientas externas.
- Licencia Apache 2.0: permite uso comercial sin restricciones significativas, pero conviene verificar el cumplimiento de las licencias de los datasets de entrenamiento (FineWeb-Edu, DCLM, The Stack) en despliegues productivos.
- La longitud de contexto no está documentada en la información disponible; debe consultarse la configuración del tokenizador o el paper antes de usarlo en tareas de contexto largo.
- Este repositorio concreto (SLM-Records/HuggingFaceTB__SmolLM2-360M) tiene 0 descargas y 0 likes, por lo que es una réplica no oficial; se recomienda usar el checkpoint original de HuggingFaceTB para producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SLM-Records/HuggingFaceTB__SmolLM2-360M
- Checkpoint original: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Paper: https://arxiv.org/abs/2502.02737
- Repositorio de código: https://github.com/huggingface/smollm
- Framework de entrenamiento: https://github.com/huggingface/nanotron/tree/main
- Dataset UltraFeedback: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Dataset Synth-APIGen-v0.1: https://huggingface.co/datasets/argilla/Synth-APIGen-v0.1
- Herramienta de evaluación: https://github.com/huggingface/lighteval
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
