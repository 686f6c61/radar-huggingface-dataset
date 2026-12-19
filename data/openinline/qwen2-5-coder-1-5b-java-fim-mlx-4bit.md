# OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-4bit

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-4bit es un checkpoint cuantizado a 4 bits en formato MLX del modelo OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16, un derivado de Qwen2.5-Coder-1.5B afinado especificamente para completado de codigo Java en modo fill-in-the-middle (FIM). Lo publica el proyecto OpenInline, orientado a autocompletado de codigo en el editor (extension de VS Code) con inferencia local en Apple silicon, sin depender de servicios en la nube.

El modelo resuelve el caso de uso de sugerencias inline en Java: dado un prefijo y un sufijo de codigo separados por el cursor, genera la insercion intermedia usando las etiquetas especiales de FIM del tokenizador Qwen (prefix, suffix y middle). La cuantizacion affine en grupos de 64 pesos reduce el peso del fichero a 868,6 MB, lo que permite ejecutarlo en portatiles con chip Apple (M1/M2/M3/M4) con memoria unificada modesta.

Es relevante porque demuestra un flujo completo de especializacion vertical: modelo base pequeno (1,5B), dataset propio de FIM en Java, ajuste LoRA fusionado y distribucion en varias precisiones (BF16, MLX-8bit, MLX-4bit, GGUF) para distintos backends. La version v0.2.0 publica metricas internas de calidad de decision del editor (OQS) y una comparacion frente a v0.1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, segun tags del repo) |
| Parametros totales | 1,5B (segun el nombre del modelo; recuento no verificado en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX con cuantizacion affine en grupos de 64 pesos; existen variantes BF16, MLX-8bit y GGUF |
| Idiomas soportados | no disponible (orientado a codigo Java; el modelo base Qwen2.5-Coder es multilingue en codigo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), un unico fichero `model.safetensors` de 868,6 MB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, heredado de Qwen2.5-Coder-1.5B y afinado por OpenInline para FIM en Java. El checkpoint publicado es la cuantizacion MLX a 4 bits del modelo BF16 OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16, con el adaptador LoRA ya fusionado en los pesos. La cuantizacion es affine en grupos de 64 pesos, lo que explica que el fichero de pesos ocupe 868,6 MB frente a los aproximadamente 3 GB de un BF16 de 1,5B.

El ajuste se realizo sobre el dataset OpenInline/OpenInline-FIM (segun los metadatos del repo). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles. El modelo espera el prompt en formato FIM crudo con las etiquetas especiales de prefijo, sufijo y middle del tokenizador Qwen, sin plantilla de chat, y devuelve la insercion exacta respetando espacios en blanco.

## Capacidades

- Generacion de codigo Java en modo fill-in-the-middle: completa el hueco entre un prefijo y un sufijo dados, incluyendo la preservacion de espacios iniciales.
- Decision de parada: puede devolver una insercion vacia cuando el codigo ya esta completo (la model card reporta 60/68 paradas correctas sobre codigo intacto en la version v0.2.0).
- Continuacion de expresiones e identificadores cortos dentro de un fichero Java.
- Comprobacion implicita de tipos: la model card reporta 36/36 fixtures aceptados por el comprobador de tipos de Java.
- Integracion con el editor mediante la extension OpenInline para VS Code, con servidor local compatible con el endpoint `/v1` y plantilla `qwen`.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento extendido; estas capacidades no estan disponibles en la informacion proporcionada.
- El modelo no esta pensado para conversacion general: la model card indica explicitamente omitir plantillas de chat.

## Casos de uso

- Autocompletado inline en VS Code para proyectos Java: el modelo recibe el prefijo y el sufijo alrededor del cursor con las etiquetas FIM y devuelve la insercion; al ejecutarse en local con MLX, las peticiones no salen del equipo del desarrollador.
- Asistentes de codigo en portatiles Apple silicon con memoria limitada: el checkpoint de 868,6 MB cabe en equipos con 8-16 GB de memoria unificada y permite completados con latencia baja sin GPU dedicada.
- Generacion de cuerpos de metodo a partir de firma y contexto: por ejemplo, completar el interior de un metodo `sum(int a, int b)` a partir del prefijo `return a +` y del sufijo `;`, como muestra el ejemplo de la model card.
- Completado de expresiones y literales en refactorizaciones: el modelo puede sugerir constantes y llamadas (por ejemplo, `Math.PI * radius * radius` en un metodo de area) cuando el contexto circundante lo permite.
- Filtrado de sugerencias en pipelines de evaluacion de editores: las metricas OQS y OQS-250 permiten medir decisiones correctas y el cumplimiento de un presupuesto de 250 ms, util para comparar versiones de modelo antes de desplegarlas.
- Prototipado de herramientas de revision de codigo: al poder devolver una insercion vacia en codigo intacto, el modelo sirve como base para un asistente que solo propone cambios cuando detecta un hueco real.
- Inferencia embebida en flujos de CI o scripts de generacion de codigo Java: la variante GGUF y la MLX permiten ejecutar el modelo en entornos sin GPU dedicada, aunque la calidad en codigo completo debe validarse con compilacion y tests.

## Benchmarks y rendimiento

La model card publica metricas internas de OpenInline (no benchmarks academicos estandar como MMLU o HumanEval). La comparacion v0.1.0 frente a v0.2.0 se realizo sobre 1.099 casos historicos de Java con generacion greedy serial y limite de 128 tokens:

| Check | v0.1.0 | v0.2.0 | Cambio |
|---|---:|---:|---:|
| Decisiones correctas | 532 / 1.099 | 577 / 1.099 | +45 |
| Huecos naturales | 64 / 210 | 69 / 210 | +5 |
| Hechos soportados | 16 / 144 | 33 / 144 | +17 |
| Paradas en codigo intacto | 53 / 68 | 60 / 68 | +7 |
| Paradas por informacion ausente | 3 / 72 | 2 / 72 | -1 |
| Comprobaciones de tipos | 36 / 36 | 36 / 36 | 0 |

Ademas, la model card menciona una comparacion de desarrollo con el modelo MLX 8-bit sobre 2.256 casos Java puntuados con OpenInline Quality Score (OQS) y OQS-250 (decision correcta en menos de 250 ms), pero la tabla completa no aparece en la informacion disponible. Tampoco se han publicado resultados de benchmarks estandar en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 0,9 GB de pesos en 4-bit MLX mas overhead de KV cache y runtime; la model card no publica cifras exactas de memoria total.
- Plataforma objetivo: Apple silicon (M1, M2, M3, M4) con memoria unificada; la libreria es `mlx` y el ejemplo usa `mlx-lm`.
- GPU recomendadas: no se documentan GPU NVIDIA; el checkpoint MLX-4bit esta pensado para chips Apple. Para CUDA o CPU existe la variante GGUF del mismo modelo base.
- Cabe en GPU de consumo: si, en equipos Apple con 8 GB o mas de memoria unificada; no aplica a RTX 4090/A100/H100 por el formato MLX.
- Opciones de despliegue: `mlx-lm` (ejemplo oficial), servidor local compatible con `/v1` (oMLX, segun la documentacion de OpenInline), y la variante GGUF para llama.cpp/Ollama.
- Latencia y throughput: la model card define OQS-250 con un presupuesto de 250 ms por decision, pero no se publican valores de tokens por segundo ni latencias medidas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-4bit | 1,5B | no disponible | FIM en Java, 4-bit MLX | apache-2.0 | Hugging Face (46 descargas) |
| OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16 | 1,5B | no disponible | FIM en Java, BF16 | apache-2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-8bit | 1,5B | no disponible | FIM en Java, 8-bit MLX | apache-2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-GGUF | 1,5B | no disponible | FIM en Java, GGUF | apache-2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B (base) | 1,5B | no disponible en esta ficha | Codigo general multilingue | apache-2.0 | Hugging Face |

La comparacion con modelos de otros autores (por ejemplo, CodeLlama o StarCoder) no esta disponible en la informacion proporcionada. La diferencia clave entre las variantes de OpenInline es la precision y el backend: BF16 para maxima calidad, MLX-8bit y MLX-4bit para Apple silicon, y GGUF para llama.cpp/Ollama. La model card indica que el build de 4 bits acierta menos hechos soportados que el de 8 bits.

## Limitaciones y advertencias

- Alucinacion en contexto incompleto: la model card advierte de que el modelo "a menudo adivina cuando falta informacion"; ofrecio texto en 417 de 432 prompts de ese tipo. Revisar suposiciones, literales y argumentos repetidos.
- Codigo ya completo: puede proponer cambios sobre codigo que ya funciona; solo 60 de 68 casos de codigo intacto terminaron con parada correcta en v0.2.0.
- Booleanos: el modelo de 1,5B no acerto ambas respuestas booleanas cambiadas en 120 comprobaciones emparejadas, ni siquiera admitiendo expresiones constantes equivalentes.
- Literales numericos: el build de 4 bits puede generar digitos de mas; conviene revisar literales numericos frente al build de 8 bits.
- Formato de prompt estricto: requiere las etiquetas especiales de FIM (prefix, suffix, middle) y no plantillas de chat; un prompt mal formado degrada la salida.
- Decodificacion: algunos decodificadores en streaming eliminan el espacio inicial; hay que decodificar los IDs generados juntos para preservar el espacio en blanco.
- Alcance de idioma: orientado a Java; no hay datos de idiomas soportados ni de rendimiento en otros lenguajes.
- Licencia: apache-2.0 permite uso comercial, pero se recomienda validar el cumplimiento de las condiciones de la licencia del modelo base Qwen2.5-Coder.
- Produccion: la model card recomienda ejecutar la compilacion y los tests habituales; las metricas publicadas son internas y especificas de los pesos de este build.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-4bit
- Variante BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-BF16
- Variante MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-8bit
- Variante GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-GGUF
- Adaptador LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-LoRA
- Dataset: https://huggingface.co/datasets/OpenInline/OpenInline-FIM
- Checksums: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Java-FIM-MLX-4bit/blob/main/SHA256SUMS
- Documentacion: https://docs.openinline.dev/
- Guia de oMLX: https://docs.openinline.dev/providers/omlx/
- Inicio rapido: https://docs.openinline.dev/getting-started/
- Configuracion de lenguajes: https://docs.openinline.dev/configuration/languages/
- Repositorio GitHub: https://github.com/OpenInline/OpenInline
- Repositorio de entrenamiento y evaluacion: https://github.com/OpenInline/training
- Documento OQS: https://github.com/OpenInline/training/blob/773b9c1f09379879b29e418204706fb2be6daf05/docs/evaluation/oqs.md
- Extension de VS Code: https://marketplace.visualstudio.com/items?itemName=nick-rose-gh.openinline
