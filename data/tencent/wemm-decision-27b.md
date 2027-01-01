# tencent/WeMM-Decision-27B

## Resumen
WeMM-Decision-27B es un modelo multimodal de gran tamaÃ±o desarrollado por Tencent, distribuido en Hugging Face bajo la licencia Apache 2.0. Con 26.085 millones de parÃ¡metros totales (aproximadamente 26B) y una arquitectura basada en Qwen3.5 segÃºn los metadatos del Hub, el modelo estÃ¡ orientado a tareas de comprensiÃ³n y razonamiento sobre pares imagen-texto, con pipeline declarado como image-text-to-text y feature-extraction.

El modelo se distribuye en formato safetensors y se integra con la biblioteca transformers mediante cÃ³digo personalizado (custom_code), lo que sugiere adaptaciones especÃficas para el procesamiento multimodal. El repositorio ocupa 208,8 GB, coherente con un modelo de 26B parÃ¡metros en varias precisiones o mÃºltiples checkpoints. Su acceso estÃ¡ restringido (gated): requiere aceptar las condiciones en Hugging Face antes de descargarlo.

Su relevancia actual radica en ser una propuesta reciente de Tencent (creado en noviembre de 2026, actualizado en enero de 2027) para modelos multimodales de tamaÃ±o medio-grande con licencia permisiva, aunque la informaciÃ³n pÃºblica disponible sobre su entrenamiento y capacidades es muy limitada.

## Especificaciones tÃ©cnicas
| ParÃ¡metro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen3.5 (segÃºn metadatos del Hub: tag `qwen3_5`, `custom_code`) |
| ParÃ¡metros totales | 26.085.330.160 (~26B) |
| ParÃ¡metros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizaciÃ³n | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La Ãºnica informaciÃ³n arquitectÃ³nica disponible proviene de los metadatos del Hub: el modelo estÃ¡ etiquetado con el tag `qwen3_5`, lo que indica que su backbone lingÃ¼Ã­stico es una variante de la familia Qwen3.5, y con `custom_code`, lo que implica que la implementaciÃ³n requiere cargar cÃ³digo personalizado mediante `trust_remote_code=True` en transformers. El pipeline es image-text-to-text, lo que confirma un diseÃ±o multimodal con entrada de imÃ¡genes y texto.

No se dispone de informaciÃ³n pÃºblica sobre el nÃºmero de tokens de entrenamiento, la composiciÃ³n del dataset, el uso de RLHF o DPO, ni sobre innovaciones tÃ©cnicas especÃ­ficas como decodificaciÃ³n especulativa, atenciÃ³n lineal o mecanismos de razonamiento extendido. Toda esta informaciÃ³n debe consultarse en la model card cuando el acceso restringido sea concedido.

## Capacidades
- GeneraciÃ³n de texto y comprensiÃ³n de imÃ¡genes en combinaciÃ³n con instrucciones de texto (pipeline image-text-to-text).
- ExtracciÃ³n de caracterÃ­sticas (feature-extraction), Ãºtil para tareas de recuperaciÃ³n o embeddings multimodales.
- ConversaciÃ³n multiturno (tag `conversational`).
- Compatible con endpoints de inferencia (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingÃ¼es: no disponible.
- Modo thinking, visiÃ³n, audio u otras capacidades especiales: no disponible.

## Casos de uso
- ComprensiÃ³n de documentos visuales: el modelo puede procesar capturas de documentos, diagramas o formularios acompaÃ±ados de preguntas en texto para extraer informaciÃ³n estructurada, aprovechando su naturaleza image-text-to-text.
- Asistencia en anÃ¡lisis de imÃ¡genes tÃ©cnicas: integraciÃ³n en flujos de inspecciÃ³n donde se combinan imÃ¡genes de equipos con consultas descriptivas en lenguaje natural.
- Developer tooling: al estar disponible en transformers con `custom_code`, puede utilizarse en notebooks y pipelines de Python para prototipado rÃ¡pido de tareas visuales.
- ExtracciÃ³n de features multimodales: gracias al pipeline `feature-extraction`, sirve para generar embeddings de pares imagen-texto en sistemas de bÃºsqueda o recomendaciÃ³n.
- Bases de datos multimodales: indexaciÃ³n de imÃ¡genes con descripciones generadas por el modelo para bÃºsqueda semÃ¡ntica posterior.
- EvaluaciÃ³n comparativa de modelos de razonamiento multimodal: al tratarse de un modelo de 26B con licencia Apache 2.0, permite experimentaciÃ³n acadÃ©mica en entornos controlados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informaciÃ³n disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informaciÃ³n proporcionada. Como referencia general, un modelo de 26B en FP16 requiere aproximadamente 52 GB de VRAM; en cuantizaciÃ³n INT8 rondarÃ­a 26 GB y en INT4 unos 13-15 GB, pero estas cifras no estÃ¡n confirmadas por la documentaciÃ³n del modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible (depende de la cuantizaciÃ³n, no confirmada).
- Opciones de despliegue: transformers con `trust_remote_code=True` es la Ãºnica vÃ­a confirmada por los tags. vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponible.
- TamaÃ±o del repositorio: 208,8 GB, lo que implica necesidades de almacenamiento considerables.

## Comparativa con modelos similares
No disponible. No se han encontrado en la bÃºsqueda web modelos comparables con datos verificables para esta categorÃ­a.

| Modelo | ParÃ¡metros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tencent/WeMM-Decision-27B | 26,09B | no disponible | no disponible | Apache 2.0 | Gated en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no disponible.
- Riesgo de alucinaciÃ³n: no disponible; debe asumirse el riesgo genÃ©rico de modelos generativos multimodales.
- Limitaciones de contexto y de idioma: no disponibles; el campo de idiomas aparece vacÃ­o en los metadatos del Hub.
- El acceso estÃ¡ restringido (gated) en Hugging Face y requiere aceptar condiciones, lo que condiciona la distribuciÃ³n en producciÃ³n.
- Licencia Apache 2.0: permite uso comercial, pero deberÃ¡ revisarse la model card completa y las tÃ©rminas de acceso para confirmar restricciones adicionales de Tencent.
- Requiere `trust_remote_code=True` en transformers por el tag `custom_code`, lo que implica ejecutar cÃ³digo no auditado por la librerÃ­a estÃ¡ndar.
- El tamaÃ±o del repositorio (208,8 GB) supone un coste elevado en almacenamiento y descarga.
- Ausencia de documentaciÃ³n pÃºblica (benchmarks, datos de entrenamiento, idiomas) hace arriesgada una adopciÃ³n en producciÃ³n sin evaluaciÃ³n propia.

## Enlaces
- Hugging Face: https://huggingface.co/tencent/WeMM-Decision-27B
- Web de Tencent: https://www.tencent.com/
- Acerca de Tencent: https://www.tencent.com/en-us/about.html.html
- Wikipedia (en): https://en.wikipedia.org/wiki/Tencent
- Wikipedia (fr): https://fr.wikipedia.org/wiki/Tencent
- Tencent Meeting: https://meeting.tencent.com/
