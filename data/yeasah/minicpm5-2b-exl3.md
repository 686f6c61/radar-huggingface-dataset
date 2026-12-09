# yeasah/MiniCPM5-2B-exl3

## Resumen

MiniCPM5-2B-exl3 es una colección de cuantizaciones EXL3 del modelo MiniCPM5-2B de OpenBMB, publicadas por el usuario yeasah. No se trata de un modelo entrenado desde cero, sino de una serie de conversiones con precisión reducida (entre 3,00 y 6,00 bits por peso) que permiten ejecutar el modelo base en hardware de gama baja, incluyendo GPUs de consumo y dispositivos edge. El modelo base es un transformer de aproximadamente 2.000 millones de parámetros, orientado a generación de texto, contexto largo, tool calling y despliegue on-device, con licencia Apache 2.0.

La relevancia de esta publicación reside en su metodología de cuantización: en lugar de aplicar bits uniformes, asigna bits por tensor según la sensibilidad medida del modelo en sus propias respuestas, y calibra sobre datos representativos del uso real (documentos, salidas de herramientas, código y diffs) en lugar de texto web genérico. Además, el autor documenta métricas de degradación (KLD, perplejidad y retención de hechos) para cada nivel de compresión, lo que facilita elegir el compromiso entre tamaño y fidelidad.

El repositorio ocupa 15,0 GB en total porque aloja todas las revisiones de bitrate, pero cada revisión individual pesa entre 0,98 GiB (3,00 bpw) y 1,73 GiB (6,00 bpw). El modelo solo soporta inglés y chino según su model card, y está pensado para inferencia con exllamav3 o vLLM mediante el plugin vllm-exl3-plugin.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base MiniCPM5-2B; familia MiniCPM5, compatible con llama) |
| Parametros totales | Aproximadamente 2.000 millones (modelo base; no se detalla la cifra exacta en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el tag long-context sugiere contexto extendido, sin cifra concreta) |
| Tipos de cuantizacion | EXL3 con 3,00, 3,50, 4,00, 5,00 y 6,00 bits por peso (BPW), asignacion por tensor y calibracion amplia |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (compatible con exllamav3 y vLLM via vllm-exl3-plugin); no es safetensors ni GGUF estandar |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-2B es un transformer de aproximadamente 2.000 millones de parámetros desarrollado por OpenBMB. La model card de esta cuantizacion no detalla la arquitectura interna del modelo base (número de capas, dimensión oculta, mecanismo de atención), por lo que esos datos no están disponibles en la información proporcionada. Los tags indican compatibilidad con la familia llama y capacidades de contexto largo, tool calling y despliegue edge.

El entrenamiento del modelo base, según los datasets referenciados, incluye corpus de preentrenamiento como Ultra-FineWeb, UltraX-Preview y Ultra-FineWeb-L3, datos especializados de matemáticas (UltraData-Math) y código (UltraData-Code), y datos de ajuste supervisado y refuerzo (UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609). Esto sugiere un pipeline con SFT y RL, incluyendo entrenamiento orientado a agentes. La innovación principal de esta publicación es la cuantización: bits asignados por tensor según sensibilidad medida en las propias respuestas del modelo, calibración sobre documentos, código, diffs y salidas de herramientas, y redondeo con LDLQ de dos lados con factor de Fisher del lado de salida (tras YAQA). La tabla de embeddings también está cuantizada, lo que requiere exllamav3 1.6.4 o superior.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y respuesta a preguntas de tipo cerrado (la model card evalúa 871 preguntas factuales).
- Tool calling y function calling, según los tags y los datasets de agentes del modelo base.
- Razonamiento multi-paso y flujos de agente, respaldado por UltraData-SFT-Agent-2609.
- Contexto largo, según el tag long-context (sin cifra concreta disponible).
- Capacidades matemáticas y de código, derivadas de los datasets UltraData-Math y UltraData-Code.
- Despliegue on-device y edge, gracias a los tamaños de 0,98 a 1,73 GiB por revisión.
- No se mencionan capacidades de visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Asistentes locales en portátiles y equipos de sobremesa: con la revisión de 4,00 bpw (1,24 GiB en disco, 1,11 GiB de VRAM en vLLM) el modelo cabe en GPUs de consumo modestas y permite un asistente de texto sin conexión.
- Herramientas de línea de comandos con tool calling: el modelo base está entrenado con datos de agentes y soporta function calling, por lo que puede integrarse en CLIs que invocan APIs o ejecutan comandos de forma estructurada.
- Procesamiento de documentos largos: el tag long-context y la calibración sobre documentos y salidas de herramientas lo hacen adecuado para resumir o extraer información de textos extensos dentro de los límites de contexto del modelo base.
- Generación y revisión de código en entornos con recursos limitados: la calibración incluye código y diffs, y la revisión de 5,00 bpw conserva el 93,4% de los hechos con solo 1,50 GiB en disco.
- Despliegue en dispositivos edge o embebidos: las revisiones de 3,00 y 3,50 bpw ocupan menos de 1,1 GiB y están pensadas para hardware con poca memoria, aceptando una pérdida de fidelidad medible.
- Atención al cliente en inglés o chino: el modelo cubre ambos idiomas y puede gestionar conversaciones multi-turno, aunque el contexto máximo no está documentado en esta ficha.
- Evaluación comparativa de cuantizaciones: los datos de KLD, perplejidad y retención de hechos permiten a un equipo elegir el bitrate óptimo para su presupuesto de VRAM antes de desplegar.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K), pero sí métricas de degradación por cuantización frente al modelo sin cuantizar:

| BPW | Tamano en disco | VRAM (vLLM) | Excess KLD | Delta perplejidad | Hechos conservados | Errores con confianza |
|---|---|---|---|---|---|---|
| 3,00 | 0,98 GiB | 0,85 GiB | 0,0573 | +6,24% | 75,8% | 3,56% |
| 3,50 | 1,09 GiB | 0,97 GiB | 0,0283 | +2,95% | 84,9% | 2,99% |
| 4,00 | 1,24 GiB | 1,11 GiB | 0,0142 | +1,42% | 86,9% | 1,38% |
| 5,00 | 1,50 GiB | 1,34 GiB | 0,0037 | +0,36% | 93,4% | 0,46% |
| 6,00 | 1,73 GiB | 1,57 GiB | 0,0010 | +0,13% | 97,0% | 0,11% |
| Base | 4,69 GiB | No disponible | 0 | 0 | 100% (referencia) | No disponible |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: entre 0,85 GiB (3,00 bpw) y 1,57 GiB (6,00 bpw) con vLLM y el plugin vllm-exl3-plugin; el modelo base sin cuantizar ocupa 4,69 GiB en disco.
- GPU recomendadas: cualquier GPU con al menos 2 GiB de VRAM libre para las revisiones bajas; para producción con contexto largo se recomienda margen adicional para la caché KV, cuyo tamaño no se detalla.
- GPU de consumo: sí, cabe en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria compartida, especialmente en las revisiones de 3,00 a 4,00 bpw.
- Opciones de despliegue: exllamav3 (versión 1.6.4 o superior por la cuantización de embeddings) y vLLM mediante vllm-exl3-plugin. No se menciona soporte para llama.cpp, Ollama ni TGI en esta publicación; para GGUF existe una conversión alternativa de bartowski.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-exl3 (esta ficha) | Aprox. 2B | No disponible | EXL3 3,00-6,00 bpw | Apache 2.0 | Hugging Face, exllamav3, vLLM |
| openbmb/MiniCPM5-2B (base) | Aprox. 2B | No disponible | Sin cuantizar (4,69 GiB) | Apache 2.0 | Hugging Face |
| bartowski/MiniCPM5-2B-GGUF | Aprox. 2B | No disponible | GGUF (Q6_K y otras) | Apache 2.0 | Hugging Face, llama.cpp |

La comparativa se limita a variantes del mismo modelo base porque la información proporcionada no incluye datos de rendimiento de modelos alternativos de otros desarrolladores.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- La cuantización introduce degradación medible: a 3,00 bpw se pierde el 24,2% de los hechos que el modelo base respondería correctamente, con un 3,56% de errores confiados.
- Riesgo de alucinación incrementado en las revisiones bajas: los errores confiados (el modelo afirma algo falso con al menos 70% de probabilidad) crecen a medida que disminuye el bitrate.
- La retención de hechos no se distribuye uniformemente: el modelo conserva mejor lo que sabía con seguridad y pierde más lo que apenas conocía.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base y de los datasets de entrenamiento referenciados.
- Requiere exllamav3 1.6.4 o superior por la cuantización de embeddings; versiones anteriores no son compatibles.
- El contexto máximo real no está documentado en esta ficha, lo que dificulta planificar el tamaño de la caché KV en producción.
- El repositorio completo ocupa 15,0 GB; es necesario descargar solo la revisión del bitrate deseado para evitar un consumo de disco innecesario.
- No se han publicado benchmarks de capacidad estándar, por lo que la evaluación se limita a métricas de fidelidad de cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yeasah/MiniCPM5-2B-exl3
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Commit del modelo base usado: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
- Plugin vLLM para EXL3: https://github.com/yeasah/vllm-exl3-plugin
- Cuantizaciones GGUF alternativas: https://huggingface.co/bartowski/MiniCPM5-2B-GGUF
- Documentación técnica de las cuantizaciones: https://huggingface.co/yeasah/MiniCPM5-2B-exl3/blob/main/TECHNICAL.md
