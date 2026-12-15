# rohanpatra/Qwen4-35B-A3B-Unbound-CPU-Optimized-GGUF

## Resumen

`rohanpatra/Qwen4-35B-A3B-Unbound-CPU-Optimized-GGUF` es una cuantización GGUF en un único archivo del modelo `Qwen4-35B-A3B-Unbound`, un fine-tune de nokeep sobre la base `Qwen/Qwen4-35B-A3B` de Alibaba Cloud. La build está orientada a CPU y usa un layout de precisión mixta (Q4_K, IQ4_XS, Q5_K, Q6_K e IQ4_NL) calibrado con una importance matrix de 55.296 tokens. El resultado es un archivo de 32,04 GB que contiene el modelo de lenguaje completo y la tabla de embeddings por capa.

La relevancia de esta conversión reside en su rendimiento relativo: el autor reporta aproximadamente un 33 % más de throughput de decodificación que el IQ4_XS publicado por nokeep, sin un aumento medible de la perplejidad en held-out (4,0738 ± 0,093 frente a 4,0712 ± 0,094, diferencia menor que la incertidumbre de medida). No es una recuantización ni un fine-tune adicional, sino una nueva cuantización de los pesos originales de alta precisión. Se publica como conversión comunitaria independiente, no oficial de nokeep ni de Qwen.

El nombre del repositorio indica una arquitectura MoE con 35B de parámetros totales y 3B activos, aunque la model card no detalla la arquitectura ni la longitud de contexto; los metadatos del Hub reportan 56.376.690.560 parámetros de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según nomenclatura del nombre del modelo; detalles no disponibles) |
| Parametros totales | 56.376.690.560 según metadatos del Hub (nombre del modelo: 35B) |
| Parametros activos | 3B (según nomenclatura del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS mixto: Q4_K (down projections de expertos), IQ4_XS (gate y up projections de expertos), Q5_K (token embeddings), Q6_K (output projection), IQ4_NL (tabla de embeddings por capa) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único archivo de 32,04 GB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni del fine-tune. La nomenclatura `Qwen4-35B-A3B` sugiere un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, pero no se proporcionan detalles sobre número de capas, dimensión oculta, número de expertos ni mecanismo de atención. Tampoco hay información sobre el dataset de entrenamiento, número de tokens, ni si se aplicó RLHF o DPO en el fine-tune Unbound.

La innovación técnica documentada es exclusivamente la del proceso de cuantización: el layout de precisión mixta cambia 204 de 912 tipos de tensor respecto al IQ4_XS publicado, con una importance matrix calibrada sobre 55.296 tokens. El tokenizer y la plantilla de chat se verificaron contra el GGUF publicado. El archivo incluye la plantilla de chat y no requiere adaptador. Se incluye además una tabla de embeddings por capa en IQ4_NL. Para entrada de imagen se requiere un proyector de visión BF16 separado (0,90 GB), tomado del repositorio de nokeep.

## Capacidades

- Generación de texto conversacional (pipeline etiquetado como conversational).
- Tool calling / function calling: la model card menciona spot checks de argumentos de llamada a función.
- Capacidad multimodal: soporte de entrada de imagen mediante el proyector BF16 opcional.
- Recuperación de información en prompts largos: se reporta un spot check con un prompt de aproximadamente 5.000 tokens.
- Capacidad multilingüe: no disponible (la card advierte que la evaluación no establece precisión entre idiomas).
- Razonamiento multi-paso y agentes: no documentado explícitamente en la información disponible.

## Casos de uso

- Inferencia en CPU sin GPU: el formato GGUF y el diseño CPU-optimized permiten ejecutar el modelo con `llama.cpp` en equipos sin acelerador dedicado, usando un único archivo de 32 GB.
- Asistentes conversacionales locales: la plantilla de chat incluida y el modo conversacional de `llama-cli` permiten desplegar un chatbot en local sin infraestructura de servidor.
- Automatización con tool calling: los spot checks de argumentos de función sugieren uso en flujos donde el modelo invoca herramientas; el autor recomienda validar las salidas estructuradas y exigir aprobación en llamadas consecuentes.
- Procesamiento de documentos con imagen: combinado con el proyector BF16, puede usarse para tareas de reconocimiento de imagen y extracción de información de capturas o documentos escaneados.
- Recuperación sobre contextos de varios miles de tokens: el spot check a ~5.000 tokens indica viabilidad para tareas de QA sobre documentos, aunque no se garantiza precisión en la longitud máxima de contexto.
- Generación de código y tareas de desarrollo: la model card indica que la cuantización IQ4_XS es adecuada para "coding and tools", aunque no se aportan benchmarks de código.
- Evaluación comparativa de cuantizaciones: útil como referencia para investigadores que comparan layouts de precisión mixta en modelos MoE sobre CPU.

## Benchmarks y rendimiento

| Medida | Unbound IQ4_XS publicado | Esta build |
|---|---:|---:|
| Throughput de generación relativo | 1,00× | ~1,33× |
| Perplejidad en held-out (menor es mejor) | 4,0712 ± 0,094 | 4,0738 ± 0,093 |
| Tamaño de descarga (GB decimales) | 32,23 | 32,04 |

El throughput se midió con cuatro generaciones greedy de 128 tokens por build, sobre dos prompts, en ejecuciones separadas; mide decodificación, no tiempo hasta el primer token. La perplejidad se midió sobre 24 fragmentos held-out de 1.024 tokens. La diferencia en perplejidad es menor que la incertidumbre de medida. El autor advierte que el rendimiento varía según runtime y carga de trabajo y que estas pruebas no establecen un ranking universal. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM: el archivo GGUF ocupa 32,04 GB; la inferencia en CPU requiere al menos esa cantidad de RAM más overhead del runtime. No se dispone de estimaciones de VRAM para GPU.
- GPU recomendadas: no disponible. El modelo está optimizado para CPU, no para GPU.
- GPU de consumo: no se documenta compatibilidad con GPUs de consumo; el tamaño de 32 GB excede la VRAM de la mayoría de GPUs consumer.
- Despliegue: `llama.cpp` (requiere una versión reciente con soporte para `qwen4exp`), mediante `llama-cli` o servidor compatible con endpoints. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no se proporcionan valores absolutos; solo el ratio relativo de ~1,33× frente al IQ4_XS publicado.
- Multimodal: requiere descargar el proyector `mmproj-BF16.gguf` (0,90 GB) del repositorio de nokeep y pasarlo con `--mmproj`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (Qwen4-35B-A3B-Unbound CPU IQ4_XS) | 56,4B totales / 3B activos (según metadatos y nombre) | no disponible | Perplejidad 4,0738; throughput relativo ~1,33× | Apache 2.0 | Hugging Face, GGUF |
| Unbound v1.4 IQ4_XS publicado (nokeep) | 35B / 3B | no disponible | Perplejidad 4,0712; throughput 1,00× | Apache 2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B base (Alibaba Cloud) | 35B / 3B | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo y su base, ya que no se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización hereda el comportamiento del fine-tune Unbound; no se ha validado la precisión en tareas de producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual; el autor recomienda validar salidas estructuradas antes de usarlas.
- Llamadas a herramientas consecuentes: el autor exige aprobación humana para tool calls con consecuencias.
- Idiomas: la evaluación no establece precisión entre idiomas; los idiomas soportados no están documentados.
- Contexto: no se ha evaluado la precisión en la longitud máxima de contexto; solo hay un spot check a ~5.000 tokens.
- Licencia: Apache 2.0 permite uso comercial, pero se deben respetar los términos de atribución de `LICENSE` y `NOTICE` del repositorio.
- Es una conversión comunitaria no oficial de nokeep ni de Qwen; no debe presentarse como release oficial.
- Los datos de throughput provienen de una comparación pequeña (cuatro generaciones por build) y no constituyen un ranking universal.
- El modelo requiere una versión reciente de `llama.cpp` con soporte para `qwen4exp`; versiones antiguas pueden no cargarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rohanpatra/Qwen4-35B-A3B-Unbound-CPU-Optimized-GGUF
- Modelo base (Unbound): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- GGUF publicado de nokeep (v1.4): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF/tree/v1.4
- Proyector de visión BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF/resolve/v1.4/mmproj-BF16.gguf
- Modelo Qwen4-35B-A3B base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio de nokeep: https://nokeep.ai
- llama.cpp: https://github.com/ggml-org/llama.cpp
