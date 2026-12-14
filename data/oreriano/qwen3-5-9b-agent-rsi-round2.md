# oreriano/qwen3.5-9b-agent-rsi-round2

## Resumen

Qwen3.5-9b-agent-rsi-round2 es un checkpoint experimental de tipo image-text-to-text publicado por el usuario oreriano en Hugging Face. Se trata de la segunda iteración de un experimento de "recursive self-improvement" (RSI) sobre un modelo Qwen3.5-9B, en el que el propio modelo, actuando como agente de codificación, genera trayectorias que se utilizan para afinarlo mediante LoRA. El modelo resultante se distribuye como pesos fusionados en BF16, listos para inferencia, junto con un harness de agente denominado H2.

El modelo resuelve un problema muy concreto: explorar si un agente de código puede mejorar sus propias capacidades resolviendo tareas de tipo SWE-bench y reentrenándose con las trayectorias exitosas. Los pesos completos suman 9.409.813.744 parámetros (aproximadamente 9,4 mil millones) y el repositorio ocupa 18,9 GB, lo que es coherente con un checkpoint BF16 sin cuantizar.

Es relevante ahora porque documenta un ciclo completo de auto-mejora con métricas agregadas publicadas: 243 tareas superadas de 400 en SWE-bench Verified durante la fase de adaptación, con 45 ganancias y 25 regresiones frente a la ronda anterior. No obstante, el propio autor advierte que estos resultados miden adaptación, no rendimiento en held-out, y no aíslan la contribución de cada componente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), multimodal image-text-to-text; el checkpoint omite 15 tensores auxiliares MTP del export original de Qwen |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card; el checkpoint se distribuye en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (seis shards en la raíz del repositorio), BF16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal con pipeline image-text-to-text. Sobre la ronda 1 (modelo A) se aplica un ajuste LoRA de rango 4 y alpha 8 durante dos épocas y 50 pasos de optimizador, y el resultado se fusiona en los pesos base en BF16. El snapshot de entrenamiento cubre 98 tareas de evolución y 466 acciones: 153 acciones procedentes de reinicios exitosos del profesor en 17 tareas fallidas y 313 acciones de 81 trayectorias exitosas del estudiante. Solo se supervisa la última acción del asistente y la actualización usa ponderación balanceada por tarea.

La innovación principal no está en la arquitectura sino en el bucle de entrenamiento: el modelo actúa como agente de codificación (con el harness H2, extensión del H1) que edita ficheros y ejecuta comandos, y sus trayectorias se reciclan para el siguiente ciclo de ajuste. H2 aporta retroalimentación durante la edición y la verificación. El repositorio incluye un runtime Pi 1.4.0 empaquetado (Linux x86-64) y scripts de lanzamiento, pero no incluye el entorno ni el grader de SWE-bench.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Agente de codificación: edición de ficheros y ejecución de comandos a través del harness H2 y del runtime Pi.
- Resolución de tareas de tipo issue-to-patch sobre repositorios (estilo SWE-bench).
- Tool calling implícito vía el harness de agente (ejecución de comandos, edición de ficheros).
- Razonamiento multi-paso dentro de un bucle de agente con verificación.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Investigación en auto-mejora recursiva: servir como punto de partida reproducible para experimentos RSI, ya que el repositorio incluye `provenance.json`, `evaluation_summary.json` y `files.sha256` para auditar linaje e integridad.
- Agente de resolución de issues en repositorios: lanzar `run_agent.py` con un checkout y un fichero de issue para generar una trayectoria de parche; adecuado porque el modelo fue ajustado precisamente sobre tareas SWE-bench Verified.
- Evaluación comparativa de harnesses: comparar H1 frente a H2 sobre el mismo checkpoint para medir el efecto del feedback durante edición y verificación.
- Generación de trayectorias de entrenamiento: usar el agente para producir datos de imitación (última acción supervisada) que alimenten la siguiente ronda de LoRA.
- Automatización de tareas de mantenimiento de código en pipelines internos: el agente puede editar ficheros y ejecutar comandos en un workspace aislado, integrándose como paso de un CI que abre parches para revisión humana.
- Estudio de regresiones en ajuste fino: analizar las 25 regresiones documentadas frente a la ronda 1 para caracterizar qué tipos de tareas degrada el reciclado de trayectorias.
- Despliegue experimental en servidor compatible con Qwen3.5: servir el checkpoint bajo el nombre `Qwen/Qwen3.5-9B` con un servidor de inferencia compatible y consumirlo vía API OpenAI en `http://127.0.0.1:8000/v1`.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre las 400 tareas de SWE-bench Verified usadas para la adaptación (no held-out):

| Sistema | Tareas superadas | Fallidas | Desconocidas |
|---|---|---|---|
| B + H2 (ronda 2) | 243 | 146 | 11 |
| A + H1 (ronda 1, sobre 383 tareas con resultado conocido en ambos) | 221 | no disponible | no disponible |
| B + H2 (sobre las mismas 383 tareas) | 241 | no disponible | no disponible |

Comparativa directa sobre las 383 tareas con resultado conocido en ambos sistemas: 45 ganancias y 25 regresiones de B+H2 frente a A+H1. El autor indica explícitamente que estos resultados miden adaptación, no establecen rendimiento en held-out y no aíslan la contribución de cada componente. Las otras 100 tareas quedaron excluidas de esta actualización y evaluación. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda 24 GB o más.
- Cuantización: no se documentan tipos de cuantización en la model card; sería necesario convertir a GGUF/AWQ/GPTQ por cuenta propia.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 ajustado; GPUs consumer de 16 GB requerirían cuantización no oficial.
- Cabe en consumer GPU: sí en RTX 4090 (24 GB) en BF16 con margen limitado; en GPUs de 16 GB solo mediante cuantización no documentada.
- Opciones de despliegue: servidor de inferencia compatible con Qwen3.5 bajo el nombre `Qwen/Qwen3.5-9B`; el harness se ejecuta con `python harness/run_agent.py` y el runtime Pi 1.4.0 empaquetado para Linux x86-64. No se mencionan vLLM, llama.cpp, Ollama ni TGI de forma explícita.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oreriano/qwen3.5-9b-agent-rsi-round2 | 9,41 B | no disponible | Agente de código con RSI, multimodal | Apache-2.0 | Hugging Face, 0 descargas |
| oreriano/qwen3.5-9b-agent-rsi-round1 | no disponible | no disponible | Ronda previa del mismo experimento | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (upstream) | ~9 B | no disponible | Modelo base multimodal | Apache-2.0 | Hugging Face (referenciado en la model card) |

No se dispone de datos de benchmarks comparables con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint marcado como `experimental-checkpoint`: no es un modelo de producción.
- Los resultados de SWE-bench corresponden a las tareas usadas para la adaptación, no a un conjunto held-out; el autor lo advierte explícitamente.
- No se aísla la contribución del modelo frente a la del harness H2, por lo que las cifras no son atribuibles solo a los pesos.
- Se documentan 25 regresiones frente a la ronda anterior, lo que indica degradación en algunos tipos de tarea.
- El repositorio no incluye el entorno ni el grader de SWE-bench, así que la reproducción completa de la evaluación no es directa.
- El checkpoint omite 15 tensores auxiliares MTP del export original de Qwen, lo que puede afectar a funcionalidades que dependan de decodificación especulativa multitoken.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero esperables en un modelo de 9 B ajustado con LoRA sobre un dataset pequeño (466 acciones).
- Idiomas soportados no declarados; no se garantiza cobertura multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero el runtime Pi usa licencia MIT y las dependencias empaquetadas conservan sus licencias respectivas; conviene revisarlas antes de redistribuir.
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round2
- Ronda 1 (modelo base): https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round1
- Repositorio de Pi: https://github.com/earendil-works/pi
- Model card upstream de Qwen: docs/UPSTREAM_MODEL_CARD.md (dentro del repositorio)
- Metadatos de linaje: provenance.json (dentro del repositorio)
- Resultados agregados: evaluation_summary.json (dentro del repositorio)
- Checksums: files.sha256 (dentro del repositorio)
