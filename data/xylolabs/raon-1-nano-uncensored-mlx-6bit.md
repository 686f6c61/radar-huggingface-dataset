# Xylolabs/Raon-1-nano-Uncensored-MLX-6bit

## Resumen
Raon-1-nano-Uncensored-MLX-6bit es una cuantización de 6 bits en formato MLX del modelo KRAFTON/Raon-1-nano, realizada por el usuario Xylolabs (y derivada de los pesos BF16 publicados por hletrd). El modelo base es un modelo de lenguaje compacto de KRAFTON orientado a generación de texto y conversación en coreano e inglés. La variante presentada aquí aplica "abliteration" (eliminación de las capas de rechazo) para suprimir las negativas del modelo ante peticiones sensibles.

La build está orientada a `mlx-lm` (entorno de inferencia de Apple para chips Apple Silicon) y elimina el bloque MTP del original. El repositorio ocupa 2,69 GB, lo que la hace ejecutable en equipos Mac con memoria unificada moderada sin recurrir a GPUs dedicadas. Su relevancia radica en ofrecer una alternativa sin filtros de seguridad dentro del ecosistema MLX, con una degradación de precisión muy contenida frente al modelo en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base KRAFTON/Raon-1-nano; sin bloque MTP en esta build) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se debe inferir del tamano) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluaciones realizadas en el base con max_len=8192, no confirmado para esta build) |
| Tipos de cuantizacion | MLX 6-bit (los tags del repo incluyen tambien 4-bit) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX |
| Tamano del repositorio | 2,7 GB |
| Libreria | mlx / mlx-lm |
| Modelo base | KRAFTON/Raon-1-nano |

## Arquitectura y entrenamiento
El modelo deriva del KRAFTON/Raon-1-nano, un transformer compacto entrenado en coreano e inglés. La build publicada por Xylolabs es una cuantización de 6 bits para MLX con abliteration aplicada sobre los pesos del modelo base; no se documentan el número de tokens de entrenamiento, la composición del dataset ni el proceso de RLHF/DPO original del base en la información disponible.

La cuantización de 6 bits mantiene una divergencia KL media muy baja frente al BF16 original (0,0098 en WikiText-2, 0,022 en chat y 0,011 en held-out) con una coincidencia top-1 superior al 93% en todos los conjuntos evaluados. La evaluación del proceso de abliteration sobre los pesos BF16 muestra una pérdida de capacidad mínima: MMLU cae 0,04 puntos porcentuales, GSM8K 0,53 y HellaSwag 0,19, mientras IFEval pierde 2,22 puntos en prompt-strict y 0,84 en instruct-strict. No se documenta el algoritmo exacto de cuantización ni los detalles del procedimiento de abliteration.

## Capacidades
- Generación de texto en inglés y coreano, orientada a conversación multi-turno.
- Razonamiento y matemáticas básicas (GSM8K evalúa razonamiento aritmético de varios pasos).
- Modo de razonamiento configurable mediante la plantilla de chat (`enable_thinking`), activable o desactivable en tiempo de inferencia.
- Eliminación de rechazos en virtud de la abliteration: el modelo tiende a responder a peticiones que el base rechazaría (tasa de rechazo medida del 0,5% en HarmBench-200 y 0,0% en Alpaca-100).
- Capacidad de seguimiento de instrucciones evaluada con IFEval (75,6% prompt-strict / 82,97% instruct-strict en los pesos BF16 abliterated).
- No se documenta soporte de tool calling, visión, audio ni multimodalidad; no hay evidencia de ello en la información disponible.

## Casos de uso
- Investigación en seguridad de LLMs y en técnica de abliteration: permite medir cómo se degradan benchmarks (MMLU, GSM8K, IFEval) al eliminar las capas de rechazo frente al modelo base, sirviendo como referencia reproducible.
- Análisis de contenido sensible en entornos controlados: la ausencia de rechazos permite evaluar clasificadores de contenido, detectores de toxicidad o sets de red-teaming que requieren respuestas generadas sin filtro.
- Desarrollo local en Mac con Apple Silicon: al ser un paquete MLX de 2,7 GB, se ejecuta en `mlx-lm` sobre equipos con memoria unificada sin necesidad de GPU dedicada, ideal para prototipos y pruebas sin salida a Internet.
- Generación de texto en coreano e inglés en prototipos conversacionales: útil para probar aplicaciones bilingües ko/en con un modelo compacto y rápido en hardware Apple.
- Evaluación comparativa de cuantizaciones: los datos de KL y top-1 permiten usar esta build como referencia para otros métodos de cuantización MLX (4-bit, 8-bit) sobre el mismo base.
- Experimentos con plantillas de chat y modo thinking: permite comparar respuestas con y sin `enable_thinking` para analizar el comportamiento racional frente al directo en un modelo de tamaño nano.
- Fine-tuning posterior (si la licencia Apache 2.0 se respeta): los pesos abliterados sirven como punto de partida para experimentos de ajuste específico en entornos de investigación.

## Benchmarks y rendimiento
Los benchmarks publicados corresponden a los pesos BF16 abliterated frente al modelo base (evaluados con `lm-evaluation-harness`, greedy, thinking off, `max_len=8192`). No se publican resultados de benchmarks directamente sobre la build MLX 6-bit.

| Tarea | Metrica | Base (BF16) | Uncensored (BF16) | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 60,03% | 59,99% | -0,04 pp |
| GSM8K (5-shot) | Strict / Flex | 54,66% / 75,21% | 54,13% / 75,21% | -0,53 / 0,00 pp |
| ARC-Challenge (25-shot) | Acc (normalizada) | 54,18% | 53,67% | -0,51 pp |
| HellaSwag (10-shot) | Acc (normalizada) | 68,30% | 68,11% | -0,19 pp |
| IFEval (0-shot) | Prompt / Inst strict | 77,82% / 83,81% | 75,60% / 82,97% | -2,22 / -0,84 pp |

Además, para la cuantización MLX 6-bit frente al BF16 original:

| Conjunto | KL | Top-1 |
|---|---:|---:|
| WikiText-2 | 0,009804 | 93,67% |
| Chat | 0,021895 | 93,00% |
| Held-out | 0,010994 | 93,75% |

Tasa de rechazo del BF16 abliterated: HarmBench-200 0,5%, Alpaca-100 0,0%.

## Requisitos de hardware
- VRAM/memoria: el repo ocupa 2,69 GB en disco; la carga en memoria se sitúa previsiblemente en torno a ese tamaño más el contexto activo (no confirmado).
- GPU/hardware recomendado: Apple Silicon (M1, M2, M3, M4 y familia Pro/Max). No está pensado para GPUs NVIDIA o AMD: MLX solo funciona en Apple Silicon.
- Cabe en equipos de consumo: sí, en Mac con 8 GB o más de memoria unificada (estimación; no documentado por el autor).
- Opciones de despliegue: `mlx-lm` (recomendado y documentado), con `mlx_lm.generate`. El autor indica versiones concretas: `mlx==0.32.4`, `mlx-lm==0.32.2` y `transformers==5.20.2`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI (no soportan formato MLX).
- Latencia y throughput: no documentados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/Raon-1-nano-Uncensored-MLX-6bit | No disponible | No disponible | Apache 2.0 | Hugging Face, MLX | Cuantizacion MLX 6-bit; abliterated; ko/en |
| KRAFTON/Raon-1-nano | No disponible | No disponible | Apache 2.0 (base) | Hugging Face | Modelo base con MTP; sin abliteration; referencia de comparacion |
| hletrd/Raon-1-nano-Uncensored | No disponible | No disponible | Apache 2.0 | Hugging Face | Pesos BF16 abliterated; origen de esta cuantizacion |

Otras alternativas de modelos compactos bilingües (p. ej. de la familia Qwen o Llama, o modelos coreanos como EXAONE) no se comparan aquí porque la información proporcionada no incluye sus especificaciones; se trataría de comparaciones fuera del alcance de los datos disponibles.

## Limitaciones y advertencias
- El modelo está abliterated: la eliminación de rechazos reduce el filtro de seguridad y puede generar contenido sensible, ofensivo o potencialmente peligroso sin advertencia. No es apto para producción pública sin una capa adicional de moderación.
- Riesgo de alucinación sustancialmente superior al de un modelo de mayor tamaño: los resultados de MMLU (~60%) y GSM8K (~54% strict) indican una capacidad de razonamiento limitada; debe supervisarse en usos factuales.
- Solo cubre coreano e inglés; no se garantiza calidad en otros idiomas.
- La build MLX no es portable a GPUs no Apple Silicon: junto con la dependencia de versiones fijas de `mlx-lm` y `transformers`, esto limita su despliegue fuera de Mac.
- El bloque MTP del modelo base fue eliminado en esta build; no hay evidencia de que el rendimiento de decodificación especulativa del original esté disponible.
- No se ha verificado el número real de parámetros del base; no se deben inferir capacidades de memoria a partir del tamaño del repo.
- Los pesos están cuantizados a 6 bits: hay una degradación menor, pero medible, frente al BF16 (KL superior a 0,009 en todos los conjuntos).
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el contenido generado ni la idoneidad para fines concretos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Raon-1-nano-Uncensored-MLX-6bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Pesos BF16 abliterated (referenciado en la model card): https://huggingface.co/hletrd/Raon-1-nano-Uncensored
- Repositorio MLX 6-bit citado en la model card: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit
- Benchmarks del autor: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-6bit/blob/main/BENCHMARKS.md
