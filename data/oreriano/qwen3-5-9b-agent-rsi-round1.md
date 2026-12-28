# oreriano/qwen3.5-9b-agent-rsi-round1

## Resumen

qwen3.5-9b-agent-rsi-round1 es un checkpoint experimental de Qwen3.5-9B publicado por el usuario oreriano en Hugging Face, concebido como archivo de investigación de un framework de mejora recursiva de agentes (RSI, recursive self-improvement). El modelo resulta de un ajuste fino supervisado del modelo base Qwen/Qwen3.5-9B con 70 ejemplos procedentes de 7 tareas de evolución, 13.935 tokens supervisados, LoRA de rango 4 y alpha 8 durante dos épocas y cuatro pasos de optimizador. Los pesos son un merge completo del adaptador, no un adaptador LoRA aislado, y pesan 9.409.813.744 parámetros.

Su relevancia es metodológica: forma parte de una serie de rondas (0 a 3) que emparejan un checkpoint de modelo (M0, A, B, C) con un arnés de agente (H0, H1, H2, H3) distribuido por separado en el repositorio oreriano/agent-rsi-harnesses. La ronda 1 se presenta con el emparejamiento A + H1 y una comparación interna, con el mismo arnés, de 42 tareas: M0+H1 obtuvo 17/42 y A+H1 obtuvo 24/42. Los resultados posteriores de evolution400 se describen en la propia model card como comparativas de adaptación o históricas, no como resultados independientes de un conjunto de retención, y no se reclama ninguna mejora final sobre un conjunto protegido de 100 tareas.

Aunque la pipeline declarada es image-text-to-text y el modelo conserva capacidad multimodal heredada del base, todos los experimentos reportados son de agente de código en modo solo texto. Es, por tanto, un checkpoint de archivo para reproducir experimentos concretos, con requisitos de versión (revisión model-round1) y de runtime bien especificados en la documentación del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (familia qwen3_5), ajustado con LoRA rango 4 / alpha 8 y fusionado en los pesos |
| Parametros totales | 9.409.813.744 (metadatos del Hub) |
| Parametros activos | No es MoE (no disponible arquitectura MoE) |
| Longitud de contexto | 131.072 tokens (configuracion de servicio descrita por el autor) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos safetensors sin cuantizar; repo de 18,9 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con licencias de terceros para componentes separados) |
| Formato de pesos | safetensors (libreria transformers); verificables con files.sha256 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3.5-9B multimodal, cuya arquitectura base es un transformer con soporte de imagen y texto en la pipeline declarada. El proceso de entrenamiento descrito en la model card es muy acotado: 70 ejemplos extraidos de 7 tareas de evolución, 13.935 tokens supervisados, LoRA de rango 4 con alpha 8, dos épocas y cuatro pasos de optimizador. A partir de esos datos se generó un merge de pesos completos que constituye el checkpoint A de la ronda 1. El checkpoint original tenia 15 tensores auxiliares MTP (multi-token prediction, por sus siglas en inglés) que no se incluyen en esta exportación de entrenamiento; el autor indica que el checkpoint A archivado se conserva byte a byte sin reconstruir esos tensores. Es un detalle relevante para quien espere decodificación especulativa nativa basada en MTP: los tensores correspondientes no están presentes.

La configuración de servicio capturada por el autor para los experimentos de agente solo texto es: nombre de modelo servido `Qwen/Qwen3.5-9B`, contexto 131.072, 32.768 tokens máximos nuevos, modo de razonamiento alto ("thinking high"), temperatura 1,0, top_p 0,95 y presence_penalty 1,5. El perfil se ejecutó con SGLang, parser de razonamiento de Qwen3, parser de herramientas qwen3_coder y backend de atención Triton; el tensor parallelism dependía del hardware asignado. La instalación del runtime de inferencia es independiente del modelo archivado y del runtime Pi.

## Capacidades

- Agente de código en entorno SWE-bench Verified, ejecutando tareas de resolución de incidencias sobre repositorios.
- Razonamiento en modo alto ("thinking") mediante etiquetas think, con parser específico de Qwen3 en SGLang.
- Soporte de tool calling / function calling con parser qwen3_coder.
- Capacidad multimodal heredada del base Qwen3.5-9B en la pipeline image-text-to-text (no evaluada en los experimentos reportados).
- Flujos de agente de varios pasos coordinados por un arnés externo (Pi Harness H1), distribuido aparte con checksums propios.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Reproducción de experimentos de mejora recursiva de agentes: el checkpoint se empareja con la revisión `model-round1` y el arnés H1 (revisión `31ff986eabd8e623d069eccd370e8188177664ff`) para reproducir la comparación interna de 42 tareas, verificando los pesos con `sha256sum -c files.sha256`.
- Investigación en arneses de agente para SWE-bench: permite aislar el efecto del componente de modelo (A frente a M0) manteniendo constante el arnés H1, lo que resulta útil para estudiar qué parte de la mejora proviene del ajuste fino y cuál del diseño del arnés.
- Auditoría de metodología en RSI: el repositorio incluye `provenance.json` y `agent.json` con checksums y versiones, lo que facilita revisiones de trazabilidad de pesos, arnés y extensión Pi por separado.
- Evaluación de configuraciones de servicio para agentes de código: la configuración capturada (SGLang, 131.072 de contexto, top_p 0,95, presence_penalty 1,5, modo thinking alto) sirve como punto de partida reproducible para experimentos de inferencia con modelos Qwen3.5 de 9B.
- Estudio de acoplamiento modelo-arnés: al existir cuatro rondas emparejadas (M0+H0, A+H1, B+H2, C+H3) y una comparación posterior en evolution400, se pueden analizar cambios de rendimiento entre rondas como series históricas, con la cautela de que no son conjuntos de retención independientes.
- Base para experimentación secundaria con tool calling: el parser qwen3_coder y la capacidad multimodal del Qwen3.5-9B permiten probar flujos de agente que combinen llamadas a herramientas y entradas de imagen, aunque tales combinaciones no están validadas por los experimentos del autor.

## Benchmarks y rendimiento

La model card solo reporta una comparación interna no pública sobre 42 tareas de SWE-bench Verified con el mismo arnés H1:

| Benchmark | Comparación | Resultado |
|---|---|---|
| SWE-bench Verified (42 tareas, comparación interna con H1) | M0 + H1 | 17/42 |
| SWE-bench Verified (42 tareas, comparación interna con H1) | A + H1 (este checkpoint) | 24/42 |

No se han publicado resultados de benchmarks independientes (MMLU, HumanEval, GSM8K u otros) ni resultados sobre el conjunto protegido de 100 tareas. Los resultados de evolution400 son comparativas de adaptación o históricas según el propio autor, y diez resultados completos de full400 constan como desconocidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 9.409.813.744 parámetros en safetensors sin cuantizar, el repositorio ocupa 18,9 GB, lo que requiere al menos ese orden de magnitud de memoria para cargar los pesos en precisión de almacenamiento, más memoria para contextos largos y caché KV.
- GPU recomendadas: no disponibles en la información proporcionada. El autor indica que el tensor parallelism dependía del hardware asignado en SGLang, sin especificar modelos concretos.
- Cabe en GPU de consumo: no disponible. No se documenta ejecución en GPUs de consumo ni cuantizaciones GGUF o de 4/8 bits.
- Opciones de despliegue: perfil capturado con SGLang (parser de razonamiento Qwen3, parser de herramientas qwen3_coder, backend de atención Triton) y compatibilidad con runtimes de inferencia compatibles con Qwen3.5. También puede cargarse con transformers dado que la librería declarada es transformers y el formato es safetensors. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento reportado | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-9B (base) | 9.409.813.744 (según metadatos del checkpoint derivado; no se publica cifra exacta del base por separado) | no disponible en la información proporcionada | no disponible en la información proporcionada | no disponible | Hugging Face, referencia del autor como modelo base |
| oreriano/qwen3.5-9b-agent-rsi-round1 (este) | 9.409.813.744 | 131.072 | Apache 2.0 | 24/42 en comparación interna de 42 tareas con H1 | Hugging Face, revisión model-round1 |
| oreriano/qwen3.5-9b-agent-rsi-round0 (M0) | no disponible | no disponible | Apache 2.0 (según el patrón del proyecto) | 17/42 en la misma comparación interna de 42 tareas con H1 | Hugging Face, revisión model-round0 |
| oreriano/qwen3.5-9b-agent-rsi-round2 / round3 (B y C) | no disponible | no disponible | Apache 2.0 (según el patrón del proyecto) | no disponible en la información proporcionada | Hugging Face, revisiones model-round2 y model-round3 |

No se dispone de comparativas con modelos externos de la misma categoría (agentes de código de unos 9B parámetros) en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de archivo para investigación, no un modelo listo para producción: la propia model card lo etiqueta como experimental-checkpoint y lo describe como archivo específico de ronda.
- Entrenamiento muy reducido: 70 ejemplos, 7 tareas y cuatro pasos de optimizador; el ajuste fino tiene un alcance muy limitado y sus efectos se documentan solo en la comparación interna de 42 tareas.
- Ausencia de tensores MTP: faltan 15 tensores auxiliares de predicción multipaso respecto al checkpoint original, lo que puede afectar a optimizaciones de decodificación que dependan de ellos.
- Evaluación no independiente: los resultados de evolution400 son comparativas de adaptación o históricas según el autor; no se reclama ninguna ganancia sobre conjuntos de retención protegidos y diez resultados de full400 siguen sin conocerse.
- Acoplamiento fuerte a un arnés específico: el rendimiento reportado corresponde a la pareja A + H1; usar el modelo con otro arnés o configuración de servicio no está validado.
- Trazabilidad parcial de los trazos históricos: el autor indica que el binario de Node y las dependencias históricas de Pi 1.4.0 no fueron atestados de forma independiente, aunque los pesos y la extensión H1 sí se verifican contra los manifiestos del experimento.
- Idiomas, cuantizaciones y sesgos: no hay información disponible sobre idiomas soportados, sesgos conocidos ni riesgo de alucinación medido.
- Licencia Apache 2.0 para los pesos, pero el runtime Pi distribuido aparte conserva sus propios avisos de licencias de terceros; cualquier uso comercial debe revisar esos avisos de forma separada.
- Requisitos de runtime fijados a versiones concretas (revisión model-round1, revisión 31ff986 der arnés): usar otras revisiones puede invalidar la reproducibilidad de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round1
- Revisión del checkpoint de ronda 1: https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round1/tree/model-round1
- Release combinada original: https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round1/tree/bf0692f7b1197aa4bec10e14a28dce8adbf5cb4b
- Repositorio de arneses: https://huggingface.co/oreriano/agent-rsi-harnesses
- Guía del arnés H1: https://huggingface.co/oreriano/agent-rsi-harnesses/blob/main/swe-bench-verified/round-1/README.md
- Ficheros del arnés H1: https://huggingface.co/oreriano/agent-rsi-harnesses/tree/main/swe-bench-verified/round-1
- Extensión H1.mjs: https://huggingface.co/oreriano/agent-rsi-harnesses/resolve/main/swe-bench-verified/round-1/harness/H1.mjs
- Checkpoint de ronda 0 (M0): https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round0/tree/model-round0
- Checkpoint de ronda 2 (B): https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round2/tree/model-round2
- Checkpoint de ronda 3 (C): https://huggingface.co/oreriano/qwen3.5-9b-agent-rsi-round3/tree/model-round3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
