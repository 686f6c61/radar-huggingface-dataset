# rkazants/Qwen3.5-122B-A10B-ov-mxfp8

## Resumen

Qwen3.5-122B-A10B-ov-mxfp8 es una conversión del modelo Qwen3.5-122B-A10B al formato OpenVINO en precisión MXFP8, publicada por el usuario rkazants en Hugging Face. El nombre indica que se trata de un modelo de la familia Qwen 3.5 con 122.000 millones de parámetros totales y 10.000 millones activos, lo que corresponde a una arquitectura de mezcla de expertos (MoE) con activación dispersa, optimizada para inferencia en hardware Intel mediante el runtime OpenVINO.

La relevancia de esta publicación radica en que ofrece una variante cuantizada en MXFP8 (formato de punto flotante de 8 bits con bloque de escala compartida) pensada para despliegue en aceleradores Intel, lo que permite ejecutar un modelo de escala de 122B con solo 10B de parámetros activos por token en entornos con memoria limitada. La model card no incluye descripción técnica, datos de entrenamiento ni benchmarks, por lo que la mayoría de especificaciones deben considerarse no disponibles en la información proporcionada.

La ficha se basa exclusivamente en los metadatos de la publicación (ID, autor, licencia Apache 2.0, fechas de creación y actualización) y en la información implícita en el nombre del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), inferida del sufijo A10B; detalles internos no disponibles |
| Parámetros totales | 122B (según el nombre del repositorio) |
| Parámetros activos | 10B (según el nombre del repositorio) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP8 (formato OpenVINO) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO (formato ov-mxfp8); no se indica si incluye safetensors o GGUF |

## Arquitectura y entrenamiento

El nombre del repositorio sugiere una arquitectura de mezcla de expertos con 122.000 millones de parámetros totales y 10.000 millones activos por token, típica de los modelos Qwen de la serie MoE. Sin embargo, la model card no proporciona información sobre el número de expertos, la estrategia de enrutamiento, la longitud de contexto nativa ni la arquitectura de atención.

No hay datos disponibles sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la conversión a MXFP8 para OpenVINO, que reduce el ancho de bit de los pesos a 8 bits con escalas por bloque para mantener precisión en inferencia.

## Capacidades

- Generación de texto y razonamiento: capacidades inferidas de la familia Qwen 3.5, no documentadas en la model card.
- Generación de código y matemáticas: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas no está informado).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Inferencia en hardware Intel con OpenVINO: el formato MXFP8 y el runtime OpenVINO permiten desplegar el modelo en CPU, iGPU o NPU de Intel con menor huella de memoria que una versión en FP16, adecuado para entornos de borde o servidores Intel sin GPU NVIDIA.
- Servicio de chat con memoria limitada: al activar solo 10B de parámetros por token, el modelo puede atender conversaciones multi-turno en máquinas con VRAM o RAM moderada, siempre que el runtime OpenVINO gestione la carga de expertos.
- Prototipado de asistentes de código: si el modelo base conserva las capacidades de Qwen 3.5 para programación, podría integrarse en entornos de desarrollo con aceleración Intel; no obstante, no hay evidencia en la model card de que estas capacidades estén verificadas en esta conversión.
- Evaluación de cuantización MXFP8: este repositorio sirve como referencia para medir la degradación de precisión de MXFP8 frente a FP16/BF16 en un modelo MoE de 122B, útil para equipos que calibran despliegues en OpenVINO.
- Despliegue en clústeres heterogéneos: al estar en formato OpenVINO, puede combinarse con nodos Intel en pipelines de inferencia donde no hay GPUs NVIDIA disponibles.
- Investigación sobre eficiencia de MoE: el ratio 122B/10B lo hace interesante para estudiar el equilibrio entre capacidad total y coste computacional por token en entornos de investigación con presupuesto de hardware restringido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: con 122B parámetros en MXFP8 (8 bits), el peso del modelo ronda los 122 GB, más overhead de escalas y activaciones; no se dispone de cifras oficiales.
- GPU recomendadas: no disponibles; el formato OpenVINO está orientado a CPU, iGPU y NPU de Intel, no a GPU NVIDIA.
- ¿Cabe en GPU de consumo? No es probable con 122B parámetros en 8 bits (≈122 GB), salvo con descarga dinámica de expertos y almacenamiento en RAM/SSD, no documentada.
- Opciones de despliegue: OpenVINO Runtime (formato ov-mxfp8); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-122B-A10B-ov-mxfp8 | 122B | 10B | no disponible | Apache 2.0 | OpenVINO MXFP8 |
| Qwen3.5-122B-A10B (base) | 122B | 10B | no disponible | Apache 2.0 (inferida) | no disponible |
| Alternativas MoE de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card está vacía salvo la licencia; no hay documentación de sesgos, alucinaciones ni limitaciones conocidas.
- El campo de idiomas no está informado, por lo que no se puede garantizar soporte multilingüe.
- La cuantización MXFP8 puede introducir degradación de precisión frente a FP16/BF16; no hay evaluación publicada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen3.5-122B-A10B antes de producción.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que es una conversión reciente y no validada por la comunidad.
- El formato OpenVINO limita el despliegue a hardware y runtime Intel; no es directamente compatible con ecosistemas GPU como vLLM o TensorRT-LLM.
- No hay información sobre requisitos de memoria reales ni sobre si la conversión conserva todas las capacidades del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/rkazants/Qwen3.5-122B-A10B-ov-mxfp8
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
