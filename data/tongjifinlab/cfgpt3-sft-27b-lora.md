# TongjiFinLab/CFGPT3-sft-27B-LoRA

## Resumen

CFGPT3-sft-27B-LoRA es un adaptador LoRA de ajuste fino supervisado (SFT) para el modelo base Qwen/Qwen3.8-27B, desarrollado por TongjiFinLab (Universidad de Tongji) como parte de la familia CFGPT (Chinese Financial Assistant with Large Language Model). Está especializado en tareas de dominio financiero en chino: respuesta a preguntas financieras, análisis de mercado, resumen de informes, alertas de riesgo, generación de sugerencias de inversión y clasificación de textos financieros.

El repositorio no publica pesos completos, sino únicamente el adaptador PEFT/LoRA de 0,9 GB que se carga sobre el modelo base mediante `PeftModel`. Esto reduce drásticamente los requisitos de almacenamiento y distribución del artefacto de ajuste, aunque la inferencia requiere igualmente instanciar el modelo base de 27.000 millones de parámetros.

Su relevancia inmediata es acotada: el repositorio se creó el 27 de diciembre de 2026 y registra 0 descargas y 0 «likes» en el momento de la consulta. La model card es breve y no incluye datos de entrenamiento, hiperparámetros del LoRA ni resultados de evaluación, por lo que las cifras no disponibles se marcan como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.8-27B; la arquitectura del base no se detalla en la informacion disponible |
| Parametros totales | No disponible para el adaptador; el modelo base tiene 27B segun su nombre |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 (sujeta ademas a la licencia del modelo base Qwen3.8 y a los terminos de los datos de entrenamiento) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 0,9 GB) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA entrenado mediante ajuste fino supervisado (SFT) con datos de instrucciones financieras en chino, según indica la model card. Se integra con el modelo base Qwen/Qwen3.8-27B mediante la librería PEFT y la clase `PeftModel`; el ejemplo de la model card carga el base con `AutoModelForImageTextToText` en `bfloat16` y `trust_remote_code=True`, lo que sugiere que el modelo base expone componentes multimodales o una clase de carga unificada de texto e imagen.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset financiero, el rango o la tasa de aprendizaje del LoRA, ni si hubo etapas de RLHF o DPO posteriores. Tampoco se describe la arquitectura interna del modelo base (tipo de atención, uso de decodificación especulativa, attention lineal u otras innovaciones). Toda esa información debe consultarse en la model card de Qwen/Qwen3.8-27B.

## Capacidades

- Generación de texto en chino orientada a dominio financiero.
- Respuesta a preguntas financieras y análisis de mercado.
- Resumen de informes y documentos financieros.
- Generación de alertas de riesgo.
- Generación de sugerencias de inversión (la model card advierte que no constituyen asesoramiento).
- Clasificación de textos financieros, incluido análisis de sentimiento, como demuestra el ejemplo de la model card sobre una noticia de resultados de una empresa.
- Soporte de plantillas de chat mediante `apply_chat_template` con roles de usuario/asistente.
- Soporte de tool calling, agentes, razonamiento multi-paso, matemáticas avanzadas, visión, audio o modo de razonamiento explícito: no disponible en la información proporcionada para el adaptador.
- Capacidades multilingües más allá del chino: no disponibles; la model card etiqueta el modelo únicamente con `zh`.

## Casos de uso

- Clasificación de sentimiento de noticias financieras: tal como muestra la model card, se puede alimentar una noticia en chino y solicitar una etiqueta entre neutro, positivo y negativo; el adaptador está ajustado específicamente con datos financieros de ese tipo.
- Análisis de mercado y síntesis de informes: el modelo puede recibir fragmentos de informes trimestrales o notas de analistas y generar resúmenes estructurados en chino, aprovechando el ajuste sobre el dominio.
- Generación de alertas de riesgo: para equipos de cumplimiento, se puede usar en un pipeline que evalúe comunicados y marque menciones de riesgo (cambios de rating, advertencias de resultados) para revisión humana.
- Asistencia a la respuesta de consultas financieras internas: integrado como backend de un asistente que responde preguntas sobre productos, normativa o terminología financiera en chino, siempre con verificación humana dado el riesgo de alucinación.
- Extracción y clasificación de documentos: categorización de textos financieros (informes, noticias, comunicados) mediante prompts con formato de respuesta restringido, como en el ejemplo de la model card.
- Investigación académica en PLN financiero en chino: el adaptador sirve como punto de partida reproducible para experimentos de ajuste LoRA sobre un modelo base de 27B, y el repositorio CFGPT proporciona el código de entorno.
- Generación de borradores de comentario de mercado: para analistas que necesitan un primer borrador en chino a partir de datos estructurados, sujeto a revisión profesional obligatoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,9 GB, pero la inferencia requiere cargar el modelo base Qwen/Qwen3.8-27B completo.
- VRAM estimada para el modelo base en `bfloat16`: aproximadamente 54 GB solo para pesos (27B x 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 60-80 GB para contexto moderado.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU; no cabe en una única GPU de consumo de 24 GB en precisión completa.
- En consumer GPU: no es viable en bfloat16; sería necesario cuantizar el modelo base (por ejemplo, a 4 bits, aproximadamente 14-16 GB de pesos), pero no se documenta en la model card ningún formato GGUF ni procedimiento de cuantización para este adaptador.
- Opciones de despliegue: la model card solo documenta la carga con `transformers` + `accelerate` + `peft` (`PeftModel.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; la combinación de PEFT con servidores de inferencia de alto rendimiento requeriría fusión previa del adaptador con el base, procedimiento no documentado aquí.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| CFGPT3-sft-27B-LoRA | Adaptador sobre 27B | No disponible | Apache 2.0 (mas licencia del base) | safetensors (PEFT/LoRA) | Dominio financiero en chino; 0,9 GB de adaptador |
| Qwen/Qwen3.8-27B | 27B | No disponible | No disponible en esta ficha | No disponible | Modelo base sin ajuste financiero |
| Otros modelos financieros en chino de la familia CFGPT | No disponible | No disponible | No disponible | No disponible | No se detallan en la informacion proporcionada |
| Alternativas generalistas de ~27B (p. ej., otros modelos de la familia Qwen u otros proveedores) | No disponible | No disponible | No disponible | No disponible | Sin datos de comparacion en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con datos financieros en chino, puede heredar sesgos del corpus y del modelo base.
- Riesgo de alucinación: relevante en un dominio donde los errores tienen consecuencias; la model card advierte explícitamente de que las salidas no deben considerarse asesoramiento financiero, de inversión, legal o contable.
- Limitaciones de idioma: el modelo está etiquetado solo para chino (`zh`); el rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior.
- Limitaciones de contexto: la longitud de contexto del modelo base no se detalla en la información proporcionada.
- Restricciones de licencia: el adaptador es Apache 2.0, pero su uso está sujeto además a la licencia de Qwen/Qwen3.8-27B y a los términos de los datos de entrenamiento; debe revisarse antes de uso comercial.
- Dependencia del modelo base: no es un modelo autónomo; requiere descargar y servir el base de 27B, con el coste de hardware asociado.
- Madurez: repositorio con 0 descargas y 0 «likes», creado el 27 de diciembre de 2026; sin benchmarks ni validación externa publicada.
- El código de ejemplo usa `AutoModelForImageTextToText` y `trust_remote_code=True`, lo que implica ejecutar código remoto del modelo base; conviene auditar antes de desplegar en producción.
- No se documentan hiperparámetros del LoRA, datos de entrenamiento ni procedimiento de fusión del adaptador; esto dificulta la reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TongjiFinLab/CFGPT3-sft-27B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de código CFGPT: https://github.com/TongjiFinLab/CFGPT
- Página del autor en Hugging Face: https://huggingface.co/TongjiFinLab
