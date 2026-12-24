# qualcomm/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal de tipo mixture-of-experts (MoE) desarrollado originalmente por Alibaba Cloud y redistribuido por Qualcomm en una version optimizada para dispositivos con sus chips. Combina 35.000 millones de parametros totales con solo 3.000 millones activos por token, e integra atencion lineal Gated DeltaNet junto con atencion dispersa (sparse attention) y un codificador de vision, lo que le permite aceptar texto e imagenes y producir texto.

La relevancia de esta ficha radica en que Qualcomm publica los artefactos ya exportados para su runtime GenieX basado en llama.cpp, con cuantizacion UD-Q4_K_M del repositorio de Unsloth, de modo que el modelo puede ejecutarse en hardware Snapdragon X Elite sin necesidad de conversiones manuales. La ventana de contexto nativa alcanza 1.048.576 tokens, una cifra notable en el segmento de despliegue en dispositivo.

La distribucion se ampara en licencia Apache 2.0, aunque la model card impone restricciones de uso adicionales en una lista amplia de ambitos sensibles (justicia, biometria, empleo, infraestructuras criticas, entre otros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet (atencion lineal), atencion dispersa, capas MoE y codificador de vision |
| Parametros totales | 35B |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256 por token) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | UD-Q4_K_M (Unsloth Dynamic) para GenieX llama.cpp; otras precisiones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con restricciones de uso adicionales en la model card) |
| Formato de pesos | GGUF (exportado para GenieX llama.cpp); repositorio en PyTorch |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida que sustituye parte de la atencion estandar por Gated DeltaNet, una forma de atencion lineal, combinada con atencion dispersa. Las capas feed-forward son mixture-of-experts con 256 expertos, de los cuales 8 enrutados y 1 compartido se activan por token, lo que explica la relacion 35B totales / 3B activos. Ademas incorpora un codificador de vision que habilita la entrada de imagenes junto con texto (modelo VLM).

No se dispone en la informacion proporcionada de datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni sobre el uso de RLHF, DPO u otras tecnicas de alineamiento. Tampoco se documentan innovaciones adicionales como decodificacion especulativa en esta ficha de Qualcomm; la informacion se limita a la arquitectura y a los artefactos de despliegue.

## Capacidades

- Generacion de texto con ventana de contexto de hasta 1.048.576 tokens.
- Entrada multimodal: acepta texto e imagenes y genera texto (pipeline text-generation).
- Razonamiento y generacion de codigo: capacidad esperable en un LLM de su clase, aunque no se documentan benchmarks en la informacion disponible.
- Eficiencia computacional: solo 3B parametros activos por token, adecuado para despliegue en dispositivo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no listados).
- Capacidades especiales (modo pensamiento, audio, etc.): no disponible.

## Casos de uso

- Asistentes en dispositivo para portatiles Snapdragon X Elite: el modelo corre en GenieX llama.cpp con cuantizacion Q4_K_M a 9-20 tokens por segundo con contextos de 512 a 4096 tokens, lo que permite asistentes locales sin dependencia de la nube.
- Analisis de imagenes con descripcion textual: gracias al codificador de vision integrado, puede recibir una imagen junto con una pregunta y devolver una respuesta en texto, util en aplicaciones de accesibilidad o revision de documentos escaneados.
- Procesamiento de documentos extensos: con 1M tokens de contexto, resulta adecuado para resumir o extraer informacion de manuales, contratos o transcripciones largas sin trocear.
- Generacion de codigo asistida en el IDE: modelo de 35B con 3B activos, suficientemente capaz para autocompletado y explicacion de codigo, y con huella de memoria reducida al estar cuantizado a 4 bits.
- Prototipado de pipelines multimodales: al estar disponible en GGUF y con codigo de exportacion en Qualcomm AI Hub Models, sirve como base para experimentar con variantes fine-tuned y formas de entrada personalizadas.
- Educacion tecnica y demostraciones offline: su despliegue en Snapdragon X Elite permite ejecutar demos sin red, relevante en entornos con conectividad limitada o requisitos de privacidad.
- Percepcion asistida en dispositivos de borde: combinado con camaras o pantallas, puede describir escenas o extraer texto de imagenes capturadas en tiempo real, aunque el rendimiento a contextos largos es limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son de throughput en Snapdragon X Elite con runtime GENIEX_LLAMACPP y precision q4_k_m:

| Contexto | Tokens por segundo (rango observado) |
|---|---|
| 512 tokens | 9,01 - 19,86 |
| 4096 tokens | 8,65 - 17,93 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 35B parametros y cuantizacion de 4 bits, el peso ronda los 18-20 GB, aunque no se confirma en la documentacion.
- GPU recomendadas: no listadas en la informacion proporcionada; el foco de Qualcomm es hardware Snapdragon X Elite.
- Ejecucion en GPU de consumo: no confirmada; el modelo puede no caber en GPUs consumer de 16 GB a 4 bits sin offload, pero no hay dato verificado.
- Opciones de despliegue: runtime GenieX basado en llama.cpp (GENIEX_LLAMACPP); exportacion mediante libreria Qualcomm AI Hub Models; tambien se menciona disponibilidad de GGUF en Unsloth, compatible con llama.cpp genericamente.
- Latencia y throughput: entre 9 y 20 tokens por segundo en Snapdragon X Elite con contexto de 512 tokens, y entre 8,6 y 17,9 tokens por segundo con 4096 tokens, segun la tabla de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (Qualcomm) | 35B totales / 3B activos | 1.048.576 tokens | Apache 2.0 (+ restricciones en model card) | Hugging Face y Qualcomm AI Hub |
| Qwen4-35B-A3B (Alibaba Cloud) | 35B totales / 3B activos | 1.048.576 tokens | Apache 2.0 | Hugging Face (repo original) |
| Otros MoE de 30-40B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: inherente a los LLM; no hay evaluacion cuantitativa publicada en la informacion disponible.
- Sesgos: no se documentan analisis de sesgos en la model card.
- Idiomas: los idiomas soportados no estan disponibles, por lo que no se garantiza un rendimiento adecuado en castellano ni en otros idiomas especificos.
- Restricciones de licencia: ademas de la licencia Apache 2.0, la model card prohibe su uso en ambitos como justicia, biometria, gestion de empleo y trabajadores, sistemas de scoring social, aplicaciones de orden publico, control de infraestructuras criticas, identificacion biometrica remota en tiempo real, recomendacion en redes sociales, extraccion de imagenes faciales y manipulacion subliminal. Es necesario revisar estas clausulas antes de un despliegue comercial.
- Rendimiento limitado a contextos largos: con 4096 tokens el throughput cae respecto a 512 (9-18 frente a 9-20 tokens por segundo), por lo que los contextos muy largos pueden ser poco practicos en dispositivo.
- El modelo se distribuye como artefactos exportados para GenieX llama.cpp; usarlo con otros runtimes requiere conversion o exportacion adicional.
- El uso en entornos de produccion debe considerar que la ficha de Qualcomm no documenta evaluaciones de calidad (MMLU, HumanEval, etc.), solo throughput en dispositivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/Qwen4-35B-A3B
- Repositorio original en Hugging Face: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/qwen4_35b_a3b
- Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/qwen4_35b_a3b
- Quickstart de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- GitHub de Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models
- Repositorio GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Descarga directa UD-Q4_K_M: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/resolve/main/UD-Q4_K_M/Qwen4-35B-A3B-UD-Q4_K_M-00001-of-00002.gguf
- Comunidad Slack de Qualcomm AI Hub: https://aihub.qualcomm.com/community/slack
- Contacto de soporte: mailto:ai-hub-support@qti.qualcomm.com
- Sitio web de Qualcomm: https://www.qualcomm.com/
- Wikipedia de Qualcomm: https://en.wikipedia.org/wiki/Qualcomm
- Centro de software de Qualcomm: https://softwarecenter.qualcomm.com/
