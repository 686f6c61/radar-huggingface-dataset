# OpenVINO/gemma-4-E2B-it-int4-ov

## Resumen

`OpenVINO/gemma-4-E2B-it-int4-ov` es la version cuantizada a INT4 del modelo multimodal `google/gemma-4-E2B-it` de Google, convertida al formato OpenVINO IR (Intermediate Representation) por el equipo de OpenVINO. El modelo original es un modelo de lenguaje y vision de tipo "E2B" (variante eficiente de 2.000 millones de parametros aproximadamente), disenado para tareas de comprension de imagen y texto, conversacion multimodal y razonamiento con un enfoque en eficiencia computacional.

El paquete incluye pesos comprimidos a INT4 mediante NNCF (`nncf.compress_weights` con modo INT4_ASYM, group_size 128 y ratio 1.0), lo que reduce significativamente el tamano del repositorio (5,0 GB) y permite su despliegue en hardware Intel (CPU, GPU integrada, NPU) mediante OpenVINO. Ademas, incluye embeddings de audio (`openvino_audio_embeddings_model.xml/.bin`) que habilitan entrada de audio a traves de OpenVINO GenAI, ampliando sus capacidades a audio-a-texto.

La relevancia de esta ficha radica en que ofrece una via de despliegue optimizada y de bajo consumo para un modelo multimodal de Google, con licencia Apache 2.0, compatible con Optimum Intel y OpenVINO Model Server, lo que facilita su integracion en entornos de produccion con hardware Intel y en aplicaciones de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), variante E2B de Gemma 4; no se detalla si es MoE o densa en la informacion disponible |
| Parametros totales | No disponible (el nombre "E2B" sugiere ~2.000 millones, pero no se confirma) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 asimetrica (INT4_ASYM), group_size 128, ratio 1.0 (NNCF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (XML/BIN); incluye `openvino_audio_embeddings_model.xml/.bin` |
| Tamano del repositorio | 5,0 GB |
| Version de OpenVINO requerida | 2026.4.0 o superior |
| Version de Optimum Intel requerida | 2.2.0 o superior |
| Pipeline | image-text-to-text (y audio-to-text via OpenVINO GenAI) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E2B-it` es un modelo multimodal de la familia Gemma 4 de Google, disenado para procesar imagenes y texto (pipeline `image-text-to-text`) y, segun la model card, tambien audio mediante los embeddings incluidos en este paquete OpenVINO. La arquitectura concreta (transformer denso o MoE, atencion lineal, etc.) no se especifica en la informacion proporcionada; el sufijo "E2B" indica una variante eficiente de aproximadamente 2.000 millones de parametros, orientada a despliegue en dispositivos con recursos limitados.

La cuantizacion se realizo con `nncf.compress_weights` en modo INT4 asimetrico con group_size 128 y ratio 1.0, comprimiendo todos los pesos a 4 bits. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La model card remite a la ficha original de Google para detalles de entrenamiento y limitaciones.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Comprension de imagen y texto (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales.
- Entrada de audio: el paquete incluye embeddings de audio y soporte en OpenVINO GenAI para audio-to-text (ejemplo con audio mono de 16 kHz).
- Modo de razonamiento ("thinking"): el ejemplo con OpenVINO Model Server muestra el parametro `enable_thinking` y la exposicion de `reasoning_content` en la respuesta, lo que indica soporte de etiquetas think.
- Soporte de tool calling / function calling: el ejemplo de cliente OpenAI incluye el parametro `tools=[]`, lo que sugiere compatibilidad con herramientas, aunque no se detalla su funcionamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Integracion con el ecosistema OpenAI API mediante OpenVINO Model Server.

## Casos de uso

- **Atencion al cliente multimodal**: el modelo puede gestionar conversaciones multi-turno en las que el usuario envia imagenes (por ejemplo, capturas de pantalla de errores o productos danados) y el modelo responde con texto. Su naturaleza image-text-to-text y el tag `conversational` lo hacen adecuado para asistentes de soporte que necesitan interpretar contenido visual.
- **Analisis de imagenes en el borde**: gracias a la cuantizacion INT4 y al despliegue con OpenVINO en CPU/GPU/NPU Intel, el modelo puede ejecutarse en dispositivos sin GPU dedicada para tareas como inspeccion visual de calidad o clasificacion de imagenes en entornos industriales.
- **Transcripcion y comprension de audio**: con los embeddings de audio incluidos y el ejemplo `audio_to_text_chat.py` de OpenVINO GenAI, el modelo puede convertir audio de 16 kHz a texto, util para notas de voz, accesibilidad o asistentes por voz.
- **Asistentes con razonamiento paso a paso**: el soporte de `enable_thinking` permite activar un modo de razonamiento que expone `reasoning_content`, adecuado para tareas que requieren cadenas de pensamiento antes de la respuesta final, como resolucion de problemas tecnicos.
- **Integracion en pipelines con API compatible con OpenAI**: mediante OpenVINO Model Server, el modelo se expone como endpoint `/v1` compatible con el cliente OpenAI, lo que facilita su integracion en aplicaciones existentes que ya usan esa interfaz, incluyendo streaming de respuestas.
- **Prototipado y experimentacion en notebooks**: el modelo es compatible con Optimum Intel y con los OpenVINO Notebooks (busqueda "Gemma 4"), lo que permite a desarrolladores e investigadores probar rapidamente el modelo en entornos Jupyter sin necesidad de infraestructura GPU.
- **Despliegue en Windows y contenedores Docker**: la model card proporciona instrucciones para desplegar con el binario de OVMS en Windows y en contenedor Docker con soporte de GPU Intel (`/dev/dri`), lo que cubre escenarios de produccion en entornos corporativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: el repositorio ocupa 5,0 GB en disco; con cuantizacion INT4, la inferencia requiere aproximadamente ese orden de memoria (no se proporciona una cifra exacta de VRAM).
- **GPU recomendadas**: el modelo esta optimizado para hardware Intel mediante OpenVINO (CPU, GPU integrada Intel y NPU). No se especifican requisitos para GPUs NVIDIA o AMD.
- **Compatibilidad con GPU de consumo**: no se indica explicitamente; al ser un modelo de ~2.000 millones de parametros en INT4, es plausible que quepa en GPUs de consumo, pero no hay datos confirmados en la informacion disponible.
- **Opciones de despliegue**:
  - Optimum Intel (`OVModelForVisualCausalLM`) con Transformers 5.5.4.
  - OpenVINO GenAI (`VLMPipeline`) para audio-to-text.
  - OpenVINO Model Server (OVMS) con API compatible con OpenAI, en Windows (binario) o Docker.
  - OpenVINO Notebooks para ejemplos interactivos.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo base es `google/gemma-4-E2B-it` (version sin cuantizar, en formato original de Google), del que esta ficha es una conversion cuantizada a INT4 para OpenVINO; sin embargo, no se han proporcionado datos comparativos de rendimiento, contexto o licencia de alternativas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OpenVINO/gemma-4-E2B-it-int4-ov | No disponible (~2B por nombre) | No disponible | Apache 2.0 | OpenVINO IR INT4 | Version cuantizada para OpenVINO |
| google/gemma-4-E2B-it | No disponible (~2B por nombre) | No disponible | Apache 2.0 | Original (no disponible) | Modelo base sin cuantizar |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | Sin datos en la informacion proporcionada |

## Limitaciones y advertencias

- **Sesgos conocidos**: no se detallan en la informacion proporcionada; la model card remite a la ficha original de Google para limitaciones.
- **Riesgo de alucinacion**: no se cuantifica, pero es inherente a los modelos de lenguaje; se recomienda validacion en produccion.
- **Limitaciones de contexto e idioma**: la longitud de contexto y los idiomas soportados no estan disponibles, lo que impide evaluar su idoneidad para tareas multilingues o de contexto largo.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero se debe verificar que la licencia del modelo base `google/gemma-4-E2B-it` sea compatible (la ficha indica Apache 2.0 para este paquete).
- **Dependencias de version**: requiere OpenVINO 2026.4.0 o superior y Optimum Intel 2.2.0 o superior; para audio, OpenVINO 2026.5.1 y OpenVINO GenAI 2026.5.1.0. Versiones inferiores pueden no funcionar.
- **Cuantizacion INT4**: la compresion a 4 bits puede degradar la precision respecto al modelo original; no se han publicado evaluaciones de la perdida de calidad.
- **Entrada de audio**: requiere mantener los archivos `openvino_audio_embeddings_model.xml` y `.bin` en el directorio del modelo; sin ellos, la entrada de audio no esta disponible.
- **Hardware**: el modelo esta orientado a hardware Intel con OpenVINO; su uso en GPUs NVIDIA/AMD no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVINO/gemma-4-E2B-it-int4-ov
- Modelo base original: https://huggingface.co/google/gemma-4-E2B-it
- Documentacion del formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- NNCF (herramienta de cuantizacion): https://github.com/openvinotoolkit/nncf
- Guia de optimizacion de modelos OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Ejemplo audio-to-text chat: https://github.com/openvinotoolkit/openvino.genai/blob/2026.5.1.0/samples/python/visual_language_chat/audio_to_text_chat.py
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- OpenVINO Notebooks (Gemma 4): https://openvinotoolkit.github.io/openvino_notebooks/?search=Gemma+4
- OpenVINO Model Server: https://github.com/openvinotoolkit/model_server
- Documentacion OVMS baremetal: https://docs.openvino.ai/ovms_baremetal
