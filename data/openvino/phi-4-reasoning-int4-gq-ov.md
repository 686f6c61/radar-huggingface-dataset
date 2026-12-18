# OpenVINO/Phi-4-reasoning-int4-gq-ov

## Resumen

Phi-4-reasoning-int4-gq-ov es la conversion al formato OpenVINO IR del modelo Microsoft Phi-4-reasoning, con los pesos comprimidos a INT4 mediante NNCF. Lo publica el repositorio oficial de OpenVINO y esta pensado para ejecutar inferencia en la NPU integrada de los procesadores Intel Core Ultra 200V y Core Ultra Series 3, no en GPU dedicada. El modelo base es un transformer de la familia Phi-4 orientado a razonamiento, matematicas y generacion de codigo, distribuido bajo licencia MIT.

La relevancia de esta version concreta es de despliegue: permite correr un modelo de razonamiento de la familia Phi-4 en portatiles con NPU Intel, sin GPU dedicada, usando OpenVINO GenAI como runtime. La cuantizacion INT4 simetrica con group_size 128 reduce el peso del repositorio a 8,1 GB, lo que lo hace viable en equipos de consumo con memoria unificada. El modelo solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Phi-4, etiqueta phi3 en el repo); no disponible el detalle interno en la informacion proporcionada |
| Parametros totales | No disponible (el modelo base es de la familia Phi-4; el repo ocupa 8,1 GB en INT4) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 simetrica (INT4_SYM), ratio 1.0, group_size 128, mediante NNCF |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (formato intermedio de OpenVINO), no safetensors ni GGUF |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base. Se sabe que Phi-4-reasoning es un modelo de la familia Phi-4 de Microsoft orientado a razonamiento, matematicas y codigo, y que esta version es una conversion de ese modelo a OpenVINO IR con compresion de pesos INT4 simetrica por grupos de 128. La compresion se realizo con `nncf.compress_weights` en modo INT4_SYM con ratio 1.0, es decir, todos los pesos comprimibles se cuantizan.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. Tampoco se describe ninguna innovacion tecnica especifica del modelo base en la informacion proporcionada. La innovacion de esta ficha es de despliegue: la conversion a OpenVINO IR con cuantizacion INT4 group-wise esta optimizada para inferencia en NPU Intel.

## Capacidades

- Generacion de texto en ingles con enfasis en razonamiento, matematicas y codigo, segun las etiquetas del repositorio (math, code, chat, conversational).
- Conversacion multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento de varios pasos: el modelo base es Phi-4-reasoning, orientado a tareas de razonamiento.
- Ejecucion en NPU Intel Core Ultra 200V y Core Ultra Series 3 mediante OpenVINO GenAI.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Asistente de razonamiento en portatil con NPU: ejecutar Phi-4-reasoning en local sobre un Intel Core Ultra 200V usando OpenVINO GenAI, sin GPU dedicada, para resolver problemas matematicos o de logica en un entorno sin conexion.
- Generacion de codigo en el puesto de trabajo: usar el modelo como asistente de programacion local en un IDE, aprovechando la NPU para no consumir GPU ni bateria en exceso.
- Chat conversacional privado: desplegar un asistente en ingles que no envia datos a la nube, adecuado para entornos con requisitos de privacidad.
- Prototipado de pipelines RAG: integrar el modelo en un sistema de generacion aumentada por recuperacion en local, usando los ejemplos de OpenVINO Notebooks para RAG text generation.
- Evaluacion de modelos de razonamiento en hardware de consumo: comparar el comportamiento de Phi-4-reasoning cuantizado a INT4 frente al modelo en precision completa antes de decidir un despliegue.
- Educacion y formacion: usar el modelo como tutor de matematicas en ingles en aulas con equipos Intel Core Ultra, sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 8,1 GB en INT4; se necesita memoria unificada o RAM suficiente para cargar los pesos y el contexto.
- GPU recomendadas: no aplica; el modelo esta optimizado para NPU, no para GPU dedicada.
- Plataformas objetivo: Intel Core Ultra 200V y Intel Core Ultra Series 3 con NPU.
- Runtime: OpenVINO 2026.5.1 como requisito base; OpenVINO GenAI para inferencia.
- Controlador en Windows: Intel NPU Driver 32.0.100.4023 como requisito base.
- Despliegue: `openvino-genai` con `ov_genai.LLMPipeline(model_path, "NPU")`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-reasoning-int4-gq-ov | No disponible (repo 8,1 GB INT4) | No disponible | OpenVINO IR INT4 | MIT | Hugging Face, OpenVINO |
| microsoft/Phi-4-reasoning | No disponible | No disponible | No disponible | MIT | Hugging Face |
| Otras conversiones OpenVINO de Phi-4 | No disponible | No disponible | OpenVINO IR | MIT | No disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a esta conversion, ya que la informacion proporcionada no incluye datos de modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara soporte multilingue.
- La cuantizacion INT4 puede degradar la precision en tareas de razonamiento y matematicas frente al modelo en precision completa; no hay benchmarks publicados que cuantifiquen la perdida.
- El modelo esta optimizado para NPU Intel; el rendimiento en otras plataformas no esta documentado.
- Requiere OpenVINO 2026.5.1 y, en Windows, el driver NPU 32.0.100.4023; versiones anteriores pueden no funcionar.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan medidas especificas de mitigacion.
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia del modelo base en el enlace indicado.
- No se documentan capacidades de tool calling, agentes ni vision; no asumirlas en produccion.
- El autor remite a la model card original de Phi-4-reasoning para limitaciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVINO/Phi-4-reasoning-int4-gq-ov
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning
- Licencia del modelo base: https://huggingface.co/microsoft/Phi-4-reasoning/resolve/main/LICENSE
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- NNCF: https://github.com/openvinotoolkit/nncf
- Guia de optimizacion de OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Inferencia en NPU con GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai/inference-with-genai-on-npu.html
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Documentacion GenAI: https://docs.openvino.ai/2026/openvino-workflow-generative/inference-with-genai.html
- OpenVINO Notebooks (LLM): https://openvinotoolkit.github.io/openvino_notebooks/?search=LLM
- OpenVINO Notebooks (RAG): https://openvinotoolkit.github.io/openvino_notebooks/?search=RAG+system&tasks=Text+Generation
