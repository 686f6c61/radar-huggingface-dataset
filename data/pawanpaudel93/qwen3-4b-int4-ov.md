# pawanpaudel93/Qwen3-4B-int4-ov

## Resumen

Qwen3-4B-int4-ov es una versión cuantizada del modelo Qwen3-4B de Alibaba Qwen, exportada al formato OpenVINO IR con compresión de pesos a int4 mediante NNCF. El autor del artefacto es pawanpaudel93, que publica esta conversión como un derivado del modelo base original, sin reentrenamiento ni ajuste fino. El objetivo es permitir la inferencia del modelo en hardware Intel (CPU y GPU integrada) con un consumo de memoria reducido, manteniendo la licencia Apache-2.0 del modelo original.

El modelo base Qwen3-4B es un transformer denso de 4.000 millones de parámetros perteneciente a la familia Qwen3, que incorpora modo de razonamiento (etiquetas think) y modo no-thinking, soporte multilingüe amplio y capacidades de generación de texto, código y tool calling. Esta conversión concreta no añade capacidades nuevas: se limita a ofrecer los mismos pesos en un formato optimizado para el runtime OpenVINO.

La relevancia de esta ficha radica en que el artefacto ocupa 2,7 GB en el repositorio y comprime los pesos a 1,35 GiB en int4 (más 1,05 GiB en int8), lo que lo hace desplegable en equipos sin GPU dedicada. Es un ejemplo típico de cuantización data-free: no se usó dataset de calibración, AWQ, GPTQ ni corrección LoRA, lo que simplifica la reproducibilidad pero limita la calidad frente a métodos con calibración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B), exportado a OpenVINO IR |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base Qwen3-4B) |
| Tipos de cuantizacion | int4 simetrico (group_size 64, ratio 0.8) con backup int8 simetrico; embedding y output head en int8_sym |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (`openvino_model.xml` / `.bin`) con tokenizer y detokenizer OpenVINO |

## Arquitectura y entrenamiento

El artefacto no entrena ni ajusta el modelo: es una conversión del checkpoint Qwen/Qwen3-4B (revisión `1cfa9a7208912126459214e8b04321603b3df60c`) al formato OpenVINO IR mediante `optimum-cli export openvino` con la tarea `text-generation-with-past`. La arquitectura subyacente es la del transformer denso de Qwen3-4B, con atención causal estándar y soporte de caché KV, que es lo que permite la tarea con pasado.

La compresión se realizó con NNCF en modo data-free: cuantización simétrica int4 con group_size 64 y ratio 0.8, lo que significa que aproximadamente el 80% de los pesos comprimibles quedan en int4 y el resto en la precisión de respaldo int8_sym, seleccionados según `weight_quantization_error`. No se aplicaron AWQ, scale_estimation, GPTQ ni corrección LoRA, y no se excluyó ningún scope (`ignored_scope: none`). Las capas de embedding y la cabeza de salida se mantienen en int8_sym (`all_layers: False`). Las versiones de herramientas registradas en `rt_info` son OpenVINO 2026.4.1, NNCF 3.3.0, optimum-intel 2.3.0, transformers 5.15.1 y PyTorch 2.15.0+cpu.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base Qwen3-4B.
- Razonamiento en modo thinking y modo no-thinking (etiquetas think), según las capacidades del modelo base.
- Generación de código y resolución de problemas matemáticos, en la medida en que lo soporte Qwen3-4B.
- Soporte de tool calling y function calling, dependiente del modelo base.
- Capacidades multilingües del modelo base (no detalladas en la información disponible para esta conversión).
- Inferencia en CPU Intel y en GPU mediante el plugin OpenVINO VULKAN (usado en el Cascadia Web Playground del autor).
- No se documentan capacidades de visión ni audio en esta conversión.

## Casos de uso

- Despliegue en portátiles y equipos de escritorio sin GPU dedicada: el pipeline `ov_genai.LLMPipeline(path, "CPU")` permite ejecutar el modelo con 1,35 GiB de pesos int4, adecuado para prototipos y demos locales.
- Asistentes conversacionales en el navegador: el autor integra este modelo en el Cascadia Web Playground mediante el plugin OpenVINO VULKAN, lo que habilita inferencia en GPU del navegador sin backend remoto.
- Aplicaciones de escritorio con requisitos de privacidad: al ejecutarse en local sobre CPU, los datos no salen del equipo, útil para procesamiento de texto sensible en entornos controlados.
- Generación de texto por lotes en servidores sin aceleradores: la compresión int4 reduce la huella de memoria y permite ejecutar varias instancias en un mismo host con CPU Intel.
- Evaluación y benchmarking de cuantización: sirve como referencia para comparar la calidad de una cuantización data-free int4 frente al modelo base en tareas de generación y razonamiento.
- Educación y experimentación con OpenVINO: el repositorio incluye el comando de exportación exacto, lo que facilita reproducir la conversión y estudiar el efecto de los parámetros de NNCF.
- Integración en pipelines de CI para pruebas de regresión de calidad: al ser un artefacto ligero, se puede cargar en tests automatizados que verifiquen que las respuestas del modelo cuantizado no se degradan respecto a umbrales definidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: pesos int4 de 1,35 GiB más 1,05 GiB en int8 para las capas de respaldo; el repositorio completo ocupa 2,7 GB. El consumo en ejecución añade la caché KV, cuyo tamaño depende de la longitud de contexto configurada (no disponible).
- GPU recomendadas: no se especifican en la información disponible; el artefacto está orientado a CPU Intel y al plugin OpenVINO VULKAN para GPU.
- Cabe en CPU consumer y en equipos sin GPU dedicada; también en iGPU Intel compatibles con OpenVINO.
- Opciones de despliegue: OpenVINO GenAI (`openvino-genai==2026.4.1`) con `LLMPipeline` sobre "CPU"; plugin OpenVINO VULKAN para GPU en navegador. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-int4-ov (este) | 4.000 M | no disponible | OpenVINO IR int4/int8 | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B (base) | 4.000 M | no disponible | safetensors | Apache-2.0 | Hugging Face (modelo original) |
| Otras conversiones int4 de Qwen3-4B (GGUF, AWQ, GPTQ) | 4.000 M | no disponible | GGUF / safetensors cuantizado | Apache-2.0 (heredada) | no disponible en la informacion proporcionada |

La comparación de rendimiento entre estas variantes no está disponible: no se han publicado benchmarks para esta conversión ni se dispone de métricas del modelo base en la información proporcionada.

## Limitaciones y advertencias

- La cuantización es data-free: no se usó dataset de calibración, AWQ, GPTQ ni corrección LoRA, por lo que la degradación de calidad respecto al modelo base no está medida ni documentada.
- El ratio 0.8 deja un 20% de pesos comprimibles en int8, lo que implica un tamaño mayor que una cuantización int4 pura; no debe interpretarse como int4 completo.
- El repositorio no incluye archivo LICENSE ni NOTICE propio; la licencia Apache-2.0 se hereda del modelo base y debe verificarse en el repositorio original de Qwen.
- Riesgo de alucinación inherente al modelo base Qwen3-4B; la cuantización puede amplificarlo en tareas de razonamiento largo.
- No se documentan los idiomas soportados en esta conversión; la cobertura multilingüe depende del modelo base y no está verificada aquí.
- La longitud de contexto efectiva no se indica en la información disponible; debe consultarse en la model card de Qwen3-4B.
- El formato OpenVINO IR limita el despliegue a runtimes OpenVINO; no es directamente compatible con vLLM, llama.cpp u Ollama sin conversión adicional.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.
- El plugin OpenVINO VULKAN usado en el playground del autor es un proyecto personal; su madurez y soporte no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/pawanpaudel93/Qwen3-4B-int4-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio del plugin OpenVINO VULKAN: https://github.com/pawanpaudel93/openvino-vulkan-plugin
