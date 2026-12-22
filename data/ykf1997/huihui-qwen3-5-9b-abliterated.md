# ykf1997/Huihui-Qwen3.5-9B-abliterated

## Resumen

Huihui-Qwen3.5-9B-abliterated es una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen/Qwen3.5-9B, publicada en Hugging Face por el usuario ykf1997 y atribuida en su model card a huihui-ai. El proceso de abliteration identifica y suprime la direccion de activacion asociada a las respuestas de rechazo, de modo que el modelo deja de negarse a peticiones que el modelo base filtraria. Se trata de una implementacion considerada por el propio autor como una prueba de concepto "cruda", realizada sin TransformerLens.

El modelo conserva la arquitectura y el tamano del Qwen3.5-9B original: aproximadamente 9.653 millones de parametros segun los metadatos del Hub, con pipeline image-text-to-text, lo que indica capacidad multimodal de entrada (imagen y texto). El repositorio ocupa 19,3 GB en formato safetensors y se distribuye bajo licencia Apache 2.0, heredada del modelo base.

Su relevancia es acotada pero clara: interesa a investigadores que estudian el comportamiento de rechazo en LLMs, tecnicas de alineacion y robustez de filtros de seguridad, y a desarrolladores que necesitan un modelo sin censura para entornos controlados. No es un modelo recomendado para produccion ni para aplicaciones de cara al publico, segun las propias advertencias del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline image-text-to-text); detalles internos no disponibles |
| Parametros totales | 9.653.104.368 (aprox. 9,65 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; existe version Ollama publicada por huihui_ai |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); version GGUF/Ollama distribuida por huihui_ai |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamano del repositorio | 19,3 GB |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base mas alla de la etiqueta qwen3_5 y el pipeline image-text-to-text, que implica un codificador visual acoplado a un modelo de lenguaje. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La innovacion tecnica de esta variante es el proceso de abliteration: se calcula una direccion en el espacio de activaciones que separa las respuestas de rechazo de las respuestas normales, y se proyecta esa direccion fuera de los pesos o activaciones del modelo. Segun la model card, la implementacion se basa en el repositorio remove-refusals-with-transformers de Sumandora y se describe como una prueba de concepto sin TransformerLens. No se publican detalles sobre que capas se modificaron, que dataset de calibracion se uso ni metricas de degradacion tras la ablacion.

## Capacidades

- Generacion de texto conversacional en formato multi-turno, heredada del modelo base.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text), lo que permite describir imagenes y responder preguntas sobre ellas.
- Capacidad multimodal de vision segun el pipeline declarado; el alcance exacto (OCR, razonamiento visual) no esta documentado.
- Respuestas sin rechazo ante peticiones que el modelo base filtraria, gracias a la abliteration.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo sirve para estudiar como se comporta un LLM cuando se elimina la direccion de rechazo, comparando sus respuestas con las del Qwen3.5-9B original en conjuntos de prompts controlados.
- Evaluacion de robustez de filtros de seguridad: permite probar si los sistemas de moderacion externos (clasificadores, filtros de salida) detectan contenido que un modelo sin alineacion puede generar, en un entorno de laboratorio.
- Red teaming interno: util para generar prompts adversarios y respuestas potencialmente problematicas que alimenten pruebas de seguridad de otros sistemas, siempre con supervision humana.
- Analisis de sesgos y comportamiento en dominios sensibles: al no negarse a responder, facilita la recoleccion de respuestas sobre temas controvertidos para estudios academicos de sesgo.
- Experimentos de destilacion o fine-tuning: como modelo base sin rechazos para investigar tecnicas de re-alineacion posterior o de control de comportamiento.
- Pruebas de capacidades multimodales en entornos aislados: el pipeline image-text-to-text permite explorar tareas de vision-lenguaje en sandboxes de investigacion, sin exposicion a usuarios finales.
- Desarrollo de herramientas de generacion creativa sin restricciones en entornos privados y controlados, con revision manual obligatoria de las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ningun otro conjunto, ni del modelo base ni de la variante abliterated.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): en torno a 19-20 GB solo para pesos, mas overhead de KV cache; se recomienda al menos 24 GB.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 10-12 GB.
- VRAM estimada con cuantizacion de 4 bits: aproximadamente 6-7 GB.
- GPU recomendadas para precision completa: A100 40 GB, H100, L40S o RTX 4090 (24 GB, justa para BF16 con contexto corto).
- Cabe en GPU de consumo: si, en RTX 4090 con cuantizacion 8 bits o 4 bits, y en GPUs de 12-16 GB con cuantizacion 4 bits.
- Opciones de despliegue: transformers (safetensors); Ollama mediante la etiqueta huihui_ai/qwen3.5-abliterated:9b con Ollama v0.17.7 o superior; vLLM, llama.cpp y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-9B-abliterated | 9,65 mil millones | No disponible | Si (image-text-to-text) | Apache 2.0 | Sin rechazos; prueba de concepto |
| Qwen/Qwen3.5-9B | 9,65 mil millones | No disponible | Si (image-text-to-text) | Apache 2.0 | Modelo base con alineacion estandar |
| Otras variantes abliterated de 7-9B (p. ej. de la familia Huihui) | 7-9 mil millones | No disponible | Variable | Apache 2.0 o similar | Mismo enfoque de eliminacion de rechazos; datos concretos no disponibles |

La comparativa se limita al modelo base, del que esta variante hereda arquitectura, tamano y licencia; no se dispone de datos de rendimiento para comparar calidad tras la abliteration.

## Limitaciones y advertencias

- El autor advierte explicitamente de un riesgo elevado de salidas sensibles o controvertidas: el filtrado de seguridad esta significativamente reducido.
- No es adecuado para audiencias generales, menores ni aplicaciones que requieran alta seguridad.
- El propio autor recomienda uso exclusivamente de investigacion, pruebas o entornos controlados, evitando produccion o aplicaciones comerciales de cara al publico.
- Se recomienda monitorizacion en tiempo real y revision manual de las salidas.
- No hay garantias de seguridad por defecto; huihui.ai declina responsabilidad por las consecuencias de su uso.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo de 9B, es esperable un comportamiento similar al del base, pero no hay datos.
- La abliteration puede degradar capacidades del modelo base; no se publican metricas de la perdida de rendimiento.
- Longitud de contexto e idiomas soportados no estan documentados en la ficha; conviene verificar la model card del Qwen3.5-9B original.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin filtros de seguridad puede acarrear responsabilidades legales y eticas segun la jurisdiccion.
- El usuario debe cumplir la legislacion local y los estandares eticos aplicables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ykf1997/Huihui-Qwen3.5-9B-abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Repositorio de abliteration (remove-refusals-with-transformers): https://github.com/Sumandora/remove-refusals-with-transformers
- Version en Ollama: https://ollama.com/huihui_ai/qwen3.5-abliterated:9b
- Release de Ollama recomendada (v0.17.7): https://github.com/ollama/ollama/releases/tag/v0.17.7
- Apoyo al autor (Ko-fi): https://ko-fi.com/huihuiai
