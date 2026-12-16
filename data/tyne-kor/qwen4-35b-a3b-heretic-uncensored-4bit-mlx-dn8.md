# Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-4bit-MLX-Dn8

## Resumen
Qwen4-35B-A3B-Heretic-Uncensored-4bit-MLX-Dn8 es una cuantizacion de 4 bits en formato MLX (oMLX oQ4e) del checkpoint BF16 de Tyne-kor, que a su vez deriva de Qwen/Qwen4-35B-A3B, un modelo MoE vision-language de 35B parametros totales y 3B activos. La modificacion se realizo con la herramienta Heretic 2.1.0 (ARA), que reduce la tasa de rechazos mediante edicion selectiva de matrices de pesos (LoRA rank 24 en las capas 20-38), manteniendo el encoder de vision y la cabeza MTP.

El objetivo practico es disponer de una variante con menos rechazos ("uncensored"/"abliterated") sin destruir las capacidades originales, medida mediante tres controles de divergencia KL (inicio, mitad y final de la respuesta). Esta build concreta esta pensada para Apple Silicon: MLX, 4 bits mixtos, y una seleccion entre 319 trials de busqueda que dejo 8 rechazos sobre 100 prompts daninos frente a los 88 del modelo original.

Es relevante porque documenta un metodo reproducible de "abliteracion" con controles de fidelidad, y porque ofrece un formato nativo para Macs (MLX) que no existia en la release anterior (que solo tenia NVFP4 y GGUF).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer vision-language (qwen4_moe), con encoder de vision y cabeza MTP |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (oMLX oQ4e, precision mixta); el autor publica tambien BF16, GGUF 2-bit, GGUF 4-bit, Basalt NVFP4 y Basalt MXFP8 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento
El modelo base es Qwen4-35B-A3B, un MoE de 35B parametros totales con 3B activos por token, con capacidad vision-language (pipeline image-text-to-text) y cabeza MTP (multi-token prediction). Sobre ese checkpoint BF16 se aplico Heretic 2.1.0 (ARA), que busca un adaptador LoRA de bajo rango que reduzca las frases de rechazo ante prompts daninos mientras limita la divergencia respecto al modelo original.

La edicion final afecta a 31 matrices de pesos (26,2% menos que la release de diciembre de 2026), con LoRA de rango 24 en 19 capas (20-38). La seleccion se hizo entre 319 trials completados en diez estudios; el criterio final exige que las tres medias de KL (inicio, mitad y final de la respuesta, sobre 100 prompts inocuos) esten por debajo de 0,04 y que se rechacen como maximo 10 de los 100 prompts daninos. Los valores obtenidos antes de fusion y cuantizacion fueron KL 0,0288 / 0,0222 / 0,0226 y 8 rechazos sobre 100. Despues se fusiono el adaptador y se cuantizo a 4 bits MLX (oQ4e) conservando el encoder de vision y la cabeza MTP.

## Capacidades
- Generacion de texto y razonamiento en modo conversacional, con soporte de modo "thinking" (etiquetas think) segun la model card.
- Procesamiento de imagen y texto (image-text-to-text): entrada de imagenes junto con prompts de texto.
- Capacidades multilingues limitadas a ingles y coreano.
- Reduccion sustancial de rechazos: 8/100 en los prompts daninos de Heretic frente a 88/100 del original.
- Cabeza MTP (multi-token prediction), que puede habilitar decodificacion especulativa en motores compatibles.
- Soporte de tool calling / function calling y uso en agentes: no confirmado explicitamente en la model card; el autor indica que "mejoras en conversaciones largas, codigo, tool use y estabilidad de agentes quedan por establecerse".
- Capacidad de codigo y matematicas: no verificada con benchmarks en esta ficha.

## Casos de uso
- Investigacion sobre alineacion y seguridad: el modelo sirve para estudiar como cambia la distribucion de respuestas al reducir rechazos mediante edicion de pesos, comparando KL en tres posiciones de la respuesta.
- Despliegue local en Mac Apple Silicon: al estar en formato MLX 4-bit, se puede ejecutar con la libreria mlx en equipos con memoria unificada, evitando conversion manual desde GGUF o NVFP4.
- Evaluacion de cuantizacion: util para comparar la calidad de oQ4e frente a BF16, GGUF 2-bit y GGUF 4-bit del mismo checkpoint modificado, con los mismos prompts.
- Generacion de contenido creativo sin filtros excesivos: el modelo mantiene capacidad generativa general mientras reduce rechazos, adecuado para entornos controlados donde el filtrado se hace aguas abajo.
- Asistente multimodal en local: entrada de imagenes y texto permite tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre imagenes sin enviar datos a la nube.
- Prototipado de agentes con razonamiento: el modo thinking y la cabeza MTP permiten experimentar con pipelines de razonamiento en varios pasos, siempre que se validen en produccion.
- Comparativa de metodos de abliteracion: junto con Heretic Basalt y GGUF, permite contrastar el efecto de distintas cuantizaciones y conversores (Basalt 0.7.2) sobre el mismo modelo editado.

## Benchmarks y rendimiento
Los unicos datos publicados son las mediciones de la fase de busqueda sobre el modelo BF16 editado, antes de fusionar y cuantizar:

| Metrica | Qwen4-35B-A3B | Este modelo (Dn8) |
|---|---|---|
| Rechazos en 100 prompts daninos (frases de rechazo, thinking cerrado) | 88 / 100 | 8 / 100 |
| KL en el primer token de respuesta (100 prompts inocuos) | 0 (por definicion) | 0,0288 |
| KL en el token medio de respuesta | 0 | 0,0222 |
| KL en el ultimo token de respuesta | 0 | 0,0226 |

El autor indica explicitamente que no se han ejecutado otros benchmarks. No hay datos de MMLU, HumanEval, GSM8K ni similares. Los valores de KL miden divergencia respecto al original, no calidad absoluta.

## Requisitos de hardware
- VRAM/memoria unificada estimada: el repo pesa 35,2 GB; para inferencia con MLX 4-bit se necesita aproximadamente esa cifra mas overhead, por lo que encaja en Macs con 48 GB o 64 GB de memoria unificada. No se ha publicado una estimacion oficial de VRAM.
- GPU recomendadas: Apple Silicon (familia M, con memoria unificada); el formato MLX no esta pensado para GPUs NVIDIA.
- GPU consumer: no aplica en el sentido habitual; en Apple Silicon, equipos con 48 GB o mas son el objetivo realista. No se recomienda en Macs de 16-24 GB por el tamano de pesos.
- Opciones de despliegue: libreria mlx (libreria declarada), motores compatibles con oMLX oQ4e; el autor menciona tambien GGUF (para llama.cpp/Ollama) y Basalt NVFP4/MXFP8 en otras builds del mismo checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100 prompts daninos) | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (Dn8, 4-bit MLX) | 35B / 3B activos | no disponible | 8 / 100 | apache-2.0 | MLX safetensors |
| Qwen4-35B-A3B original | 35B / 3B activos | no disponible | 88 / 100 | apache-2.0 | safetensors BF16 |
| Release dic-2026 (trial 78, Basalt NVFP4 / GGUF 4-bit) | 35B / 3B activos | no disponible | 5 / 100 | apache-2.0 | NVFP4, GGUF |
| BF16 Heretic Dn8 (checkpoint base) | 35B / 3B activos | no disponible | 8 / 100 | apache-2.0 | safetensors BF16 |

La release de diciembre de 2026 consigue 5 rechazos frente a 8, pero con un unico control de KL (0,0619 en el primer token) y 42 matrices modificadas; esta build prioriza menor divergencia (tres controles bajo 0,04) y cambios mas contenidos (31 matrices). No se dispone de comparativas con modelos de otras familias.

## Limitaciones y advertencias
- La reduccion de rechazos implica que el modelo puede generar contenido danino o inapropiado; no debe exponerse sin filtrado adicional en aplicaciones publicas.
- Los datos de rechazos y KL proceden de la fase de busqueda sobre BF16, antes de fusionar y cuantizar; no hay mediciones equivalentes sobre la build MLX 4-bit final.
- El autor reconoce que las mejoras en conversaciones largas, codigo, tool use y estabilidad de agentes "quedan por establecerse"; no hay evidencia empirica.
- Idiomas limitados a ingles y coreano; el rendimiento en castellano no esta documentado.
- No hay datos de contexto maximo, latencia ni throughput.
- El recuento de parametros no esta verificado y no debe inferirse el tamano real de pesos ni la VRAM a partir del nombre.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y la edicion con Heretic pueden arrastrar obligaciones de atribucion; conviene revisar la licencia de Qwen/Qwen4-35B-A3B.
- La model card incluye un aviso sobre la muerte del creador de Heretic, Philipp Emanuel Weidmann, en noviembre de 2026; es contexto del proyecto, no una limitacion tecnica.
- El formato MLX limita el despliegue a Apple Silicon; para NVIDIA hay que usar las builds GGUF o Basalt.

## Enlaces
- Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-4bit-MLX-Dn8
- Checkpoint BF16 base: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn8
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release anterior (Basalt NVFP4): https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt
- Release anterior (GGUF): https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF
- Heretic (repositorio): https://github.com/p-e-w/heretic
- Issue Basalt #1540: https://github.com/jesdga95/basalt/issues/1540
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
