# Samo007/EuroLLM1.5-9B-SFT-FP8-Qwen3

## Resumen

EuroLLM1.5-9B-SFT-FP8-Qwen3 es una cuantizacion dinamica en FP8 del modelo utter-project/EuroLLM1.5-9B-SFT, desarrollado originalmente por el equipo del proyecto UTTER. La cuantizacion la firma Samo007 (MS THERM s.r.o.), con apoyo de APVV, y se publica bajo licencia Apache 2.0. El modelo base es un transformer denso de aproximadamente 9.152 millones de parametros (9,15 B) orientado a generacion de texto multilingue, con enfasis en traduccion y lenguas europeas.

La intervencion principal de esta version no es solo la cuantizacion: el autor ha corregido la plantilla de chat (`chat_template.jinja`), ha alineado la estructura de salida con la convencion del parser de Qwen3 (de ahi el sufijo del nombre) y ha ajustado los parametros de generacion por defecto a temperatura 0,3 y top_p 0,9. El resultado es un checkpoint de aproximadamente 9,5 GiB que conserva en BF16 las capas sensibles a la precision (embeddings, layer norms y cabeza de salida) mientras cuantiza a FP8 las capas lineales de atencion y MLP.

Es relevante ahora porque reduce el peso del modelo base a la mitad aproximadamente sin degradacion apreciable en lenguas europeas, y porque corrige problemas de plantilla que impedian un uso limpio en motores de inferencia con parser de razonamiento. Esta pensado para despliegues de traduccion y conversacion multilingue en hardware de gama alta de consumo, como una RTX 5090 de 24 GB, que es donde el autor lo valido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de EuroLLM1.5; familia llama en transformers) |
| Parametros totales | 9.152.319.488 (9,15 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 dinamico en capas lineales (atencion y MLP) + BF16 en embeddings, layer norms y cabeza de salida; formato compressed-tensors |
| Idiomas soportados | no disponibles de forma explicita; orientado a lenguas europeas y traduccion multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria transformers |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 9,15 B parametros entrenado por el equipo UTTER (EuroLLM1.5-9B-SFT). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; la model card del autor indica explicitamente que el modelo no ha sido alineado a preferencias humanas. El checkpoint original es un SFT (supervised fine-tuning), no un modelo alineado.

La innovacion de esta version es la cuantizacion mixta: las capas lineales de atencion y MLP se convierten a FP8 con escalas dinamicas, mientras que los componentes sensibles a la precision se mantienen en BF16 para preservar la calidad en lenguas con morfologia rica. Ademas, se corrige la plantilla de chat para eliminar tokens especiales mal formados al final y se alinea la salida con el parser de Qwen3, lo que permite activar y desactivar el modo de razonamiento en motores compatibles. Los parametros de generacion por defecto se han ajustado a temperatura 0,3 y top_p 0,9.

## Capacidades

- Generacion de texto conversacional multi-turno en varias lenguas europeas.
- Traduccion automatica y parafraseo, con ajuste de temperatura pensado para evitar literalidad excesiva y alucinaciones.
- Modo de razonamiento (thinking) activable y desactivable, con salida compatible con el parser de Qwen3.
- Soporte de plantilla de chat corregida para integracion en clientes compatibles con OpenAI.
- Compatibilidad con API compatible con OpenAI y paralelizacion de peticiones (validado en freetoken 0.2-beta26).
- Capacidades multilingues orientadas a lenguas europeas (el conjunto exacto de idiomas no esta detallado).
- No se documentan capacidades de vision, audio ni tool calling nativo en la informacion disponible.

## Casos de uso

- Traduccion de documentos: el modelo esta ajustado con temperatura 0,3 y top_p 0,9 para traduccion de alta precision en lenguas morfologicamente ricas, y su huella de 9,5 GiB permite ejecutarlo en una sola GPU de 24 GB para flujos de traduccion por lotes.
- Atencion al cliente multilingue: al ser un modelo conversacional con plantilla de chat corregida, puede gestionar dialogos multi-turno en varias lenguas europeas a traves de una API compatible con OpenAI.
- Asistentes internos con razonamiento: el modo thinking activable permite resolver consultas que requieren pasos intermedios, y el parser de Qwen3 facilita separar el razonamiento de la respuesta final en produccion.
- Despliegue en estaciones de trabajo: con 9,5 GiB de pesos cuantizados cabe en GPUs de consumo de gama alta (validado en RTX 5090 de 24 GB), lo que permite prototipado local sin depender de la nube.
- Generacion de contenido editorial en lenguas europeas: el ajuste de muestreo favorece una redaccion natural y evita el literalismo, util para resumenes y reescritura.
- Investigacion en eficiencia de cuantizacion: al ser una cuantizacion FP8/BF16 mixta con scripts propios, sirve como referencia para estudiar el impacto de FP8 en modelos multilingues de 9 B.
- Integracion en pipelines de traduccion via API compatible con OpenAI, con paralelizacion de peticiones para alto volumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones de traduccion (por ejemplo, BLEU o COMET) para esta cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,5 GiB solo para pesos; con overhead de contexto y cache KV, se recomienda al menos 12-16 GB para contextos moderados.
- GPU recomendadas: RTX 5090 (24 GB, validada por el autor), A100 40 GB, H100 80 GB para mayor contexto y concurrencia.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas (RTX 4080/4090/5090, segun contexto y lote).
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints compatibles con OpenAI; el autor valido freetoken 0.2-beta26. No se confirma soporte de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| EuroLLM1.5-9B-SFT-FP8-Qwen3 | 9,15 B | no disponible | Apache 2.0 | Hugging Face (132 descargas) | Cuantizacion FP8 mixta con plantilla corregida |
| utter-project/EuroLLM1.5-9B-SFT (base) | 9,15 B | no disponible | Apache 2.0 | Hugging Face | Pesos en BF16, sin cuantizar |
| Otros modelos europeos de ~9 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo base no ha sido alineado a preferencias humanas: puede generar alucinaciones, contenido danino o afirmaciones falsas.
- La cuantizacion FP8, aunque preserva BF16 en capas sensibles, puede introducir degradaciones menores de calidad frente al modelo base en tareas exigentes.
- Algunos motores de inferencia pueden requerir seleccionar manualmente el parser de razonamiento de Qwen3 para interpretar correctamente la salida.
- No se detalla la lista exacta de idiomas soportados ni la longitud de contexto; conviene validar ambos extremos antes de usarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda citar el trabajo original (EuroLLM-22B Technical Report) segun indica el autor.
- El modelo es una cuantizacion de terceros, no una publicacion oficial del equipo UTTER; la responsabilidad de la calidad del checkpoint recae en el autor de la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Samo007/EuroLLM1.5-9B-SFT-FP8-Qwen3
- Modelo base: https://huggingface.co/utter-project/EuroLLM1.5-9B-SFT
- Paper citado (EuroLLM-22B Technical Report): https://arxiv.org/abs/2602.05879
