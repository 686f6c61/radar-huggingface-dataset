# X-LawJapan/xlaw-jp-4b

## Resumen

XLaw-JP-4B es un modelo de lenguaje especializado en derecho japones, desarrollado por X-LawJapan y publicado el 24 de diciembre de 2026. Se trata de un ajuste fino (destilacion) del modelo base Qwen/Qwen3.5-4B, orientado a responder consultas legales en japones con apoyo de recuperacion de normativa y jurisprudencia. Su propuesta principal es ofrecer un modelo de 4,66 mil millones de parametros que cabe en un portatil (unos 2,8 GB en cuantizacion Q4_K_M) y que, con recuperacion de fuentes, alcanza una media que supera la seccion de respuesta multiple del examen de abogacia japones (司法試験, formato 短答式) en convocatorias 2024-2026, tres examenes excluidos de todo entrenamiento.

El modelo conserva la disposicion vision-lenguaje del Qwen3.5-4B original, aunque la torre de vision no se ha evaluado y debe servirse como modelo de texto. La licencia es Apache 2.0 y el repositorio incluye pesos en bf16 (unos 9 GB) junto con artefactos de trazabilidad del entrenamiento (MANIFEST.json, SHA256SUMS y configuraciones). Su relevancia ahora radica en que demuestra que un modelo de 4B destilado de un 27B puede acercarse al rendimiento de su profesor en tareas legales japonesas con recuperacion aumentada, reduciendo drasticamente los requisitos de hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5-4B), con torre de vision heredada del modelo base (no evaluada) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | Se recomienda max_model_len >= 16k; entorno de servido ejemplo con 20.480 tokens (-c 20480); ventana nativa del modelo base no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 disponibles en repositorio separado; pesos bf16 sin cuantizar en el repositorio principal |
| Idiomas soportados | japones (ja) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16); GGUF en X-LawJapan/xlaw-jp-4b-GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y mantiene su disposicion de vision-lenguaje: la torre de vision esta sin modificar y no se evaluo, por lo que el modelo debe servirse como texto puro (por ejemplo, con `--language-model-only` en vLLM). La especializacion se logro mediante destilacion en dos rondas con LoRA bf16 de rango 64 y 2 epocas a partir de XLaw-JP-27B. La primera ronda uso respuestas verificadas del modelo de 27B a preguntas de abogacia de 2019-2023, preguntas y respuestas sobre normativa con contexto recuperado escritas por el 27B, y revisiones de contratos, en total unos 18.000 ejemplos. La segunda ronda incorporo las respuestas correctas mas cortas generadas por el propio modelo de 4B sobre las preguntas de 2019-2023, mas 1.000 ejemplos de la primera ronda.

Se excluyeron del entrenamiento los examenes de 2024-2026, los items de 行政書士, 弁理士 y 宅建 de 2024-25, los conjuntos COLIEE, JBE-QA y LawQA, y las clausulas de test de OI-Contract. Se probaron dos metodos descartados: promediar los pesos de las rondas 1 y 2 (mejor con recuperacion estandar, peor con la recuperacion ampliada) y destilacion on-policy a partir de las distribuciones de tokens del 27B (las respuestas tendian a cortarse antes de la respuesta final). Las fuentes gubernamentales (Ministerio de Justicia, Oficina de Patentes, e-Gov y otras) se usaron bajo la licencia PDL 1.0 con atribucion y transformacion. No se menciona RLHF ni DPO en la informacion disponible; no hay datos publicados del numero de tokens de entrenamiento del modelo base ni del proceso completo.

## Capacidades

- Generacion de texto en japones y respuesta a preguntas de derecho japones (normativa, jurisprudencia, contratos).
- Razonamiento juridico con contexto recuperado: el modelo se diseno para recibir articulos de ley y resumenes de sentencias en el prompt (unos 2,5-3k caracteres por pregunta funciona mejor).
- Resolucion de preguntas de examen de abogacia japonesa (司法試験 短答式) y de examenes profesionales relacionados (宅建, 行政書士, 弁理士).
- Redaccion y revision de contratos, aunque con rendimiento limitado (ver seccion de limitaciones).
- Multilingue limitado: la model card indica que el japones es el idioma soportado; el rendimiento en chino o ingles queda truncado en la documentacion disponible.
- Hereda la torre de vision del modelo base, aunque no se ha evaluado ni se recomienda su uso.
- Modo de pensamiento (etiquetas think) disponible pero desactivado por defecto; la documentacion recomienda mantenerlo apagado en hardware de borde.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y plantilla de chat propia de Qwen.

## Casos de uso

- Atencion al ciudadano sobre derecho japones: el modelo gestiona consultas en japones sobre articulos de ley y jurisprudencia con recuperacion previa (unos 2,5-3k caracteres de contexto relevante por consulta), ofreciendo respuestas con referencias normativas que un profesional debe validar.
- Preparacion de examenes de abogacia: con recuperacion de estatutos y casos, el modelo supera la nota de corte de la seccion 短答式 en las convocatorias 2024-2026 en promedio de cuatro ejecuciones, lo que lo hace util como herramienta de estudio y simulacion de preguntas.
- Asistencia a la redaccion y revision de contratos: genera borradores y senala clausulas; los resultados medidos en OI-Contract Draft (0,613 de puntuacion por fila) y Review (0,170 de recall) lo sitúan como apoyo inicial que requiere revision humana.
- Despliegue en portatil para usuarios legales: al ocupar unos 2,8 GB en Q4_K_M, cabe en un portatil y se ejecuta con llama.cpp u Ollama, lo que permite consultas legales sin conexion ni cuota de API.
- Servicio de API propio o construido sobre el: el modelo es compatible con endpoints OpenAI y con el servido de vLLM, de modo que puede integrarse en un backend que añada su propia capa de recuperacion de normativa actualizada.
- Automatizacion de respuestas de primer nivel en despachos o departamentos legales: el modelo filtra consultas frecuentes con fuentes normativas citadas y deriva a un profesional las que requieren juicio o matices.
- Simulacion de preguntas de examenes 宅建 y 行政書士: los resultados publicados (32,8/29,0 sobre 50 y 0,641 de precision) lo hacen util como herramienta de practica, siempre con validacion de las respuestas correctas.

## Benchmarks y rendimiento

Examen de abogacia (司法試験 短答式), puntos sobre 175; media de cuatro ejecuciones con 8.192 tokens nuevos; examenes 2024-2026 excluidos del entrenamiento. Las notas de corte son 93 (2024), 81 (2025) y 99 (2026).

| Recuperacion | Modelo | 2024 | 2025 | 2026 |
|---|---|---|---|---|
| ampliada (aprox. 1,7x) | **XLaw-JP-4B** | **96,8** | **97,0** | **109,5** |
| ampliada (aprox. 1,7x) | XLaw-JP-4B Q4_K_M (GGUF, llama.cpp) | 85,0 | 95,8 | 99,0 |
| ampliada (aprox. 1,7x) | XLaw-JP-4B Q8_0 (GGUF, llama.cpp, 2 ejec.) | 86,0 | 92,0 | 93,5 |
| estandar | XLaw-JP-4B | 84,5 | 90,3 | 99,8 |
| estandar | Qwen3.5-4B sin ajustar | 68,3 | 73,8 | 69,0 |
| estandar | XLaw-JP-27B (1 ejec.) | 115 | – | 116 |

Otros benchmarks (recuperacion estandar, mismos prompts para todos):

| Benchmark | XLaw-JP-4B | Qwen3.5-4B sin ajustar | XLaw-JP-27B |
|---|---|---|---|
| 宅建 2024 / 2025, puntos /50 | **32,8 / 29,0** | 30,8 / 27,3 | aprueba |
| 行政書士 2024-25, precision | **0,641** | 0,606 | aprueba |
| 弁理士 短答 2024-25, precision | **0,342** | 0,329 | 0,473 |
| LawQA-JP, precision | **0,720** | 0,707 | 0,818 |
| JBE-QA, precision | **0,765** | 0,682 | MCC 0,537 |
| OI-Contract Draft, puntuacion por fila (1 ejec.) | **0,613** | 0,573 | 0,769 |
| OI-Contract Review, recall de checklist (1 ejec.) | **0,170** | 0,126 | 0,220 |

Notas de la model card: las filas GGUF se sirvieron con `llama-server` de llama.cpp con los mismos parametros de muestreo; el modelo sin cuantizar bajo llama.cpp obtuvo 86,5 en 2024 (2 ejecuciones), por lo que la diferencia con las filas de vLLM procede del stack de servido y no de la cuantizacion, y Q4_K_M no pierde practicamente nada frente a Q8_0. El modo de pensamiento esta desactivado; activarlo mejoro la nota de 2026 pero empeoro la de 2025 y alargo las respuestas unas 1,7 veces, por lo que no se recomienda en hardware de borde. JBE-QA se nutre de examenes pasados, incluidos los de 2019-2023 presentes en los datos de entrenamiento, por lo que su puntuacion puede estar inflada.

## Requisitos de hardware

- VRAM estimada: unos 2,8 GB en Q4_K_M (pesos), aproximadamente 9 GB en bf16 sin cuantizar; el requisito de decodificacion con `max_model_len >= 16k` y hasta 8.192 tokens nuevos exige margen adicional de KV cache.
- GPU recomendadas: no se indican GPU concretas en la informacion disponible. Por tamano, el modelo en bf16 cabe previsiblemente en A100 de 40/80 GB, H100 o RTX 4090 de 24 GB; en cuantizacion Q4_K_M puede ejecutarse en portatiles y, por tanto, en GPU de consumo.
- Cabe en GPU de consumo: si, en cuantizacion Q4_K_M (2,8 GB), segun la propia model card ("runs on a laptop").
- Opciones de despliegue: vLLM (con `language_model_only=True` y `max_model_len=16384`), llama.cpp con `llama-server -hf X-LawJapan/xlaw-jp-4b-GGUF:Q4_K_M --jinja -c 20480`, Ollama (`ollama run hf.co/X-LawJapan/xlaw-jp-4b-GGUF:Q4_K_M`), y API alojada en `https://api.x-law.jp/v1` con modelo `xlaw-jp-4b`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Parametros de decodificacion recomendados: thinking off, temperature 0,7, top-p 0,8, top-k 20, min-p 0, presence penalty 1,5, hasta 8.192 tokens nuevos. La decodificacion greedy entra en bucle en respuestas largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (examen 2024 / 2026, recuperacion estandar) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XLaw-JP-4B | 4,66 B | >= 16k recomendado | 84,5 / 99,8 | Apache 2.0 | Hugging Face (safetensors y GGUF) y API alojada |
| Qwen3.5-4B sin ajustar | 4 B (base) | no disponible | 68,3 / 69,0 | Apache 2.0 (heredada) | Hugging Face |
| XLaw-JP-27B | aprox. 27 B (segun nombre) | no disponible | 115 / 116 (1 ejec.) | no disponible en la informacion proporcionada | Hugging Face |

El modelo de 4B mejora al base Qwen3.5-4B en todos los benchmarks publicados, en especial en el examen de abogacia (+16,2 puntos en 2024 y +30,8 en 2026 con recuperacion estandar) y en JBE-QA (0,765 frente a 0,682). Frente al 27B del mismo autor, el 4B queda por debajo en casi todas las metricas, especialmente en 弁理士 (0,342 frente a 0,473) y en la redaccion de contratos (0,613 frente a 0,769), pero con una reduccion de tamano de aproximadamente 7 veces en cuantizacion Q4_K_M.

## Limitaciones y advertencias

- No es asesoramiento legal: la model card advierte de que las salidas deben revisarse por un profesional cualificado.
- Claramente inferior a XLaw-JP-27B, sobre todo en derecho de patentes (弁理士) y redaccion de contratos; puede citar articulos o sentencias de forma incorrecta.
- En preguntas dificiles, aproximadamente el 5% de las respuestas superan los 8.192 tokens sin llegar a una respuesta final.
- La recuperacion es determinante: los resultados mejoran sustancialmente con unos 2,5-3k caracteres de articulos y resumenes de sentencias en el prompt; sin ella el rendimiento cae hacia el del modelo base.
- La evaluacion publicada usa el repositorio XLaw-Bench >= 0.1.1 con `--rag5 --rag-size large`; otras configuraciones de recuperacion pueden dar resultados distintos.
- JBE-QA puede estar inflado porque incluye preguntas de examenes pasados cuyas respuestas estan en los datos de entrenamiento.
- Los resultados bajo llama.cpp difieren de los de vLLM (86,5 frente a 96,8 en 2024) por el stack de servido, no por la cuantizacion.
- La decodificacion greedy genera bucles en respuestas largas; hay que usar muestreo con los parametros recomendados.
- El modo de pensamiento (etiquetas think) esta desactivado por defecto y, activado, alarga las respuestas unas 1,7 veces con resultados mixtos; no se recomienda en hardware de borde.
- La torre de vision esta presente pero no se ha evaluado; el modelo debe servirse como texto.
- Idioma limitado al japones; el rendimiento en chino o ingles queda truncado en la informacion disponible pero no se documenta.
- Licencia Apache 2.0: permite uso comercial, pero las fuentes gubernamentales usadas requieren atribucion (PDL 1.0) y la responsabilidad de revisar las salidas en produccion es del operador.

## Enlaces

- Repositorio principal: https://huggingface.co/X-LawJapan/xlaw-jp-4b
- GGUF (llama.cpp / Ollama): https://huggingface.co/X-LawJapan/xlaw-jp-4b-GGUF
- Modelo mayor de la misma familia: https://huggingface.co/X-LawJapan/xlaw-jp-27b
- Conjunto de evaluacion: https://huggingface.co/datasets/X-LawJapan/xlaw-bench
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Servicio web y API: https://x-law.jp/ (API compatible con OpenAI en `https://api.x-law.jp/v1`, modelo `xlaw-jp-4b`)
