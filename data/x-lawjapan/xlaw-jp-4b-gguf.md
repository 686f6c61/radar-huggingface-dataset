# X-LawJapan/xlaw-jp-4b-GGUF

## Resumen

XLaw-JP-4B GGUF es la distribucion cuantizada en formato GGUF de XLaw-JP-4B, un modelo de lenguaje de 4.326 millones de parametros especializado en derecho japones, publicado por X-LawJapan (X-Law LLC). Deriva de Qwen3.5-4B, destilado a su vez desde el modelo mayor XLaw-JP-27B, y esta orientado a tareas de consulta, razonamiento y redaccion sobre normativa japonesa.

El modelo se distribuye en dos cuantizaciones (Q4_K_M y Q8_0) pensadas para ejecutarse en llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF, lo que lo hace desplegable en hardware de consumo. Su relevancia actual radica en que ofrece un asistente legal especializado y de codigo abierto bajo licencia Apache 2.0, con resultados publicados en el examen de abogacia japones (司法試験 短答式) sobre los examenes de 2024, 2025 y 2026, que quedaron fuera de los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-4B (modelo base X-LawJapan/xlaw-jp-4b, destilado de XLaw-JP-27B) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 20.480 tokens segun el ejemplo de llama-server (`-c 20480`); no se especifica el maximo oficial |
| Tipos de cuantizacion | Q4_K_M (2,8 GB) y Q8_0 (4,6 GB) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Qwen3.5-4B, un transformer denso de aproximadamente 4.300 millones de parametros. XLaw-JP-4B es el resultado de una destilacion de XLaw-JP-27B (el modelo principal de la familia) sobre la base de Qwen3.5-4B, seguida de un ajuste fino supervisado y de la conversion a GGUF mediante `convert_hf_to_gguf.py` y `llama-quantize` de llama.cpp. No se proporcionan en la informacion disponible datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF o DPO.

Se recomienda decodificacion con el modo de razonamiento desactivado (`enable_thinking: false` segun la model card, es decir, etiquetas think desactivadas), temperature 0.7, top-p 0.8, top-k 20, min-p 0 y presence penalty 1.5, con hasta 8.192 tokens generados. El modelo esta disenado para trabajar con contexto recuperado en el prompt (RAG): el autor recomienda insertar articulos legislativos y resumenes de sentencias antepuestos a la pregunta, aproximadamente 2.500-3.000 caracteres por consulta.

## Capacidades

- Generacion de texto y respuesta conversacional en japones.
- Razonamiento y analisis juridico sobre normativa y jurisprudencia japonesa cuando recibe el texto legal en el prompt.
- Resolucion de preguntas tipo examen de abogacia (司法試験 短答式), validada en los examenes de 2024, 2025 y 2026.
- Modo de razonamiento configurable (desactivado por defecto en la decodificacion recomendada).
- Compatible con endpoints OpenAI y con runtimes GGUF (llama.cpp, Ollama, LM Studio).
- No consta soporte de tool calling, agentes, vision, audio ni otros idiomas distintos del japones.

## Casos de uso

- Asistencia en despachos de abogacia japoneses: el modelo responde preguntas sobre articulos legislativos y sentencias cuando el documento relevante se inyecta en el prompt, reduciendo el tiempo de busqueda documental.
- Elaboracion de borradores de dictamenes y resumenes juridicos: a partir de la norma recuperada, redacta explicaciones en japones con citas a articulos, siempre con revision de un profesional.
- Herramientas de estudio para aspirantes al examen de abogacia japonés: genera explicaciones y preguntas tipo examen con feedback sobre los examenes de practica.
- Sistemas de atencion en primera linea para consultas legales administrativas: responde preguntas frecuentes sobre tramites y obligaciones legales con contexto legal precargado.
- Integracion en pipelines RAG juridicos: su tamano de 4,6 GB en Q8_0 permite desplegarlo junto a un motor de recuperacion en la misma GPU, sirviendo respuestas sobre base documental.
- Entornos con recursos limitados o sin conexion: la cuantizacion Q4_K_M (2,8 GB) permite ejecutar el modelo en un portatil o estacion de trabajo con GPU de consumo, adecuado para escenarios de privacidad donde los datos legales no pueden salir de la organizacion.
- Como base para fine-tuning adicional en subdominios legales especificos (laboral, societario, fiscal) gracias a su licencia Apache 2.0 y a su tamano manejable.

## Benchmarks y rendimiento

Resultados publicados por el autor en el examen de abogacia japones (司法試験 短答式), puntuacion sobre 175, media de cuatro ejecuciones (dos en Q8_0), con contexto recuperado. Los examenes de 2024-2026 quedaron excluidos de todo entrenamiento.

| Modelo / runtime | 2024 (aprobado 93) | 2025 (aprobado 81) | 2026 (aprobado 99) |
|---|---|---|---|
| XLaw-JP-4B bf16, vLLM | 96,8 | 97,0 | 109,5 |
| Q4_K_M, llama.cpp | 85,0 | 95,8 | 99,0 |
| Q8_0, llama.cpp | 86,0 | 92,0 | 93,5 |

El modelo sin cuantizar servido por llama.cpp obtuvo 86,5 en 2024 (media de dos ejecuciones), lo que segun el autor indica que la diferencia frente a la fila de vLLM proviene del runtime y no de la cuantizacion. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB para Q4_K_M (2,8 GB de pesos) y 5-6 GB para Q8_0 (4,6 GB de pesos), incluyendo cache KV segun contexto.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM para Q8_0, y con 4 GB o mas para Q4_K_M; en servidores, A100, H100 o L4 permiten alto throughput mediante vLLM.
- Cabe en GPU de consumo: si, en RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070/4080/4090 y similares; en GPUs de 8 GB se recomienda Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server -hf X-LawJapan/xlaw-jp-4b-GGUF:Q4_K_M --jinja -c 20480`), Ollama (`ollama run hf.co/X-LawJapan/xlaw-jp-4b-GGUF:Q4_K_M`), LM Studio; para el modelo sin cuantizar, vLLM.
- Latencia y throughput: no disponibles numericamente; el autor indica que llama.cpp obtiene puntuaciones inferiores a vLLM en el mismo modelo base, sugiriendo mayor calidad de servicio con vLLM en el formato bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XLaw-JP-4B GGUF (Q4_K_M) | 4.326 M | hasta 20.480 en el ejemplo del autor | Derecho japones | Apache 2.0 | Hugging Face (GGUF) |
| XLaw-JP-27B | no disponible | no disponible | Derecho japones | no disponible | Hugging Face |
| Qwen3.5-4B | ~4.000 M | no disponible | Proposito general, multilingue | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de XLaw-JP-27B ni de modelos legales japoneses comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es exclusivamente en japones; no se garantiza calidad en castellano ni otros idiomas.
- Riesgo de alucinacion en citas legales: el autor advierte que sin el texto de la ley en el prompt el modelo responde de memoria y cita articulos con menor fiabilidad; se recomienda inyectar la norma relevante (2,5-3k caracteres) y verificar las citas.
- No constituye asesoramiento legal: la model card exige que las salidas sean revisadas por un profesional cualificado.
- Riesgo de sesgos o desactualizacion normativa: no se documenta la fecha de corte de los datos de entrenamiento ni cobertura de reformas posteriores.
- El rendimiento depende significativamente del runtime: en llama.cpp las puntuaciones del examen son inferiores a vLLM en el modelo sin cuantizar.
- La cuantizacion Q8_0 no ofrece mejoras medibles frente a Q4_K_M en las pruebas del autor, por lo que Q8_0 solo aporta coste adicional de memoria.
- Descargas y likes registrados: 0 en el momento de la consulta; el modelo es muy reciente (creado el 2026-12-24) y su adopcion no esta contrastada.
- El repositorio GGUF ocupa 7,4 GB; verificar espacio de disco antes de la descarga.

## Enlaces

- Repositorio GGUF: https://huggingface.co/X-LawJapan/xlaw-jp-4b-GGUF
- Modelo base: https://huggingface.co/X-LawJapan/xlaw-jp-4b
- Modelo principal de la familia: https://huggingface.co/X-LawJapan/xlaw-jp-27b
- Modelo Qwen de origen: https://huggingface.co/Qwen/Qwen3.5-4B
- API alojada y sitio del proyecto: https://x-law.jp/
- API compatible con OpenAI: https://api.x-law.jp/v1 (modelo `xlaw-jp-4b`)
