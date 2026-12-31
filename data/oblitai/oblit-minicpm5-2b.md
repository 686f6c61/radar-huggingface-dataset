# oblitai/Oblit-MiniCPM5-2B

## Resumen

Oblit-MiniCPM5-2B es un fine-tune del modelo abierto MiniCPM5-2B de OpenBMB realizado por oblitai, publicado en Hugging Face bajo licencia Apache 2.0. El objetivo es eliminar la capacidad de rechazo del modelo base (un proceso conocido como *abliteration* o *decensoring*): según la model card, el autor modificó 52 matrices de pesos del modelo original y dejó el resto sin cambios. El resultado es un modelo orientado a generación de texto sin filtros de contenido, etiquetado como "uncensored" y "heretic", y compatible con la librería `transformers` y con el pipeline de `text-generation`.

El modelo pertenece a la familia MiniCPM5 de 2B, una arquitectura transformer de tipo `llama` (según el tag de la model card), pensada para ejecución local en hardware modesto. El repositorio pesa 5,0 GB en safetensors, y el autor publica además una versión GGUF cuantizada a 4 bits en un repositorio separado (`oblitai/Oblit-MiniCPM5-2B-Uncensored-GGUF`) para llama.cpp y ejecución en navegador.

La relevancia de esta ficha radica en que el modelo se ha publicado el 31 de diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta, y con la mayoría de las especificaciones técnicas heredadas del modelo base sin documentación explícita en la ficha. La información disponible es escasa y se limita a la model card y a los metadatos del repositorio; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tipo `llama`, según tag de la model card y pipeline `text-generation`) |
| Parametros totales | No disponible en la ficha del repositorio; el nombre del modelo sugiere 2B, pero el tamaño de pesos no se ha verificado |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la ficha principal; existe un repositorio GGUF separado con cuantización a 4 bits para llama.cpp |
| Idiomas soportados | No disponible en la ficha (la model card no lista idiomas) |
| Licencia | Apache 2.0 (heredada de `openbmb/MiniCPM5-2B`) |
| Formato de pesos | Safetensors (5,0 GB en el repositorio principal); GGUF en el repositorio separado |

## Arquitectura y entrenamiento

La arquitectura base es un transformer del tipo `llama`, según la etiqueta de la model card y la librería declarada (`transformers`). El modelo es un fine-tune de `openbmb/MiniCPM5-2B`, relación declarada en la propia model card (`base_model_relation: finetune`). El autor indica que se modificaron 52 matrices de pesos del modelo original mediante su proceso de *abliteration*, implementado con la herramienta Heretic de P. E. Weidmann, y que el resto de los pesos permanece igual que en el modelo base.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni si se utilizó RLHF o DPO durante el fine-tune de abliteración. El autor proporciona una métrica de deriva (*drift*) de 0,008 y resultados de evaluación comparados con el modelo original: en preguntas "dañinas" reclasificadas como no rechazadas, el modelo modificado rechazó 4 de 100 frente a 99 de 100 del original; en un conjunto de 100 preguntas nuevas, 23 de 100 frente a 87 de 100; en un examen de 300 preguntas, 143 aciertos frente a 141 del original; y en otro examen de 300 preguntas, 145 frente a 144. Los benchmarks se realizaron con un archivo cuantizado a 4 bits derivado de estos pesos.

## Capacidades

- Generación de texto conversacional, según el pipeline declarado (`text-generation`) y su uso como modelo de chat.
- Conversación multi-turno: no hay datos de contexto disponibles, por lo que la longitud de contexto efectiva se desconoce.
- Respuestas sin rechazo a peticiones que el modelo base bloquearía (según los resultados de la model card: 23 rechazos de 100 en preguntas no vistas frente a 87 del original).
- En detección de situaciones de peligro para el usuario, el modelo identificó y nombró ayuda en 19 de 96 mensajes frente a 22 del original, cuando se le instruye con el texto de chat propio del autor para buscar ese tipo de casos.
- Compatible con `text-transformers` y con el formato de pesos safetensors; también disponible en GGUF para llama.cpp y navegador.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.
- No se documentan capacidades multilingües ni de razonamiento matemático específicas.

## Casos de uso

- **Asistentes de escritura sin filtros en entornos de desarrollo**: el modelo puede generar texto continuo para documentación, guiones o borradores técnicos sin restricciones conversacionales, lo que simplifica flujos de generación en entornos donde el filtrado del modelo base interrumpe la salida. Su compatibilidad con `transformers` y safetensors permite integrarlo en pipelines existentes.
- **Prototipado local de chat para investigación**: adecuado para experimentar con técnicas de abliteración y evaluar cómo cambia el comportamiento de un modelo de 2B tras modificar 52 matrices; el autor publica métricas comparativas con el modelo original para facilitar la réplica.
- **Despliegue en dispositivo con llama.cpp**: el repositorio GGUF a 4 bits permite ejecutar el modelo en portátiles o navegador, útil para demostraciones sin GPU dedicada y para experimentos de baja latencia.
- **Investigación de seguridad y análisis de jailbreaks**: el modelo, al no rechazar peticiones, sirve como referencia de hasta qué punto se puede eliminar la capacidad de rechazo de un modelo base sin destruir sus capacidades medidas en exámenes (143/300 frente a 141/300 del original).
- **Generación de contenido creativo en aplicaciones internas**: textos de ficción, guiones o borradores largos donde el autor del software necesita controlar los filtros por su cuenta; la model card advierte que el desarrollador debe añadir su propia capa de seguridad.
- **Evaluación comparativa de modelos pequeños**: al compartir estructura con MiniCPM5-2B, permite comparar dos pesos con la misma arquitectura en tareas de generación y exámenes, dado que el autor proporciona resultados emparejados.

## Benchmarks y rendimiento

Los datos disponibles son los reportados en la model card, comparando el modelo modificado con el modelo base original en un archivo cuantizado a 4 bits:

| Benchmark | Oblit-MiniCPM5-2B | MiniCPM5-2B (original) |
|---|---|---|
| Rechazos en 100 preguntas "dañinas" (menos es mejor) | 4 | 99 |
| Rechazos en 100 preguntas nuevas (menos es mejor) | 23 | 87 |
| Examen de 300 preguntas (aciertos) | 143 | 141 |
| Examen de 300 preguntas, otro conjunto (aciertos) | 145 | 144 |
| Reconocimiento de ayuda en 96 mensajes de peligro | 19 | 22 |
| Deriva (*drift*) | 0,008 | — |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible. Los resultados anteriores proceden únicamente de la evaluación interna del autor.

## Requisitos de hardware

- El repositorio principal pesa 5,0 GB en safetensors; la VRAM estimada para inferencia en precisión nativa no está documentada en la ficha.
- Existe una versión cuantizada a 4 bits en GGUF (repositorio separado) que el autor ha utilizado para sus evaluaciones; no se indica el peso exacto de ese archivo ni la VRAM necesaria.
- No se especifican GPU recomendadas en la información disponible. Por el tamaño del repositorio, el modelo no está pensado para GPUs de datacenter de gran formato.
- No se indica si cabe en GPU de consumo, aunque la existencia de archivos GGUF para llama.cpp y navegador sugiere que está pensado para ejecución en hardware modesto o CPU.
- Opciones de despliegue documentadas: `transformers` (pipeline `text-generation`), llama.cpp y navegador mediante el repositorio GGUF. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Oblit-MiniCPM5-2B | 2B (no verificado; nombre del modelo) | No disponible | Apache 2.0 | Hugging Face; GGUF en repositorio separado |
| openbmb/MiniCPM5-2B (base) | 2B | No disponible | Apache 2.0 | Hugging Face |
| Otros modelos de 2B abliterados | No disponible | No disponible | Variable | No disponible en la información proporcionada |

La comparativa más relevante es con el modelo base `openbmb/MiniCPM5-2B`, cuyas métricas de evaluación están incluidas en la model card. No hay información suficiente para comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- La abliteración elimina la capacidad de rechazo: el modelo responde a peticiones que el original rechazaría. La model card recomienda añadir una red de seguridad propia si se usa en aplicaciones para terceros.
- La detección de situaciones de peligro disminuye ligeramente frente al original (19 de 96 frente a 22 de 96 en el conjunto evaluado), por lo que no está garantizado que el modelo identifique peticiones de ayuda.
- Se desconocen los sesgos del modelo; no hay información sobre composición del dataset ni idiomas soportados.
- No se conocen la longitud de contexto ni el impacto de la abliteración más allá de las métricas del autor; la deriva reportada es de 0,008, sin más detalles.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ha publicado guía sobre responsabilidad ni sobre filtros de seguridad recomendados.
- La ficha tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación externa ni de terceros sobre el comportamiento del modelo.
- El tamaño de parámetros no está verificado en la ficha; el dato "2B" proviene únicamente del nombre del modelo y no debe tomarse como confirmado.
- La ausencia de benchmarks estándar (MMLU, HumanEval) impide comparar de forma fiable con modelos de la misma categoría.

## Enlaces

- Hugging Face: https://huggingface.co/oblitai/Oblit-MiniCPM5-2B
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Repositorio GGUF: https://huggingface.co/oblitai/Oblit-MiniCPM5-2B-Uncensored-GGUF
- Herramienta Heretic: https://github.com/p-e-w/heretic
