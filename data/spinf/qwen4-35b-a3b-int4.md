# Spinf/qwen4-35b-a3b-int4

## Resumen

Spinf/qwen4-35b-a3b-int4 es una copia cuantizada de Qwen4-35B-A3B, un modelo MoE multimodal (texto e imagen) de Qwen, preparada por Spinf para inferencia de decisión: una única lectura de la entrada se reutiliza para puntuar cientos de preguntas a partir de sus log-probabilidades. La cuantización mantiene los 256 expertos enrutados por capa en GPTQ int4, pero conserva todas las proyecciones densas (delta-net con compuerta, atención dispersa y experto compartido) en int8 para no degradar la ruta que atraviesa todo el lote.

El resultado ocupa unos 45 GB en disco (24 GB de transformer y 20,5 GB de tabla n-gram en fp8) frente a los 111 GB del original en bf16, de modo que el transformer cabe en una única GPU de 24 GB y la tabla n-gram vive en RAM del host. En once benchmarks públicos de decisión (20.000 ítems) obtiene una media de 79,99, frente a 80,28 del release bf16/FP8 en H100 y 77,04 de una copia pública GPTQ todo-int4.

Es relevante porque demuestra que una cuantización selectiva (int4 solo en expertos, int8 en el camino denso) reduce a menos de la mitad el huella de memoria con una pérdida de calidad inferior a un punto en nueve de los once conjuntos, permitiendo servir un MoE multimodal de este tamaño en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer con delta-net con compuerta (gated delta-net), atención dispersa, experto compartido y tabla n-gram (PLE); cabeza MTP incluida |
| Parametros totales | No disponible de forma verificada (el recuento del repo queda sin verificar; por el nombre del modelo, 35B totales y 3B activos) |
| Parametros activos | No disponible de forma verificada (el ID sugiere 3B activos) |
| Longitud de contexto | 12288 tokens en la configuración de servicio recomendada (`--max-model-len 12288`); la longitud máxima nativa del modelo base no está indicada |
| Tipos de cuantizacion | GPTQ int4 (grupo 64, simétrico, sin act-order) en expertos enrutados; int8 (grupo 128) en proyecciones densas; fp8 e4m3 con escala global en tabla n-gram; bf16 en torre de visión y cabeza MTP |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers; compatible con vLLM y spinf-serve) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 256 expertos enrutados por capa, un experto compartido, atención dispersa y proyecciones de tipo gated delta-net, además de una tabla de embeddings n-gram (PLE) de 160 millones de filas y una cabeza de predicción multi-token (MTP). No es un ajuste fino: el tokenizador, la plantilla de chat y la cabeza MTP se mantienen sin cambios respecto al original.

El proceso de cuantización se realizó el 22 de diciembre de 2026 en una H100 con GPTQModel 7.15.0 (transformers 5.27.1, torch 2.16.0), semilla 20261221, durante 6 horas, sobre la revisión c93e56b88723044caa5fb44d752795e41f7a0cc8 de Qwen/Qwen4-35B-A3B. Se usaron 512 muestras de calibración (518.000 tokens), 136 de ellas prompts de decisión con marco de chat. Fue GPTQ estándar sin compensación de error; solo el 1,4 % de las matrices de expertos con menos de 256 tokens enrutados recurrió a round-to-nearest. La pérdida de reconstrucción mediana fue 4,7e-5 por matriz de experto y 2,6e-7 en atención. La tabla n-gram se pasó a fp8 e4m3 con una única escala global (vLLM la lee con `text_config.ple_embedding_dtype = "float8_e4m3fn"`), lo que reduce esa tabla de 41 GB a 20,5 GB fijados en RAM del host sin coste medible de calidad (79,89 con tabla bf16 frente a 79,99 con tabla fp8, dentro del ruido entre ejecuciones).

## Capacidades

- Generación de texto conversacional y continuación de texto en modo base (sin tokens especiales de plantilla, el modelo continúa el texto; dentro del marco de chat responde como asistente, y ambas lecturas dan log-probabilidades distintas a las mismas opciones).
- Razonamiento y puntuación de opciones mediante log-probabilidades exactas: una lectura de la entrada permite evaluar cientos de preguntas (puntuación de decisión).
- Entrada de imagen y vídeo: la torre de visión se conserva en bf16.
- Razonamiento multi-paso evaluado en benchmarks de decisión (BBH, JEVBench, JudgeBench, etc.).
- Capacidades multilingües evaluadas parcialmente en Belebele (96,67), sin lista oficial de idiomas soportados.
- Modo de razonamiento desactivable: spinf-serve aplica la plantilla de Qwen4 con el razonamiento apagado por defecto.
- Cabezas MTP (multi-token prediction) conservadas en bf16 para decodificación especulativa.
- No se menciona soporte de tool calling ni de agentes en la información disponible.

## Casos de uso

- Puntuación de decisiones a gran escala: dado un documento o consulta, se lee una vez y se puntúan cientos de preguntas sí/no o de opción múltiple a partir de las log-probabilidades de cada respuesta, aprovechando la ruta invariante al lote de spinf-serve.
- Enrutado y clasificación de tickets: el modelo evalúa múltiples etiquetas candidatas sobre el mismo texto de entrada con probabilidades calibradas, útil como clasificador de decisión en atención al cliente.
- Verificación de afirmaciones y evaluación de respuestas (judge): los conjuntos TruthfulQA (81,79) y JudgeBench (77,71) indican un uso directo como evaluador automático de respuestas generadas por otros modelos.
- Extracción de campos estructurados: las "slots" de extracción de spinf-serve permiten rellenar campos de contratos o formularios puntuando opciones candidatas, apoyado en los resultados de ContractNLI (81,30) y TabFact (84,58).
- Despliegue en una sola tarjeta de consumo: con el transformer en 24 GB y la tabla n-gram en RAM del host, puede servir en una RTX 4090 con vLLM o spinf-serve a unas 21-23k tokens/s de prompt con caché de prefijos.
- Análisis de documentos con imágenes: la torre de visión en bf16 permite tareas image-text-to-text como preguntas sobre capturas o páginas escaneadas, aunque spinf-serve debe lanzarse con `--no-media` si no se necesita.
- Búsqueda y recuperación aumentada (RAG) con evaluación integrada: el modelo puede generar respuestas y puntuar simultáneamente la fidelidad frente al contexto (RAGTruth, 76,07).

## Benchmarks y rendimiento

Resultados de la copia cuantizada en once benchmarks públicos de decisión (20.000 ítems, prompts sin etiquetas de spinf, log-probabilidades exactas vía vLLM con marco de chat de Qwen4). La media es 79,99.

| Benchmark | Puntuación |
|---|---|
| Belebele | 96,67 |
| TabFact | 84,58 |
| Winogrande | 83,35 |
| TruthfulQA | 81,79 |
| ContractNLI | 81,30 |
| JEVBench | 80,18 |
| JudgeBench | 77,71 |
| Circa | 77,60 |
| RAGTruth | 76,07 |
| FPB | 73,40 |
| BBH | 67,23 |
| **Media** | **79,99** |

Comparativa de calidad frente a otras versiones del mismo modelo:

| Versión | Media en los 11 conjuntos |
|---|---|
| Qwen4-35B-A3B bf16/FP8 (H100) | 80,28 |
| Spinf int4 (esta copia, tabla fp8) | 79,99 |
| Spinf int4 con tabla n-gram en bf16 | 79,89 |
| Copia pública GPTQ todo-int4 | 77,04 |

Está a menos de un punto del FP8 en nueve conjuntos y por delante en cinco; los dos conjuntos que acusan el int4 en expertos son FPB (-2,6) y RAGTruth (-2,3).

Rendimiento de inferencia medido en una RTX 4090: unas 21,7k tokens/s en prompts de decisión con spinf-serve (unas 48k tokens/s con prefijos compartidos, 1,5x la tasa de cálculo de vLLM en la misma tarjeta) y unas 21-23k tokens/s de prompt en vLLM con caché de prefijos.

## Requisitos de hardware

- Disco: unos 45 GB en total (24 GB de transformer y 20,5 GB de tabla n-gram).
- VRAM: el transformer (24 GB) cabe en una única GPU de 24 GB; la tabla n-gram de 20,5 GB se mantiene en RAM del host (fijada).
- GPU recomendada: RTX 4090 de 24 GB para el transformer; el proceso de cuantización se hizo en una H100 que también sirvió de referencia para medir el bf16/FP8.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4` o build con soporte Qwen4; `--max-model-len 12288 --max-num-seqs 16 --max-num-batched-tokens 1024 --gpu-memory-utilization 0.98`) y spinf-serve 0.1.9 o superior (`pip install "spinf-serve[server]"`, `spinf-serve serve spinf/qwen4-35b-a3b-int4 --token-budget 8192 --no-media`). No se indican otros motores.
- Latencia y throughput: ~21-23k tokens/s de prompt en vLLM con caché de prefijos sobre RTX 4090; ~21,7k tokens/s con spinf-serve y ~48k tokens/s con prefijos compartidos. No se dan cifras de generación en tokens/s.

## Comparativa con modelos similares

| Modelo | Formato y cuantización | Calidad media (11 conjuntos) | Huella | Licencia |
|---|---|---|---|---|
| Spinf/qwen4-35b-a3b-int4 | GPTQ int4 en expertos, int8 denso, fp8 n-gram | 79,99 | ~45 GB en disco; transformer en 24 GB VRAM | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (original) | bf16/FP8 | 80,28 | 111 GB en bf16 | Apache 2.0 |
| Copia pública GPTQ todo-int4 (no identificada) | int4 inclusivo en atención y experto compartido | 77,04 | No disponible | No disponible |

No se dispone de datos sobre otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los dos conjuntos penalizados por el int4 en expertos son FPB (-2,6 frente a FP8) y RAGTruth (-2,3); en tareas basadas en fidelidad al contexto o probabilidad de falso positivo conviene validar la pérdida frente al modelo original.
- El modelo tiene dos lecturas distintas (dentro y fuera del marco de chat) que producen log-probabilidades diferentes para las mismas opciones; hay que fijar explícitamente `scoring.frame` (`auto`, `chat` o `none`) para evitar resultados no comparables. En spinf-serve 0.1.6 y 0.1.7 hubo cambios y errores en el manejo del marco (en 0.1.7 los tokens especiales se tokenizaban como texto); se recomienda 0.1.9 o superior.
- El 1,4 % de las matrices de expertos recurrió a round-to-nearest por falta de tokens de calibración, lo que puede degradar ligeramente el enrutado en dominios muy alejados de los prompts de calibración.
- La calidad de la tabla n-gram en fp8 es indistinguible de bf16 dentro del ruido, pero todos los benchmarks citados son de decisión y de la firma de parcialidad del autor del repo; no hay validación independiente disponible.
- No se dispone de lista de idiomas soportados ni de análisis de sesgos; el uso multilingüe solo está respaldado por Belebele.
- Licencia Apache 2.0 con atribución de las modificaciones y lectura de log-probabilidades: los nombres "Qwen4" y derivados son marcas de sus propietarios y no implican endoso.
- No se menciona soporte de tool calling ni de agentes; si el caso de uso lo exige, debe verificarse antes de la puesta en producción.
- La torre de visión se sirve en bf16, pero spinf-serve desactiva el procesamiento de medios con `--no-media`; para tareas imagen-texto hay que usar vLLM o habilitar medios en spinf-serve.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Spinf/qwen4-35b-a3b-int4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio spinf-serve: https://github.com/spinfinc/spinf-serve
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Documentación de calidad y mediciones citada por el autor: `docs/QWEN4.md` en el repositorio de spinf-serve
