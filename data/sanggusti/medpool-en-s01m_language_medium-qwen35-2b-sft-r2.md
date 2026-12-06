# sanggusti/medpool-en-s01m_language_medium-qwen35-2b-sft-r2

## Resumen

Este modelo es un ajuste fino supervisado (SFT) publicado por el usuario sanggusti en Hugging Face bajo el identificador `sanggusti/medpool-en-s01m_language_medium-qwen35-2b-sft-r2`. Por la nomenclatura del repositorio (prefijo "medpool", sufijo "en" y "language_medium") y por el tag `qwen3_5_text`, se trata de un modelo de generacion de texto derivado de la familia Qwen, con aproximadamente 1.880 millones de parametros reales confirmados en los pesos safetensors. El repositorio tiene un tamano de 3,9 GB, coherente con pesos en bf16 o fp16.

El modelo esta orientado a generacion de texto conversacional y ha sido entrenado mediante SFT con la libreria TRL, segun los tags del repositorio. No obstante, la model card es la plantilla autogenerada por Hugging Face y no contiene informacion sustantiva: ni datos de entrenamiento, ni hiperparametros, ni evaluacion, ni licencia, ni idiomas declarados. Esto limita enormemente la evaluacion rigurosa del modelo.

Su relevancia practica es limitada en el momento de redactar esta ficha: cuenta con cero descargas y cero likes, no dispone de licencia declarada y no se ha publicado ningun benchmark. Debe tratarse como un experimento de ajuste fino de caracter privado o preliminar, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.5, tag `qwen3_5_text`); detalles no disponibles |
| Parametros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio (pesos safetensors); cuantizacion a 8 y 4 bits tecnicamente posible con herramientas estandar, pero no publicada |
| Idiomas soportados | no disponible (el sufijo "en" sugiere orientacion al ingles, sin confirmacion) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen 3.5, segun el tag `qwen3_5_text` y el campo `pipeline_tag` de generacion de texto. El numero exacto de capas, dimensiones ocultas, cabezas de atencion y longitud de contexto no se especifica en la informacion disponible. El tamano de 1,88 mil millones de parametros situa al modelo en la gama compacta, apta para inferencia en GPU de consumo.

El entrenamiento consistio en un ajuste fino supervisado (SFT) realizado con TRL, segun los tags `trl` y `sft`. No se documentan el dataset utilizado, el numero de tokens de entrenamiento, la composicion de los datos, la existencia de fases de RLHF o DPO, ni los hiperparametros (precision, learning rate, batch size, epocas). Tampoco se indica el checkpoint base exacto del que parte el ajuste. No hay informacion sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal o modos de razonamiento extendido.

## Capacidades

- Generacion de texto conversacional en formato multi-turno, segun el tag `conversational`.
- Ajuste fino orientado a dominio, presumiblemente medico por el prefijo "medpool", aunque no confirmado en la model card.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Carga mediante la libreria transformers con la clase correspondiente al modelo base Qwen 3.5.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible (no documentado).
- Capacidades especiales (vision, audio, modo thinking): no disponible (no documentado).

## Casos de uso

- Prototipado de asistentes conversacionales de dominio sanitario: dado el prefijo "medpool", el modelo podria emplearse como base para experimentar con respuestas a preguntas clinicas en ingles, aunque sin evaluacion publicada no puede validarse su calidad.
- Investigacion sobre ajuste fino con TRL: sirve como ejemplo reproducible de un pipeline SFT sobre un modelo Qwen de ~2B, util para estudiar hiperparametros y comportamiento.
- Generacion de texto en entornos con recursos limitados: con 1,88 mil millones de parametros cabe en GPU de consumo, lo que permite desplegarlo en estaciones de trabajo para pruebas internas.
- Clasificacion y extraccion de informacion en textos: al ser un modelo de lenguaje compacto, puede adaptarse a tareas de etiquetado o resumen en dominios acotados.
- Base para posteriores ajustes (continued pretraining o DPO): su tamano reducido facilita iteraciones rapidas en investigación.
- Evaluacion comparativa de modelos pequenos: util como punto de referencia en estudios sobre calidad de SFT en modelos de menos de 2B.
- Despliegue en entornos de demostracion o sandbox: por su tamano y formato safetensors, puede servirse con transformers o vLLM en configuraciones modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 4 GB solo para pesos, mas overhead de activaciones y cache KV; aproximadamente 6-8 GB en la practica.
- VRAM estimada en cuantizacion 8 bits: unos 2-3 GB de pesos; en 4 bits, alrededor de 1,2-1,5 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4, A100 y H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 8 GB o mas en bf16, y en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (nativo), vLLM, TGI y llama.cpp/Ollama previa conversion a GGUF (no publicada).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/medpool-en-s01m_language_medium-qwen35-2b-sft-r2 | 1,88 B | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens (tipico en la familia) | Apache 2.0 (familia Qwen2.5) | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (tipico en la familia) | Apache 2.0 (familia Qwen2.5) | Hugging Face, ampliamente usado |
| SmolLM2-1.7B-Instruct | 1,71 B | 8.192 tokens (tipico) | Apache 2.0 | Hugging Face |

La comparativa se ofrece como referencia de categoria (modelos compactos de 1-3B); los datos de los modelos alternativos corresponden a sus especificaciones publicas habituales y no se han verificado contra la informacion proporcionada en esta busqueda. El modelo objeto de la ficha no declara licencia ni contexto, lo que lo situa en desventaja frente a alternativas con licencia permisiva y documentacion completa.

## Limitaciones y advertencias

- Ausencia total de model card sustantiva: no hay informacion sobre datos de entrenamiento, evaluacion ni uso previsto.
- Licencia no declarada: no puede asumirse uso comercial; en la practica, el modelo no es apto para produccion hasta que el autor aclare los terminos.
- Riesgo de alucinacion desconocido y no medido; al ser un SFT sobre dominio presumiblemente medico, el riesgo de respuestas incorrectas con apariencia de autoridad es especialmente alto.
- Sesgos desconocidos: sin documentacion sobre composicion del dataset, no es posible evaluar sesgos de genero, raza o idioma.
- Idiomas no declarados: el sufijo "en" sugiere ingles, pero no se confirma; el rendimiento en castellano es incierto.
- Longitud de contexto no disponible: no puede planificarse su uso en tareas de contexto largo.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni validacion externa.
- Fecha de creacion futura (2026-12-06) en los metadatos: posible inconsistencia que conviene verificar antes de confiar en el repositorio.
- No debe utilizarse en contextos clinicos reales sin validacion exhaustiva por profesionales y sin auditoria de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/medpool-en-s01m_language_medium-qwen35-2b-sft-r2
- Referencia citada en la model card (calculo de impacto de carbono, Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales especificos de este modelo.
