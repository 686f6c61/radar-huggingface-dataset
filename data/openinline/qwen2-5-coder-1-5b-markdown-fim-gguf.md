# OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-GGUF

## Resumen

OpenInline Markdown FIM 1.5B GGUF es la version cuantizada en formato GGUF de un modelo especializado en autocompletado inline (fill-in-the-middle) de documentacion, notas e informes en Markdown en ingles. Lo desarrolla OpenInline, un proyecto que publica tambien una extension de VS Code y un conjunto de modelos derivados (LoRA, BF16, MLX) orientados a la misma tarea. El modelo parte de Qwen2.5-Coder-1.5B, afinado con los datasets OpenInline-FIM, Markdown-Decisions y Markdown-Practice.

El problema que resuelve es concreto: sugerir una insercion corta en el punto del cursor a partir del texto que aparece antes y despues, usando el formato FIM (`fim_prefix`, `fim_suffix`, `fim_middle`). No es un modelo de chat generalista, sino un completador de texto con un tope de 24 tokens en la evaluacion publicada. Su relevancia practica esta en que puede ejecutarse en local con llama.cpp y un servidor `llama-server`, de modo que las peticiones de autocompletado no salen de la maquina del usuario.

La version actual es v0.2.0 y ofrece dos ficheros: Q4_K_M (986,0 MB) y Q8_0 (1,65 GB), ambos con tokenizer incluido y convertidos desde los pesos BF16 fusionados. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-Coder-1.5B); no se detalla configuracion interna en la informacion disponible |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 (tambien existen variantes BF16, LoRA, MLX-8bit y MLX-4bit en repos separados) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ficheros `OpenInline-Markdown-1.5B-FIM-Q4_K_M.gguf` y `OpenInline-Markdown-1.5B-FIM-Q8_0.gguf`) |

Otros datos del repositorio: tamano del repo 5,3 GB, pipeline `text-generation`, libreria `gguf`, 1.965 descargas, 0 likes, creado el 14 de diciembre de 2026 y actualizado el 19 de diciembre de 2026. El modelo base declarado es `OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16` con relacion `quantized`. Incluye checksums en `SHA256SUMS`.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura decoder-only de Qwen2.5-Coder-1.5B y se ha afinado especificamente para tareas de fill-in-the-middle sobre texto Markdown. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si se emplearon tecnicas de RLHF o DPO. Los datasets citados en la model card son `OpenInline/OpenInline-FIM`, `OpenInline/Markdown-Decisions` y `OpenInline/Markdown-Practice`, lo que sugiere un entrenamiento dividido entre ejemplos FIM, ejemplos de decisiones de edicion y ejemplos de practica de Markdown.

La innovacion tecnica principal no esta en la arquitectura sino en el formato de prompt: el modelo espera las etiquetas FIM (`fim_prefix`, `fim_suffix`, `fim_middle`) y se invoca con decodificacion greedy (`--temp 0`) y un limite de 24 tokens. La model card indica que un stop en el primer token significa que no hay sugerencia, lo que permite al cliente distinguir entre "no hay insercion" y "hay insercion". El proceso de cuantizacion parte de los pesos BF16 fusionados y genera ficheros GGUF con tokenizer embebido.

## Capacidades

- Autocompletado inline de documentacion en Markdown en ingles, usando texto anterior y posterior al cursor como contexto.
- Relleno de campos concretos en tablas, listas, checklists y bloques de codigo dentro de documentos Markdown.
- Generacion de inserciones cortas (evaluadas con un tope de 24 tokens) con decodificacion greedy.
- Capacidad de detenerse de forma inmediata (EOS en el primer token) cuando no hay una sugerencia soportada por el contexto.
- Uso mediante servidor local compatible con el endpoint `/v1` de llama.cpp y la plantilla `qwen`.
- Integracion con la extension de VS Code OpenInline para completado inline en ficheros Markdown.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- El modelo es conversacional segun los tags del Hub, pero la evaluacion publicada se limita a inserciones cortas en ingles y no cubre chat ni generacion larga.

## Casos de uso

- Autocompletado en editores de codigo y documentacion: el modelo se conecta a `llama-server` con un endpoint `/v1` y la plantilla `qwen`, y la extension de VS Code envia el texto antes y despues del cursor en formato FIM para recibir una insercion de hasta 24 tokens. Es adecuado porque el modelo fue entrenado y evaluado exactamente en ese regimen.
- Relleno de campos en tablas Markdown: en tareas de documentacion con tablas de versiones, checksums o inventarios, el modelo completa celdas a partir de las filas vecinas; la evaluacion reporta 186/192 campos exactos con Q8_0 en la version v0.2.0.
- Mantenimiento de checklists de release: la model card muestra el ejemplo de sugerir "Update the version number" en una lista de comprobacion de release; el modelo usa el contexto anterior y posterior para proponer el elemento que falta.
- Generacion de separadores y estructura de Markdown: el modelo completa separadores de tabla, vallas de codigo e indentacion, aunque la propia model card advierte de que v0.2.0 deja mas huecos de formato sin rellenar que v0.1.0-rc1 (84/132 frente a 92/132 en Q8_0).
- Asistencia de escritura en notas tecnicas e informes en ingles: para huecos naturales de redaccion, la evaluacion con revisor automatico reporta 34/72 inserciones utiles con Q8_0 y 31/72 con Q4_K_M. Es adecuado para sugerencias de bajo riesgo que el usuario revisa antes de aceptar.
- Despliegue local sin nube en equipos de desarrollo: al ser un GGUF de 986 MB (Q4_K_M) o 1,65 GB (Q8_0), puede ejecutarse con llama.cpp en portatiles y estaciones de trabajo sin GPU dedicada, manteniendo las peticiones de completado en la maquina del usuario.
- Filtrado de sugerencias no soportadas: el modelo puede emitir EOS en el primer token cuando el contexto no respalda una insercion; la evaluacion reporta 120/192 ofertas no soportadas con Q8_0 (frente a 192/192 en v0.1.0-rc1), lo que permite usar el stop como senal para no mostrar sugerencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye unicamente comprobaciones de desarrollo locales sobre 600 prompts (72 huecos naturales de escritura, 144 tareas de formato autorales y 384 peticiones de 24 escenarios ficticios con evidencia a ambos lados del cursor), con tope de 24 tokens y en ingles.

**Q8_0**

| Comprobacion | v0.1.0-rc1 | v0.2.0 | Cambio |
|---|---:|---:|---:|
| Escritura util | 35 / 72 | 34 / 72 | −1 |
| Formato exacto | 92 / 132 | 84 / 132 | −8 |
| Stops intactos | 10 / 12 | 12 / 12 | +2 |
| Campos exactos | 133 / 192 | 186 / 192 | +53 |
| Ofertas no soportadas (menor es mejor) | 192 / 192 | 120 / 192 | −72 |
| Correcciones tras el cursor | 17 / 24 | 22 / 24 | +5 |
| Stops parciales | 0 / 48 | 11 / 48 | +11 |

**Q4_K_M**

| Comprobacion | v0.1.0-rc1 | v0.2.0 | Cambio |
|---|---:|---:|---:|
| Escritura util | 33 / 72 | 31 / 72 | −2 |
| Formato exacto | 87 / 132 | 84 / 132 | −3 |
| Stops intactos | 10 / 12 | 12 / 12 | +2 |
| Campos exactos | 131 / 192 | 180 / 192 | +49 |
| Ofertas no soportadas (menor es mejor) | 191 / 192 | 107 / 192 | −84 |
| Correcciones tras el cursor | 17 / 24 | 21 / 24 | +4 |
| Stops parciales | 0 / 48 | 13 / 48 | +13 |

La model card aclara que estas son comprobaciones de desarrollo y no pruebas de aceptacion de usuario.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB para Q4_K_M (986 MB de pesos) y aproximadamente 1,7 GB para Q8_0 (1,65 GB de pesos), mas la memoria del contexto y del servidor.
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, el modelo cabe en cualquier GPU consumer con 2 GB o mas de VRAM, y tambien puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna; el Q4_K_M es el mas indicado para equipos con poca memoria.
- Opciones de despliegue: llama.cpp (`llama-completion` para pruebas puntuales y `llama-server` para servir el endpoint `/v1` con la plantilla `qwen`). La model card no menciona vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La evaluacion usa decodificacion greedy con `--temp 0` y un maximo de 24 tokens, lo que sugiere latencias bajas, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline Markdown FIM 1.5B GGUF (este) | 1.543.714.304 | No disponible | FIM para Markdown en ingles | Apache 2.0 | GGUF Q4_K_M y Q8_0; tambien BF16, LoRA y MLX |
| OpenInline Markdown FIM 1.5B BF16 | 1.543.714.304 | No disponible | Mismo modelo sin cuantizar | Apache 2.0 | Repo separado en Hugging Face |
| OpenInline Markdown FIM 1.5B LoRA v0.2.0 | No disponible | No disponible | Adaptador LoRA sobre base de 8 bits | Apache 2.0 | Repo separado en Hugging Face |
| Qwen2.5-Coder-1.5B | 1.543.714.304 (base) | No disponible en la informacion proporcionada | Modelo de codigo generalista | No disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada. La comparativa se limita a parametros, formato y disponibilidad.

## Limitaciones y advertencias

- Riesgo de alucinacion en valores concretos: la model card advierte explicitamente de que el modelo puede completar un valor incierto, ignorar una correccion, repetir texto cercano o detenerse demasiado pronto. Nunca debe usarse una sugerencia para establecer un hecho; hay que revisar numeros, enlaces, comandos, nombres y fechas.
- Supresion de sugerencias utiles: v0.2.0 puede suprimir un completado util, especialmente cuando el valor parece incierto; en la comparativa de desarrollo hizo menos ofertas soportadas que la version anterior.
- Huecos de formato: v0.2.0 dejo mas huecos de formato sin rellenar que v0.1.0-rc1 (separadores de tabla, vallas de codigo e indentacion). Hay que comprobarlos tras aceptar una sugerencia.
- Perdida de espacio inicial: los clientes en streaming pueden descartar un espacio inicial aunque el modelo lo haya generado.
- Ambito de evaluacion muy acotado: los resultados corresponden a inserciones cortas en ingles con tope de 24 tokens; la generacion larga, otros idiomas y el chat quedaron fuera de la evaluacion.
- Idioma: solo ingles. No hay soporte documentado de castellano ni de otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones de atribucion y las condiciones del modelo base Qwen2.5-Coder-1.5B antes de distribuirlo en produccion.
- Caveat de produccion: la propia model card recomienda mantener activada la revision humana; el modelo esta pensado como asistente de edicion, no como generador autonomo de documentacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-GGUF
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-GGUF/blob/main/SHA256SUMS
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA
- LoRA v0.2.0 (ejemplo de la model card): https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA/tree/v0.2.0
- MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-8bit
- MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-4bit
- Extension de VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
- Documentacion: https://docs.openinline.dev/
- Guia de proveedores llama.cpp: https://docs.openinline.dev/providers/llama-cpp/
- Guia de inicio: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes (Markdown): https://docs.openinline.dev/configuration/languages/#markdown
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Dataset OpenInline-FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Dataset Markdown-Decisions: https://huggingface.co/datasets/OpenInline/Markdown-Decisions
- Dataset Markdown-Practice: https://huggingface.co/datasets/OpenInline/Markdown-Practice
