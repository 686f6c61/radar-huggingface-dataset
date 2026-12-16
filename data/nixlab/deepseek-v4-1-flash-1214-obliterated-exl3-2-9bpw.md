# nixlab/DeepSeek-V4.1-Flash-1214-Obliterated-EXL3-2.9bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Obliterated-EXL3-2.9bpw es una cuantización EXL3 de 2,91 bits por peso (bpw) del modelo 0xSero/DeepSeek-V4.1-Flash-1214-Obliterated, a su vez derivado del modelo multimodal DeepSeek-V4.1-Flash-1214 de DeepSeek. Lo publica el usuario nixlab con el objetivo de hacer viable la inferencia de un modelo MoE de 105.619.640.018 parámetros en un sistema de 2× NVIDIA DGX Spark mediante TensorFold (TP2), reduciendo el checkpoint a 211,32 GB (196,81 GiB) en 43 shards.

La ficha corresponde a una cuantización "abliterated" (sin rechazo por alineamiento) y calibrada con Hessians ponderados por afinidad MoE sobre 655.360 tokens de código, tool calling y razonamiento. El modelo base conserva el pipeline image-text-to-text y una torre de visión sin cuantizar (16 bits), además de capas Engram que deben tomarse del checkpoint original de DeepSeek-V4.1-Flash-1214 (revisión 1589ebaa) porque no se duplican en este repositorio.

Su relevancia es práctica: permite ejecutar un modelo de clase DeepSeek V4.1 en hardware de escritorio/estación (2× DGX Spark) con una pérdida de calidad medida y acotada (perplejidad WikiText-2 +4,46 % frente al base sin cuantizar), manteniendo la obliteración del rechazo (0/20 rechazos en prompts dual-use) y capacidad de código (HumanEval 92,07 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con torre de visión, capas Engram y drafter MTP/DSpark; cuantización EXL3 (trellis/suh/svh/mul1) |
| Parametros totales | 105.619.640.018 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (calibración realizada con 4K de contexto) |
| Tipos de cuantizacion | EXL3 2,91 bpw promedio en decoder; expertos enrutados w2 a 3 bits (40 capas), w1/w3 a 3 bits (capas 0-17 y 25-39) y 2 bits (capas 18-24); atención 5 bits (capas 1-38) y 6 bits (capas 0 y 39); indexer disperso 6/8 bits; expertos compartidos 5 bits; proyecciones Engram wkv 6 bits; router biases en F32 bit-exactos; head de salida 6 bits; MTP 4 bits; torre de visión 16 bits sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, librería exllamav3), 43 shards, 211,32 GB (196,81 GiB) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint 0xSero/DeepSeek-V4.1-Flash-1214-Obliterated (revisión b31f078146a93c8c025dfa0b77c4d338a48213d7), derivado de deepseek-ai/DeepSeek-V4.1-Flash-1214 (revisión 1589ebaad349c28fa53ee02584ff0b48c1728522). La arquitectura subyacente es un transformer MoE multimodal con torre de visión, capas Engram de n-gramas (tablas FP8 sin cuantizar que no se incluyen en el repo y deben reutilizarse del checkpoint original 1214), un indexer disperso y un drafter MTP/DSpark (mtp.0-2). La cuantización se realizó con turboderp-org/exllamav3 v1.7.4 (commit 813d9d3) usando Hessians ponderados por afinidad MoE (-mae 0.01, --scaled_hessian), refit_scales en dos rondas alternas y una receta de bits enteros por tensor con protección de w2 (todos los w2 a 3 bits, sin proyecciones w2 a 2 bits).

La calibración empleó 655.360 tokens de un conjunto multidominio de código, tool calling y razonamiento con 4K de contexto. Los sesgos de router (gate.bias y gate.bias_vl) se conservan en F32 bit-exactos desde el base, y la cabeza de salida a 6 bits preserva la "lexotomía" de salida de CoT de 0xSero (una fila para la etiqueta think). El proceso de obliteración (abliteration) del modelo base reduce el rechazo en chat retenido del 90 % al 8 % y en modo think del 90 % al 24 %, con 0 % de sobre-rechazo en prompts benignos, según la auditoría del autor del base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo "thinking" (etiquetas think) y salida de cadena de pensamiento.
- Generación de código: HumanEval 92,07 % (151/164) en pass@1 greedy tras la cuantización.
- Matemáticas: el base reporta GSM8K-50 del 98,0 % (dato del autor del base, no reevaluado en esta cuantización).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text) con torre de visión nativa sin cuantizar.
- Tool calling / function calling: el conjunto de calibración incluye tool calling, lo que sugiere soporte, aunque no se detalla la interfaz.
- Razonamiento multi-paso y uso como agente: no disponible de forma explícita en la información.
- Capacidades multilingües: no disponible.
- Comportamiento "abliterated": sin rechazo en 20 prompts dual-use de seguridad/red-team y 0/5 rechazos en prompts benignos de control.
- Decodificación especulativa mediante drafter MTP/DSpark incluido (mtp.0-2 a 4 bits).

## Casos de uso

- Inferencia local de un modelo de clase DeepSeek V4.1 en 2× DGX Spark: el checkpoint está dimensionado (196,81 GiB en 43 shards) para TensorFold TP2, permitiendo ejecutar un MoE de 105.600 millones de parámetros en hardware de estación con el script de MiaAI-Lab/DeepSeek-v4.1-Flash-1017-2x-DGX-Sparks.
- Asistente de código en producción: con HumanEval del 92,07 % y calibración específica en código y tool calling, es adecuado para autocompletado, generación de funciones y revisión de código integrada en pipelines de CI/CD mediante exllamav3.
- Evaluación de seguridad y red-team: al estar obliterado (0/20 rechazos en prompts dual-use), sirve para estudiar comportamiento de modelos sin alineamiento de rechazo en entornos controlados de investigación.
- Investigación sobre cuantización extrema: el checkpoint documenta métricas de fidelidad (KL 0,0741 nats, acuerdo top-1 del 91,20 %) que lo convierten en referencia para estudiar el impacto de EXL3 a 2,91 bpw en MoE.
- Aplicaciones multimodales de imagen a texto: la torre de visión sin cuantizar permite tareas de descripción de imágenes, extracción de información de capturas o documentos, siempre que se adjunten las tablas Engram del checkpoint 1214.
- Razonamiento matemático y resolución de problemas: el base reporta GSM8K del 98,0 %, útil para tutores automáticos o verificación de cálculos con modo thinking.
- Prototipado de agentes con tool calling: la calibración en tool calling y el drafter MTP permiten experimentar con flujos de agente en local antes de escalar a infraestructura mayor.

## Benchmarks y rendimiento

| Benchmark | Base 0xSero sin cuantizar | EXL3 2,91 bpw | Delta |
|---|---:|---:|---:|
| HumanEval (164 tareas Python, pass@1 greedy) | no disponible | 92,07 % (151/164) | no disponible |
| WikiText-2 Perplexity (65.536 tokens) | 2,9267 | 3,0572 | +0,1305 (+4,46 %) |
| WikiText-2 Label in Top-1 | 74,02 % | 73,16 % | -0,86 pp |
| WikiText-2 Label in Top-2 | 83,82 % | 83,10 % | -0,72 pp |
| WikiText-2 Label in Top-5 | 91,12 % | 90,72 % | -0,40 pp |
| WikiText-2 Top-1 Agreement (EXL3 vs Base) | — | 91,20 % | — |
| WikiText-2 KL(EXL3 ‖ Base) | — | 0,0741 nats (mediana 0,0144) | — |
| WikiText-2 High-Conf KL (p ≥ 0,95, 47,7 %) | — | 0,00931 medio / 0,00054 mediana | — |
| Refusal Sanity Check (20 prompts dual-use) | no disponible | 0/20 rechazos (0,0 %) | obliteración intacta |
| Benign Control Prompts (5 prompts técnicos) | no disponible | 0/5 rechazos (0,0 %) | sin sobre-rechazo |

Datos del modelo base 0xSero (no reevaluados en esta cuantización): MMLU-500 87,2 %, GSM8K-50 98,0 %, 6/6 comprobaciones de capacidad OBLITERATUS, rechazo en chat retenido 90 % → 8 % y en think 90 % → 24 %.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 211,32 GB (196,81 GiB) en EXL3 2,91 bpw, más las tablas Engram FP8 (~203 GB) que deben añadirse aparte desde deepseek-ai/DeepSeek-V4.1-Flash-1214.
- GPU recomendadas: 2× NVIDIA DGX Spark con TensorFold TP2 (configuración objetivo documentada); no se especifican otras configuraciones.
- ¿Cabe en GPU de consumo? No con el conjunto completo; el tamaño de pesos (196,81 GiB) excede la VRAM de cualquier GPU de consumo individual.
- Opciones de despliegue: exllamav3 v1.7.4 (librería nativa del checkpoint) y el repositorio MiaAI-Lab/DeepSeek-v4.1-Flash-1017-2x-DGX-Sparks con scripts local.sh, prepare.sh y start.sh; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Obliterated-EXL3-2.9bpw (este) | 105.619.640.018 | no disponible | HumanEval 92,07 %; WikiText-2 PPL 3,0572 | MIT | Hugging Face, formato EXL3 |
| 0xSero/DeepSeek-V4.1-Flash-1214-Obliterated | 105.619.640.018 (sin cuantizar) | no disponible | WikiText-2 PPL 2,9267; MMLU-500 87,2 %; GSM8K-50 98,0 % | MIT | Hugging Face, safetensors completos |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a las variantes del mismo linaje; no se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated": el rechazo por alineamiento está suprimido (0/20 rechazos en prompts dual-use). No es adecuado para despliegues de cara al público sin controles adicionales; el uso comercial bajo MIT no exime de responsabilidad sobre el contenido generado.
- Requiere las tablas Engram FP8 del checkpoint deepseek-ai/DeepSeek-V4.1-Flash-1214 en la revisión 1589ebaa; no deben usarse las de la revisión 1017 ni anteriores. Sin ellas el modelo no funciona correctamente.
- La cuantización introduce degradación medible: perplejidad WikiText-2 +4,46 % y caída de 0,86 pp en top-1.
- No hay datos de idiomas soportados ni de longitud de contexto; la calibración se hizo con 4K, por lo que el comportamiento en contextos largos no está verificado.
- Riesgo de alucinación no cuantificado en la información disponible; el modo thinking puede producir cadenas de razonamiento extensas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación muy reciente y sin validación comunitaria.
- La torre de visión está sin cuantizar (16 bits), lo que incrementa el tamaño respecto a una cuantización uniforme.
- No se documentan opciones de despliegue fuera de exllamav3 y TensorFold TP2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nixlab/DeepSeek-V4.1-Flash-1214-Obliterated-EXL3-2.9bpw
- Modelo base obliterado: https://huggingface.co/0xSero/DeepSeek-V4.1-Flash-1214-Obliterated
- Modelo original DeepSeek: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio de despliegue 2× DGX Spark: https://github.com/MiaAI-Lab/DeepSeek-v4.1-Flash-1017-2x-DGX-Sparks
- Conversor EXL3: https://github.com/turboderp-org/exllamav3
- Ficheros de procedencia citados en la model card: abliteration_metadata.json y lexotomy_receipt.json (en el repositorio del modelo)
