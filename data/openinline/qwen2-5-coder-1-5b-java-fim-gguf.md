# OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-GGUF

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-GGUF es un modelo de generacion de codigo especializado en Java con relleno de huecos (fill-in-the-middle, FIM), distribuido en formato GGUF por el proyecto OpenInline. Deriva de Qwen2.5-Coder-1.5B, un transformer decoder-only de 1.543.714.304 parametros, afinado mediante LoRA sobre un dataset propio (OpenInline/OpenInline-FIM) para completar codigo Java en el punto del cursor usando los tokens especiales `fim_prefix`, `fim_suffix` y `fim_middle`.

El modelo esta pensado para autocompletado inline en editores, concretamente en la extension de VS Code de OpenInline, que se conecta a un servidor local `llama-server` y mantiene las peticiones en la maquina del usuario sin servicio en la nube. La version v0.2.0 se publica en dos cuantizaciones GGUF (Q4_K_M de 986,0 MB y Q8_0 de 1,65 GB) con checksums SHA-256, y el autor reporta mejoras medibles frente a v0.1.0 en decisiones correctas, hechos soportados y paradas sobre codigo intacto en una evaluacion de 1.099 casos historicos.

Su relevancia practica es acotada pero clara: es un modelo pequeno (1,5B) ejecutable en portatil, con licencia Apache 2.0 y sin dependencia de API externa, orientado a un nicho muy concreto (completado Java FIM) donde la latencia y el coste por token importan mas que el rendimiento generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder-1.5B); no disponible el detalle de capas y dimensiones |
| Parametros totales | 1.543.714.304 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M (986,0 MB) y Q8_0 (1,65 GB) |
| Idiomas soportados | No disponibles (orientado a codigo Java y prompts en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; el modelo base BF16, LoRA y variantes MLX-8bit/MLX-4bit se publican en repos separados |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA del checkpoint OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16, que a su vez parte de Qwen2.5-Coder-1.5B. La arquitectura subyacente es un transformer decoder-only con atencion causal; el autor no publica en esta ficha el numero de capas, cabezas ni dimension de embeddings. El ajuste se realizo sobre el dataset OpenInline/OpenInline-FIM, cuyo tamano, composicion y numero de tokens no se detallan en la informacion disponible.

La innovacion funcional no esta en la arquitectura sino en la interfaz de entrenamiento: el modelo consume prompts con los tokens crudos de fill-in-the-middle (`fim_prefix`, `fim_suffix`, `fim_middle`) en lugar de plantillas de chat, y devuelve la insercion con el espaciado original. La model card insiste en omitir plantillas de conversacion y en generar con temperatura 0 para autocompletado. No se menciona el uso de RLHF, DPO ni decodificacion especulativa. Si se documenta un proceso de evaluacion propio, OpenInline Quality Score v0.1 (OQS), con 2.256 casos Java puntuados y una comparativa de desarrollo sobre la variante MLX 8-bit.

## Capacidades

- Generacion de codigo Java en modalidad fill-in-the-middle: completa inserciones entre un prefijo y un sufijo dados.
- Decisiones de editor: puede emitir una insercion valida o una decision vacia cuando no procede ofrecer sugerencia.
- Manejo de huecos naturales, continuaciones de expresiones, identificadores cortos y fixtures independientes.
- Generacion determinista con temperatura 0, adecuada para autocompletado reproducible.
- Integracion con `llama-server` y clientes compatibles con la API `/v1`, incluida la extension OpenInline para VS Code.
- No se documentan capacidades de razonamiento multi-paso, tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles; el ajuste esta orientado a Java y la documentacion esta en ingles.

## Casos de uso

- Autocompletado inline en VS Code: el modelo se conecta a un `llama-server` local en el endpoint `/v1` con plantilla `qwen`; al escribir en un fichero Java, la extension envia prefijo y sufijo con los tokens FIM y muestra la sugerencia para aceptar con Tab. Es adecuado porque el modelo esta afinado especificamente para esa tarea y la inferencia local evita enviar codigo propiedad de la empresa a la nube.
- Asistente de codigo en entornos con requisitos de privacidad: al ejecutarse con llama.cpp en la propia maquina, encaja en equipos de desarrollo con prohibicion de usar servicios externos, siempre que se acepte la calidad propia de un modelo de 1,5B.
- Completado de metodos y expresiones en proyectos Java existentes: el modelo rellena cuerpos de metodos, condiciones y expresiones a partir del contexto inmediato; util en tareas repetitivas como getters, constructores, comparadores o calculos sencillos.
- Generacion de fixtures y tests unitarios cortos: la evaluacion del autor incluye fixtures independientes y comprobaciones de tipos Java, por lo que el modelo puede proponer fragmentos de codigo de prueba que luego se validan con el compilador.
- Integracion en pipelines de revision de codigo: mediante `llama-completion` en modo offline y temperatura 0 se pueden generar sugerencias reproducibles para comparar o auditar cambios propuestos, aunque la revision final debe hacerla el equipo.
- Prototipado de herramientas de edicion asistida: el repo incluye un ejemplo autonomo con `llama-completion` y prompts FIM, util para construir prototipos de plugins o scripts de completado sin depender de la extension oficial.
- Despliegue en portatiles y equipos sin GPU dedicada: la cuantizacion Q4_K_M de 986,0 MB permite ejecutar el modelo en CPU con llama.cpp, lo que lo hace viable para formacion o entornos con hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica en cambio una evaluacion propia (OpenInline Quality Score v0.1) sobre 1.099 casos historicos Java, con generacion greedy serial y limite de 128 tokens, comparando v0.1.0 y v0.2.0 de este mismo checkpoint:

| Check | Q8_0 v0.1.0 | Q8_0 v0.2.0 | Cambio | Q4_K_M v0.1.0 | Q4_K_M v0.2.0 | Cambio |
|---|---:|---:|---:|---:|---:|---:|
| Decisiones correctas | 598 / 1.099 | 637 / 1.099 | +39 | 578 / 1.099 | 632 / 1.099 | +54 |
| Huecos naturales | 77 / 210 | 80 / 210 | +3 | 65 / 210 | 79 / 210 | +14 |
| Hechos soportados | 24 / 144 | 48 / 144 | +24 | 19 / 144 | 47 / 144 | +28 |
| Paradas en codigo intacto | 61 / 68 | 66 / 68 | +5 | 58 / 68 | 65 / 68 | +7 |
| Paradas con informacion ausente | 1 / 72 | 0 / 72 | -1 | 4 / 72 | 1 / 72 | -3 |
| Comprobaciones de tipos | 36 / 36 | 35 / 36 | -1 | 36 / 36 | 35 / 36 | -1 |

El exito exige una insercion visible exacta o una decision vacia valida cuando no se quiere sugerencia; el total incluye identificadores cortos, continuaciones, fixtures independientes y limites de expresion. Las comprobaciones de tipos cuentan los fixtures aceptados por el compilador Java. Existe ademas una comparativa de desarrollo sobre la variante MLX 8-bit con 2.256 casos Java puntuados, cuyos resultados no se detallan en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,0 GB para Q4_K_M y 1,7 GB para Q8_0, mas la memoria del contexto y del servidor; el modelo cabe holgadamente en cualquier GPU consumer actual.
- GPU recomendadas: no se especifican en la documentacion; por tamano, cualquier GPU con 2 GB o mas de VRAM es suficiente, y tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna (por ejemplo, series RTX 30/40, incluso modelos de gama de entrada).
- Opciones de despliegue: llama.cpp (`llama-completion` y `llama-server`), cliente compatible con la API `/v1` del servidor, y la extension OpenInline para VS Code. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. El unico dato operativo es que la evaluacion se realizo con generacion greedy serial y limite de 128 tokens; el ejemplo de la model card genera 12 tokens con temperatura 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-GGUF | 1,5B | No disponible | FIM en Java, cuantizado GGUF | Apache 2.0 | Hugging Face, 503 descargas |
| OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16 | 1,5B | No disponible | Mismo ajuste en BF16 | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-LoRA | 1,5B (adaptador) | No disponible | Adaptador LoRA sobre el base | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B (base) | 1,5B | No disponible en esta ficha | Modelo generalista de codigo | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo ajuste y al modelo base del que deriva, porque la informacion proporcionada no incluye datos de rendimiento de terceros. Frente al base, la ventaja de este checkpoint es el ajuste especifico para FIM en Java y la disponibilidad en GGUF listo para llama.cpp; la desventaja es un alcance mas estrecho (solo Java y solo FIM).

## Limitaciones y advertencias

- Alucinacion y suposiciones: la model card advierte de que el modelo "a menudo adivina cuando falta informacion"; en la comparativa de desarrollo ofrecio texto en 417 de 432 prompts de ese tipo. Hay que revisar suposiciones, literales, argumentos repetidos y cambios sobre codigo ya completo.
- Errores concretos documentados: en una comprobacion Java escribio un bucle pero omitio el `return` requerido; Q8_0 repitio un argumento de constructor en una expresion corta; Q4_K_M genero un decimal implausiblemente largo en una completion. Revisar numeros y condiciones de parada.
- Razonamiento booleano: el modelo de 1,5B no acerto ambas respuestas booleanas cambiadas en 120 comprobaciones emparejadas, ni siquiera admitiendo expresiones constantes equivalentes.
- Empeoramiento en paradas por informacion ausente: en v0.2.0 las paradas correctas con informacion ausente bajaron de 1/72 a 0/72 en Q8_0 y de 4/72 a 1/72 en Q4_K_M; es decir, el modelo mejoro en hechos soportados y codigo intacto pero para menos a menudo cuando falta contexto.
- Comprobaciones de tipos: bajaron de 36/36 a 35/36 en ambas cuantizaciones entre v0.1.0 y v0.2.0.
- Alcance reducido: el ajuste esta orientado a Java y a fill-in-the-middle; no hay evidencia de buen rendimiento en otros lenguajes, en generacion libre ni en tareas conversacionales.
- Uso correcto de tokens: hay que usar los tokens crudos FIM y omitir plantillas de chat; usar plantillas de conversacion degrada el resultado.
- Licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen2.5-Coder-1.5B; no se detallan restricciones adicionales en la informacion disponible.
- Evaluacion limitada: los numeros de calidad son del propio autor, sobre casos historicos propios, con generacion greedy y limite de 128 tokens; no equivalen a benchmarks independientes.
- Produccion: ejecutar siempre el build y los tests habituales sobre el codigo generado; no aceptar sugerencias sin revision.

## Enlaces

- Repositorio GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-GGUF
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16
- Adaptador LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-LoRA
- Variante MLX 8-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-4bit
- Dataset FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Checksums SHA-256: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-GGUF/blob/main/SHA256SUMS
- Documentacion de OpenInline: https://docs.openinline.dev/
- Guia del proveedor llama.cpp: https://docs.openinline.dev/providers/llama-cpp/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/
- Repositorio GitHub de OpenInline: https://github.com/OpenInline/OpenInline
- Documentacion del OpenInline Quality Score: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
