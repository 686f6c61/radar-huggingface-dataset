# pinfieldlogic/lily-qwen3-4b

## Resumen

Lily (Qwen3-4B, GGUF Q4_K_M) es un ajuste fino de Qwen/Qwen3-4B desarrollado por Pinfield Logic como companero de investigacion sin spoilers para lectores de la novela *The Source Protocol* de John Harris Coffman. El modelo responde exclusivamente a preguntas sobre la Biblia, 1 a 3 Enoch, los Manuscritos del Mar Muerto, Jubileos, el Libro de los Gigantes, los Apocrifos y textos religiosos judios, citando libro, capitulo y versiculo o fragmento de rollo, y rechaza de forma explicita cualquier consulta sobre la trama, personajes o final de la novela.

El repositorio distribuye unicamente la cuantizacion Q4_K_M en formato GGUF (2,5 GB) para uso local en Ollama, LM Studio y otras aplicaciones basadas en llama.cpp. Existe una build para navegador (WebLLM) en un repositorio hermano. El modelo base es Qwen3-4B, con 4.022.468.096 parametros y licencia Apache 2.0, lo que permite uso comercial siempre que se respete la licencia del modelo original.

Su relevancia es acotada: no es un modelo de proposito general, sino un asistente de dominio muy restringido con un system prompt que fuerza un comportamiento concreto (tono calmo y preciso, sin saludos, sin contracciones, con citas verificables y rechazo de temas fuera de alcance). Es util como ejemplo de ajuste fino de nicho sobre un modelo pequeno y de despliegue local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuracion recomendada en el Modelfile) |
| Tipos de cuantizacion | GGUF Q4_K_M (unica incluida en el repo); build Q4F16_1 para WebLLM en repo separado |
| Idiomas soportados | no disponibles en metadatos; el system prompt esta en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`lily-q4_k_m.gguf`, 2.497.288.064 bytes) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B, un transformer decoder-only de 4.022 millones de parametros. El autor no documenta en la model card el proceso de ajuste fino: no se indica numero de tokens de entrenamiento, composicion del dataset, ni si se emplearon tecnicas como SFT, DPO o RLHF. Tampoco se detalla si el ajuste se hizo con LoRA o con actualizacion completa de pesos.

La innovacion tecnica destacable no esta en la arquitectura sino en el diseno de comportamiento: el Modelfile incluye un system prompt extenso que fija el rol (companero de investigacion), el tono (calmo, preciso, cortes, breve, sin saludos ni small talk, sin contracciones), las reglas de citacion (libro, capitulo y versiculo, o rollo y fragmento, prohibiendo inventar referencias), la neutralidad entre tradiciones (judia, catolica, ortodoxa, protestante, ortodoxa etiopica) y el rechazo explicito de cualquier tema ajeno a las escrituras. Las etiquetas think de Qwen3 no aparecen mencionadas en la model card.

## Capacidades

- Generacion de texto en ingles orientada a consultas sobre textos biblicos y literatura del Segundo Templo.
- Citacion estructurada de referencias: libro, capitulo y versiculo, o identificador de rollo y fragmento (por ejemplo 1QS, 4Q521).
- Distincion entre escritura canonica, literatura del Segundo Templo y comentario rabinico segun la tradicion.
- Explicacion breve de terminos en hebreo, arameo y griego.
- Reconocimiento explicito de incertidumbre: el prompt indica decir cuando no se esta seguro de una referencia o cuando las fuentes discrepan.
- Rechazo educado de temas fuera de alcance (codigo, clima, deportes, politica, matematicas, charla general).
- Restriccion fuerte contra spoilers de la novela *The Source Protocol*.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Acompanamiento de lectura de la novela: el lector consulta pasajes o conceptos que aparecen en *The Source Protocol* y Lily responde solo desde las fuentes antiguas, sin revelar trama ni personajes, gracias al system prompt que prohibe confirmar o negar conjeturas sobre el libro.
- Consulta de referencias biblicas: un usuario pregunta por un pasaje concreto (por ejemplo Genesis 6:1-4) y el modelo devuelve la cita y su contexto, con la instruccion de no inventar versiculos.
- Estudio de literatura del Segundo Templo: preguntas sobre 1 Enoch, Jubileos, el Libro de los Gigantes o los Manuscritos del Mar Muerto con identificacion de rollo y fragmento (1QS, 4Q521).
- Comparacion entre tradiciones: el modelo indica si un texto es canonico en la tradicion judia, catolica, ortodoxa, protestante o etiopica, manteniendose neutral, lo que resulta util para estudiantes de teologia comparada.
- Glosario de terminos originales: explicacion breve de vocablos hebreos, arameos y griegos que aparecen en los textos, aprovechando la instruccion especifica del prompt.
- Despliegue local sin conexion: al ser un GGUF Q4_K_M de 2,5 GB, cabe en un portatil con GPU de consumo y se ejecuta en Ollama o LM Studio sin depender de la nube, lo que permite consultas privadas sobre textos religiosos.
- Demo educativa de ajuste fino de nicho: sirve como ejemplo reproducible de como un system prompt detallado mas un ajuste sobre Qwen3-4B puede restringir el dominio de un modelo pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 a 3 GB con la cuantizacion Q4_K_M incluida en el repo (el archivo pesa 2.497.288.064 bytes); el contexto de 8192 tokens anade unos cientos de MB de cache KV.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM. Cabe con holgura en RTX 3060, RTX 4060, RTX 4070 y superiores; en A100 o H100 es sobredimensionada para este tamano.
- Cabe en GPU de consumo: si, en tarjetas de 4 GB o mas; tambien puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: Ollama (`ollama run hf.co/pinfieldlogic/lily-qwen3-4b` o `ollama create lily -f Modelfile`), LM Studio (`lms get pinfieldlogic/lily-qwen3-4b`), llama.cpp y cualquier runtime compatible con GGUF. Existe build WebLLM (Q4F16_1) para navegador en repositorio separado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Configuracion de muestreo recomendada por el autor: temperature 0.4, top_p 0.9, repeat penalty 1.05, contexto 8192.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lily (pinfieldlogic/lily-qwen3-4b) | 4.022 M | 8192 (recomendado) | Asistente de dominio sobre escrituras y textos del Segundo Templo | Apache 2.0 | GGUF Q4_K_M en HF; build WebLLM |
| Qwen/Qwen3-4B (modelo base) | 4.022 M | no disponible en esta ficha | Proposito general, multilingue, razonamiento | Apache 2.0 | Pesos completos y cuantizaciones en HF |
| Modelos de 4B de proposito general (por ejemplo familias Llama o Gemma de tamano equivalente) | ~4.000 M | variable | Proposito general | variable | amplia |

La comparativa directa con alternativas de nicho no esta disponible: no se conocen en la informacion proporcionada otros ajustes finos de Qwen3-4B orientados a consultas sobre escrituras con restriccion anti-spoiler. Frente al modelo base Qwen3-4B, Lily sacrifica cobertura general y capacidades multilingues a cambio de un comportamiento muy controlado en su dominio.

## Limitaciones y advertencias

- Alcance muy restringido: el system prompt fuerza el rechazo de temas generales (codigo, matematicas, clima, politica), por lo que no es adecuado como asistente generalista.
- Riesgo de alucinacion en referencias: aunque el prompt prohibe inventar versiculos o fragmentos, el modelo base puede generar citas incorrectas; conviene verificar toda referencia.
- Sesgo de dominio: el ajuste esta orientado a un publico lector de una novela concreta y a un conjunto especifico de textos; puede mostrar sesgos en la seleccion de fuentes o tradiciones.
- Idioma: la model card y el system prompt estan en ingles; no se documenta soporte multilingue del ajuste, aunque el modelo base Qwen3-4B es multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el del modelo base Qwen/Qwen3-4B.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes y fue creado y actualizado el mismo dia (2026-12-23), sin historial de validacion por la comunidad; no hay benchmarks publicados.
- Solo se distribuye la cuantizacion Q4_K_M; no hay pesos en safetensors ni otras cuantizaciones en este repositorio.
- La fecha de creacion indicada en los metadatos (2026-12-23) es posterior a la fecha actual; conviene verificar la procedencia del repositorio antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pinfieldlogic/lily-qwen3-4b
- Build WebLLM (Q4F16_1): https://huggingface.co/pinfieldlogic/lily-qwen3-4b-q4f16_1-MLC
- Modelo base Qwen/Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
