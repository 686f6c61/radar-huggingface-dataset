# TeamIDE/Qwen3.8-27B-Pantheon-K80

## Resumen

TeamIDE/Qwen3.8-27B-Pantheon-K80 es un repositorio de redistribucion de cuantizaciones GGUF del modelo Qwen/Qwen3.8-27B, desarrollado por el equipo Qwen de Alibaba Cloud. El autor, TeamIDE, publica en este repositorio el archivo Q8_0 generado por unsloth sin modificaciones, orientado a despliegues en hardware legacy con GPUs NVIDIA Tesla K80 (dos placas, cuatro GPUs). El repositorio no introduce cambios en los pesos ni en la arquitectura del modelo base.

El modelo base Qwen3.8-27B cuenta con 27.320.697.856 parametros y esta distribuido bajo licencia Apache 2.0. La relevancia de esta ficha radica en que documenta un caso de uso especifico: ejecutar un modelo de 27B en cuantizacion Q8_0 sobre hardware antiguo, con metricas medidas de rendimiento (4,1 tokens por segundo en decodificacion con prompts cortos, decodificacion voraz y MTP desactivado).

El repositorio ocupa 29,0 GB y contiene un unico archivo GGUF de 29.047.086.048 bytes con hash sha256 `a680f44a06920e5d689774823782006aa3acc8db95750323373b24139b67e348`. Se trata de un modelo solo de texto, sin capacidades de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; detalles internos no disponibles) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico, 29.047.086.048 bytes) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen/Qwen3.8-27B del equipo Qwen (Alibaba Cloud), del que no se proporcionan detalles internos en la informacion disponible: no se especifica si emplea atencion estandar, atencion lineal, arquitectura hibrida o mezcla de expertos. El repositorio de TeamIDE no modifica los pesos: redistribuye sin cambios la cuantizacion Q8_0 producida por unsloth a partir del modelo original.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base fue sometido a RLHF, DPO u otras tecnicas de alineacion. La model card menciona que el despliegue medido se realizo con MTP (multi-token prediction) desactivado, lo que sugiere que el modelo base soporta decodificacion especulativa mediante MTP, aunque no se detallan sus caracteristicas tecnicas.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` indica que el modelo esta orientado a dialogos.
- Modelo solo de texto: la model card indica explicitamente "Text only (no vision)".
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere compatibilidad con APIs de inferencia estandar.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se listan idiomas soportados.
- Modo de razonamiento (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de codigo, matematicas o vision: no disponible (solo texto, sin vision).

## Casos de uso

- Despliegue en hardware legacy con Tesla K80: el repositorio esta disenado especificamente para instalaciones de Moltra Local en equipos con dos placas K80 (cuatro GPUs). Permite ejecutar un modelo de 27B en cuantizacion Q8_0 con 4,1 tokens por segundo en decodificacion, adecuado para entornos donde no hay acceso a GPUs modernas.
- Inferencia local de texto en entornos con memoria limitada: la cuantizacion Q8_0 reduce el peso a 29 GB, lo que permite cargar el modelo en configuraciones multi-GPU de gama antigua donde un modelo en FP16 (unos 54 GB) no cabria.
- Prototipado de aplicaciones conversacionales offline: el tag `conversational` y la compatibilidad con endpoints permiten integrar el modelo en aplicaciones de chat locales sin dependencia de servicios en la nube.
- Evaluacion comparativa de cuantizaciones: al ser una redistribucion sin modificar del Q8_0 de unsloth, sirve como referencia verificable (hash sha256 publico) para comparar el rendimiento de Q8_0 frente a otras cuantizaciones en el mismo hardware.
- Reproduccion de experimentos en Moltra: el repositorio documenta la configuracion exacta (cuatro K80, un usuario, MTP desactivado, decodificacion voraz) y permite reproducir las mediciones de rendimiento.
- Base para pipelines de generacion de texto por lotes en entornos academicos: con 4,1 tokens por segundo y un unico usuario, es viable para tareas de generacion no interactivas donde la latencia no es critica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica proporcionada es de rendimiento de inferencia: 4,1 tokens por segundo en decodificacion con prompts cortos, medido en Pantheon con cuatro GPUs K80 en dos placas, un usuario, MTP desactivado y decodificacion voraz (greedy), verificado contra la referencia de CPU de llama.cpp (Q8_0).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 29.047.086.048 bytes (aproximadamente 27,1 GiB), por lo que se necesita al menos esa cantidad de memoria de GPU mas el overhead de contexto y buffers de inferencia.
- GPU recomendadas: el caso de uso documentado es NVIDIA Tesla K80 (dos placas, cuatro GPUs), con 24 GB de VRAM por placa (12 GB por GPU), lo que requiere repartir el modelo entre las cuatro GPUs.
- Cabe en consumer GPU: no en una unica GPU de consumo; un modelo Q8_0 de 27B requiere memoria distribuida o GPUs con mas de 24 GB. No se proporcionan datos para GPUs consumer especificas.
- Opciones de despliegue: llama.cpp (referencia de CPU mencionada en la model card), Moltra Local (anteriormente Pantheon), y cualquier runtime compatible con GGUF. No se confirma compatibilidad con vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: 4,1 tokens por segundo en decodificacion con prompts cortos en el hardware K80 documentado; no se proporcionan datos de prefill ni de otros hardware.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base Qwen3.8-27B en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas. Se indica a continuacion lo que si es verificable:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| TeamIDE/Qwen3.8-27B-Pantheon-K80 | 27.320.697.856 | no disponible | Apache 2.0 | GGUF Q8_0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27.320.697.856 | no disponible | Apache 2.0 | no disponible | Hugging Face |
| unsloth/Qwen3.8-27B-GGUF | 27.320.697.856 | no disponible | Apache 2.0 | GGUF (varias cuantizaciones) | Hugging Face |

La diferencia entre este repositorio y el de unsloth es que TeamIDE redistribuye unicamente el archivo Q8_0 sin modificar, con una configuracion de despliegue documentada para K80.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos del modelo base en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; no se proporcionan evaluaciones de fiabilidad del modelo base.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados. El modelo es solo de texto, sin capacidades de vision.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; el modelo base es copyright del equipo Qwen (Alibaba Cloud) y la cuantizacion es de unsloth, redistribuida sin cambios por TeamIDE.
- Rendimiento muy bajo para uso interactivo: 4,1 tokens por segundo en el hardware documentado (cuatro K80) limita su uso a tareas no interactivas o de baja concurrencia.
- Requisito de memoria elevado: 29 GB de archivo Q8_0 exige repartir el modelo entre varias GPUs en configuraciones legacy, lo que anade complejidad de despliegue.
- MTP desactivado en las mediciones: no se documenta el rendimiento con MTP activado, que podria mejorar la decodificacion especulativa.
- Repositorio con pocas descargas (234) y un unico like: la validacion comunitaria es limitada.
- Fecha de creacion y actualizacion en 2026: verificar la vigencia y el mantenimiento del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TeamIDE/Qwen3.8-27B-Pantheon-K80
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Cuantizacion de unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Moltra (anteriormente Pantheon): https://github.com/dcherrera/Moltra
