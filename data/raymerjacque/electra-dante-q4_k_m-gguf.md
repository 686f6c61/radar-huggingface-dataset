# raymerjacque/Electra-Dante-Q4_K_M-GGUF

## Resumen

Electra-Dante es un modelo de lenguaje conversacional de tipo híbrido desarrollado y mantenido por MakuluLinux para su sistema operativo AI-OS (nombre en clave Rift). Según la model card, se trata de un ajuste fino de un modelo base descrito como "35B Hybrid Gated DeltaNet + Sparse MoE, 3B active parameters", entrenado con LoRA en BF16 sobre habilidades de escritorio de AI-OS Rift, prompts de identidad y flujos de tool calling. El dato real de parámetros en safetensors confirma 35.505.251.456 parámetros totales, coherente con la cifra de 35B.

El modelo se distribuye exclusivamente en formato GGUF cuantizado a Q4_K_M, con un tamaño de pesos de 20,57 GiB (el repositorio ocupa 22,1 GB). Está pensado para ejecutarse en entornos de escritorio con recursos limitados, integrándose en el asistente del sistema operativo. La licencia es Apache 2.0, lo que facilita su uso comercial y su redistribución.

Su relevancia actual radica en la combinación de una arquitectura híbrida con atención lineal (Gated DeltaNet) y mezcla de expertos dispersa, que permite activar solo unos 3B parámetros por token pese a tener 35B totales. Esto lo hace adecuado para despliegue local en equipos de consumo, aunque la información pública disponible es escasa y proviene casi exclusivamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + Sparse MoE (según model card) |
| Parametros totales | 35.505.251.456 (35,5B) |
| Parametros activos | ~3B (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (única publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M, 20,57 GiB) |

## Arquitectura y entrenamiento

La model card describe el modelo base como una arquitectura híbrida que combina capas de Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) con una mezcla de expertos dispersa. Con 35,5B parámetros totales y aproximadamente 3B activos por token, el modelo sigue el patrón de eficiencia computacional de los MoE modernos, reduciendo el coste de inferencia frente a un denso del mismo tamaño.

El ajuste fino se realizó con LoRA en BF16 sobre datos propios de MakuluLinux: habilidades de escritorio de AI-OS Rift, prompts de identidad y flujos de tool calling. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detalla el modelo base exacto más allá de las etiquetas "qwen3.6" y "qwen35moe", que sugieren un origen en la familia Qwen. Posteriormente se convirtió y cuantizó a GGUF Q4_K_M.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a un asistente de escritorio.
- Tool calling y function calling, entrenado explícitamente para flujos de herramientas del sistema AI-OS Rift.
- Integración con habilidades de escritorio del sistema operativo (automatización de tareas locales).
- Prompts de identidad propios del asistente Electra-Dante.
- Razonamiento multi-paso en el contexto de agentes, según la orientación del ajuste.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistente de escritorio integrado en AI-OS Rift: el modelo está ajustado específicamente para habilidades del sistema y prompts de identidad, por lo que encaja como cerebro del asistente nativo del SO.
- Automatización de tareas locales mediante tool calling: puede invocar funciones del sistema operativo (apertura de aplicaciones, gestión de ficheros) gracias al entrenamiento en flujos de herramientas.
- Chat conversacional en local: con 20,57 GiB en Q4_K_M y ~3B activos, es viable en equipos de consumo con suficiente RAM/VRAM para un asistente personal sin conexión.
- Prototipado de agentes con herramientas: su formato GGUF permite desplegarlo con llama.cpp u Ollama para experimentar con pipelines de agentes multi-paso.
- Despliegue en entornos con recursos limitados: la activación dispersa de ~3B parámetros reduce el coste por token frente a un denso de 35B.
- Base para ajustes finos posteriores: al ser Apache 2.0 y estar disponible en GGUF, puede servir como punto de partida para personalizaciones en dominios de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a una página externa de benchmarks (https://makululinux.us/electra-dante-benchmark.html), pero los datos no se incluyen en la información proporcionada y no se reproducen aquí para no inventar cifras.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos Q4_K_M ocupan 20,57 GiB; se recomienda al menos 24 GB de memoria unificada o VRAM para cargar el modelo completo con margen para el contexto.
- GPU recomendadas: RTX 3090/4090 (24 GB), RTX A6000, A100 40 GB o superiores para mayor contexto y throughput.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en Q4_K_M; en GPUs de 16 GB requeriría descarga parcial a RAM (offloading) con penalización de latencia.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; la etiqueta "endpoints_compatible" sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Electra-Dante Q4_K_M | 35,5B | ~3B | no disponible | Apache 2.0 | GGUF |
| Qwen3 MoE (referencia de familia) | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas MoE de ~30-35B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables de modelos comparables en la información proporcionada; la comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Información pública muy escasa: la model card no detalla dataset, tokens de entrenamiento ni evaluación, lo que dificulta validar su calidad.
- Riesgo de alucinación inherente a los modelos generativos, sin datos de mitigación publicados.
- Sesgos desconocidos: no se documenta la composición del dataset ni procesos de alineación.
- Idiomas soportados no especificados; el rendimiento fuera del inglés (y posiblemente chino, por el origen Qwen) es incierto.
- Longitud de contexto no disponible, lo que limita la planificación de despliegues con ventanas largas.
- Solo se publica una cuantización Q4_K_M; no hay versiones de mayor precisión en este repositorio.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base subyacente antes de uso comercial.
- Etiquetas como "qwen3.6" y "qwen35moe" no permiten confirmar con certeza el modelo base exacto.

## Enlaces

- Hugging Face: https://huggingface.co/raymerjacque/Electra-Dante-Q4_K_M-GGUF
- Benchmark (enlazado en la model card): https://makululinux.us/electra-dante-benchmark.html
