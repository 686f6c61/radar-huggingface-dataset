# OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-4bit

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-4bit es un modelo de generacion de texto de 1.500 millones de parametros, derivado de Qwen2.5-Coder-1.5B y especializado en completado de huecos (fill-in-the-middle, FIM) en documentacion Markdown en ingles. Lo desarrolla OpenInline, un proyecto que publica un ecosistema de modelos y una extension de VS Code para autocompletado inline local, sin depender de servicios en la nube.

El modelo parte de OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16, al que se ha aplicado una cuantizacion afina de 4 bits en grupos de 64 (formato MLX), reduciendo el peso a 868,6 MB. Esta pensado para ejecutarse en Apple Silicon mediante `mlx-lm` u oMLX y ofrecer sugerencias cortas (con un tope de 24 tokens en la evaluacion del autor) que el usuario acepta con Tab en el editor.

Su relevancia actual es practica: demuestra un flujo de trabajo de autocompletado local, privado y de baja latencia para Markdown, con un modelo pequeno que cabe en memoria unificada de portatiles Apple. La model card documenta de forma poco habitual los resultados de evaluaciones de desarrollo (600 prompts), incluyendo tasas de sugerencias utiles, exactitud de formato y campos, y supresiones prematuras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, modelo base Qwen2.5-Coder-1.5B) |
| Parametros totales | 1.500 millones (1.5B), segun el nombre del modelo; recuento no verificado |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine en grupos de 64 (MLX); disponibles tambien BF16, MLX-8bit y GGUF del mismo proyecto |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), un unico archivo `model.safetensors` de 868,6 MB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, heredado de Qwen2.5-Coder-1.5B y ajustado por OpenInline para la tarea de fill-in-the-middle en Markdown. El prompt emplea el formato FIM nativo de Qwen con las etiquetas `fim_prefix`, `fim_suffix` y `fim_middle`, y se recomienda decodificacion greedy (`temp=0.0`) con un limite de 24 tokens. La cuantizacion es afina de 4 bits en grupos de 64, aplicada sobre el checkpoint BF16 del mismo proyecto.

El autor cita tres conjuntos de datos propios en el entrenamiento o ajuste: OpenInline/OpenInline-FIM, OpenInline/Markdown-Decisions y OpenInline/Markdown-Practice. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. Existe una variante LoRA publicada (OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA) cuyos adaptadores ya estan fusionados en este checkpoint.

## Capacidades

- Generacion de texto y completado de huecos (FIM) en documentos Markdown en ingles, usando el contexto anterior y posterior al cursor.
- Sugerencias breves orientadas a inserciones cortas (evaluadas con tope de 24 tokens), como valores, frases, separadores de tabla, vallas de codigo o indentacion.
- Capacidad de detenerse de forma inmediata (EOS) cuando no hay una sugerencia fiable, aunque la model card advierte de que esta version puede suprimir completados utiles cuando el valor parece incierto.
- Integracion con la extension OpenInline para VS Code mediante un servidor local compatible con el endpoint `/v1` y la plantilla `qwen`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (etiquetas think) en la informacion disponible.
- Soporte multilingue limitado al ingles segun la etiqueta de idioma del modelo.

## Casos de uso

- Autocompletado inline en VS Code para documentacion tecnica: el modelo recibe el texto antes y despues del cursor en formato FIM y propone una insercion corta que el usuario acepta con Tab; encaja porque el flujo esta optimizado para huecos breves en Markdown en ingles.
- Relleno de campos en notas y reportes: en escenarios con evidencia a ambos lados del cursor (por ejemplo, rutas, versiones o nombres), el modelo completa valores exactos; la evaluacion del autor reporta 173/192 campos exactos en v0.2.0.
- Generacion de estructura Markdown: separadores de tabla, vallas de codigo e indentacion, con una tasa de formato exacto de 63/132 en las pruebas de desarrollo, por lo que conviene revisar el resultado.
- Edicion local y privada en portatiles Apple Silicon: al ejecutarse con `mlx-lm` u oMLX, las peticiones no salen de la maquina, lo que resulta adecuado para documentacion interna o confidencial.
- Correccion de texto tras el cursor: el modelo puede proponer cambios sobre texto ya escrito (20/24 correcciones tras el cursor en la evaluacion), util en revisiones de documentacion.
- Prototipado de asistentes de escritura especializados: al ser un checkpoint pequeno con licencia Apache 2.0, sirve como base para experimentar con FIM en Markdown antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica comprobaciones de desarrollo propias sobre 600 prompts (72 huecos de escritura natural, 144 tareas de formato y 384 peticiones de 24 escenarios ficticios):

| Comprobacion | v0.1.0-rc1 | v0.2.0 | Cambio |
|---|---:|---:|---:|
| Escritura util | 26 / 72 | 27 / 72 | +1 |
| Formato exacto | 70 / 132 | 63 / 132 | -7 |
| Paradas intactas | 11 / 12 | 11 / 12 | 0 |
| Campos exactos | 120 / 192 | 173 / 192 | +53 |
| Ofertas no soportadas (menor es mejor) | 190 / 192 | 115 / 192 | -75 |
| Correcciones tras el cursor | 15 / 24 | 20 / 24 | +5 |
| Paradas parciales | 1 / 48 | 14 / 48 | +13 |

Ademas, en la comparacion con la variante MLX-8bit sobre los mismos 72 prompts de escritura, el build de 8 bits obtuvo 35 sugerencias utiles frente a 27 de este build de 4 bits. El autor advierte de que estas cifras son comprobaciones de desarrollo, no tasas de aceptacion de usuarios, y que diferencias pequenas pueden ser ruido.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo de pesos ocupa 868,6 MB en 4 bits; con overhead de ejecucion y cache KV, el consumo real sera algo mayor, pero no se proporciona una cifra medida.
- GPU recomendadas: el modelo es de formato MLX, por lo que esta pensado para Apple Silicon (memoria unificada de Mac). No se documenta soporte CUDA para este checkpoint concreto; el autor menciona que CUDA BF16, MLX y llama.cpp pueden producir respuestas distintas.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; para GPUs NVIDIA habria que usar la variante GGUF del mismo proyecto con llama.cpp.
- Opciones de despliegue: `mlx-lm` (ejemplo oficial en la model card), oMLX como servidor local compatible con `/v1`, y la extension OpenInline para VS Code. Existen variantes GGUF, BF16 y MLX-8bit en el mismo repositorio de autor.
- Latencia y throughput: no disponibles. La evaluacion usa decodificacion greedy con un tope de 24 tokens, lo que sugiere inserciones muy cortas y latencia baja en Apple Silicon, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-4bit | 1.5B | No disponible | FIM en Markdown, 4-bit MLX | Apache 2.0 | Hugging Face (131 descargas) |
| OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-8bit | 1.5B | No disponible | FIM en Markdown, 8-bit MLX | Apache 2.0 | Hugging Face; 35/72 sugerencias utiles frente a 27/72 del 4-bit |
| OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16 | 1.5B | No disponible | FIM en Markdown, BF16 | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-GGUF | 1.5B | No disponible | FIM en Markdown, GGUF | Apache 2.0 | Hugging Face; para llama.cpp |
| Qwen2.5-Coder-1.5B (base original) | 1.5B | No disponible en esta ficha | Codigo general, no especializado en Markdown FIM | Apache 2.0 | Hugging Face |

La comparativa relevante es dentro de la propia familia OpenInline: el 8-bit rinde mejor en calidad (35 frente a 27 sugerencias utiles) a cambio de mayor memoria, y el GGUF cubre entornos no Apple. Frente al Qwen2.5-Coder-1.5B original, este checkpoint anade el ajuste especifico de FIM en Markdown y la cuantizacion MLX.

## Limitaciones y advertencias

- Riesgo de alucinacion en valores: el modelo puede completar numeros, enlaces, comandos, nombres o fechas de forma incierta; el autor recomienda revisar siempre esos elementos y no usar la sugerencia para establecer hechos.
- Puede ignorar una correccion previa, repetir texto cercano o detenerse demasiado pronto; en la evaluacion se observaron 14/48 paradas parciales en v0.2.0 frente a 1/48 en v0.1.0-rc1.
- Supresion de sugerencias utiles: esta version puede no ofrecer completado cuando el valor parece incierto, con menos ofertas soportadas que la version anterior.
- Huecos de formato: deja mas separadores de tabla, vallas de codigo e indentacion sin completar que v0.1.0-rc1 (63/132 frente a 70/132).
- Clientes en streaming pueden eliminar un espacio inicial aunque el modelo lo haya generado.
- Evaluacion limitada: los resultados corresponden a inserciones cortas en ingles con tope de 24 tokens; la generacion larga, otros idiomas y el modo chat quedan fuera de la evaluacion.
- Idioma: solo ingles; no hay soporte multilingue declarado.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de licencia y atribucion.
- En produccion, mantener revision humana activada y preferir el build de 8 bits cuando la memoria lo permita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-4bit
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-4bit/blob/main/SHA256SUMS
- Variante LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-8bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-GGUF
- Documentacion: https://docs.openinline.dev/
- Guia de oMLX: https://docs.openinline.dev/providers/omlx/
- Primeros pasos: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/#markdown
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Repositorio de entrenamiento: https://github.com/OpenInline/training
- Extension VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
