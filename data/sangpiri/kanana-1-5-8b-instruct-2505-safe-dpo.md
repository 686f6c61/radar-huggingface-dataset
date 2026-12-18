# sangpiri/kanana-1.5-8b-instruct-2505-Safe-DPO

## Resumen

`sangpiri/kanana-1.5-8b-instruct-2505-Safe-DPO` es un ajuste fino (fine-tuning) del modelo Kanana 1.5 8B Instruct, publicado por el usuario sangpiri en Hugging Face. Se trata de un modelo de generacion de texto de 8.030 millones de parametros, derivado de la familia Kanana 1.5 de Kakao, orientado a conversacion y con una variante de alineacion segura (Safe-DPO) como base. El repositorio ocupa 16,1 GB en formato safetensors y se distribuye bajo licencia Apache 2.0.

El modelo se presenta como un checkpoint experimental de la comunidad, con cero descargas y cero "likes" en el momento de la consulta. Su relevancia principal es como ejemplo de adaptacion de un modelo instructivo de 8B mediante DPO (Direct Preference Optimization) para reducir respuestas inseguras, aunque la documentacion disponible es minima y no detalla el dataset de entrenamiento ni los hiperparametros utilizados.

El ajuste se realizo con Unsloth y la libreria TRL de Hugging Face, lo que indica un proceso de entrenamiento optimizado para reducir el coste computacional (segun la model card, "2x faster"). No obstante, la informacion publicada no permite verificar el alcance real de la alineacion ni el rendimiento del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tags del Hub) |
| Parametros totales | 8.030.285.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Llama, segun las etiquetas del Hub (`llama`, `transformers`). El checkpoint deriva de `sangpiri/kanana-1.5-8b-instruct-2505-Safe-DPO`, que a su vez procede de la familia Kanana 1.5 de Kakao (modelo base de 8B). La model card no especifica el numero de capas, dimensiones de atencion, tipo de atencion (MHA/GQA) ni la longitud de contexto nativa.

El entrenamiento se realizo mediante fine-tuning con Unsloth y TRL, segun la propia model card. El nombre del repositorio sugiere una etapa de DPO orientada a seguridad ("Safe-DPO"), pero no se publican detalles sobre el dataset de preferencias, el numero de pasos, la tasa de aprendizaje ni si se aplico RLHF adicional. Tampoco se documenta la composicion del dataset original de Kanana 1.5. La innovacion tecnica destacable es el uso de Unsloth para acelerar el fine-tuning, pero no hay informacion sobre tecnicas de inferencia como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y respuesta a instrucciones (hereda las capacidades del modelo instructivo base Kanana 1.5 8B Instruct).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Alineacion de seguridad: el nombre del checkpoint indica una variante Safe-DPO, pero no se documenta su comportamiento concreto.

## Casos de uso

- Asistentes conversacionales en ingles: el modelo puede gestionar dialogos multi-turno en ingles gracias a su naturaleza instructiva, aunque no se conoce la ventana de contexto exacta.
- Generacion de respuestas seguras en entornos de prueba: al derivar de una variante Safe-DPO, puede emplearse para experimentar con reduccion de contenido danino en prototipos de chatbots.
- Investigacion sobre DPO: el checkpoint sirve como referencia para estudiar el efecto de la alineacion por preferencias en modelos de 8B.
- Fine-tuning adicional: al estar bajo Apache 2.0 y en safetensors, puede usarse como punto de partida para ajustes especificos en ingles.
- Evaluacion comparativa de modelos de 8B: util como baseline en experimentos academicos sobre seguridad y alineacion.
- Despliegue en entornos con recursos limitados: con 8B de parametros, es viable en GPU de consumo mediante cuantizacion (aunque no se documentan formatos GGUF disponibles en el repo).
- Integracion en pipelines de text-generation-inference (TGI): el tag `text-generation-inference` sugiere compatibilidad con TGI, aunque no hay guia de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo de 8B en fp16, se requeririan aproximadamente 16 GB de VRAM; en cuantizacion de 8 bits, unos 8-9 GB; en 4 bits, unos 4-5 GB (estimaciones genericas, no confirmadas por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 16 GB o mas (RTX 4080/4090) en cuantizacion, pero no confirmado por el autor.
- Opciones de despliegue: el tag `text-generation-inference` y la libreria `transformers` indican compatibilidad con TGI y Transformers. No se documenta soporte para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sangpiri/kanana-1.5-8b-instruct-2505-Safe-DPO | 8,03B | no disponible | Apache 2.0 | Hugging Face |
| Kanana 1.5 8B Instruct (Kakao, modelo base) | ~8B | no disponible | no disponible | Hugging Face (referencia) |
| Llama 3.1 8B Instruct | 8,03B | 128K | Llama 3.1 Community License | Hugging Face |
| Qwen2.5 7B Instruct | 7,6B | 128K | Apache 2.0 | Hugging Face |

La comparativa se limita a parametros, contexto y licencia; no hay datos de rendimiento del checkpoint analizado que permitan una comparacion cuantitativa. El modelo base Kanana 1.5 8B Instruct es la referencia directa, pero no se dispone de sus especificaciones completas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al ser un fine-tuning de un modelo base, hereda los sesgos del mismo, que no se documentan.
- Riesgo de alucinacion: no cuantificado; los modelos de 8B tienden a alucinar en tareas factuales, pero no hay evaluacion publicada.
- Limitaciones de contexto o idioma: solo se declara ingles; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Kanana 1.5 podria tener condiciones adicionales no reflejadas en este repo; conviene verificar la licencia del modelo original.
- Caveats para produccion: el repositorio tiene cero descargas y cero "likes", y la model card es minima (generada automaticamente por Unsloth). No hay garantias de calidad, evaluacion ni mantenimiento. No se recomienda su uso en produccion sin una evaluacion propia exhaustiva.
- El campo `base_model` del Hub apunta al propio repositorio, lo que sugiere una configuracion de metadatos incompleta o erronea.

## Enlaces

- Hugging Face: https://huggingface.co/sangpiri/kanana-1.5-8b-instruct-2505-Safe-DPO
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL (Hugging Face): https://github.com/huggingface/trl
- Kanana 1.5 (familia de modelos de Kakao): no se proporciona enlace en la informacion disponible.
