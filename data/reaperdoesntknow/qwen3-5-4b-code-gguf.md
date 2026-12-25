# reaperdoesntknow/qwen3.5-4B-Code-GGUF

## Resumen
`reaperdoesntknow/qwen3.5-4B-Code-GGUF` es una conversión a formato GGUF de un supuesto lanzamiento Qwen3.5 4B orientado a código, publicada por el usuario reaperdoesntknow y destinada a runtime de llama.cpp compatible con Qwen3.5. El repositorio ofrece tres cuantizaciones del modelo de lenguaje (Q4_0, Q4_K_M y Q8_0) más un proyector multimodal BF16 (`Qwen3.5-4B.BF16-mmproj.gguf`), lo que sugiere una arquitectura condicional texto+visión identificada en su `config.json` como `Qwen3_5ForConditionalGeneration`.

La relevancia principal es práctica: facilita la ejecución local de una variante multimodal de 4B parámetros en equipos de consumo sin necesidad de Transformers. Sin embargo, el propio autor advierte que el repositorio no documenta la revisión exacta de checkpoint origen, ni la herramienta o versión de cuantización, ni una licencia declarada en metadatos. Los pesos completos registrados por el Hub suman 4.326.350.848 parámetros y el repositorio ocupa 10,7 GB.

No existen resultados de benchmarks, evaluación de calidad entre cuantizaciones, documentación de datos de entrenamiento ni evaluación de seguridad publicados en la model card. Conviene tratar este export como material de experimentación local y verificar los términos del modelo fuente antes de usarlo en producción o redistribuirlo.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` con componentes de texto y visión (según `config.json` del repo) |
| Parámetros totales | 4.326.350.848 (metadatos del Hub en pesos completos) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_0, Q4_K_M, Q8_0 para el modelo de lenguaje; proyector multimodal BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors del modelo fuente no incluidos en este repo) |

## Arquitectura y entrenamiento
El `config.json` incluido en el repositorio identifica una arquitectura `Qwen3_5ForConditionalGeneration` con componentes separados de texto y visión. La configuración textual declara `bfloat16`, dato que no describe la precisión de almacenamiento de los ficheros GGUF cuantizados. El export incluye un proyector multimodal (`Qwen3.5-4B.BF16-mmproj.gguf`) que actúa como adaptador visión-lenguaje para entradas de imagen en runtimes multimodales de llama.cpp (`mtmd`); el proyector no sustituye al modelo principal.

No se documentan en la model card datos de entrenamiento, número de tokens, composición del dataset, metodología de alineación (RLHF, DPO u otras) ni innovaciones arquitectónicas internas más allá de la identificación de la clase `Qwen3_5ForConditionalGeneration`. Tampoco se publica la revisión exacta del checkpoint fuente, el comando de conversión ni la versión de Unsloth o de la herramienta de cuantización empleada, por lo que no puede afirmarse una correspondencia exacta con el repositorio relacionado `Qwen3.5-4B-Coder`.

## Capacidades
- Generación de texto conversacional en formato chat, con soporte declarado para `--jinja` en llama-cli y llama-mtmd-cli.
- Procesamiento multimodal de imagen entrada emparejando el fichero principal con el proyector BF16 (`mmproj`) en runtimes llama.cpp que soporten Qwen3.5 y `mtmd`.
- Uso en aplicaciones endpoints-compatible según los tags del repositorio.
- Orientación a tareas de código indicada por el nombre (`Code`), si bien no se ha publicado evaluación que la respalde.
- Soporte de tool calling, agentes, razonamiento multi-paso o thinking mode: no disponible en la documentación.
- Idiomas soportados: no disponible.

## Casos de uso
- Asistentes de programación en local: el modelo puede cargarse en llama.cpp para autocompletar y revisar código en el propio equipo del desarrollador, siempre con revisión humana de la salida antes de ejecutarla.
- Prototipado multimodal de escritorio: emparejando el fichero Q4_K_M con el proyector BF16 se puede montar una demo local de pregunta-respuesta sobre capturas o diagramas mediante `llama-mtmd-cli`, sin depender de servicios en la nube.
- Integración en herramientas tipo IDE: usando el tag `endpoints_compatible`, el modelo puede exponerse detrás de un servidor compatible con OpenAI para plugins experimentales de asistencia al código.
- Evaluación comparativa de cuantizaciones: el repositorio publica Q4_0, Q4_K_M y Q8_0, lo que permite al investigador medir el impacto de cada cuantización en tareas concretas en su propio hardware antes de fijar una configuración.
- Investigación reproductiva de exports GGUF: útil como caso de estudio sobre cadenas de conversión desde Transformers a GGUF y sobre cómo los metadatos incompletos afectan a la trazabilidad de modelos derivados.
- Despliegue educativo con recursos limitados: al estar en 4B parámetros y en formato GGUF, puede usarse en aulas y talleres para mostrar inferencia local y multimodal sin GPU dedicada.
- Filtrado o generación asistida de fragmentos de código en pipelines internos no críticos: solo con validación posterior obligatoria, dado que no hay benchmarks publicados que acrediten calidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia (sin mediciones oficiales del autor; estimaciones orientativas según los 4.326.350.848 parámetros de pesos completos y el peso de los ficheros en un repo de 10,7 GB con tres cuantizaciones más proyector): Q4_0 y Q4_K_M deben caber en GPUs de consumo con 8-12 GB, Q8_0 en el entorno de 8-12 GB de VRAM adicionales respecto a Q4_K_M; el proyector BF16 añade overhead mínimo.
- GPUs recomendadas: tarjetas con al menos 8 GB de VRAM para Q4_K_M y 12-16 GB para Q8_0 son el rango habitual para modelos de 4B en GGUF; GPUs de datacenter (A100, H100) permiten servir varias réplicas o cuantizar en Q8_0 sin presión de memoria.
- Compatibilidad con GPU de consumo: RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090 son candidatas razonables para las tres cuantizaciones; tarjetas con 6-8 GB solo deberían usar Q4_0 o Q4_K_M si el autor del modelo empaqueta los multiplexores adecuados.
- Opciones de despliegue: llama.cpp (recomendado en la model card), `llama-cli`, `llama-mtmd-cli` con `--jinja`, servidor `llama-server` para endpoints compatibles; otras herramientas (vLLM, Ollama, TGI) no están confirmadas en la documentación y dependen de que la versión del runtime soporte Qwen3.5.
- Latencia y throughput: no disponible; el autor no documenta pruebas de rendimiento ni requisitos de memoria verificados.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `reaperdoesntknow/qwen3.5-4B-Code-GGUF` | 4.326.350.848 (pesos completos) | no disponible | no disponible | no disponible | GGUF en HF, 6.179 descargas |
| `reaperdoesntknow/Qwen3.5-4B-Coder` | no disponible | no disponible | no disponible | no disponible | Repo Transformers relacionado |
| Qwen3.5 4B oficial | no disponible en la información | no disponible | no disponible | no disponible | Referenciado indirectamente como origen probable, no confirmado |

## Limitaciones y advertencias
- Metadatos de licencia y de modelo base ausentes en el GGUF: no se puede asumir una licencia concreta; antes de redistribuir o comercializar el export hay que consultar los términos del modelo fuente.
- No se declara la revisión exacta del checkpoint transformado ni el comando o versión de la herramienta de cuantización, por lo que la trazabilidad frente al Qwen3.5-4B-Coder u otros modelos Qwen3.5 no puede afirmarse.
- No hay auditores de tensores ni comparativas entre Q4_0, Q4_K_M y Q8_0: las etiquetas de cuantización son simples nombres de fichero.
- No existen benchmarks publicados ni evaluación de calidad de código o rendimiento multimodal; el sufijo `Code` no garantiza capacidad de programación superior.
- Riesgo de alucinación y de código con errores o vulnerabilidades: el autor recomienda revisar y probar la salida antes de ejecutarla y no exponer secretos ni sistemas productivos.
- La cuantización puede alterar el comportamiento: se debe validar el fichero y runtime concretos antes de fijar una configuración.
- Soporte de tool calling, agentes y thinking mode no está documentado y depende de la versión de llama.cpp empleada.
- El proyector BF16 no sustituye al modelo principal: los ficheros multimodal no funcionan de forma aislada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF
- Ficheros del repositorio: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF/tree/main
- Repositorio Transformers relacionado: https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Coder
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación multimodal de llama.cpp (`mtmd`): https://github.com/ggml-org/llama.cpp/tree/master/tools/mtmd
- Unsloth: https://github.com/unslothai/unsloth
