# popcorn28/gemma-4-E4B-it-int8-ov

## Resumen

`popcorn28/gemma-4-E4B-it-int8-ov` es una conversión al formato OpenVINO IR (Intermediate Representation) del modelo multimodal `google/gemma-4-E4B-it`, con los pesos comprimidos a INT8 mediante NNCF. El modelo original lo desarrolla Google; este repositorio es una conversión de terceros publicada por el usuario `popcorn28` el 30 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

El pipeline declarado es `image-text-to-text`, es decir, un modelo de visión-lenguaje que acepta imágenes (y, según la model card, también audio mediante ficheros de embeddings adicionales) y genera texto conversacional. El repositorio ocupa 9,0 GB y usa la librería `openvino`. La conversión resulta relevante para desarrolladores que quieran desplegar el modelo sobre CPU, iGPU o NPU de Intel sin depender de CUDA, usando OpenVINO, Optimum Intel u OpenVINO Model Server.

El autor advierte explícitamente de que se trata de un modelo experimental: no ha sido validado por completo con OpenVINO y requiere una rama personalizada de `optimum-intel`. Los datos de arquitectura, número de parámetros y longitud de contexto del modelo base no aparecen en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; familia Gemma 4) |
| Parámetros totales | no disponible (la nomenclatura E4B del modelo base sugiere 4B, dato no confirmado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | pesos en INT8 (INT8_ASYM, group_size -1, vía NNCF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | OpenVINO IR (.xml / .bin) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base `google/gemma-4-E4B-it` (tipo de transformer, mecanismo de atención, composición del dataset o si hubo RLHF/DPO). Lo único documentado es que el pipeline es `image-text-to-text` y que el paquete incluye ficheros de embeddings de audio (`openvino_audio_embeddings_model.xml` y `.bin`), lo que indica soporte de entrada multimodal de imagen y audio en el runtime OpenVINO GenAI.

La innovación técnica de esta publicación no está en el entrenamiento, sino en la conversión: compresión de pesos con `nncf.compress_weights` en modo INT8_ASYM y `group_size` -1, generando un artefacto IR compatible con OpenVINO 2026.4.0+ y Optimum Intel 2.2.0+. Para el modo audio se recomienda OpenVINO 2026.5.1 y OpenVINO GenAI 2026.5.1.0, con `VLMPipeline` y audio mono a 16 kHz.

## Capacidades

- Generación de texto conversacional multimodal (entrada de imagen y texto en el mismo prompt).
- Entrada de audio a texto mediante el ejemplo `audio_to_text_chat.py` de OpenVINO GenAI (audio mono de 16 kHz).
- Modo de razonamiento opcional: el ejemplo con OpenVINO Model Server activa `chat_template_kwargs` con `enable_thinking` y expone `reasoning_content` en el stream.
- Interfaz compatible con la API de chat completions de OpenAI a través de OpenVINO Model Server (incluye el parámetro `tools`, aunque el ejemplo se envía vacío).
- Ejecución sobre CPU, GPU integrada Intel (dispositivo DRM) y otros dispositivos soportados por OpenVINO.

## Casos de uso

- Descripción y análisis de imágenes en local: el modelo recibe una imagen y una pregunta y genera texto descriptivo, útil para aplicaciones de accesibilidad o catálogos en máquinas sin GPU dedicada gracias al backend OpenVINO.
- Transcripción y resumen de audio en pipelines de reuniones: usando el paquete de embeddings de audio y `VLMPipeline` con audio de 16 kHz, se puede convertir una grabación a texto sin servicios en la nube.
- Despliegue como servidor compatible con OpenAI: con OpenVINO Model Server se expone el modelo en `http://localhost:8000/v1` y se consume desde clientes `openai`, lo que facilita integrarlo en aplicaciones ya existentes.
- Inferencia en Windows provisional: el binario OVMS para Windows permite levantar el modelo con una orden en línea de comandos, adecuado para demostraciones y prototipos en equipos de desarrollo.
- Procesamiento en contenedor sobre servidores Linux con GPU integrada: el ejemplo Docker de la model card habilita `/dev/dri`, de modo que el modelo puede ejecutarse en servidores con iGPU Intel sin hardware NVIDIA.
- Evaluación comparativa de cuantización: al ser una conversión INT8 del modelo original, sirve para medir la degradación de calidad frente a la versión sin cuantizar antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 9,0 GB en disco; la VRAM o memoria necesaria para inferencia no está indicada, aunque con pesos INT8 el modelo debería poder cargarse en memoria de 8–12 GB.
- GPU recomendadas: no disponible. El material describe despliegue sobre dispositivos Intel mediante OpenVINO (`/dev/dri` para GPU integrada) y sobre CPU.
- Compatibilidad con GPU de consumo: no confirmada; no se mencionan modelos concretos como RTX 4090 ni GPU Intel específicas.
- Opciones de despliegue documentadas: Optimum Intel (`OVModelForVisualCausalLM`), OpenVINO GenAI (`VLMPipeline`), OpenVINO Model Server (binario Windows o Docker con API OpenAI) y los cuadernos de OpenVINO Notebooks.
- Versiones mínimas: OpenVINO 2026.4.0+, Optimum Intel 2.2.0+, `transformers==5.5.4`; para audio, OpenVINO 2026.5.1 y OpenVINO GenAI 2026.5.1.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Cuantización | Licencia | Observaciones |
|---|---|---|---|---|
| popcorn28/gemma-4-E4B-it-int8-ov (este) | OpenVINO IR | INT8 asimétrica | Apache 2.0 | Conversión experimental de terceros, 0 descargas |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible | Modelo base original; el resto de datos no figura en la información |
| Otras conversiones OpenVINO de Gemma 4 | OpenVINO IR | no disponible | no disponible | La model card apunta a `OpenVINO/gemma-4-E4B-it-int8-ov` como alternativa en los ejemplos |

No se dispone de datos de rendimiento para comparar y no se han identificado en la información otros modelos comparables con especificaciones completas.

## Limitaciones y advertencias

- Modelo marcado como EXPERIMENTAL: no ha sido validado por completo con OpenVINO y depende de una rama personalizada de `optimum-intel`, por lo que no es recomendable en producción sin pruebas previas.
- Requiere versiones muy recientes del stack: OpenVINO 2026.4.0+ y Optimum Intel 2.2.0+; el modo audio exige además OpenVINO 2026.5.1 y GenAI 2026.5.1.0.
- Repositorio con 0 descargas y 0 likes: sin evidencia de uso ni validación por parte de la comunidad.
- La model card se corta en la sección "Limitations" sin contenido, por lo que no se documentan sesgos, riesgos de alucinación ni restricciones idiomáticas.
- Idiomas soportados no disponibles: no se puede asumir buen rendimiento multilingüe.
- El ejemplo de Model Server define `tools=[]`, así que el soporte real de function calling en este artefacto no está demostrado.
- Licencia Apache 2.0 declarada en el repositorio; conviene verificar la licencia del modelo base `google/gemma-4-E4B-it` antes de un uso comercial, ya que la información disponible no la incluye.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/popcorn28/gemma-4-E4B-it-int8-ov
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- NNCF: https://github.com/openvinotoolkit/nncf
- Guía de compresión de pesos: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Ejemplo audio a texto: https://github.com/openvinotoolkit/openvino.genai/blob/2026.5.1.0/samples/python/visual_language_chat/audio_to_text_chat.py
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- OpenVINO Notebooks (Gemma 4): https://openvinotoolkit.github.io/openvino_notebooks/?search=Gemma+4
- OpenVINO Model Server: https://github.com/openvinotoolkit/model_server
- Documentación OVMS baremetal: https://docs.openvino.ai/ovms_baremetal
