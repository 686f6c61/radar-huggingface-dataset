# unsloth/flint-v1.1-GGUF

## Resumen

Flint 1.1 es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Recursive, disenado especificamente para agentes de codigo. Cuenta con 39.800 millones de parametros totales y aproximadamente 2.500 millones de parametros activos por token, lo que lo situa en la categoria "40B-A2.5B". Su proposito es investigar bases de codigo, corregir errores, implementar funcionalidades y escribir tests dentro de flujos de trabajo agenticos multi-turno.

Esta ficha documenta la version GGUF publicada por Unsloth (unsloth/flint-v1.1-GGUF), que cuantiza el checkpoint BF16 original de RecursiveSI/flint-v1.1 para su despliegue en runtime locales. La relevancia de esta version radica en que Unsloth aplica su esquema Dynamic 3.0 de cuantizacion, orientado a preservar la precision del modelo original con un coste de almacenamiento y VRAM notablemente menor.

El modelo destaca por su ventana de contexto documentada de 262.144 tokens, su soporte de razonamiento y tool calling multi-turno, y unos resultados notables en benchmarks de ingenieria de software (76,6% en SWE-bench Verified, 91,5% en SWE-bench Pro v2). La licencia Apache 2.0 facilita su adopcion tanto en investigacion como en produccion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mixture-of-experts |
| Parametros totales | 39.800 millones (39,8B) |
| Parametros activos | Aproximadamente 2.500 millones por token (2,2B sin la cabeza de salida) |
| Longitud de contexto | 262.144 tokens (prompt + salida generada) |
| Tipos de cuantizacion | GGUF (esquema Unsloth Dynamic 3.0); variantes adicionales para NVIDIA y Apple Silicon preparadas por separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (este repositorio); BF16 safetensors en el repositorio base |

## Arquitectura y entrenamiento

Flint 1.1 es un transformer decoder-only con arquitectura MoE de 49 capas: 2 capas densas seguidas de 47 capas MoE. Cada capa MoE contiene 256 expertos enrutados, de los cuales se seleccionan 6 por token, mas un experto compartido siempre activo. La atencion combina 35 capas de ventana deslizante (ventana de 513 tokens: el token actual y los 512 precedentes) con 14 capas de atencion completa. Emplea 32 cabezas de consulta y 4 cabezas clave/valor con dimension de cabeza 128, normalizacion QK RMSNorm por cabeza y sinks de atencion aprendidos por cabeza. La codificacion posicional usa RoPE en las capas de ventana deslizante y ninguna codificacion posicional en las capas de atencion completa. El vocabulario es de 150.144 tokens.

El modelo esta orientado a tareas de codigo agentico: investigacion de repositorios, correccion de bugs, implementacion de funcionalidades y escritura de tests. Segun la model card, la version 1.1 mejora el rendimiento en codificacion agentica, uso de herramientas y generalizacion entre distintos harnesses (entornos de ejecucion de agentes) respecto a Flint. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque declara un corte de conocimiento en junio de 2026. La version GGUF de Unsloth aplica cuantizacion dinamica con matrices de importancia (imatrix), con el objetivo de minimizar la perdida de calidad respecto al checkpoint BF16.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento (reasoning).
- Codificacion agentica: exploracion de bases de codigo, localizacion y correccion de bugs, implementacion de funcionalidades y generacion de tests.
- Tool calling y function calling multi-turno, con tolerancia a errores de llamada reducida en multiples harnesses (Pi, Mini-SWE-Agent, Claude Code, Cline, Codex).
- Razonamiento multi-paso y uso de agentes en entornos de ejecucion reales.
- Generalizacion entre harnesses de agentes de codigo distintos.
- Entrada y salida exclusivamente de texto (sin vision ni audio).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Correccion automatica de bugs en repositorios: el modelo puede recibir un issue y el arbol del proyecto, localizar el fallo y proponer un parche verificable, gracias a su contexto de 262.144 tokens y a su entrenamiento especifico en SWE-bench.
- Implementacion de funcionalidades en pipelines de CI: integrado como agente que recibe una descripcion de tarea, explora el codigo y genera un pull request, con soporte de tool calling para ejecutar tests y comandos.
- Generacion de tests unitarios: el modelo analiza modulos existentes y produce suites de pruebas coherentes con las APIs del proyecto, reduciendo el trabajo manual de cobertura.
- Agentes de terminal y automatizacion de shell: su rendimiento en Terminal-Bench 2.1 (64,5%) lo hace adecuado para tareas de administracion y scripting guiadas por lenguaje natural.
- Asistente de exploracion de bases de codigo grandes: con contexto de 262K tokens puede ingerir multiples ficheros y responder preguntas sobre dependencias, arquitectura o patrones de uso.
- Despliegue en hardware de consumo mediante GGUF: las cuantizaciones de Unsloth permiten ejecutar el modelo con llama.cpp u Ollama en equipos con VRAM limitada, manteniendo una precision razonable segun los benchmarks de KLD y top-1 publicados.
- Integracion en entornos de agentes comerciales (Claude Code, Cline, Codex): su baja tasa de errores de tool calling (≤0,4%) facilita el uso como backend en harnesses existentes.

## Benchmarks y rendimiento

Resultados publicados en la model card del modelo base (media pass@1 sobre 5 intentos, salvo indicacion; temperatura 1.0, top-p 0.95, top-k 20):

| Benchmark | Flint 1.1 |
|---|---|
| Terminal-Bench 2.1 | 64,5% |
| SWE-bench Pro v2 | 91,5% |
| SWE-bench Verified | 76,6% |
| MCP-Atlas (filtrado, 407/500) | 66,8% |
| WideSearch (Item F1) | 66,6% |
| IFEval | 96,2% |

En generalizacion de tool calling sobre seis harnesses (200 tareas cada uno, un intento), el modelo mantiene tasas de resolucion del 91,0% al 93,5% con errores de llamada no ejecutables de ≤0,4%. En robustez a cuantizacion, la cuantizacion 4-bit NVFP4 (simulada en BF16) reduce la tasa de resolucion 1,2 puntos (92,0% a 90,8%), frente a 3,4 puntos en Flint, con errores de tool calling cercanos a cero. No se dispone de resultados comparativos con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 39,8B parametros totales, las cuantizaciones GGUF de 4 bits requieren aproximadamente 20-25 GB de VRAM, y las de mayor precision escalan proporcionalmente (el repositorio completo ocupa 587,6 GB).
- GPU recomendadas: el modelo base en BF16 esta pensado para ejecutarse en una GPU B300 o H200 por replica con el kit SGLang; las versiones GGUF permiten GPUs de consumo.
- GPU de consumo: las cuantizaciones de 4 bits caben en GPUs con 24 GB (por ejemplo, RTX 4090) o superiores; las variantes de menor bitrate pueden caber en GPUs con 16 GB.
- Opciones de despliegue: SGLang (kit oficial del modelo base), llama.cpp, Ollama y otros runtimes compatibles con GGUF; Unsloth publica variantes para NVIDIA y Apple Silicon.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo base incluye comparaciones internas con Flint (version anterior de la misma familia), donde Flint 1.1 mejora en todos los benchmarks reportados, pero no se ofrecen cifras de modelos de otros desarrolladores. Por tanto, la comparativa con alternativas externas se indica como no disponible.

## Limitaciones y advertencias

- Entrada y salida exclusivamente de texto: no soporta vision, audio ni otras modalidades.
- Idiomas soportados no documentados: se desconoce el grado de cobertura multilingue y el rendimiento fuera del ingles.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en tareas de codigo donde puede generar APIs o ficheros inexistentes; se recomienda validacion con tests.
- El corte de conocimiento declarado es junio de 2026, por lo que puede desconocer cambios posteriores en librerias y frameworks.
- La cuantizacion GGUF introduce una perdida de precision respecto al BF16; aunque Unsloth reporta perdidas reducidas, conviene validar en el caso de uso concreto.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el fichero LICENSE del repositorio base por si incluye terminos adicionales.
- Los benchmarks del modelo base se obtuvieron con configuraciones especificas (Terminus 2, mini-swe-agent, temperatura 1.0); los resultados pueden variar con otros ajustes.
- El repositorio GGUF ocupa 587,6 GB, lo que exige planificacion de almacenamiento si se descargan multiples cuantizaciones.

## Enlaces

- Repositorio GGUF: https://huggingface.co/unsloth/flint-v1.1-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Licencia del modelo base: https://huggingface.co/RecursiveSI/flint-v1.1/blob/main/LICENSE
- Guia de ejecucion de Flint (Unsloth): https://unsloth.ai/docs/models/flint
- Benchmarks de cuantizacion Unsloth Dynamic 3.0: https://unsloth.ai/docs/basics/unsloth-dynamic-v3.0-gguf
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Discord de Unsloth: https://discord.gg/unsloth
- Motor local de Recursive: https://github.com/recursive-oss/rec
- Documentacion de Recursive: https://docs.recursive.com/getting-started
- Perfil de Hugging Face de Recursive: https://huggingface.co/RecursiveSI
