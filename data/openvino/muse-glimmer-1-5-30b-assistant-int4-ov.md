# OpenVINO/Muse-Glimmer-1.5-30B-assistant-int4-ov

## Resumen

Muse-Glimmer-1.5-30B-assistant-int4-ov es la conversion al formato OpenVINO IR de un modelo borrador (draft model) DFlash-2 diseñado para decodificacion especulativa junto a Muse-Glimmer-1.5-30B-int4-ov. El modelo original, Muse-Glimmer-1.5-30B-assistant, lo desarrolla Meta Inc. y esta orientado a generacion de texto conversacional en el rol de asistente. La version publicada por OpenVINO (Intel) mantiene los pesos de 4 bits del checkpoint oficial entrenado con quantization-aware training (Muse-Glimmer-1.5-30B-INT4-assistant), sin recuantizacion adicional.

La relevancia de esta ficha radica en que no se trata de un modelo autonomo, sino de un componente auxiliar que acelera la inferencia del modelo principal mediante decodificacion especulativa: el borrador propone varios tokens candidatos que el modelo principal verifica en paralelo. El repositorio ocupa 2,0 GB, lo que concuerda con un modelo borrador compacto en int4.

Se trata de un modelo marcado como experimental por el propio autor: no ha sido validado completamente con OpenVINO y depende de versiones de desarrollo de Optimum Intel y OpenVINO GenAI (builds nocturnos 2027.0.0.dev20261218 o superiores). La licencia heredada del modelo original es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2 (modelo borrador para decodificacion especulativa); arquitectura base no detallada en la informacion disponible |
| Parametros totales | No disponible (el modelo base se denomina 30B, pero el borrador no declara su numero de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 (pesos de 4 bits del checkpoint QAT oficial, sin recuantizacion) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (Intermediate Representation) |

## Arquitectura y entrenamiento

El modelo es un borrador DFlash-2 para decodificacion especulativa, pensado para emparejarse con Muse-Glimmer-1.5-30B-int4-ov. En decodificacion especulativa, un modelo pequeno y rapido genera propuestas de tokens que el modelo principal valida en una sola pasada, reduciendo el numero de pasos secuenciales y aumentando el throughput. La model card indica que conserva los pesos de 4 bits del checkpoint Muse-Glimmer-1.5-30B-INT4-assistant, que fue entrenado con quantization-aware training, de modo que no se ha aplicado una recuantizacion posterior que pudiera degradar la calidad del borrador.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales del borrador. La unica referencia arquitectonica explicita es la familia DFlash-2 y su rol como draft model. El modelo base pertenece a la familia Qwen3 segun las etiquetas del repositorio, aunque la model card no detalla la arquitectura interna del borrador.

## Capacidades

- Generacion de texto como modelo borrador: propone tokens candidatos para que el modelo principal Muse-Glimmer-1.5-30B-int4-ov los verifique en decodificacion especulativa.
- No es un modelo autonomo: la model card indica explicitamente que el borrador no puede usarse por si solo.
- Integracion con OpenVINO GenAI mediante `ov_genai.draft_model` y `VLMPipeline` con `draft_model` como parametro.
- Soporte de parametros de generacion como `num_assistant_tokens` (numero de tokens propuestos por paso) y contexto extra `reasoning_effort`.
- Compatibilidad con el pipeline de chat (`ChatHistory`) de OpenVINO GenAI.
- Capacidades multilingues: no disponibles.
- Tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Aceleracion de inferencia en CPU con OpenVINO: emparejar este borrador con Muse-Glimmer-1.5-30B-int4-ov en `VLMPipeline` para reducir la latencia de generacion en equipos sin GPU dedicada, aprovechando la decodificacion especulativa sobre CPU.
- Despliegue en portatiles y equipos de escritorio con Intel: usar el stack OpenVINO GenAI para servir el modelo principal con el borrador en entornos donde no hay acceso a GPU NVIDIA, con un coste de memoria adicional reducido (repo de 2,0 GB).
- Servicios de chat conversacional de baja latencia: integrar el par principal+borrador en una API de chat multi-turno usando `ChatHistory`, ajustando `num_assistant_tokens` segun la tasa de aceptacion observada.
- Prototipado de pipelines de generacion en edge: validar el rendimiento de la decodificacion especulativa en dispositivos Intel antes de decidir la arquitectura de despliegue definitiva.
- Evaluacion comparativa de tecnicas de aceleracion: medir el speedup del borrador DFlash-2 frente a inferencia sin decodificacion especulativa en el mismo modelo principal, con distintas configuraciones de `num_assistant_tokens`.
- Investigacion sobre decodificacion especulativa con pesos int4: estudiar como se comporta un borrador que conserva los pesos QAT de 4 bits sin recuantizar, en comparacion con borradores cuantizados de forma independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para el borrador: el repositorio ocupa 2,0 GB en disco; se requiere ademas el modelo principal Muse-Glimmer-1.5-30B-int4-ov, cuyo consumo no se detalla en la informacion disponible.
- GPU recomendadas: no disponible. El ejemplo de la model card usa `device = "CPU"`, lo que sugiere que el caso de uso principal es inferencia en CPU con OpenVINO.
- Cabe en GPU consumer: no disponible (no se especifica el consumo total del par principal+borrador).
- Opciones de despliegue: OpenVINO GenAI (`openvino-genai`, `openvino-tokenizers`) con builds nocturnos 2027.0.0.dev20261218 o superiores; requiere `ATTENTION_BACKEND="PA"` en el ejemplo.
- Latencia y throughput: no disponibles. La model card no publica cifras de speedup ni de tokens por segundo.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (borradores para decodificacion especulativa en formato OpenVINO IR).

## Limitaciones y advertencias

- Modelo experimental: la model card advierte que no ha sido validado completamente con OpenVINO y que usa versiones de desarrollo de Optimum Intel y OpenVINO GenAI.
- No es un modelo autonomo: no puede usarse sin el modelo principal Muse-Glimmer-1.5-30B-int4-ov.
- Dependencia de builds nocturnos: requiere OpenVINO nightly 2027.0.0.dev20261218 o superior, lo que implica inestabilidad potencial en produccion.
- Sesgos conocidos: no disponibles; la model card remite a la del modelo original.
- Riesgo de alucinacion: no evaluado en la informacion disponible; depende del modelo principal.
- Limitaciones de contexto o idioma: no disponibles.
- Licencia: Apache 2.0, permisiva para uso comercial, pero sujeta a los terminos del modelo original de Meta Inc.
- Caveat de produccion: al ser un componente de decodificacion especulativa, su rendimiento efectivo depende de la tasa de aceptacion de tokens del modelo principal; no se publican metricas al respecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OpenVINO/Muse-Glimmer-1.5-30B-assistant-int4-ov
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Checkpoint QAT: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Modelo principal OpenVINO: https://huggingface.co/OpenVINO/Muse-Glimmer-1.5-30B-int4-ov
- Licencia: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant/blob/main/LICENSE
- Documentacion OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- OpenVINO GenAI (repositorio): https://github.com/openvinotoolkit/openvino.genai
- Documentacion de inferencia con GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- Muestras de OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai?tab=readme-ov-file#openvino-genai-samples
- Principios de derechos humanos de Intel: https://www.intel.com/content/dam/www/central-libraries/us/en/documents/policy-human-rights.pdf
