# OpenVINO/Phi-3.5-mini-instruct-int4-cw-ov

## Resumen

Phi-3.5-mini-instruct-int4-cw-ov es la version cuantizada y convertida a formato OpenVINO IR del modelo Phi-3.5-mini-instruct de Microsoft, publicada por el equipo de OpenVINO. El modelo original es un transformer decoder-only de 3.800 millones de parametros, disenado por Microsoft para tareas de razonamiento, generacion de codigo y comprension multilingue en entornos con recursos limitados. Esta variante comprime los pesos a INT4 simetrico (int4_sym) mediante NNCF, reduciendo el espacio en disco a 6,0 GB y permitiendo la inferencia en la NPU integrada de los procesadores Intel Core Ultra.

La relevancia de esta ficha radica en que demuestra el despliegue de un LLM de 3.800 millones de parametros en hardware cliente (PC con NPU Intel), sin GPU dedicada, usando el runtime OpenVINO 2026.5.1 y la libreria OpenVINO GenAI. Es una opcion practica para desarrolladores que quieren ejecutar inferencia de LLM en local en portatiles y equipos de sobremesa con Intel Core Ultra Series 1, 200V o Series 3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-3.5-mini-instruct) |
| Parametros totales | 3.800 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 simetrico (int4_sym), compresion channel-wise con NNCF, ratio 1 |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (Intermediate Representation) |

## Arquitectura y entrenamiento

El modelo base Phi-3.5-mini-instruct es un transformer decoder-only de 3.800 millones de parametros desarrollado por Microsoft. Esta variante no modifica la arquitectura: se limita a convertir los pesos al formato OpenVINO IR y a comprimirlos a INT4 simetrico mediante `nncf.compress_weights` con ratio 1 y compresion channel-wise. El objetivo es habilitar la ejecucion en la NPU integrada de los procesadores Intel Core Ultra.

La model card de esta variante no detalla el proceso de entrenamiento del modelo original (numero de tokens, composicion del dataset, si hubo RLHF o DPO). Esa informacion debe consultarse en la model card de `microsoft/Phi-3.5-mini-instruct`. La innovacion tecnica destacable de esta ficha es la propia cuantizacion INT4 channel-wise optimizada para NPU, que reduce el tamano del repositorio a 6,0 GB y permite inferencia en hardware cliente sin GPU dedicada.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados de Phi-3.5-mini-instruct.
- Generacion de codigo y resolucion de problemas matematicos, segun las capacidades del modelo base.
- Capacidades multilingues del modelo base (la lista concreta de idiomas no esta disponible en la informacion proporcionada).
- Inferencia en NPU integrada de Intel Core Ultra Series 1, 200V y Series 3, y Core Series 3.
- Ejecucion mediante OpenVINO GenAI con `LLMPipeline` sobre el dispositivo `NPU`.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada para esta variante.

## Casos de uso

- Asistentes locales en portatiles con Intel Core Ultra: el modelo se ejecuta en la NPU integrada mediante OpenVINO GenAI, sin GPU dedicada, lo que permite asistentes de texto y resumen en local con baja latencia y sin conexion a la nube.
- Generacion de codigo en el IDE en equipos de desarrollo: al caber en 6,0 GB de pesos INT4 y ejecutarse en NPU, se puede integrar en extensiones de editor para autocompletado y explicacion de codigo en local.
- Procesamiento de documentos en el dispositivo: resumen y extraccion de informacion de documentos ofimaticos en aplicaciones de escritorio, aprovechando la inferencia local para mantener la privacidad de los datos.
- Chatbot de atencion al cliente embebido en aplicaciones de escritorio: el modelo puede gestionar conversaciones multi-turno en local, aunque la longitud de contexto concreta no esta disponible en la informacion proporcionada.
- Prototipado de agentes y pipelines de IA generativa: la API de OpenVINO GenAI permite construir prototipos de agentes y flujos multi-paso en hardware cliente antes de escalar a servidor.
- Educacion y demos de IA en el aula: al ejecutarse en hardware Intel Core Ultra comun, sirve para demostrar conceptos de LLM, cuantizacion e inferencia en NPU sin infraestructura de GPU.
- Validacion de cuantizacion INT4: util para investigadores que quieren medir el impacto de la compresion channel-wise INT4 frente al modelo original en FP16/BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 6,0 GB en disco con pesos INT4; el modelo esta pensado para ejecutarse en la NPU integrada, no en GPU dedicada.
- GPU recomendadas: no aplica; el destino es la NPU de Intel Core Ultra Series 1, Intel Core Ultra 200V, Intel Core Ultra Series 3 e Intel Core Series 3.
- Cabe en GPU consumer: no es el objetivo de esta variante; esta optimizada para NPU.
- Opciones de despliegue: OpenVINO GenAI (`ov_genai.LLMPipeline` con `device="NPU"`), runtime OpenVINO 2026.5.1 como requisito base.
- Sistema operativo y drivers: Microsoft Windows con Intel NPU Driver 32.0.100.4023 como requisito base.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Destino |
|---|---|---|---|---|---|
| Phi-3.5-mini-instruct-int4-cw-ov | 3.800 M (INT4) | no disponible | OpenVINO IR | MIT | NPU Intel Core Ultra |
| microsoft/Phi-3.5-mini-instruct | 3.800 M | no disponible | safetensors | MIT | GPU/CPU generico |
| Otras variantes OpenVINO de Phi-3.5-mini | 3.800 M | no disponible | OpenVINO IR | MIT | CPU/GPU/NPU Intel |

La comparativa se limita a variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos de otros autores.

## Limitaciones y advertencias

- La model card remite a la model card original de `microsoft/Phi-3.5-mini-instruct` para las limitaciones; esta variante no anade un analisis propio de sesgos o alucinacion.
- La cuantizacion INT4 simetrica puede degradar la precision respecto al modelo original en FP16/BF16; no se han publicado metricas de esa degradacion en la informacion disponible.
- El funcionamiento puede variar segun la configuracion de runtime, plataforma y driver, segun advierte la propia model card.
- Requiere OpenVINO 2026.5.1 como version base y, en Windows, Intel NPU Driver 32.0.100.4023 como minimo.
- La licencia MIT permite uso comercial, pero se recomienda revisar la model card original para condiciones adicionales del modelo base.
- No se dispone de informacion sobre la longitud de contexto efectiva, los idiomas soportados ni el soporte de tool calling en esta variante concreta.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVINO/Phi-3.5-mini-instruct-int4-cw-ov
- Modelo base: https://huggingface.co/microsoft/Phi-3.5-mini-instruct
- OpenVINO IR: https://docs.openvino.ai/2024/documentation/openvino-ir-format.html
- NNCF: https://github.com/openvinotoolkit/nncf
- Guia de optimizacion de OpenVINO: https://docs.openvino.ai/2024/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia GenAI en NPU: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Documentacion de OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai/blob/master/src/README.md
- Ejemplos de OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai?tab=readme-ov-file#openvino-genai-samples
- Licencia MIT: https://choosealicense.com/licenses/mit/
