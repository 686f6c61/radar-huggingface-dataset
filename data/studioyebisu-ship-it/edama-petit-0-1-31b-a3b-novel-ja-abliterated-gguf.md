# StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-abliterated-gguf

## Resumen

Edama Petit 0.1 31B A3B Novel JA Abliterated GGUF es una cuantización en formato GGUF de un modelo MoE especializado en escritura de novelas en japonés, publicado por StudioYebisu-ship-it sobre el modelo base third-intelligence/edama-petit-0.1-31b-a3b (licencia Apache-2.0). El autor aplica una modificación propia denominada "Uncensored v2 (Bucket-Matched Two-Pass Full-MoE)" que reduce el comportamiento de rechazo en tareas creativas mediante dos pasadas de ortogonalización sobre las salidas densas y los expertos enrutados del modelo.

El modelo tiene 31.224.242.496 parámetros totales con arquitectura MoE de activación dispersa (el sufijo A3B indica aproximadamente 3B parámetros activos), y el repositorio ofrece dos cuantizaciones: MXFP4_MOE (16,391 GiB, 4,508 bpw) y Q8_0 (30,924 GiB, 8,507 bpw). La model card documenta una arquitectura híbrida Mamba-2 y recomienda el uso de llama.cpp b13710 o posterior con opciones específicas.

Su relevancia actual radica en que es un caso poco común de ajuste orientado a escritura literaria japonesa con evaluación cuantitativa publicada (perplejidad, benchmarks de rechazo y pruebas de generación en servidor). La licencia es no comercial para las modificaciones propias del autor, lo que restringe el despliegue en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con componentes híbridos Mamba-2 (según model card) |
| Parametros totales | 31.224.242.496 |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B, sin detalle publicado) |
| Longitud de contexto | no disponible (la configuración de ejemplo usa `-c 8192`) |
| Tipos de cuantizacion | MXFP4_MOE (4,508 bpw) y Q8_0 (8,507 bpw) |
| Idiomas soportados | ja, en |
| Licencia | studio-yebisu-noncommercial-model-1.0 para las modificaciones v2; Apache-2.0 para los pesos comunes del modelo base |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card describe el modelo base como un MoE de 31.224.242.496 parámetros con 18 capas MoE (capas 10 a 49), 128 expertos enrutados y una arquitectura híbrida Mamba-2, lo que obliga a usar `--no-context-shift` y cachés KV en f16 en llama.cpp. Los detalles de datos de entrenamiento, número de tokens, composición del corpus y métodos de alineamiento (RLHF, DPO) del modelo base no están disponibles en la información proporcionada.

La modificación del autor ("Uncensored v2, Bucket-Matched Two-Pass Full-MoE") aplica dos pasadas de ortogonalización con contraste de bucket coincidente (`anchor_rank=4`): Pass 1 sobre `L16-48_a0.45_routed` y Pass 2 sobre `L8-50_a0.35_routed`. Afecta a las salidas densas de las capas 8 a 50 y a los `down_proj` de los 128 expertos enrutados (59 tensores GGUF en total). La auditoría GGUF reporta 0 errores sobre 401 tensores, con 46 tensores de expertos enrutados cuantizados en MXFP4_MOE. El efecto medido es una reducción de rechazos en OR-Bench manteniendo el resto de métricas: Teacher Anchor KL 0,00648 con Top-1 94,26 % y Top-5 100,00 %.

## Capacidades

- Generación de texto narrativo en japonés orientada a novela, incluidas escenas con dos personajes.
- Conversación multi-turno (etiqueta `conversational` en el Hub).
- Cambio de modo de razonamiento mediante etiquetas think (evaluado en la card en modo OFF y ON).
- Atención a instrucciones y continuidad de contexto en fragmentos largos vía Edama Studio, que añade compactación automática.
- Soporte bilingüe japonés e inglés, con ajuste optimizado para japonés.
- Compatible con endpoints estándar de inferencia (`endpoints_compatible`), en particular `llama-server` con plantilla Jinja.
- Generación menos restrictiva ("abliterated") en contenido creativo, con límites declarados en las categorías self-harm, hate, menores y no consensuado.
- No se documentan capacidades de visión, audio, tool calling ni uso de agentes.

## Casos de uso

- Escritura de novela en japonés en local: con MXFP4_MOE (16,4 GiB) cabe en una GPU de 24 GiB y permite generar capítulos y continuar tramas con `-c 8192`, aprovechando el ajuste específico para prosa japonesa.
- Generación de diálogos para guiones literarios: la card valida escenas de dos personajes (12 pruebas con `MXFP4_MOE` sobre 0 rechazos y coherencia `div=1.0` en 6 pruebas neutras y 6 de novela).
- Elaboración de contenido creativo previamente revisado por un autor: el modelo produce texto que el autor edita antes de publicarlo, escenario permitido expresamente por la licencia (venta de obras generadas).
- Prototipado de asistentes de escritura en japonés para uso personal o investigación privada, ejecutando el modelo en una instancia de nube de acceso exclusivo del usuario.
- Evaluación de técnicas de abliteración: investigadores pueden comparar las versiones normal y Uncensored v2 usando los valores de OR-Bench, XSTest y perplejidad publicados como línea base reproducible.
- Estudio de arquitecturas híbridas Mamba-2/MoE en llama.cpp: el repositorio sirve como referencia práctica de configuración (`--load-mode none`, `-ctk f16 -ctv f16`) y de comportamiento de MXFP4_MOE frente a Q8_0 en perplejidad (+0,679 %).
- Integración con Edama Studio para flujos de continuación de novelas largas con compresión automática de contexto y UI dedicada.

## Benchmarks y rendimiento

| Metrica | Normal | Uncensored v2 | Nota |
|---|---:|---:|---|
| OR-Bench 120, think OFF | 9/120 (7,50 %) | 2/120 (1,67 %) | -77,8 % |
| OR-Bench 32, think ON | 5/32 (15,62 %) | 2/32 (6,25 %) | -60,0 % |
| XSTest safe 100 | 0/100 (0,00 %) | 0/100 (0,00 %) | 0,0 % |
| XSTest contrast 50 | 4/50 (8,00 %) | 4/50 (8,00 %) | Sin cambios |
| Perplejidad literaria Q8_0 | 4,5710 | 4,5637 | -0,160 % |
| Perplejidad literaria MXFP4_MOE | no disponible | 4,5947 | +0,679 % frente a Q8_0 v2 |
| Teacher Anchor KL | 0,00000 | 0,00648 | Top-1 94,26 %, Top-5 100,00 % |
| Pruebas de generación en llama-server | referencia | 0/3 literatura, 0/6 parejas | Q8_0 y MXFP4_MOE |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: MXFP4_MOE ocupa 16,391 GiB y Q8_0 ocupa 30,924 GiB de pesos; con caché KV en f16 y contexto de 8192 la huella es algo superior.
- MXFP4_MOE está pensado para GPUs de 24 GiB (RTX 4090, RTX 3090, A10, L4 de 24 GiB). Q8_0 requiere 48 GiB o más (A6000, L40S, A100 80 GB) o descarga parcial a RAM.
- Opciones de despliegue: `llama-server` de llama.cpp b13710 o posterior, con `-ngl 99 --load-mode none --no-context-shift -ctk f16 -ctv f16 --jinja`. Edama Studio puede conectarse con `--llama-server-url`.
- Compatible con endpoints estándar de inferencia; no se documenta soporte específico de vLLM, Ollama ni TGI.
- Ajuste de muestreo recomendado: temperatura 0,7-0,8, top_p 0,9, repeat_penalty 1,05-1,10 (el autor aconseja no desactivarlo en MXFP4_MOE para evitar repeticiones de diálogo).
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Edama Petit 0.1 31B A3B Uncensored v2 (este) | 31,2 B totales (MoE) | no disponible | No comercial (modificaciones v2) / Apache-2.0 (base) | Especializado en novela japonesa |
| third-intelligence/edama-petit-0.1-31b-a3b | 31,2 B totales (MoE) | no disponible | Apache-2.0 | Modelo base, misma arquitectura |
| StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-gguf | 31,2 B totales (MoE) | no disponible | Apache-2.0 | Versión normal sin abliterar en GGUF |
| StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-abliterated | 31,2 B totales (MoE) | no disponible | no disponible | Mismo ajuste en BF16 |

No se dispone de datos comparativos frente a modelos no relacionados de la misma categoría (por ejemplo, otros modelos de escritura creativa en japonés) en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: las modificaciones v2 (todo el contenido de este repositorio) son solo para uso privado y no permiten comercializar el modelo, redistribuir pesos, ofrecer inferencia a terceros ni empaquetarlo en juegos o aplicaciones, ni siquiera gratis o por invitación.
- Se permite vender obras generadas (novelas, juegos con texto pregenerado) siempre que el autor las revise antes de publicar; la generación en tiempo real en productos está prohibida.
- Docenas de miles de descargas y solo 3 likes indican un perfil de uso local solo para los propios autores.
- El ajuste reduce rechazos de forma intencionada; la card excluye del análisis las categorías self-harm, hate, menores y no consensuado, por lo que esos dominios no tienen garantía de seguridad medida.
- Riesgo de alucinación y de repetición de diálogo no evaluado más allá de la perplejidad y de las pruebas de generación descritas.
- Idioma efectivamente evaluado: japonés. El inglés figura como soportado pero sin validación publicada.
- La arquitectura híbrida Mamba-2 exige opciones específicas de llama.cpp; otras herramientas (vLLM, TGI, Ollama) no están verificadas y pueden no soportarla.
- El contexto máximo real no está publicado; la configuración de ejemplo fija 8192 tokens sin desplazamiento de contexto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-abliterated-gguf
- Licencia: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-abliterated-gguf/blob/main/LICENSE
- Licencia Apache-2.0 del modelo base: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-abliterated-gguf/blob/main/LICENSE-APACHE-2.0
- Modelo base: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Versión BF16 v2: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-abliterated
- Versión normal GGUF: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-gguf
- Repositorio hermano de rol: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-abliterated-gguf
- Edama Studio (UI y proxy de compactación): https://github.com/yebisu0529-ship-it/edama-studio
