# RagingGirlAI/HexaDragon-32GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon

## Resumen

HexaDragon-32GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon es una cuantizacion GGUF en Q4_K_M del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por RagingGirlAI para equipos con 32 GB de memoria, con enfasis en portatiles con Qualcomm Snapdragon X (ARM64). El modelo base es un Qwen4-35B-A3B de arquitectura MoE (35,3 B de parametros nominales, 3 B activos, con capacidad de vision por imagen y mecanismo MTP de decodificacion especulativa) sometido a un proceso de *abliteration* para eliminar los mecanismos de rechazo.

La aportacion del repo no es el modelo en si, sino el empaquetado: los pesos se dividen en 20,5 GB de modelo y 11,5 GB de tabla n-gram, de modo que la tabla puede permanecer en SSD mediante `--lazy-mode on` y dejar el espacio de trabajo en RAM por debajo de los 32 GB del dispositivo. Se incluyen ademas un proyector de vision en Q8_0 (0,6 GB) y un modelo borrador MTP (1,1 GB) para acelerar la generacion.

La relevancia practica es doble: permite inferencia de un MoE de 35 B "uncensored" en un portatil ARM64 sin GPU dedicada, y documenta un motor propio (HexaDragon) que reparte la carga entre CPU, NPU y GPU del Snapdragon X, con port a Windows realizado por un colaborador externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4, familia Qwen4-A3B) con soporte de vision y MTP; formato GGUF para llama.cpp |
| Parametros totales | 55.518.065.792 (metadatos del Hub; la nomenclatura del repo indica 35B-A3B) |
| Parametros activos | 3 B (segun nomenclatura A3B del nombre del modelo) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de ejemplo con `-c 32768`) |
| Tipos de cuantizacion | Q4_K_M (modelo principal y tabla n-gram), Q8_0 (proyector de vision), Q4_K (borrador MTP) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b13489 o superior) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint abliterated de OpenUncensored sobre Qwen4-35B-A3B, un transformer de mezcla de expertos con 3 B de parametros activos por token. La cuantizacion esta marcada como generada con `imatrix` y con una receta denominada RSI (recursive self-improvement) derivada del build `RSI-80` de otro modelo del mismo autor (HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon). El autor indica explicitamente que este checkpoint no tiene RSI propio, solo la receta importada, y que las mediciones completas se realizaron sobre el modelo Chiseled.

No hay informacion en la model card sobre el corpus de entrenamiento del modelo base, el numero de tokens, la composicion del dataset ni el tipo de ajuste (RLHF, DPO u otros). El etiquetado `image-text-to-text` y el archivo `mmproj-Qwen4-35B-A3B-Q8_0.gguf` confirman que el modelo base incluye una torre de vision que este paquete preserva. La aceleracion se apoya en投机 decoding: se distribuye un modelo borrador MTP de 1,1 GB invocado con `--spec-type draft-mtp`, y la tabla n-gram de 11,5 GB se carga de forma diferida desde SSD.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Capacidad de vision: el paquete incluye proyector multimodal `mmproj-Qwen4-35B-A3B-Q8_0.gguf`, con pipeline `image-text-to-text`.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4 (no se detallan capacidades especificas en la model card).
- Decodificacion especulativa con borrador MTP para aumentar el throughput.
- Comportamiento "uncensored": los mecanismos de rechazo se han reducido o eliminado mediante abliteration.
- Ejecucion en ARM64 (Snapdragon X en Linux Omarchy y Windows) y, segun el autor, en otros dispositivos mediante llama.cpp estandar.
- Uso orientado a agentes de programacion (OpenCode, Claude Code, Codex) segun el flujo de instalacion propuesto en la model card.
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.
- Sin datos sobre *thinking mode* ni capacidades de audio.

## Casos de uso

- Asistente de programacion local en portatil Snapdragon X: con 32 KB de contexto y el modelo borrador MTP, el modelo atiende tareas de autocompletado y refactor sobre repos medianos sin enviar codigo a servicios en la nube.
- Analisis de capturas y diagramas: el proyector de vision Q8_0 permite pasar imagenes tecnicas (graficas, esquemas, errores de pantalla) y obtener descripciones o transcripciones en local.
- Automatizacion de tareas de desarrollo con agentes: la model card propone conectar el modelo a agentes como OpenCode o Claude Code, lo que encaja en pipelines donde se necesita un LLM local para leer y modificar ficheros.
- Investigacion en seguridad de modelos: el checkpoint abliterated sirve como objeto de estudio para evaluar el efecto de la eliminacion de mecanismos de rechazo en un MoE de 35B.
- Procesamiento de documentos e imagenes en entornos sin conexion: la combinacion de ventana de 32 KB y vision permite resumir PDF renderizados o informes escaneados sin salida a red.
- Despliegue experimental en ARM64 con aceleracion NPU/GPU: el motor HexaDragon reparte la inferencia entre CPU, NPU y GPU del Snapdragon X, util para prototipos de inferencia on-device.
- Generacion creativa sin filtros de contenido: el modelo es adecuado para tareas editoriales o de ficcion donde se requiere evitar rechazos, asumiendo los riesgos de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que se realizaron mediciones completas sobre el modelo HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon y que este checkpoint solo se comprobo brevemente, pero no se presentan cifras de MMLU, HumanEval, GSM8K ni de throughput.

## Requisitos de hardware

- 32 GB de memoria del sistema: tamano objetivo del empaquetado (20,5 GB de modelo + 11,5 GB de tabla n-gram en SSD + 0,6 GB de proyector + 1,1 GB de borrador).
- 16 GB de memoria: existe una variante separada, HexaDragon-16GB, del mismo autor.
- 8 GB de memoria: el autor indica que hay versiones de 8 GB, 16 GB y 32 GB en su perfil de Hugging Face.
- La tabla n-gram debe permanecer en SSD; con `--lazy-mode on` no se carga en RAM. Omitir esta opcion haria inviable el modelo en 32 GB.
- Plataforma prioritaria: Snapdragon X / Snapdragon X2 con ARM64 (Linux Omarchy y Windows). En Windows se probo en un Snapdragon X2 Elite Extreme con 48 GB de memoria.
- GPU dedicadas (A100, H100, RTX 4090): no se mencionan ni se aportan estimaciones de VRAM para CUDA.
- Motores de despliegue: llama.cpp (b13489+), llama-server con soporte de `--md` para el borrador MTP y `--mmproj` para vision; motor propio HexaDragon (directorios `engine-omarchy` y `engine-windows`); el autor menciona como alternativa amigable ToRc (github.com/Rendeverance/ToRc).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- El motor HexaDragon se describe como "no recomendado para produccion" en la propia model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| HexaDragon-32GB-OpenUncensored-Qwen4-35B-A3B (este) | 35B-A3B (55.518.065.792 en metadatos) | 32.768 | Si (mmproj Q8_0) | Apache 2.0 | GGUF Q4_K_M, orientado a 32 GB y Snapdragon |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 35B-A3B | No disponible | Pipeline image-text-to-text | Apache 2.0 (segun herencia) | Checkpoint base antes de la cuantizacion |
| HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon | 35B-A3B | No disponible | No disponible | Apache 2.0 | Mismo autor; fue el objeto de las mediciones completas |
| HexaDragon-16GB / 8GB (mismo autor) | 35B-A3B (cuantizacion mas agresiva) | No disponible | No disponible | Apache 2.0 | Variantes para equipos con menos memoria |

## Limitaciones y advertencias

- Modelo "uncensored" sin salvaguardas: el autor advierte de que las respuestas pueden ser incorrectas, ofensivas o daninas.
- Solo ingles: la model card declara `language: en`; no hay soporte multilingue documentado.
- Contexto de 32.768 tokens en la configuracion de ejemplo; no se especifica si el modelo base soporta mas.
- La cuantizacion Q4_K_M introduce perdida de calidad frente al checkpoint original en BF16/FP8; no se aportan cifras de degradacion.
- Las mediciones de calidad y rendimiento se hicieron sobre un modelo hermano (Chiseled), no sobre este checkpoint, que segun el autor "se comprobo brevemente".
- Requiere mantener la tabla n-gram en SSD mediante `--lazy-mode on`; sin esa opcion el consumo de memoria excede el objetivo de 32 GB.
- El motor HexaDragon propio esta marcado como no recomendado para produccion.
- No se documenta soporte de tool calling ni function calling; su uso en pipelines de agentes depende de la compatibilidad del arnes externo.
- Las etiquetas de razonamiento tipo think no se mencionan en la model card; no hay garantia de un modo de razonamiento estructurado.
- Licencia Apache 2.0 con atribuciones en el archivo NOTICE; conviene revisar el NOTICE antes de redistribuir.
- La arquitectura Qwen4 y el checkpoint base no tienen informacion publica sobre dataset de entrenamiento en la informacion disponible, lo que dificulta evaluar sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo hermano Chiseled: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Variante 16 GB: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon
- Perfil del autor: https://huggingface.co/RagingGirlAI
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon/blob/main/LICENSE
- NOTICE: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon/blob/main/NOTICE
- Motor HexaDragon para Omarchy: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon/tree/main/engine-omarchy
- Motor HexaDragon para Windows: https://huggingface.co/RagingGirlAI/HexaDragon-32GB-OpenUncensored-Qwen4-35B-A3B-Uncensored-Snapdragon/tree/main/engine-windows
- ToRc (motor alternativo): https://github.com/Rendeverance/ToRc
- Omarchy: https://omarchy.org
- OpenUncensored: https://openuncensored.com
