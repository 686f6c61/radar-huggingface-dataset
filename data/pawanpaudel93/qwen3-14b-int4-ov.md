# pawanpaudel93/Qwen3-14B-int4-ov

## Resumen

Qwen3-14B-int4-ov es una conversión a formato OpenVINO IR del modelo Qwen3-14B de Alibaba Qwen, con compresión de pesos a int4 simétrico. El artefacto lo publica el desarrollador independiente pawanpaudel93 y no introduce ningún entrenamiento adicional: es una exportación cuantizada pensada para ejecutar el modelo sobre CPU Intel y, mediante el plugin Vulkan de OpenVINO, sobre GPU en el navegador. Su relevancia radica en que permite desplegar un modelo de 14 000 millones de parámetros en hardware sin GPU dedicada con un peso de solo 9,8 GB en el repositorio.

El modelo base, Qwen3-14B, es un transformer denso de la familia Qwen3, con soporte de razonamiento en modo thinking y contexto largo. Esta versión conserva la licencia Apache-2.0 del original y la arquitectura intacta; lo único que cambia es la representación numérica de los pesos (int4 con respaldo int8) y el formato de serialización (OpenVINO IR en lugar de safetensors).

La ficha se centra en las características verificables del artefacto publicado: receta de cuantización, formato, requisitos de ejecución y limitaciones derivadas de la compresión sin calibración. No se dispone de datos de benchmarks específicos de esta conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-14B) |
| Parametros totales | 14 000 millones (modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-14B) |
| Tipos de cuantizacion | int4 simetrico (group_size 64, ratio 0.8) con respaldo int8 simetrico; embeddings y cabeza de salida en int8 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (`openvino_model.xml` / `.bin`) con tokenizer y detokenizer OpenVINO |

## Arquitectura y entrenamiento

El artefacto no entrena nada: es una conversión del checkpoint Qwen/Qwen3-14B (revisión `40c069824f4251a91eefaf281ebe4c544efd3e18`) a OpenVINO IR. La arquitectura subyacente es la del modelo base, un transformer denso de 14 000 millones de parámetros; esta ficha no puede detallar la composición del dataset de entrenamiento original ni si hubo RLHF o DPO, porque esa información no aparece en la documentación proporcionada.

La innovación técnica del artefacto es la receta de compresión: NNCF en modo data-free, con cuantización int4 simétrica (`int4_sym`), tamaño de grupo 64 y ratio 0.8, de modo que aproximadamente el 80 % de los pesos comprimibles quedan en int4 y el resto en la precisión de respaldo int8 simétrico, seleccionados según el error de cuantización por peso (`weight_quantization_error`). No se aplican AWQ, scale estimation, GPTQ ni corrección LoRA, y no se usa dataset de calibración. Las capas de embedding y la cabeza de salida se mantienen en int8. El resultado: pesos int4 de 4,91 GiB e int8 de 3,93 GiB dentro del `.bin`. Las versiones de herramientas registradas en `rt_info` son OpenVINO 2026.4.1, NNCF 3.3.0, optimum-intel 2.3.0, transformers 5.15.1 y PyTorch 2.15.0+cpu.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3-14B.
- Razonamiento en modo thinking y modo no thinking (etiquetas think), según el comportamiento del modelo base.
- Generación de código y resolución de problemas matemáticos, en la medida en que lo soporte el modelo original.
- Soporte de tool calling y function calling, si el modelo base lo ofrece.
- Capacidades multilingües: no verificadas en esta conversión; dependen del modelo base.
- Ejecución en CPU mediante OpenVINO GenAI, y en GPU de navegador mediante el plugin Vulkan de OpenVINO (Cascadia Web Playground).
- No se documentan capacidades de visión ni audio en esta conversión.

## Casos de uso

- Inferencia en servidores sin GPU: el pipeline `ov_genai.LLMPipeline(path, "CPU")` permite servir el modelo en máquinas con CPU Intel, útil para entornos de desarrollo o despliegues de bajo coste donde no hay acelerador dedicado.
- Prototipado local en portátiles: con un `.bin` de 9,8 GB, el modelo cabe en equipos con 16 GB de RAM y permite probar flujos conversacionales sin infraestructura cloud.
- Demos en navegador: el plugin openvino-vulkan-plugin ejecuta el modelo en la GPU del navegador, lo que habilita playgrounds web sin backend de inferencia.
- Evaluación de la familia Qwen3 antes de adoptar el modelo completo: esta conversión sirve para medir calidad y latencia con cuantización agresiva y decidir si merece la pena desplegar la versión en fp16 o bf16.
- Generación de texto por lotes en pipelines de datos: al ejecutarse en CPU, se puede paralelizar por núcleos y encadenar con herramientas de procesamiento de texto existentes.
- Asistente conversacional interno de baja concurrencia: adecuado para equipos pequeños que necesitan un chatbot con contexto largo sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de calidad (MMLU, HumanEval, GSM8K) ni medidas de latencia o throughput para esta conversión concreta.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 9,8 GB; los pesos int4 son 4,91 GiB y los int8 3,93 GiB, por lo que se necesita al menos 10-12 GB de memoria libre para cargar el modelo y el runtime.
- GPU recomendadas: no se especifican; el artefacto está orientado a CPU y, vía plugin Vulkan, a GPU de navegador.
- Compatibilidad con GPU de consumo: no verificada en la documentación; el soporte depende de OpenVINO y del plugin Vulkan, no de CUDA.
- Opciones de despliegue: OpenVINO GenAI 2026.4.1 (`ov_genai.LLMPipeline`), plugin openvino-vulkan-plugin para navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-int4-ov (este) | 14 000 M | No disponible | OpenVINO IR int4 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-14B (base) | 14 000 M | No disponible | safetensors | Apache-2.0 | Hugging Face |
| Otras conversiones int4 de Qwen3-14B | 14 000 M | No disponible | GGUF / GPTQ / AWQ (segun el caso) | Apache-2.0 | Hugging Face |

La comparación con alternativas de la misma categoría (otras cuantizaciones de Qwen3-14B) no puede completarse con datos de rendimiento porque no se han publicado métricas para esta conversión. La diferencia principal frente al modelo base es el formato y el tamaño en disco, no la arquitectura ni la licencia.

## Limitaciones y advertencias

- La cuantización es data-free: no hay calibración con dataset, lo que puede degradar la calidad frente a métodos como AWQ o GPTQ, especialmente en tareas de razonamiento y código.
- El ratio 0.8 deja un 20 % de pesos comprimibles en int8; el ahorro de memoria es real pero no equivale a un int4 puro.
- No se han publicado evaluaciones de calidad para esta conversión; no hay garantía de que el rendimiento coincida con el del modelo base.
- Riesgo de alucinación inherente al modelo base, no mitigado por la conversión.
- Idiomas soportados no documentados en esta ficha; conviene verificar el comportamiento multilingüe antes de usarlo en producción.
- Sesgos conocidos: no documentados en la información proporcionada; deben asumirse los del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero el autor advierte de que la carpeta de exportación no incluye fichero LICENSE ni NOTICE propio; hay que remitirse al repositorio del modelo base.
- El artefacto depende de versiones concretas de OpenVINO (2026.4.1) y NNCF (3.3.0); la compatibilidad con versiones futuras no está garantizada.
- El soporte en navegador depende de un plugin de terceros (openvino-vulkan-plugin) mantenido por el mismo autor, con madurez y soporte no verificados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pawanpaudel93/Qwen3-14B-int4-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Plugin Vulkan de OpenVINO: https://github.com/pawanpaudel93/openvino-vulkan-plugin
- OpenVINO GenAI: no se proporciona enlace directo en la información disponible.
