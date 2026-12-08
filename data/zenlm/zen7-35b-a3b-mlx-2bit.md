# zenlm/zen7-35b-a3b-mlx-2bit

## Resumen

Zen 7 (35B-A3B) es un modelo de lenguaje de tipo mezcla de expertos (MoE) disperso desarrollado por Hanzo AI en colaboración con Zoo Labs Foundation (Zen LM). Se presenta como el modelo insignia de pesos abiertos de la familia Zen y está orientado a razonamiento, codificación agéntica y ejecución de herramientas mediante el protocolo MCP (HIP-0300). La variante documentada aquí es una cuantización MLX de 2 bits, empaquetada en safetensors y pensada para ejecución local en hardware Apple Silicon.

El modelo combina una arquitectura híbrida de 40 capas que alterna atención lineal Gated DeltaNet con atención completa dispersa (QSA), sobre una estructura de «Hyper-Connection» de cuatro flujos, e incorpora una recurrencia interna de tres pasadas entre las capas 12 y 27. Declara 35B parámetros totales con aproximadamente 3B activos por token, aunque el recuento real de safetensors asciende a 55.518.000.128 parámetros, discrepancia que conviene tener en cuenta.

La relevancia de esta ficha radica en que combina un contexto agéntico nativo (soporte de tool calling y de 19 herramientas MCP canónicas) con una huella de memoria reducida gracias a la cuantización de 2 bits, lo que permite desplegarlo en equipos de consumo con memoria unificada. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso híbrido: 40 capas (3:1 Gated DeltaNet linear attention + QSA sparse full attention), Hyper-Connection de 4 flujos, recurrencia de 3 pasadas en capas L12..L27 |
| Parametros totales | 35B declarados por el autor; 55.518.000.128 según safetensors |
| Parametros activos | ~3B (256 expertos enrutados, top-8 routing + experto compartido denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (esta variante MLX); existe variante MLX 4-bit y GGUF en la familia |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento

Zen 7 emplea una arquitectura MoE dispersa con 256 expertos enrutados y enrutamiento top-8, complementada por un experto compartido denso. El cuerpo del modelo consta de 40 capas híbridas que combinan atención lineal Gated DeltaNet con atención completa dispersa QSA en una proporción 3:1, montadas sobre una vía de Hyper-Connection de cuatro flujos. Además, incorpora un mecanismo de recurrencia interna de tres pasadas aplicado a las capas 12 a 27, materializado en el fichero `zen7_loop_weights.safetensors` y configurable mediante `config.json["zen7_loop"]`.

El autor indica que las capacidades de identidad, alineamiento (con un ajuste denominado `zen7_align` orientado a reducir sobrerrechazos en tareas técnicas y de seguridad benignas) y soporte de herramientas están integradas directamente en los pesos, sin adaptadores externos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Tampoco se detalla el proceso de cuantización a 2 bits más allá del resultado empaquetado.

Entre las innovaciones técnicas declaradas destacan la decodificación especulativa por difusión de bloques DFlash 2, la atención dispersa latente (LSA) y kernels Metal optimizados mediante DSL en el motor propietario `hanzo-engine`.

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte de modo de razonamiento interno (etiquetas think).
- Codificación agéntica: soporte nativo de tool calling mediante etiquetas tool_call.
- Integración con 19 herramientas MCP canónicas de Hanzo (fs, code, exec, git, fetch, workspace, browser, computer, ui, kai, think, plan, memory, tasks, tracker, coding, research, skills, hanzo).
- Ejecución en modo «Freehand»: arnés mínimo con prompt de ejecución de ~165 palabras, timeouts gestionados por el modelo y contexto autogestionado por turno.
- Capacidades multilingües en inglés, chino y otros idiomas (categoría multilingual).
- Identidad nativa sin system prompt y conocimiento del ecosistema Hanzo/Lux/Zoo.
- Alineamiento calibrado de rechazos (`zen7_align`) para reducir falsos positivos en tareas técnicas y de seguridad.
- No se declaran capacidades de visión ni de audio en la información disponible.

## Casos de uso

- Asistente de codificación en local: con ~3B parámetros activos y cuantización de 2 bits, puede ejecutarse en un portátil Apple Silicon para autocompletado, refactorización y explicación de código sin conexión a la nube.
- Agente autónomo de terminal: gracias al soporte nativo de las herramientas exec, fs y git, puede orquestar tareas de mantenimiento de repositorios (crear ramas, aplicar parches, ejecutar tests) dentro de un pipeline controlado.
- Automatización de navegación web: la herramienta browser y la de fetch permiten construir agentes que consulten documentación, extraigan datos y los resuman en un flujo multi-paso.
- Gestión de contexto largo en asistentes conversacionales: la atención lineal Gated DeltaNet reduce el coste computacional en secuencias extensas, lo que lo hace adecuado para conversaciones multi-turno con historial amplio (la longitud exacta de contexto no está disponible).
- Investigación y recuperación de información: las herramientas research y memory permiten construir un asistente que consulte fuentes, guarde hallazgos y mantenga estado entre sesiones.
- Despliegue en entornos con restricciones de privacidad: al ser Apache 2.0 y ejecutable localmente en MLX, encaja en escenarios donde los datos no pueden salir del dispositivo (sanidad, legal, banca).
- Prototipado de pipelines MCP: sirve como banco de pruebas para desarrolladores que implementan servidores MCP, ya que el modelo ya conoce el contrato de las 19 herramientas canónicas.
- Evaluación de alineamiento en tareas de seguridad: el ajuste `zen7_align` lo hace útil para estudiar la calibración de rechazos en tareas técnicas legítimas frente a solicitudes dañinas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 17,7 GB en cuantización de 2 bits; se necesita al menos esa cantidad de memoria unificada o VRAM, más overhead de ejecución (aproximadamente 18-20 GB en total).
- GPU recomendadas: Apple Silicon con memoria unificada de 24 GB o superior (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max). Para CUDA, se requiere una GPU con al menos 24 GB de VRAM (RTX 3090/4090, A10G, L4 con 24 GB, A100 40/80 GB, H100) para acomodar los pesos en 2 bits; en 4 bits o precisión superior las necesidades crecen proporcionalmente.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en 2 bits y en equipos Apple Silicon de 24 GB o más.
- Opciones de despliegue: `hanzo-engine` (motor nativo con kernels Metal), `mlx-lm` (librería declarada), y variantes GGUF para llama.cpp/Ollama en el repositorio separado.
- Latencia y throughput: no disponibles. La arquitectura MoE con ~3B activos y la decodificación especulativa DFlash 2 sugieren un throughput superior al de un modelo denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen 7 (35B-A3B) MLX 2-bit | 35B / ~3B (55,5B según safetensors) | no disponible | Apache 2.0 | Hugging Face (MLX 2-bit, MLX 4-bit, GGUF) |
| Qwen3-30B-A3B | 30B / ~3B | 128K (según especificaciones públicas de la familia Qwen3) | Apache 2.0 | Hugging Face |
| Mixtral 8x7B | 46,7B / ~12,9B | 32K | Apache 2.0 | Hugging Face |
| DeepSeek-V2-Lite | 15,7B / ~2,4B | 32K | Model license | Hugging Face |

La comparación con Qwen3-30B-A3B es la más directa por tamaño y ratio de activación, aunque no se dispone de datos de benchmarks del modelo Zen 7 para contrastar rendimiento. Mixtral 8x7B y DeepSeek-V2-Lite sirven como referencia de la categoría MoE de tamaño medio, pero sus ratios de activación son distintos.

## Limitaciones y advertencias

- Discrepancia entre los 35B declarados y los 55,5B parámetros reales en safetensors: conviene verificar el recuento antes de dimensionar el hardware.
- No se especifica la longitud de contexto soportada, lo que impide planificar despliegues con requisitos de ventana larga.
- No hay benchmarks publicados ni evaluaciones independientes; el rendimiento real es desconocido.
- El modelo está fuertemente orientado al ecosistema Hanzo (herramientas MCP propietarias, identidad nativa, motor `hanzo-engine`); su uso fuera de ese ecosistema puede requerir adaptación.
- La cuantización de 2 bits implica una pérdida de precisión notable respecto a los pesos originales; puede degradar tareas de razonamiento fino o matemáticas.
- Riesgo de alucinación no cuantificado; el autor no publica tasas de error.
- Idiomas declarados limitados a inglés, chino y multilingual genérico; el rendimiento en castellano no está verificado.
- Aunque la licencia es Apache 2.0, el modelo declara identidad y alineamiento integrados que pueden condicionar respuestas en dominios sensibles.
- El ajuste `zen7_align` busca reducir sobrerrechazos, pero no se documentan sus límites ni su comportamiento ante solicitudes ambiguas.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/zenlm/zen7-35b-a3b-mlx-2bit
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Variante GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- Variante MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Motor Hanzo Engine: https://github.com/hanzoai/engine
- Repositorio Zen 7: https://github.com/hanzoai/zen7
- Hanzo AI: https://hanzo.ai
- HIPs (Hanzo Improvement Proposals): https://hips.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- ZIPS (Zoo Improvement Proposals): https://zips.zoo.ngo
