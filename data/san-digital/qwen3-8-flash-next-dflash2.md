# san-digital/Qwen3.8-Flash-Next-DFlash2

## Resumen

DFlash2 para Qwen3.8 Flash-Next es un modelo borrador (*drafter*) de decodificación especulativa publicado por san-digital, pensado para acelerar la inferencia del modelo base Qwen/Qwen3.8-Flash-Next (aproximadamente 177B parámetros) en Mac con Apple Silicon. Con 603.065.600 parámetros en pesos, ocupa 1,21 GB en disco (unos 788 MB al cuantizarlo en carga) y propone hasta 7 tokens por paso con el preset de velocidad, que el modelo grande verifica en bloque sobre la GPU.

El modelo deriva de un ajuste fino en dos etapas sobre el drafter original de incoai (incoai/Qwen3.8-Flash-Next-DFlash2). Se entrenó primero con 2.013 conversaciones (unos 1,75 millones de tokens generados de japonés, razonamiento y código) y después durante 500 pasos con 248 conversaciones usando los estados ocultos del verificador Q4_K de tokspur. El resultado declarado es un aumento de las propuestas aceptadas por ronda de 2,45 a 2,73 en 32 prompts de código reservados.

Su relevancia es práctica: permite ejecutar el modelo grande de 177B en un Mac de 128 GB de memoria unificada con una tasa de 232,4 tokens/s en cuatro peticiones Rust completas, y con ventanas de contexto de un millón de tokens mediante el ecosistema tokspur 0.11.0 o posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificación especulativa (dflash2) sobre Qwen3; tamaño de bloque de 16 tokens |
| Parametros totales | 603.065.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como valor propio del drafter; el modelo base soporta ventanas de hasta 1 millón de tokens en tokspur |
| Tipos de cuantizacion | BF16 en origen (81 tensores); cuantización en carga a ~788 MB; el verificador asociado usa Q4_K |
| Idiomas soportados | Multilingüe; se menciona japonés de forma explícita y se recomienda `--dflash2-vocab-gather cjk64k` para chino, japonés o coreano |
| Licencia | Qwen Community License 1.0 (componentes derivados de Qwen) y Apache 2.0 (componentes derivados de incoai) |
| Formato de pesos | safetensors (`model.safetensors`, 81 tensores BF16) |

## Arquitectura y entrenamiento

El modelo es un *drafter* de decodificación especulativa, no un generador autónomo. Su función es proponer secuencias cortas de tokens (hasta 7 con el preset de velocidad, con bloques de 16 tokens configurados en `config.json`) que el modelo verificador Qwen3.8 Flash-Next valida en paralelo, reduciendo el número de pasos de decodificación necesarios. Emplea un vocabulario de borrador de 32K tokens y está optimizado para el backend Metal de Apple Silicon a través de tokspur.

El ajuste fino se realizó en dos fases: una primera con 2.013 conversaciones (~1,75 millones de tokens generados de japonés, razonamiento y código) y una segunda de 500 pasos sobre 248 conversaciones utilizando los estados ocultos del verificador Q4_K de tokspur. Con este checkpoint y el *horizon schedule*, la media de propuestas aceptadas por ronda en 32 prompts de código reservados pasó de 2,45 a 2,73. El modelo base declarado es Qwen/Qwen3.8-Flash-Next, con relación de *finetune*.

## Capacidades

- Decodificación especulativa: propone hasta 7 tokens por paso que el modelo grande verifica en bloque.
- Aceleración de generación de código: validado con 4 peticiones Rust completas compiladas y con tests de ejecución superados.
- Respuesta a preguntas de seguimiento con caché de prefijo compartido: hasta 8 agentes pueden reutilizar el mismo prompt común.
- Soporte multilingüe, con énfasis en japonés y opción de vocabulario ampliado para CJK (`cjk64k`).
- Integración con agentes y flujos multi-paso mediante tokspur (`--shared-prefix-cache`, gestión de memoria por agente).
- Contexto largo: permite ventanas de hasta 1 millón de tokens sobre el modelo base en Mac M5 de 128 GB o más con macOS 27 o posterior.
- No es un modelo de propósito general: no genera texto por sí solo ni implementa tool calling de forma independiente; su capacidad es acelerar al verificador.

## Casos de uso

- Asistencia de programación local en Mac: el drafter acelera la generación de código Rust en un M5 Max de 128 GB, alcanzando 232,4 tokens/s en cuatro peticiones completas con compilación y tests superados.
- Preguntas de seguimiento sobre documentación extensa: con caché de prefijo compartido, las respuestas medianas a 208 preguntas sobre archivos de más de un millón de tokens bajaron de 931 ms a 435 ms y la tasa de acierto exacto subió de 122/208 a 136/208.
- Despliegue de agentes múltiples sobre un proyecto común: hasta 8 agentes reutilizan el mismo prompt de proyecto colocando los archivos primero y la pregunta de cada agente al final, reduciendo el coste de prefill.
- Análisis de repositorios de gran tamaño: la ventana de 1 millón de tokens permite cargar archivos completos y responder preguntas sobre ellos con latencia de cientos de milisegundos en la fase de respuesta.
- Generación multilingüe CJK: con `--dflash2-vocab-gather cjk64k` se mejora la propuesta de tokens para chino, japonés y coreano en tareas de razonamiento y código.
- Evaluación de pipelines de decodificación especulativa: sirve como referencia para medir la tasa de aceptación por ronda y comparar configuraciones de horizonte y cuantización en entornos de investigación.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Throughput en 4 peticiones Rust completas (M5 Max 128 GB, preset de velocidad) | 232,4 tokens/s |
| Throughput con ajuste de 8K | 233,4 tokens/s |
| Propuestas aceptadas por ronda (32 prompts de código reservados) | 2,73 (frente a 2,45 del drafter base) |
| Tiempo total en 208 preguntas sobre 2 archivos de ~1M tokens (build 17 dic 2026) | 24m 24s (frente a 55m 10s en v0.12.0) |
| Mediana de respuesta en caché | 435 ms (frente a 931 ms en v0.12.0) |
| Respuestas exactas | 136/208 (frente a 122/208 en v0.12.0) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada: al menos 128 GB en Mac con Apple Silicon para ejecutar el modelo base de 177B junto al drafter.
- Sistema operativo: macOS 26 o posterior para el flujo general; macOS 27 o posterior para la ventana de 1 millón de tokens.
- GPU: Apple Silicon (M5 Max de 128 GB en las pruebas publicadas); no se documenta soporte para GPU NVIDIA ni CUDA.
- Tamaño en disco del drafter: 1,21 GB en BF16; aproximadamente 788 MB cuantizado en carga.
- Despliegue: tokspur 0.11.0 o posterior (`tokspur --model flash-next pull --dflash2` y `serve --speed-preset --drafter dflash2 --shared-prefix-cache`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 232,4 tokens/s en el escenario de 4 peticiones Rust; mediana de 435 ms en respuestas con caché sobre contexto de un millón de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| san-digital/Qwen3.8-Flash-Next-DFlash2 (este) | 603M (drafter) | Depende del verificador (hasta 1M en tokspur) | 232,4 tokens/s; 2,73 propuestas aceptadas/ronda | Qwen Community 1.0 + Apache 2.0 | Hugging Face, 1.156 descargas |
| incoai/Qwen3.8-Flash-Next-DFlash2 | No disponible | No disponible | 2,45 propuestas aceptadas/ronda | No disponible | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (modelo base verificado) | ~177B | Hasta 1M en tokspur | No disponible de forma aislada | Qwen Community 1.0 | Hugging Face |

No se dispone de datos de otros drafters comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un drafter, no un modelo generativo autónomo: no puede usarse sin el verificador Qwen3.8 Flash-Next y el runtime tokspur.
- Dependencia de plataforma: las pruebas y el soporte documentado se limitan a Apple Silicon con Metal y macOS 26/27; no hay soporte declarado para CUDA ni ROCm.
- Requisito de memoria muy alto (128 GB de memoria unificada) para ejecutar el conjunto completo.
- Riesgo de alucinación heredado del modelo verificador; el drafter no corrige errores semánticos, solo acelera la decodificación.
- Licencia mixta: los componentes Qwen están sujetos a la Qwen Community License 1.0, cuyas secciones 1 y 2 deben revisarse para uso comercial; los componentes de incoai usan Apache 2.0.
- Idiomas: la información sobre idiomas soportados no está detallada en los metadatos; se mencionan japonés y una opción CJK, pero no hay lista completa.
- El rendimiento declarado (232,4 tokens/s, 136/208 respuestas exactas) proviene de pruebas del propio autor en hardware concreto y no de una evaluación independiente.
- La cuantización en carga a ~788 MB y el uso del verificador Q4_K pueden afectar a la tasa de aceptación frente a configuraciones en BF16.

## Enlaces

- Hugging Face: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/tree/34567a4712bc9766c4449e2e98e4468bfa24d915
- Drafter original de incoai: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2/tree/a22a1744e85c17364dcc54a6a420af7135d4c7f6
- GGUF Q4_K de Flash-Next: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF
- Colección Flash-Next: https://huggingface.co/collections/san-digital/tokspur-qwen38-flash-next-6b1d7dbea2ab3355fd489f56
- Repositorio tokspur: https://github.com/san-digital/tokspur
- Resultados Rust: https://tokspur.com/results/#flash-next-rust
- Resultados de archivo largo: https://tokspur.com/results/#flash-archive
- Guía de contexto largo: https://tokspur.com/guides/flash-next/#long-context
- Configuración de agentes y caché: https://tokspur.com/docs/configuration/#memory
- Instalación de tokspur: https://tokspur.com/get-started/
- Release v0.12.0: https://github.com/san-digital/tokspur/releases/tag/v0.12.0
- Pull request 42 (build de diciembre de 2026): https://github.com/san-digital/tokspur/pull/42
- Licencia Qwen: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2/blob/main/LICENSE
- Licencia Apache: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2/blob/main/LICENSE-APACHE
- Créditos: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2/blob/main/NOTICE
- Consultoría: https://tokspur.com/consulting/
