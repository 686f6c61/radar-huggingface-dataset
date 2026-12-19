# vok-sh/DeepSeek-V4.1-Flash-1214-GizStack

## Resumen

DeepSeek-V4.1-Flash-1214-GizStack es una conversión cuantizada en precisión mixta del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario vok-sh para el motor de inferencia GizStack. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) de tipo transformer, con 384 expertos enrutados por capa, orientado a generación de texto y conversación. La conversión mantiene todos los expertos enrutados y aplica 2 bits a sus pesos, FP4 a otros pesos seleccionados y FP8 a la cabeza de salida, eliminando el codificador de visión del modelo original.

El modelo resulta relevante porque permite ejecutar un MoE de gran tamaño en una única GPU de consumo (RTX 5090 de 32 GB) apoyándose en memoria del sistema (249 GiB de RAM en las pruebas del autor), con una velocidad de decodificación de 46,5 tokens/s en carga conversacional. El repositorio ocupa 356,9 GB y requiere el runtime propietario GizStack, por lo que no es directamente utilizable con Transformers, vLLM o llama.cpp.

La licencia declarada es MIT, lo que facilita su uso comercial, aunque la dependencia del motor GizStack y la ausencia de datos sobre el modelo base en la información disponible limitan la evaluación completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, 384 expertos enrutados por capa |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de servidor usa `--context 16384`) |
| Tipos de cuantizacion | Precisión mixta: 2 bits en expertos enrutados, FP4 en pesos seleccionados, FP8 en la cabeza de salida; etiqueta general "8-bit" |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato GizStack), dos ficheros principales de 150,1 GB y 202,8 GB (352,9 GB en total) |

## Arquitectura y entrenamiento

La arquitectura es un Mixture-of-Experts con 384 expertos enrutados por capa, según la model card. La conversión es de solo texto y omite el codificador de visión del modelo base DeepSeek-V4.1-Flash-1214. La cuantización es de precisión mixta por tensor: los expertos enrutados usan 2 bits, otros pesos seleccionados usan FP4 y la cabeza de salida usa FP8. El paquete incluye tokenizador, plantilla de chat y ficheros de configuración, además de pesos opcionales de draft (4,0 GB) para decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo base empleó RLHF o DPO. Tampoco se documentan innovaciones técnicas del modelo base más allá de la propia arquitectura MoE. La conversión añade soporte para decodificación especulativa mediante pesos draft, aunque las pruebas del autor muestran que activarla reduce el rendimiento (32,5 tokens/s frente a 46,5 tokens/s sin ella).

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Generación de código: las pruebas del autor incluyen una carga de trabajo de código con 53,5 tokens/s de decodificación.
- Generación de JSON estructurado: carga de trabajo específica con 60,8 tokens/s de decodificación.
- Razonamiento y matemáticas: no disponible en la información proporcionada.
- Visión: no soportada; el codificador de visión se omite en esta conversión.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; no se declaran idiomas.
- Decodificación especulativa opcional mediante pesos draft (hasta cuatro tokens draft, con caída de rendimiento documentada).

## Casos de uso

- Servicio de chat en una única GPU de consumo: el modelo puede atender conversaciones multi-turno con una ventana de 16.384 tokens en una RTX 5090 de 32 GB apoyada en 249 GiB de RAM del sistema, con un TTFT de 753 ms y 46,5 tokens/s de decodificación en carga conversacional.
- Generación de código asistida en estación de trabajo: las pruebas de código alcanzan 53,5 tokens/s de decodificación, lo que permite integrar el modelo en flujos de autocompletado o generación de funciones mediante un cliente compatible con la API de OpenAI que expone el servidor GizStack.
- Producción de JSON estructurado para integración con APIs: la carga de trabajo JSON obtiene 60,8 tokens/s y un TTFT de 948 ms, adecuada para tareas de extracción de datos o formateo de respuestas en pipelines internos.
- Procesamiento por lotes de peticiones concurrentes: con `--slots 32` el servidor alcanza 84,0 tokens/s agregados en 32 peticiones simultáneas (2,6 tokens/s por petición), útil para trabajos batch de generación de texto en entornos con un solo nodo.
- Redacción de prosa y documentos largos: la carga de prosa genera 512 tokens en 10,60 s con 51,1 tokens/s, adecuada para borradores y resúmenes en herramientas internas.
- Evaluación e investigación de cuantización MoE: el paquete permite estudiar el comportamiento de un MoE con expertos a 2 bits y precisión mixta FP4/FP8 en hardware de consumo, con datos de rendimiento reproducibles publicados por el autor.
- Servidores locales con prompts largos: con 2.407 tokens de entrada el TTFT es de 4,05 s (594 tokens/s de entrada), lo que permite procesar documentos de varias páginas en un servidor local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica mediciones de rendimiento de inferencia (GizBench) en una RTX 5090 de 32 GB con 249 GiB de RAM, Ryzen 9 9950X y PCIe 5.0 x16:

| Carga | Tokens de entrada | Tokens de salida | TTFT | Decodificación (tokens/s) | Tiempo total |
|---|---:|---:|---:|---:|---:|
| Chat | 53 | 392 | 753 ms | 46,5 | 9,16 s |
| Prosa | 47 | 512 | 596 ms | 51,1 | 10,60 s |
| Código | 42 | 512 | 686 ms | 53,5 | 10,23 s |
| JSON | 57 | 512 | 948 ms | 60,8 | 9,36 s |

Con un prompt de 2.407 tokens, el TTFT fue de 4,05 s (594 tokens/s de entrada). En concurrencia con `--slots 32 --rows 2048`:

| Peticiones | Tokens de salida | Tiempo total | TTFT mediano | Throughput batch (tokens/s) | Tasa por petición |
|---:|---:|---:|---:|---:|---:|
| 2 | 512 | 11,60 s | 938 ms | 44,1 | 22,1 |
| 4 | 1.024 | 17,41 s | 989 ms | 58,8 | 14,7 |
| 8 | 2.048 | 31,45 s | 1.314 ms | 65,1 | 8,1 |
| 32 | 8.064 | 96,00 s | 2.146 ms | 84,0 | 2,6 |

Con decodificación especulativa de hasta cuatro tokens draft, el throughput conversacional cae a 32,5 tokens/s. Estas cifras son autodeclaradas por el autor.

## Requisitos de hardware

- VRAM: 32 GB en una RTX 5090 en la configuración probada, con uso adicional de memoria del sistema; el requisito mínimo de RAM del sistema no está medido.
- Memoria del sistema: 249 GiB de RAM utilizable en las pruebas del autor.
- Almacenamiento: 356,9 GB para el paquete completo más espacio temporal; se recomienda SSD rápido.
- GPU recomendadas: RTX 5090 (32 GB) es la única configuración documentada; no hay datos para A100, H100 u otras GPU.
- GPU de consumo: sí cabe en una RTX 5090 con 32 GB, siempre que el sistema disponga de RAM suficiente.
- Opciones de despliegue: exclusivamente Giz CLI 0.3.6 o posterior con el motor GizStack; Transformers, vLLM y llama.cpp no pueden leer estos pesos directamente.
- Latencia y throughput: TTFT de 596-948 ms en peticiones cortas, 4,05 s con 2.407 tokens de entrada; decodificación de 46,5-60,8 tokens/s en petición única y hasta 84,0 tokens/s agregados con 32 peticiones concurrentes.

## Comparativa con modelos similares

No se dispone de datos del modelo base DeepSeek-V4.1-Flash-1214 (parámetros, contexto, benchmarks) ni de otros modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

| Aspecto | DeepSeek-V4.1-Flash-1214-GizStack | Modelo base DeepSeek-V4.1-Flash-1214 | Alternativas |
|---|---|---|---|
| Parámetros | no disponible | no disponible | no disponible |
| Contexto | no disponible (ejemplo con 16.384) | no disponible | no disponible |
| Rendimiento | solo inferencia (GizBench) | no disponible | no disponible |
| Licencia | MIT | no disponible | no disponible |
| Disponibilidad | safetensors para GizStack | Hugging Face (deepseek-ai) | no disponible |

## Limitaciones y advertencias

- Requiere Giz CLI 0.3.6 o posterior y el motor GizStack; no es compatible con Transformers, vLLM ni llama.cpp.
- El requisito mínimo de memoria del sistema no está medido; las pruebas usan 249 GiB de RAM, lo que excluye la mayoría de equipos de consumo.
- El tamaño del repositorio (356,9 GB) exige almacenamiento SSD rápido y espacio temporal adicional.
- La cuantización agresiva (2 bits en expertos enrutados) puede degradar la calidad respecto al modelo base; no se publican benchmarks de calidad que lo verifiquen.
- La decodificación especulativa reduce el rendimiento en la configuración probada (32,5 frente a 46,5 tokens/s).
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni límites de contexto del modelo base.
- La visión no está disponible en esta conversión.
- Las mediciones de rendimiento son autodeclaradas por el autor y se obtuvieron con una compilación del motor desde código fuente y una copia local de los pesos.
- La licencia MIT se declara en el repositorio, pero no se especifican restricciones adicionales del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vok-sh/DeepSeek-V4.1-Flash-1214-GizStack
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Rama fp4 del repositorio: https://huggingface.co/gizai/DeepSeek-V4.1-Flash-1214-GizStack/tree/fp4
- Lista de ficheros: https://huggingface.co/gizai/DeepSeek-V4.1-Flash-1214-GizStack/tree/main
- Documentación del formato GizStack: https://gizstack.com/docs/platform/llm-formats#gizstack-the-gizstack-weights-format
- Guía de instalación de GizStack: https://gizstack.com/download
- Catálogo de releases: https://gizstack.com/api/releases
- Benchmarks GizBench del modelo: https://bench.gizstack.com/models/deepseek-v4.1-flash-1214
- Ejecución chat: https://bench.gizstack.com/runs/run-01a275195e36d61c80fd
- Ejecución prosa: https://bench.gizstack.com/runs/run-01a275195e38d84024cc
- Ejecución código: https://bench.gizstack.com/runs/run-01a275195e39cc66738a
- Ejecución JSON: https://bench.gizstack.com/runs/run-01a275195e3a4ffee220
- Ejecución prompt largo: https://bench.gizstack.com/runs/run-01a275195e3be0e7758d
- Ejecución con decodificación especulativa: https://bench.gizstack.com/runs/run-01a275149e1faba9788d
- Ejecuciones concurrentes (2, 4, 8 y 32 peticiones): https://bench.gizstack.com/runs/run-01a27526086f8489816d, https://bench.gizstack.com/runs/run-01a2752608700fa0459f, https://bench.gizstack.com/runs/run-01a275260872a0ca98d9, https://bench.gizstack.com/runs/run-01a2751f351339d91317
