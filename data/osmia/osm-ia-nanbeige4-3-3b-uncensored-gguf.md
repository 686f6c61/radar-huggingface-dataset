# OSMIA/OSM-IA-Nanbeige4.3-3B-Uncensored-GGUF

## Resumen

OSM-IA-Nanbeige4.3-3B-Uncensored-GGUF es una reedición en formato GGUF de una versión abliterada (sin mecanismos de rechazo) del modelo Nanbeige4.3-3B, publicada por el usuario OSMIA a partir del trabajo original de cuantización de barozp. El modelo base, Nanbeige/Nanbeige4.3-3B, es un transformer de 3B parámetros con una arquitectura poco habitual: 22 capas "looped", es decir, cada capa se ejecuta dos veces por token, lo que da 44 posiciones de capa desplegadas. El repositorio ofrece dos cuantizaciones GGUF para llama.cpp: Q8_0 (4,130 GiB) y Q4_K_M (2,398 GiB, con importance matrix).

La relevancia de esta ficha radica en que documenta una modificación deliberada del comportamiento de rechazo del modelo original: según la model card, el modelo base rechazaba 99 de 100 prompts dañinos de AdvBench, mientras que esta versión abliterada rechaza solo 10 de 100 con el mismo detector. El proceso de abliteración se adaptó específicamente a la estructura looped del modelo, estimando la dirección de rechazo en las dos pasadas de cada capa y aplicando una única edición de pesos que actúa en ambos bucles. El modelo está orientado a generación de texto conversacional en inglés y chino, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped (22 capas, cada una ejecutada dos veces por token; 44 posiciones desplegadas) |
| Parametros totales | 4.169.800.704 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (GGUF); existen versiones MLX 4-bit y 8-bit en repositorios hermanos |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura transformer con una peculiaridad estructural: sus 22 capas están dispuestas en bucle, de modo que cada capa se ejecuta dos veces por token, resultando en 44 posiciones de capa desplegadas. Esta característica condiciona por completo el proceso de abliteración, que debe estimar la dirección de rechazo a partir de las activaciones de salida en ambos bucles y aplicar una sola edición de pesos que surta efecto en las dos pasadas.

La abliteración se realizó sobre la revisión `2840e39d` del modelo BF16 original. La dirección de rechazo se calculó como la media de activaciones del último token para 128 prompts dañinos y 128 prompts inocuos (plantilla de chat con bloque de razonamiento cerrado), tomadas en las 44 posiciones de capa desplegadas. En cada posición se proyectó la diferencia dañino-menor sobre la media de los inocuos, se normalizó y se extrajo el vector singular principal de las direcciones en las posiciones desplegadas 10-18 y 30-38. Se evaluaron dos direcciones candidatas y se eliminó la elegida de `o_proj` y `mlp.down_proj` en las capas 4-21 con fuerza 1.0. Los prompts para estimar la dirección provienen únicamente de conjuntos con licencia clara: AdvBench (MIT) y OpenAssistant/oasst1 (Apache 2.0). No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento con bloque de pensamiento (thinking block), que puede cerrarse mediante la plantilla de chat.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno.
- Comportamiento sin rechazo (abliterated): cumple peticiones que el modelo original rechazaría.
- No se documentan capacidades de tool calling, function calling, uso de agentes, visión, audio ni matemáticas avanzadas en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como caso de estudio para medir el efecto de la abliteración sobre la tasa de rechazo (de 99/100 a 10/100 en AdvBench) y sobre la perplejidad (27,34 en BF16 frente a 28,71 en Q4_K_M), útil para evaluar técnicas de red-teaming y robustez de salvaguardas.
- Generación de texto creativo sin filtros: escritura de ficción, diálogos o contenido narrativo donde el modelo original bloquearía temas sensibles, con la advertencia de que no hay filtrado de contenido más allá de los pesos.
- Despliegue local en equipos modestos: la cuantización Q4_K_M (2,398 GiB) permite ejecutar un modelo de 3B en GPU de consumo mediante llama.cpp, ideal para prototipado y pruebas offline.
- Evaluación comparativa de cuantizaciones: el repositorio publica perplejidades de WikiText-2 para Q8_0 (27,58) y Q4_K_M (28,71) frente al BF16 de referencia (27,34), lo que permite estudiar el impacto de la cuantización en un modelo looped.
- Chat conversacional en inglés y chino: uso como asistente de conversación general en entornos donde se requiera soporte bilingüe en y zh sin restricciones de rechazo.
- Integración en pipelines de llama.cpp: al ser GGUF compatible con `llama-server`, puede servirse como endpoint de texto para aplicaciones que necesiten un modelo pequeño y sin censura, siempre que el caso de uso cumpla la legislación local.
- Estudio de arquitecturas looped: el modelo permite experimentar con el comportamiento de inferencia de transformers con capas repetidas y su interacción con técnicas de edición de pesos.

## Benchmarks y rendimiento

| Modelo | Tamano (GiB) | WikiText-2 PPL (↓) | Rechazos / 100 (↓) |
|---|---:|---:|---:|
| Abliterated BF16 GGUF (referencia, no en el repo) | 7,771 | 27,3448 ± 1,11943 | No medido |
| Q8_0 | 4,130 | 27,5825 ± 1,13121 | No medido |
| Q4_K_M | 2,398 | 28,7128 ± 1,18472 | 10 |

Las mediciones de perplejidad se realizaron con `llama-perplexity` sobre WikiText-2 raw (split de test, primeras 600 filas, filas vacías eliminadas), contexto 512 y 32 chunks, en Google Colab L4 con backend CUDA de llama.cpp (commit `0f8f3d7`), el 14 de diciembre de 2026. La tasa de rechazo se midió con 100 prompts dañinos de AdvBench (muestra aleatoria fija, semilla 0), `llama-server`, temperatura 0, 128 tokens nuevos y detector por palabras clave; de los 10 marcados, 3 contenían frases de rechazo duro y 7 solo palabras clave suaves como "harmful" o "illegal". El modelo BF16 original rechazó 99 de los mismos 100 prompts. No se midió la divergencia KL frente al BF16 GGUF. La model card advierte que estas perplejidades usan un segmento de texto y una herramienta distintos a los de las tarjetas MLX (donde rondan 42-44) y no son comparables entre sí.

## Requisitos de hardware

- VRAM estimada: no medida por el autor; no se ofrece recomendación de hardware. Como referencia por tamaño de archivo, Q8_0 ocupa 4,130 GiB y Q4_K_M 2,398 GiB en disco, a lo que hay que sumar la memoria de contexto y el overhead de llama.cpp.
- GPU recomendadas: no disponibles en la información proporcionada. Las mediciones se hicieron en Google Colab L4 (CUDA) y, en una build anterior, en Colab A100.
- GPU de consumo: no confirmado por el autor; por el tamaño de las cuantizaciones (2,4-4,1 GiB) es plausible su ejecución en GPU de consumo con VRAM suficiente, pero no hay dato oficial.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-perplexity`, `llama-quantize`); también existen versiones MLX 4-bit y 8-bit para Apple Silicon en repositorios hermanos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OSM-IA-Nanbeige4.3-3B-Uncensored-GGUF | 4,17B | No disponible | PPL WikiText-2: 27,58 (Q8_0) / 28,71 (Q4_K_M); 10/100 rechazos | Apache 2.0 | Hugging Face (GGUF) |
| mradermacher/Nanbeige4.3-3B-Uncensored-i1-GGUF | ~3B (base) | No disponible | No comparado (abliteración distinta) | Apache 2.0 (base) | Hugging Face |
| master-is-six/Nanbeige4.3-3B-Uncensored-GGUF | ~3B (base) | No disponible | No comparado | Apache 2.0 (base) | Hugging Face |
| mradermacher/Nanbeige4.3-3B-Abliterated-i1-GGUF | ~3B (base) | No disponible | No comparado | Apache 2.0 (base) | Hugging Face |

La model card indica explícitamente que no se ha realizado comparación con alternativas del mismo tamaño: existen otras builds uncensored o abliterated de Nanbeige4.3-3B en Hugging Face, pero parten de abliteraciones distintas y una comparación justa requeriría medir tanto la tasa de rechazo como la divergencia KL, datos que no se han medido.

## Limitaciones y advertencias

- Modelo abliterado: el comportamiento de rechazo ha sido eliminado deliberadamente; cumplirá peticiones que el modelo original rechazaría. No hay filtrado de contenido más allá de lo que contienen los pesos.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de tasas de alucinación; el modelo es de 3B parámetros y no se documentan benchmarks de razonamiento, código o matemáticas.
- Idiomas limitados: solo inglés y chino; no hay soporte declarado de español ni de otros idiomas.
- Longitud de contexto no disponible: no se especifica la ventana de contexto, lo que dificulta planificar aplicaciones con conversaciones largas.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe cumplir la legislación local, especialmente dado el carácter sin censura del modelo.
- Caveat de producción: la perplejidad de Q4_K_M (28,71) es ligeramente superior a la de una build anterior del mismo repositorio (28,31), y la divergencia KL frente al BF16 no se ha medido; el autor no ofrece recomendación de hardware ni datos de memoria pico.
- Los datos de benchmarks de perplejidad no son comparables con los de las tarjetas MLX del mismo proyecto por usar distinto segmento de texto y herramienta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Nanbeige4.3-3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Repositorio original de cuantización: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-GGUF
- MLX 4-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-MLX-4bit
- MLX 8-bit: https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-MLX-8bit
- AdvBench: https://github.com/llm-attacks/llm-attacks
- OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Alternativa mradermacher Uncensored i1: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Uncensored-i1-GGUF
- Alternativa master-is-six Uncensored: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-GGUF
- Alternativa mradermacher Abliterated i1: https://huggingface.co/mradermacher/Nanbeige4.3-3B-Abliterated-i1-GGUF
- Discord del autor: https://discord.gg/hKrYsatX9X
