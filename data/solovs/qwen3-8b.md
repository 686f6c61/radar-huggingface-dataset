# solovs/Qwen3-8B

## Resumen

Qwen3-8B es un modelo de lenguaje causal denso de 8.190.735.360 parametros (8,2 mil millones), desarrollado por el equipo Qwen de Alibaba. Esta ficha describe la copia alojada por el usuario `solovs` en Hugging Face, que reproduce el modelo oficial Qwen/Qwen3-8B y lo publica bajo licencia Apache 2.0. El modelo pertenece a la tercera generacion de la familia Qwen y se posiciona como una solucion equilibrada entre capacidad de razonamiento y coste de inferencia.

La innovacion central de Qwen3 es la capacidad de alternar entre un modo de razonamiento (thinking mode) y un modo de dialogo directo (non-thinking mode) dentro del mismo modelo, controlable mediante el parametro `enable_thinking` de la plantilla de chat. Esto permite usar el mismo checkpoint tanto para tareas de matematicas o codigo que requieren cadenas de razonamiento largas como para conversaciones generales de baja latencia.

El modelo emplea una arquitectura transformer con atencion de consultas agrupadas (GQA, 32 cabezas de query y 8 de key/value), 36 capas y una longitud de contexto nativa de 32.768 tokens, ampliable a 131.072 mediante YaRN. Con 8,2 mil millones de parametros encaja en GPUs de consumo con cuantizacion, lo que lo convierte en una opcion practica para despliegues locales y entornos con presupuesto limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), GQA con 32 cabezas Q y 8 KV, 36 capas |
| Parametros totales | 8.190.735.360 (8,2 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos; 131.072 con YaRN |
| Tipos de cuantizacion | No especificados en la model card; el ecosistema (llama.cpp, Ollama, MLX-LM, KTransformers) soporta cuantizaciones GGUF y otras |
| Idiomas soportados | Mas de 100 idiomas y dialectos segun la model card; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); tamano del repo 16,4 GB |

## Arquitectura y entrenamiento

Qwen3-8B es un transformer causal denso con 36 capas y atencion de consultas agrupadas (GQA) con 32 cabezas de query y 8 de key/value, lo que reduce el coste de memoria de la cache KV frente a atencion multi-cabeza completa. El modelo tiene 8,2 mil millones de parametros totales, de los cuales 6,95 mil millones corresponden a parametros no de embedding. Deriva del checkpoint Qwen/Qwen3-8B-Base mediante un proceso de preentrenamiento y postentrenamiento.

La model card indica que el modelo ha pasado por etapas de preentrenamiento y postentrenamiento, e incluye referencias a dos articulos (arXiv:2309.00071 y arXiv:2505.09388) en las etiquetas del repositorio. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO, aunque la model card menciona "superior human preference alignment", lo que sugiere etapas de alineacion con preferencias humanas. La innovacion tecnica mas destacable es el modo dual de razonamiento: el modelo puede generar contenido de razonamiento envuelto en etiquetas think y despues la respuesta final, o bien responder directamente, segun el valor de `enable_thinking`.

## Capacidades

- Generacion de texto y dialogo multi-turno con alineacion orientada a preferencias humanas.
- Razonamiento logico y matematico en modo thinking, con mejora declarada frente a QwQ y a los modelos instruct de Qwen2.5.
- Generacion de codigo y tareas de programacion, tanto en modo thinking como directo.
- Cambio dinamico entre modo thinking y non-thinking dentro del mismo modelo mediante `enable_thinking`.
- Soporte de tool calling y function calling para integracion con herramientas externas.
- Capacidades de agente y razonamiento multi-paso, con rendimiento destacado entre modelos open source en tareas de agente segun la model card.
- Capacidades multilingues: mas de 100 idiomas y dialectos, con instrucciones y traduccion.
- Escritura creativa, role-playing y seguimiento de instrucciones.
- Contexto largo mediante YaRN hasta 131.072 tokens.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto nativo, suficiente para historiales largos y documentacion de producto adjunta, con modo non-thinking para respuestas de baja latencia.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o explicacion de errores, usando el modo thinking cuando la tarea requiere razonamiento profundo.
- Asistente de razonamiento matematico: en modo thinking resuelve problemas paso a paso, adecuado para plataformas educativas o herramientas de analisis cuantitativo.
- Agentes autonomos con herramientas: su soporte de function calling y razonamiento multi-paso permite construir agentes que consultan APIs, bases de datos o servicios externos de forma encadenada.
- Traduccion y atencion multilingue: con mas de 100 idiomas declarados, sirve para localizacion de contenido y asistencia en idiomas minoritarios.
- Despliegue local en estaciones de trabajo: con 8,2 B de parametros y cuantizacion, cabe en GPUs de consumo y permite prototipado offline mediante Ollama, LM Studio o llama.cpp.
- Procesamiento de documentos largos: la extension YaRN a 131.072 tokens habilita resumen y extraccion de informacion sobre contratos, informes o bases de codigo extensas.
- Generacion de contenido creativo y role-playing: el ajuste de alineacion mejora la naturalidad en escritura creativa y dialogos de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al blog oficial, GitHub y documentacion de Qwen para datos de evaluacion, requisitos de hardware y rendimiento de inferencia, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (bf16/fp16) los pesos de 8,2 B ocupan aproximadamente 16,4 GB, por lo que se necesitan al menos 18-20 GB de VRAM considerando cache KV y overhead. En cuantizacion de 8 bits baja a unos 8-9 GB; en 4 bits, a unos 5-6 GB.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX A6000 para precision completa y contextos largos; RTX 4090 (24 GB) para bf16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090 en bf16; en RTX 3090 (24 GB) y tarjetas de 16 GB con cuantizacion 8 bits; en GPUs de 8 GB con cuantizacion 4 bits.
- Opciones de despliegue: vLLM (>=0.8.5) y SGLang (>=0.4.6.post1) para servidores OpenAI-compatibles con parser de razonamiento; llama.cpp, Ollama, LM Studio, MLX-LM y KTransformers para uso local; transformers >=4.51.0 para integracion en Python.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-8B (esta ficha) | 8,2 B denso | 32.768 nativos / 131.072 con YaRN | Apache 2.0 | Modo thinking/non-thinking conmutable |
| Qwen2.5-7B-Instruct | 7,6 B denso | 32.768 nativos / 131.072 con YaRN | Apache 2.0 | Generacion anterior; sin modo thinking dual |
| Llama 3.1-8B-Instruct | 8,0 B denso | 131.072 | Llama 3.1 Community License | Contexto nativo largo; licencia con restricciones |
| Mistral-7B-Instruct v0.3 | 7,2 B denso | 32.768 | Apache 2.0 | Alternativa ligera; sin modo de razonamiento explicito |

Los datos de rendimiento comparado no estan disponibles en la informacion proporcionada; la model card afirma mejoras frente a QwQ en modo thinking y frente a Qwen2.5 instruct en modo non-thinking, pero sin cifras concretas.

## Limitaciones y advertencias

- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas concretas.
- Sesgos conocidos: no documentados en la informacion disponible; cabe esperar sesgos derivados de los datos de preentrenamiento.
- En modo thinking no debe usarse decodificacion greedy: la model card advierte de degradacion de rendimiento y repeticiones infinitas; recomienda Temperature=0.6, TopP=0.95, TopK=20 y MinP=0.
- Requiere transformers >=4.51.0; versiones anteriores fallan con `KeyError: 'qwen3'`.
- El contexto nativo es de 32.768 tokens; superar esa longitud exige configurar YaRN y puede degradar la calidad.
- La lista concreta de idiomas soportados no esta disponible, solo la afirmacion de mas de 100 idiomas.
- Esta copia concreta (solovs/Qwen3-8B) tiene 246 descargas y 0 likes en el momento de la consulta; se recomienda verificar la integridad de los pesos frente al repositorio oficial Qwen/Qwen3-8B.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo LICENSE enlazado en el repositorio oficial.

## Enlaces

- Repositorio de esta copia: https://huggingface.co/solovs/Qwen3-8B
- Modelo oficial: https://huggingface.co/Qwen/Qwen3-8B
- Licencia oficial: https://huggingface.co/Qwen/Qwen3-8B/blob/main/LICENSE
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub: https://github.com/QwenLM/Qwen3
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Chat demo: https://chat.qwen.ai/
- Articulo arXiv 2309.00071: https://arxiv.org/abs/2309.00071
- Articulo arXiv 2505.09388: https://arxiv.org/abs/2505.09388
