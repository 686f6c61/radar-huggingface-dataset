# occ-ai/OCC-4B-GGUF

## Resumen

OCC-4B-GGUF es la distribucion en formato GGUF de OCC-4B, un modelo multimodal texto-imagen desarrollado por OCC AI. Se trata de un fine-tune de Qwen3.5-4B orientado a tareas de asistente multiturno y uso de herramientas, con capacidad de aceptar entradas de texto e imagen y generar texto. La version GGUF esta pensada para su ejecucion en llama.cpp, lo que facilita el despliegue en entornos locales y en hardware de consumo.

El modelo cuenta con aproximadamente 4.326 millones de parametros totales (4,3B), lo que lo situa en la gama compacta de modelos multimodales. La distribucion incluye multiples variantes de cuantizacion (desde BF16 hasta IQ4_XS) y un codificador visual separado en FP16 compartido por todas las variantes. Esta publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en la combinacion de capacidades multimodales, soporte de tool calling y un tamano contenido que permite ejecutarlo en GPUs de consumo, todo ello con licencia permisiva. La fecha de creacion del repositorio (noviembre de 2026) lo situa como un modelo reciente dentro del ecosistema Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (fine-tune de Qwen3.5-4B) con codificador visual |
| Parametros totales | 4.326.350.848 (aprox. 4,3B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

OCC-4B es un fine-tune de Qwen3.5-4B, por lo que hereda la arquitectura transformer del modelo base, con la adicion de un codificador visual y un proyector que permiten el procesamiento de imagenes (pipeline image-text-to-text). La distribucion GGUF separa el codificador visual en un archivo `mmproj-OCC-4B-F16.gguf` en FP16, compartido por todas las variantes de cuantizacion del modelo de lenguaje. La variante IQ4_XS se cuantizo directamente desde el modelo BF16 sin matriz de importancia.

El modelo esta especializado mediante fine-tuning para tareas de asistente multiturno y uso de herramientas. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas mas alla de la herencia del modelo base Qwen3.5. El informe tecnico referenciado (OCC Technical Report) es la fuente indicada para obtener detalles adicionales sobre el entrenamiento.

## Capacidades

- Generacion de texto e imagenes: acepta entradas de texto e imagen y genera respuestas textuales (pipeline image-text-to-text).
- Razonamiento multiturno: disenado especificamente para tareas de asistente conversacional con multiples turnos.
- Uso de herramientas (tool calling / function calling): el modelo esta fine-tuneado para uso de herramientas.
- Modo thinking: la plantilla de chat permite activar el modo de razonamiento mediante `"chat_template_kwargs": {"enable_thinking": true}`; por defecto opera en modo instruct.
- Capacidades multilingues: no disponible (los idiomas no estan documentados en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el soporte de tool calling y modo thinking lo habilita parcialmente.
- Compatibilidad con endpoints: etiquetado como `endpoints_compatible` y `conversational`.

## Casos de uso

- Asistencia conversacional multiturno: el modelo esta fine-tuneado para tareas de asistente, por lo que puede gestionar dialogos con historial conversacional y mantener coherencia entre turnos.
- Analisis de imagenes en local: gracias al codificador visual y al formato GGUF, se puede desplegar un servidor llama.cpp que reciba imagenes en base64 y responda preguntas sobre su contenido, sin depender de servicios en la nube.
- Integracion en pipelines con tool calling: al soportar function calling, puede integrarse en flujos donde el modelo decida invocar APIs o funciones externas, por ejemplo para consultar datos o ejecutar acciones.
- Prototipado rapido en hardware de consumo: con variantes como Q4_K_M (2,78 GB) o IQ4_XS (2,59 GB), es viable ejecutarlo en GPUs de consumo para experimentacion y desarrollo.
- Documentacion y extraccion de informacion de imagenes: puede procesar capturas, diagramas o documentos escaneados y generar descripciones o respuestas textuales.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente mediante llama.cpp, permite procesar texto e imagenes sin enviar datos a terceros, adecuado para entornos sensibles.
- Chatbot especializado con razonamiento opcional: el modo thinking permite activar razonamiento extendido en consultas complejas y desactivarlo para respuestas rapidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo de lenguaje):
  - BF16 / F16: 8,67 GB
  - Q8_0: 4,61 GB
  - Q6_K: 3,56 GB
  - Q5_K_M: 3,16 GB
  - Q4_K_M: 2,78 GB
  - Q4_0: 2,61 GB
  - IQ4_XS: 2,59 GB
- Codificador visual: anadir el tamano de `mmproj-OCC-4B-F16.gguf` (FP16) al total si se usa entrada de imagen; el tamano exacto del archivo no esta disponible en la informacion proporcionada.
- GPU recomendadas: no disponibles de forma especifica. Por tamano, las variantes cuantizadas Q4 y Q5 son compatibles con GPUs de consumo; las variantes BF16/F16 requieren GPUs con al menos 9-10 GB de VRAM libre.
- Cabe en GPU de consumo: si, con las variantes cuantizadas (Q4_K_M, Q4_0, IQ4_XS, Q5_K_M, Q6_K) en GPUs con 4-8 GB de VRAM, segun la variante.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de API compatible con OpenAI (`/v1/chat/completions`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de contexto que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al ser un fine-tune de Qwen3.5, puede heredar sesgos del modelo base.
- Riesgo de alucinacion: no cuantificado; como todo modelo generativo, puede producir respuestas incorrectas, especialmente en tareas de razonamiento o extraccion de informacion de imagenes.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que impide evaluar su idoneidad para tareas con ventanas largas.
- Limitaciones de idioma: los idiomas soportados no estan especificados; no se garantiza un rendimiento uniforme en castellano u otros idiomas.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales.
- Caveat para produccion: el modelo esta distribuido en GGUF para llama.cpp; para despliegues de alta concurrencia puede ser necesario evaluar otras opciones de serving no cubiertas en la informacion disponible.
- El modo thinking esta desactivado por defecto en el ejemplo de servidor; debe activarse explicitamente mediante `chat_template_kwargs`.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/occ-ai/OCC-4B-GGUF
- Modelo base: https://huggingface.co/occ-ai/OCC-4B
- Informe tecnico: https://github.com/optimal-cognitive-core/OCC/blob/main/OCC_Technical_Report.pdf
- GitHub: https://github.com/optimal-cognitive-core/OCC
