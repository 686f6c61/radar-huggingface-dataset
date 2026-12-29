# Xylolabs/Phi-4-reasoning-NVFP4

## Resumen

Phi-4-reasoning-NVFP4 es una cuantización en formato NVFP4 (4 bits en pesos, 16 bits en activaciones, W4A16) del modelo de razonamiento Phi-4-reasoning de Microsoft Research, publicada por Xylolabs. El modelo base es un transformer decoder-only denso de 14.000 millones de parámetros, afinado mediante supervisión con trazas de cadena de pensamiento y aprendizaje por refuerzo, con una ventana de contexto de 32.768 tokens y orientado a matemáticas, ciencia y programación.

La versión cuantizada reduce el peso de los ficheros a 9,72 GB, manteniendo los embeddings, la capa de salida y las normalizaciones en BF16 y aplicando 4 bits a las 160 capas de atención y MLP. Según los datos del autor, conserva una concordancia top-1 del 94,88 % con el modelo original en BF16 y una divergencia KL media de 0,01286 sobre ventanas de 512 tokens, lo que la hace viable en una GPU de 24 GB con el contexto completo.

Su relevancia actual radica en que permite desplegar un modelo de razonamiento de 14B en hardware de consumo o en dispositivos como NVIDIA DGX Spark usando vLLM, con un rendimiento de 3.074 tokens/s en prefill para prompts de 2.048 tokens y 26,4 tokens/s en decodificación. La licencia MIT facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Phi-4, tag `phi3` en transformers) |
| Parametros totales | 14B (modelo base Phi-4-reasoning) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | NVFP4 W4A16 (4 bits en pesos, 16 bits en activaciones); existe variante W4A4 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 9,7 GB, compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de 14B parámetros, el mismo que el Phi-4 original, afinado por Microsoft Research con supervisión sobre trazas de cadena de pensamiento y aprendizaje por refuerzo. El dataset de SFT combina prompts sintéticos con datos filtrados de alta calidad de dominios públicos, centrados en matemáticas, ciencia y código, más datos de alineación para seguridad y Responsible AI. El entrenamiento empleó 16.000 millones de tokens (unos 8.300 millones únicos) sobre 32 GPU H100-80G durante 2,5 días, con fechas de corte de marzo de 2025.

La cuantización de Xylolabs aplica NVFP4 con ModelOpt a las 160 capas de atención y MLP, dejando embeddings, capa de salida y normalizaciones en BF16. El modelo genera respuestas en dos bloques: una cadena de razonamiento seguida de un resumen de la respuesta. La variante W4A4, también disponible, cuantiza además las activaciones a 4 bits para acelerar el prefill en DGX Spark (7.215 tokens/s frente a 3.074 tokens/s), a costa de mayor divergencia KL (0,033 frente a 0,013).

## Capacidades

- Generación de texto con modo de razonamiento explícito en dos fases (cadena de pensamiento y resumen).
- Razonamiento matemático y científico avanzado, con entrenamiento específico en estas áreas.
- Generación y comprensión de código.
- Conversación multi-turno en formato chat.
- Ventana de contexto de 32.768 tokens para prompts largos y razonamiento extendido.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Soporte en vLLM con `--reasoning-parser deepseek_r1` para separar el bloque de razonamiento.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni uso de agentes.

## Casos de uso

- Razonamiento matemático asistido: el modelo está entrenado específicamente en matemáticas y puede resolver problemas paso a paso con la cadena de pensamiento visible, útil en herramientas educativas o de verificación de cálculos.
- Generación de código en entornos con GPU de 24 GB: al ocupar 9,7 GB de pesos, cabe en una RTX 4090 o similar y permite autocompletado y explicación de código con contexto de hasta 32k tokens.
- Análisis de documentos técnicos largos: la ventana de 32.768 tokens permite procesar informes, papers o ficheros de configuración completos en una sola pasada.
- Despliegue en DGX Spark o estaciones de trabajo: con `--gpu-memory-utilization 0.6` y el backend `humming` se obtienen 3.074 tokens/s de prefill, adecuado para prototipado local de modelos de razonamiento.
- Servicio de chat con razonamiento en producción: integrable en vLLM con el parser `deepseek_r1` para exponer por API la cadena de razonamiento y la respuesta final por separado.
- Investigación en cuantización: el repo incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con métricas KL y top-1 por tamaño, útil como referencia para estudiar el impacto de NVFP4 frente a BF16.
- Evaluación comparativa de cuantizaciones: la disponibilidad de las variantes W4A16 y W4A4 permite medir el compromiso entre velocidad de prefill y fidelidad.

## Benchmarks y rendimiento

Datos de fidelidad frente a BF16 proporcionados por el autor (80 ventanas WikiText-2, 39 de chat y 40 held-out de 512 tokens, en PyTorch con las escalas que aplica vLLM):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 9,72 GB | 0,01540 | 0,01219 | 0,01099 | 0,01286 | 94,88 % |

Rendimiento y perplejidad en vLLM 0.34.0 sobre una DGX Spark con `--linear-backend humming`:

| Version | Prompt de 2.048 tokens | Un usuario | KL media | Perplejidad |
|---|---:|---:|---:|---:|
| Solo pesos (este fichero) | 3.074 tokens/s | 26,4 tokens/s | 0,013 | 9,80 |
| Activaciones 4 bits (W4A4) | 7.215 tokens/s | 25,7 tokens/s | 0,033 | 10,10 |

La perplejidad del BF16 original es 9,66. No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización.

## Requisitos de hardware

- VRAM estimada: 9,7 GB de pesos más 6,7 GB de caché KV para los 32.768 tokens completos; el autor recomienda planificar para una GPU de 24 GB.
- GPU recomendadas: NVIDIA DGX Spark (referencia de las mediciones), RTX 4090 o cualquier GPU de 24 GB; el modelo base se entrenó en H100-80G.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB como la RTX 4090 con el contexto completo; con contexto reducido cabría en GPUs de 16 GB.
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/Phi-4-reasoning-NVFP4 --reasoning-parser deepseek_r1`), transformers y text-generation-inference. En DGX Spark añadir `--gpu-memory-utilization 0.6` y opcionalmente `--linear-backend humming`.
- Latencia y throughput: 3.074 tokens/s en prefill de 2.048 tokens y 26,4 tokens/s por usuario en decodificación sobre DGX Spark; la variante W4A4 alcanza 7.215 tokens/s en prefill con 25,7 tokens/s por usuario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-reasoning-NVFP4 | 14B | 32.768 | NVFP4 W4A16, 9,72 GB | MIT | Top-1 94,88 % frente a BF16 |
| microsoft/Phi-4-reasoning | 14B | 32.768 | BF16 | MIT | Modelo base sin cuantizar; perplejidad 9,66 |
| Xylolabs/Phi-4-reasoning-NVFP4-W4A4 | 14B | 32.768 | NVFP4 W4A4 | MIT | Prefill 7.215 tokens/s, KL media 0,033 |

No se dispone en la información proporcionada de comparativas con otros modelos de razonamiento de tamaño similar (por ejemplo, de la familia Qwen o DeepSeek) ni de sus cifras de benchmarks.

## Limitaciones y advertencias

- A temperatura 0 el modelo entra en repetición indefinida, igual que el original en BF16; el autor recomienda mantener temperature 0.8, top_p 0.95 y top_k 50, y fijar siempre `max_tokens`.
- Incluso con los ajustes recomendados pueden producirse repeticiones, también en BF16.
- La cuantización introduce una divergencia KL media de 0,01286 y una pérdida de concordancia top-1 del 5,12 % frente a BF16; la variante W4A4 es menos fiel (KL 0,033).
- Los idiomas soportados no están documentados en la información disponible.
- Riesgo de alucinación inherente a los modelos de razonamiento generativo; no se documentan evaluaciones de seguridad específicas para esta cuantización.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La licencia MIT permite uso comercial, pero el autor remite a los avisos del modelo base (NOTICE) para los cambios realizados.
- El recuento de parámetros del repo no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-NVFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Variante W4A4: https://huggingface.co/Xylolabs/Phi-4-reasoning-NVFP4-W4A4
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-reasoning-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Informe técnico de Phi-4-reasoning: https://huggingface.co/papers/2504.21318
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
