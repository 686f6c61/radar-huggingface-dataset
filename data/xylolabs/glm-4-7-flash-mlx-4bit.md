# Xylolabs/GLM-4.7-Flash-MLX-4bit

## Resumen

GLM-4.7-Flash-MLX-4bit es una cuantización de 4 bits del modelo zai-org/GLM-4.7-Flash, preparada por Xylolabs para su ejecución nativa en Apple Silicon mediante la librería MLX. El modelo base pertenece a la familia GLM (General Language Model) de Zhipu AI / Z.ai y adopta una arquitectura de mezcla de expertos (MoE) identificada en los metadatos como `glm4_moe_lite`, con 29.943.393.920 parámetros totales. Esta versión empaqueta esos pesos en un repositorio de 18,4 GB, lo que la hace viable en equipos Mac con memoria unificada desde 36 GB.

El problema que resuelve es la imposibilidad de ejecutar un modelo MoE de aproximadamente 30 000 millones de parámetros en hardware de consumo Apple sin cuantización. La combinación de una calibración Hessiana OBS (Optimal Brain Surgeon) con precisión mixta 4/6/8 bits y grupos afines de tamaño 64, manteniendo normas, escalas y sesgos en BF16, permite conservar una fidelidad alta respecto a la referencia BF16: divergencia KL de 0,0585 en WikiText-2 y una tasa de acuerdo top-1 del 91,48 % en ese mismo conjunto.

Es relevante ahora porque abre el despliegue local de un modelo de razonamiento y generación de texto de escala media-alta en el ecosistema MLX, con licencia MIT y sin dependencia de GPUs NVIDIA. La ficha se centra en la versión cuantizada; los detalles de entrenamiento del modelo base no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), identificada como `glm4_moe_lite` en los metadatos |
| Parametros totales | 29.943.393.920 |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (según la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits con precisión mixta 4/6/8 bits, grupos afines g=64, calibración Hessiana OBS; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash emplea una arquitectura transformer con mezcla de expertos, etiquetada en los metadatos de este repositorio como `glm4_moe_lite`. No se dispone de información sobre el número de expertos, la tasa de activación, la composición del dataset de entrenamiento, el número de tokens procesados ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones de decodificación o mecanismos de atención específicos en la información proporcionada.

La contribución técnica de esta ficha es la cuantización. Xylolabs aplica una calibración Hessiana basada en OBS, que estima la importancia de cada peso a partir de la matriz de curvatura (Hessiano) para minimizar el error de reconstrucción tras la cuantización. Los pesos se distribuyen en una mezcla de 4, 6 y 8 bits según su sensibilidad, agrupados en bloques afines de 64 elementos, mientras que las normas, escalas y sesgos se mantienen en BF16. El resultado se evalúa frente a la referencia BF16 mediante divergencia KL y acuerdo top-1 sobre WikiText-2 y un conjunto de prosa reservada.

## Capacidades

- Generación de texto conversacional y de propósito general, según el pipeline declarado `text-generation` y la etiqueta `conversational`.
- Razonamiento y generación de texto de escala media-alta, derivados del modelo base GLM-4.7-Flash (no verificados de forma independiente en esta ficha).
- Ejecución nativa en Apple Silicon mediante MLX, con soporte de la CLI `mlx_lm.generate`.
- Carga y ejecución con el stack MLX (`mlx_lm`), que permite integración en scripts Python y en herramientas compatibles.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, function calling, agentes, visión o audio: no disponible en la información proporcionada.
- Modo de razonamiento extendido o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto en equipos con 36 GB o más de memoria unificada, sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Generación de código y documentación en el portátil del desarrollador: al ejecutarse con MLX sobre Apple Silicon, se puede integrar en editores y scripts locales para autocompletado o generación de documentación sin depender de una API externa.
- Procesamiento de documentos largos: con 32K de contexto y una cuantización que mantiene un acuerdo top-1 del 91,48 % sobre WikiText-2, es viable resumir informes, contratos o artículos extensos en local.
- Prototipado de aplicaciones de IA en macOS: investigadores y desarrolladores pueden validar pipelines de generación de texto con un modelo de ~30 000 millones de parámetros antes de migrar a infraestructura de servidor.
- Análisis y extracción de información de corpus privados: la licencia MIT y la ejecución local permiten procesar datos sensibles sin restricciones de uso comercial derivadas de la licencia.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de fidelidad (KL y top-1) frente a BF16 y frente a la variante de 8 bits, lo que lo convierte en un banco de pruebas útil para estudiar el impacto de la cuantización mixta en modelos MoE.
- Educación y experimentación: al caber en un MacBook Pro de 36 GB, permite a estudiantes ejecutar un MoE de gran tamaño en hardware cotidiano para prácticas de inferencia y ajuste de prompts.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a la referencia BF16, no benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.), que no están disponibles en la información proporcionada.

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit OBS | 18,38 GB | 0,058462 | 91,48 % | 0,062533 | 92,36 % |
| Xylolabs MLX 8-bit | 31,82 GB | 0,030652 | 93,69 % | 0,051276 | 94,25 % |

La variante de 4 bits pierde aproximadamente 2,2 puntos de acuerdo top-1 en WikiText-2 y 1,9 puntos en el conjunto reservado respecto a la de 8 bits, a cambio de reducir el tamaño de 31,82 GB a 18,38 GB.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 18,4 GB; la model card indica que la variante de 4 bits encaja en equipos con 36 GB de memoria unificada con 32K de contexto.
- Equipos recomendados por la model card: MacBook Pro con 36 GB, MacBook Pro o Mac mini con 48 GB, MacBook Pro o Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB.
- GPU de consumo: no aplica a GPUs NVIDIA; el modelo está empaquetado para MLX y Apple Silicon. No hay datos sobre su ejecución en CUDA.
- Opciones de despliegue: `mlx_lm.generate` (CLI) y la librería `mlx_lm` en Python. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. No se han publicado mediciones de tokens por segundo en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs GLM-4.7-Flash-MLX-4bit | 29,94 B (MoE) | 32K | 4 bits mixta (4/6/8) | MIT | Hugging Face, MLX |
| Xylolabs GLM-4.7-Flash-MLX-8bit | 29,94 B (MoE) | 32K | 8 bits | MIT | Hugging Face, MLX |
| zai-org/GLM-4.7-Flash (base) | 29,94 B (MoE) | no disponible | BF16 | no disponible | Hugging Face |

La comparación se limita a las variantes del mismo modelo base documentadas en la información disponible. No se dispone de datos de benchmarks de capacidades ni de modelos alternativos de la misma categoría para una comparación cuantitativa.

## Limitaciones y advertencias

- La cuantización introduce degradación respecto a BF16: divergencia KL de 0,0585 en WikiText-2 y pérdida de aproximadamente 2,2 puntos de acuerdo top-1 frente a la variante de 8 bits.
- Solo está empaquetado para MLX y Apple Silicon; no es directamente utilizable en GPUs NVIDIA ni en servidores x86 convencionales sin reconversión.
- El contexto máximo documentado es de 32K tokens; no se especifica si el modelo base soporta ventanas mayores.
- No se dispone de información sobre sesgos, riesgo de alucinación ni comportamiento multilingüe del modelo base en la información proporcionada.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base zai-org/GLM-4.7-Flash, que no se detalla en la información disponible.
- El repositorio tiene 81 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se han publicado evaluaciones de capacidades (razonamiento, código, matemáticas) para esta cuantización; las métricas disponibles miden únicamente fidelidad de reconstrucción.
- La fecha de creación del repositorio (2026-12-04) y la referencia al commit `7dd20894` del modelo base deben contrastarse con la versión publicada por Z.ai antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-4bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Variante de 8 bits: https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-8bit
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Librería MLX: https://github.com/ml-explore/mlx
