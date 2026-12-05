# Openwist/Aletheia-1.0-GGUF

## Resumen

Aletheia 1.0 es un modelo de generacion de texto de tipo asistente general desarrollado por Openwist. Se distribuye aqui como una build cuantizada en formato GGUF (Q8_0) a partir del modelo base Openwist/Aletheia-1.0. Con 1.170.340.608 parametros totales (aproximadamente 1,17 mil millones), se situa en la categoria de modelos pequenos, disenados para inferencia local y despliegues con recursos limitados.

La relevancia de esta publicacion radica en su formato: al tratarse de un GGUF, el modelo puede ejecutarse en CPU o GPU de consumo mediante herramientas como llama.cpp u Ollama, lo que lo hace accesible para prototipado rapido, asistentes embebidos y entornos sin infraestructura dedicada. La model card remite al repositorio principal para detalles sobre arquitectura, entrenamiento, evaluacion y limitaciones, por lo que buena parte de las especificaciones tecnicas no estan documentadas en esta ficha de cuantizacion.

La licencia es la LFM Open License v1.0, una licencia con condiciones especificas que conviene revisar antes de un uso comercial. El modelo esta etiquetado como conversacional y orientado a generacion de texto en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Openwist/Aletheia-1.0) |
| Parametros totales | 1.170.340.608 (aprox. 1,17 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la informacion proporcionada. La model card de esta build GGUF no detalla si se trata de un transformer denso, un modelo MoE o una arquitectura hibrida, ni especifica el numero de capas, dimensiones ocultas o mecanismo de atencion. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo unico verificable es el proceso de cuantizacion: esta publicacion corresponde a una conversion a GGUF en precision Q8_0 (8 bits) del modelo original, con un peso de repositorio de 2,5 GB. La build incluye un `Modelfile` para Ollama que define la plantilla de chat, el token de parada y el system prompt por defecto, lo que sugiere que el modelo base fue entrenado con un formato conversacional concreto. Para conocer la arquitectura y el entrenamiento reales es necesario consultar el repositorio Openwist/Aletheia-1.0.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` y la pipeline `text-generation`.
- Uso como asistente general, tal y como describe la model card del modelo base.
- Integracion con Ollama mediante el `Modelfile` incluido, que configura plantilla de chat, token de parada y system prompt.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que facilita su despliegue en infraestructuras de inferencia estandar.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles; el resto de idiomas no esta confirmado.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local: el modelo puede ejecutarse en un portatil o estacion de trabajo mediante Ollama, gestionando dialogos multi-turno con la plantilla de chat ya configurada en el `Modelfile`. Su tamano de 1,17 B parametros lo hace viable en CPU.
- Prototipado rapido de chatbots: gracias al formato GGUF y a la compatibilidad con endpoints, sirve para validar flujos conversacionales antes de migrar a un modelo mayor, reduciendo costes de infraestructura.
- Generacion de texto en aplicaciones de escritorio: integrable en herramientas ofimaticas o editores que necesiten autocompletado o redaccion asistida sin conexion a la nube.
- Filtrado y clasificacion de texto: con 1,17 B parametros y cuantizacion Q8_0, puede procesar lotes de documentos en entornos con GPU de gama media o incluso solo CPU, por ejemplo para etiquetado preliminar de correos o tickets.
- Educacion y experimentacion: adecuado para investigadores que quieran estudiar el comportamiento de modelos pequenos alineados sin disponer de grandes clústeres, dado su bajo requisito de VRAM.
- Despliegue en dispositivos con recursos limitados: al caber en memoria de GPUs de consumo e incluso en RAM de sistemas modestos, permite asistentes embebidos en entornos edge o kioscos interactivos.
- Base para fine-tuning ligero: su tamano compacto facilita ajustes posteriores con LoRA o QLoRA sobre el modelo base, aunque esta build GGUF concreta no es la adecuada para entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta build GGUF remite al repositorio principal para la evaluacion, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de ninguna otra prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q8_0, los pesos ocupan aproximadamente 1,2 GB; con overhead de contexto y cache KV, se puede estimar un uso de 1,5 a 2,5 GB segun la longitud de contexto configurada (estimacion propia, no confirmada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q8_0 en GPU completa; tambien puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas (GTX 1650, RTX 3050, RTX 4060, RTX 4090, etc.), asi como en Apple Silicon mediante Metal.
- Opciones de despliegue: Ollama (soporte oficial via `Modelfile`), llama.cpp, y cualquier runtime compatible con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas objetivas. Se comparan alternativas de tamano similar en la categoria de modelos pequenos para asistencia local.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Aletheia 1.0 (GGUF Q8_0) | 1,17 B | no disponible | LFM Open License v1.0 | GGUF |
| TinyLlama 1.1B | 1,1 B | 2.048 tokens | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-1.5B | 1,5 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF |
| SmolLM2-1.7B | 1,7 B | 8.192 tokens | Apache 2.0 | safetensors, GGUF |

Los datos de los modelos comparables corresponden a sus especificaciones publicas conocidas; los de Aletheia 1.0 se limitan a lo indicado en la informacion proporcionada. No es posible comparar rendimiento al no haber benchmarks publicados para Aletheia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al ser un modelo entrenado predominantemente en ingles, es probable que presente sesgos culturales y linguisticos de ese dominio.
- Riesgo de alucinacion: inherente a los modelos generativos de este tamano; no se han publicado evaluaciones de fidelidad factual.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles y no se especifica la longitud de contexto, lo que impide planificar aplicaciones con ventanas largas.
- Restricciones de licencia: la LFM Open License v1.0 incluye condiciones especificas (incluido un fichero `NOTICE`); es imprescindible revisarla antes de cualquier uso comercial o redistribucion.
- Caveat de cuantizacion: esta build Q8_0 puede presentar diferencias menores de calidad respecto al modelo base en safetensors; para produccion critica conviene validar contra el original.
- Documentacion escasa: la model card de esta build remite al repositorio principal y no detalla arquitectura, entrenamiento ni evaluacion, lo que dificulta una evaluacion tecnica completa.
- Madurez: el repositorio registra 237 descargas y 0 likes en el momento de la consulta, lo que sugiere una adopcion limitada y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Openwist/Aletheia-1.0-GGUF
- Modelo base: https://huggingface.co/Openwist/Aletheia-1.0
- Perfil del autor: https://huggingface.co/Openwist
- Licencia LFM Open License v1.0: incluida en el repositorio como `LICENSE` y `NOTICE`
