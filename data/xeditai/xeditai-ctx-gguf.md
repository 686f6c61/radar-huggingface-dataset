# xeditai/xeditai-ctx-GGUF

## Resumen

xeditai-ctx es un modelo de curacion de contexto (context curator) disenado para operar como componente "System-1" dentro de pipelines de agentes de codificacion. Su funcion no es razonar de forma profunda, sino filtrar, comprimir y priorizar el contexto que se envia a un modelo principal de razonamiento, reduciendo el numero de tokens y mejorando la relacion senal-ruido en ventanas de contexto largas. El modelo es un derivado afinado con LoRA sobre prism-ml/Ternary-Bonsai-2.5-27B-GGUF, cuyo modelo base es Qwen/Qwen3.8-27B, y se distribuye principalmente en formato GGUF cuantizado para su uso con llama.cpp y Ollama.

La version publicada en este repositorio (xeditai-ctx-GGUF) contiene los pesos fusionados en Q4_K_S (unos 14,52 GiB) con el adaptador LoRA v4 ya incorporado, ademas del adaptador LoRA independiente en GGUF (1,31 MB) para su carga con el flag --lora de llama.cpp. El modelo cuenta con 26.895.998.464 parametros (aproximadamente 26,9 mil millones), lo que lo situa en la categoria de modelos de ~27B, y se publica bajo licencia Apache 2.0.

Su relevancia actual radica en el auge de los agentes de codificacion que manejan repositorios completos y trazas de herramientas: en ese escenario, un modelo especializado en curar el contexto antes de la inferencia principal puede reducir coste y latencia sin sacrificar calidad de respuesta. La model card no especifica la longitud de contexto nativa ni los idiomas soportados, por lo que estos datos deben tratarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.8-27B via Ternary-Bonsai-2.5-27B), con adaptador LoRA fusionado |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card (el ejemplo de llama-server usa -c 16384) |
| Tipos de cuantizacion | Q4_K_S (GGUF publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos fusionados y adaptador LoRA GGUF); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer derivado de Qwen/Qwen3.8-27B a traves de la cadena prism-ml/Ternary-Bonsai-2.5-27B-GGUF, sobre el que se ha aplicado un ajuste fino con LoRA (version v4) orientado a la tarea de curacion de contexto. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; estos datos figuran como no disponibles.

La innovacion principal no es arquitectonica sino funcional: el modelo se plantea como un "System-1" rapido que decide que fragmentos de contexto conservar, comprimir o descartar antes de invocar a un modelo de razonamiento mayor. La etiqueta "ternary-bonsai" sugiere que el linaje intermedio emplea pesos ternarios o tecnicas de cuantizacion agresiva, aunque la model card no aporta detalles tecnicos sobre ese proceso. El adaptador LoRA se distribuye como GGUF independiente, lo que permite cargarlo sobre el modelo base con llama.cpp --lora sin necesidad de re-fusionar pesos.

## Capacidades

- Curacion y filtrado de contexto: selecciona, comprime y prioriza fragmentos de contexto de agentes antes de enviarlos a un modelo principal.
- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Orientado a agentes de codificacion: pensado para pipelines con trazas de herramientas, ficheros de repositorio y salidas de comandos.
- Integracion con llama.cpp, llama-server y Ollama mediante GGUF.
- Carga de adaptador LoRA independiente para ajuste sobre el modelo base.
- Paquete Python (xeditai-ctx) para orquestar la curacion de contexto en pipelines propios.
- Soporte de tool calling, agentes multi-paso, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Reduccion de contexto en agentes de codificacion: antes de enviar un prompt a un modelo de razonamiento grande, xeditai-ctx filtra ficheros y trazas irrelevantes, recortando tokens y coste por inferencia.
- Preprocesado de trazas de herramientas: en pipelines con muchas llamadas a funciones, el modelo resume y prioriza las salidas relevantes para que el modelo principal no se sature.
- Compresion de historial conversacional: en asistentes de atencion al cliente con sesiones largas, el modelo condensa turnos previos preservando la informacion accionable.
- Enrutado de contexto en sistemas multiagente: decide que fragmentos de un repositorio o de una base documental son pertinentes para cada subtarea.
- Despliegue local en estaciones de trabajo: al publicarse en GGUF Q4_K_S (~14,5 GiB), puede ejecutarse con llama.cpp u Ollama en equipos con GPU de gama alta o incluso en CPU con latencia mayor.
- Filtrado previo en pipelines de RAG: selecciona los pasajes recuperados mas relevantes antes de la generacion final, reduciendo el contexto enviado al modelo grande.
- Prototipado rapido con Python: el paquete xeditai-ctx permite integrar la curacion de contexto en scripts y servicios existentes sin infraestructura adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card del modelo padre (xeditai/xeditai-ctx), al repositorio de GitHub y al blog tecnico para consultar los resultados, pero no incluye cifras en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K_S ocupa 14,52 GiB, por lo que se recomienda al menos 16 GB de VRAM para cargarlo completo en GPU; con offloading parcial puede ejecutarse con menos memoria a costa de latencia.
- GPU recomendadas: A100, H100, L40S o RTX 4090 (24 GB) para inferencia comoda en GPU; RTX 3090 (24 GB) tambien es viable.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 con la cuantizacion Q4_K_S; en GPUs de 12-16 GB requerira offloading parcial a CPU.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (ollama run xeditai/xeditai-ctx) y el paquete Python xeditai-ctx. vLLM y TGI no se mencionan en la model card.
- Latencia y throughput: no disponibles.
- Contexto en el ejemplo oficial: llama-server con -c 16384, aunque la longitud de contexto nativa no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| xeditai-ctx-GGUF | ~26,9B | no disponible | GGUF (Q4_K_S) + LoRA GGUF | Apache 2.0 | Especializado en curacion de contexto para agentes de codificacion |
| Qwen3.8-27B (base) | ~27B | no disponible | safetensors/GGUF | segun Qwen | Modelo generalista del que deriva; no especializado en curacion |
| Ternary-Bonsai-2.5-27B | ~27B | no disponible | GGUF | no disponible | Linaje intermedio con cuantizacion ternaria; no especializado en curacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, riesgo de alucinacion ni evaluaciones de robustez.
- No se especifican los idiomas soportados; el rendimiento fuera del ingles es incierto.
- La longitud de contexto nativa no esta documentada; el ejemplo oficial usa 16384 tokens, lo que puede no reflejar el maximo real.
- Al ser un modelo especializado en curacion de contexto, no esta pensado como modelo generalista de razonamiento ni de generacion de codigo de alta calidad.
- Licencia Apache 2.0: permite uso comercial, pero el software y los pesos se ofrecen "AS IS", sin garantias, y el usuario asume la responsabilidad de su evaluacion.
- Solo se publica una cuantizacion (Q4_K_S); no hay variantes de mayor o menor precision en este repositorio.
- El modelo depende de la cadena de modelos base (Ternary-Bonsai y Qwen3.8-27B); las limitaciones de esos modelos pueden heredarse.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/xeditai/xeditai-ctx-GGUF
- Modelo padre: https://huggingface.co/xeditai/xeditai-ctx
- Modelo base intermedio: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio GitHub: https://github.com/raycollabs/xeditai-ctx
- Paquete PyPI: https://pypi.org/project/xeditai-ctx/
- Blog tecnico: https://xeditai.com/blog/xeditai-ctx-system-one-curator
