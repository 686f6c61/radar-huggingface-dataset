# Zishan-Shao/FableKV

## Resumen

FableKV es un repositorio de investigación publicado por Zishan-Shao que acompaña a un conjunto de experimentos sobre compresión y gestión de la caché KV (KV-cache) en agentes basados en modelos de lenguaje. No es un modelo base nuevo, sino un snapshot reproducible de evidencia mecanística, código, traces y parámetros de proyección entrenados sobre el modelo Qwen/Qwen3-8B. El foco está en analizar cuándo la información almacenada en la KV-cache es realmente necesaria para el razonamiento posterior de un agente y cómo puede comprimirse sin degradar tareas de tipo SWE-bench o BFCL.

El repositorio incluye nueve conjuntos de parámetros de proyección (tres semillas para FableKV, TraceKV Fixed y Palu), cada uno de aproximadamente 151 MB, que retienen el 49,31 % del rank original sobre el backbone Qwen3-8B. Además, contiene traces de agentes, tokens preparados, lecturas de intervención por borrado, resultados de benchmarks y scripts de verificación y restauración. Su relevancia actual radica en que aborda un cuello de botella práctico de los sistemas agénticos: el coste de memoria y de atención de mantener contextos largos en la KV-cache durante tareas multi-paso.

La licencia del repositorio no está declarada en la información disponible, y el modelo base Qwen3-8B se descarga por separado (aproximadamente 16 GB en BF16) mediante un revision fijo. El repositorio en sí ocupa 4,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Qwen/Qwen3-8B) con proyecciones de compresión de KV-cache |
| Parametros totales | No disponible para el modelo base (Qwen3-8B: 8B); las proyecciones añaden ~151 MB por conjunto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | zh, en |
| Licencia | No disponible |
| Formato de pesos | safetensors (proyecciones); Qwen3-8B en BF16 descargado aparte |
| Modelo base | Qwen/Qwen3-8B |
| Rank retenido | 49,31 % |
| Semillas | 314, 315, 316 |

## Arquitectura y entrenamiento

FableKV no introduce una arquitectura de red nueva, sino que opera sobre el backbone Qwen3-8B (transformer denso de 8 mil millones de parámetros) mediante proyecciones de compresión de la caché KV. El repositorio entrena tres variantes —FableKV, TraceKV Fixed y Palu— con tres semillas cada una (314, 315, 316), reteniendo el 49,31 % del rank de las representaciones KV originales. Cada conjunto de proyecciones pesa aproximadamente 151 MB y se carga directamente con el script `benchmarks/run.py --fit`.

El entrenamiento y la evaluación se organizan en torno a experimentos de "borrado" (deletion replay) sobre traces de agentes: se eliminan selectivamente entradas de la KV-cache y se mide el efecto sobre la probabilidad de las respuestas posteriores (NLL). Los datos incluyen traces originales y ampliados de SWE, tokens preparados, entradas y salidas online de BFCL, lecturas de intervención por borrado y dos workloads adicionales de agentes reales. El repositorio documenta un total de 801 tareas, 2.488 checkpoints y 5.033 pares emparejados. También incluye una implementación de Importance Transfer validada en BFCL online, con 29/168 frente a 28/168 del AgentKV original, diferencia cuyo intervalo de confianza incluye el cero.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3-8B (no se documentan capacidades adicionales específicas del proyecto).
- Compresión de KV-cache para agentes multi-paso, con retención del 49,31 % del rank.
- Soporte de análisis mecanístico: borrado selectivo de entradas KV y medición de su impacto en la NLL de continuaciones.
- Evaluación reproducible en tareas de agentes: SWE (trazas de resolución de issues) y BFCL (llamadas a funciones).
- Importance Transfer para priorizar qué entradas de la KV-cache conservar.
- Idiomas: chino (zh) e inglés (en).
- Capacidad multilingüe limitada a los dos idiomas declarados.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido más allá de lo que aporta Qwen3-8B.

## Casos de uso

- Investigación en compresión de KV-cache: el repositorio permite reproducir los experimentos de borrado y medir cuánta información de la KV-cache es realmente necesaria para tareas de agentes, usando los 801 casos y 5.033 pares emparejados ya preparados.
- Evaluación de agentes en SWE-bench: los traces de SWE incluidos permiten analizar cómo la compresión de KV afecta a la resolución de issues, aunque el propio autor advierte de que la NLL offline no equivale a la tasa de finalización en SWE-bench.
- Benchmark de function calling (BFCL): los scripts `run_bfcl.py` ejecutan splits de BFCL online con el AgentKV original y con las variantes FableKV, lo que sirve para comparar la precisión de llamadas a funciones bajo compresión.
- Validación de Importance Transfer en producción experimental: el conjunto de 168 preguntas de留出 permite comprobar si la transferencia de importancia mejora el rendimiento frente al AgentKV base (29/168 vs 28/168).
- Replicación de experimentos con reproducibilidad estricta: los scripts `verify.py` y `restore.py` permiten restaurar traces, tokens y lecturas desde archivos tar.gz y verificar hashes SHA-256, útil para equipos que necesitan reproducir resultados en máquinas distintas.
- Análisis de workloads reales de agentes: el directorio `workloads/` contiene traces de uso real que permiten estudiar patrones de acceso a la KV-cache en producción y diseñar políticas de compresión.
- Estudio de geometría y query en la KV-cache: los experimentos `motivation/past_usage/` y `motivation/mechanism_expansion/` permiten investigar cómo la geometría de las representaciones afecta a la necesidad futura de entradas cacheadas.

## Benchmarks y rendimiento

Los únicos resultados numéricos publicados en la información disponible son los de Importance Transfer en el conjunto fijo de 168 preguntas de BFCL:

| Metodo | Resultado en 168 preguntas |
|---|---|
| Importance Transfer | 29/168 |
| AgentKV original | 28/168 |

El autor indica explícitamente que la diferencia entre ambos intervalos incluye el cero y que no se ha demostrado una mejora estable. No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia, el backbone Qwen3-8B en BF16 requiere aproximadamente 16 GB de pesos, más la memoria de la KV-cache y del runtime.
- GPU recomendadas: no disponible. El repositorio no especifica GPU objetivo; los scripts aceptan un parámetro `--gpu` para seleccionar dispositivo.
- Cabe en GPU de consumo: no disponible. Con el backbone en BF16 (16 GB) sería necesario al menos una GPU con 24 GB para inferencia básica, pero no se confirma en la documentación.
- Opciones de despliegue: el repositorio usa Transformers (5.x para replay, 4.x para BFCL online) y entornos virtuales separados (`replay` y `online`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Entorno recomendado: Python 3.11 sobre Linux; para solo descargar y revisar evidencia no se necesita GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FableKV (sobre Qwen3-8B) | 8B (base) + proyecciones ~151 MB | No disponible | Compresión de KV-cache para agentes | No disponible | Hugging Face (Zishan-Shao/FableKV) |
| AgentKV (original) | 8B (base) | No disponible | Baseline de gestión de KV-cache | No disponible | Incluido en el repo como baseline |
| TraceKV Fixed | 8B (base) + proyecciones ~151 MB | No disponible | Variante de compresión de KV-cache | No disponible | Incluido en el repo |
| Palu | 8B (base) + proyecciones ~151 MB | No disponible | Variante de compresión de KV-cache | No disponible | Incluido en el repo |

No se dispone de comparativas con modelos de la misma categoría fuera del propio repositorio (por ejemplo, otros métodos de compresión de KV-cache como H2O, SnapKV o StreamingLLM) en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada, por lo que no se puede confirmar el uso comercial del repositorio ni de las proyecciones.
- El autor advierte de que la NLL offline no equivale a la tasa de finalización en SWE-bench: los resultados de borrado no deben interpretarse como rendimiento de tarea final.
- La mejora de Importance Transfer (29/168 frente a 28/168) no es estadísticamente significativa: el intervalo de confianza incluye el cero.
- El repositorio es un snapshot de investigación con marcas de experimentos fallidos, incompletos e inválidos; no es un artefacto listo para producción.
- Los pesos de Qwen3-8B (aproximadamente 16 GB en BF16) no se incluyen y deben descargarse por separado con un revision fijo.
- No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K), lo que limita la comparación con otros modelos.
- Los idiomas soportados se limitan a chino e inglés.
- El repositorio no especifica requisitos de hardware ni latencia, por lo que la planificación de despliegue requiere pruebas propias.
- Los directorios históricos `motivation` y `motivations` no se han renombrado por dependencias de hashes y código original, lo que puede dificultar la navegación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Zishan-Shao/FableKV
- Proyecciones Qwen3-8B (openseeker-r36352-v1): https://huggingface.co/Zishan-Shao/FableKV/tree/main/models/Qwen3-8B/openseeker-r36352-v1
- README de carga y evaluación: https://huggingface.co/Zishan-Shao/FableKV/blob/main/models/Qwen3-8B/openseeker-r36352-v1/README.md
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
