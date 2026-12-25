# tanu360/Qwen4-35B-A3B-Heretic-Basalt

## Resumen

Qwen4-35B-A3B-Heretic-Basalt es un empaquetado en un único archivo `.basalt` (34,3 GB) de un checkpoint Qwen4-35B-A3B de tipo MoE (35.000 millones de parámetros totales, 3.000 millones activos) con la censura eliminada, distribuido por el usuario tanu360 para el motor de inferencia Basalt, un runtime orientado a GPUs NVIDIA Blackwell. El paquete incluye los expertos enrutados en NVFP4, proyecciones densas y cabeza de salida en int8, hiperconexiones en FP8, una tabla n-gram en IQ4_NL, la torre de visión, MTP y un drafter DFlash 2 (Prexon v9) para decodificación especulativa.

El modelo resuelve la necesidad de ejecutar un LLM multimodal de 35B parámetros con 262.144 tokens de contexto en una sola GPU de consumo de 32 GB (RTX 5090), con velocidades de 402–787 tok/s en un único flujo y hasta 1.173 tok/s agregados con 8 peticiones concurrentes. Es relevante ahora porque combina una cuantización mixta agresiva (NVFP4 en expertos, int8 en densas) con un drafter actualizado que mejora un 3–8% el throughput en tareas de agente y código, y porque expone las APIs OpenAI Chat Completions, OpenAI Responses y Anthropic Messages desde el propio servidor Basalt.

La ficha describe los datos publicados por el autor; la información sobre entrenamiento, idiomas soportados y benchmarks académicos (MMLU, HumanEval, GSM8K) no está disponible en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con hiperconexiones; empaquetado para el motor Basalt |
| Parametros totales | 35B (familia Qwen4-35B-A3B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 262.144 tokens (262K) con KV cache en int8 |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (densas y head), FP8 (hiperconexiones), IQ4_NL (tabla n-gram), Q8_0/NVFP4 (drafter DFlash 2) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (archivo único de 34,3 GB) |
| Tamano del repo | 68,6 GB |
| Modalidad | image-text-to-text (visión + texto) |
| Motor requerido | Basalt v0.11.0, Linux x64, CUDA 13, GPU Blackwell sm_120 |
| SHA-256 del archivo | `60ece26806834b27f3ee8297cabbfaaa76e7451804c4930fc81759fafd3744d6` |

## Arquitectura y entrenamiento

La arquitectura base es un transformer con mezcla de expertos (MoE): 35.000 millones de parámetros totales de los que 3.000 millones están activos por token. La model card no describe el dataset de entrenamiento, el número de tokens, la composición de datos ni si hubo fases de RLHF o DPO; esa información no está disponible. Tampoco detalla el entrenamiento del checkpoint "uncensored" más allá de referirlo como un checkpoint NVFP4 sin censura convertido con la receta Qwen4 de Basalt.

El proceso de empaquetado, sí detallado, conserva los códigos y escalas de los expertos NVFP4 sin rerredondearlos, convierte las proyecciones densas a filas int8 y las hiperconexiones a FP8, y añade un drafter de bloques DFlash 2 que acelera la decodificación especulativa. Se compararon dos layouts (cabeza int8 frente a cabeza con copia del vocabulario de borrador para el drafter): el layout int8 resultó más rápido (414/655/815 tok/s en prosa/código/JSON frente a 367/521/739). La actualización de diciembre de 2026 sustituye el drafter RadixArk por Prexon v9 en NVFP4, con mejoras de +8% en tareas de agente con tool calls, +4% en código y +3% en edición de archivos y prosa. La inferencia soporta modo de razonamiento configurable (`none`, `low`, `high`, `xhigh`), con `xhigh` por defecto y las etiquetas think activadas por defecto (desactivables con `reasoning_effort: none` o `enable_thinking: false`).

## Capacidades

- Generación de texto y razonamiento con esfuerzo de razonamiento configurable en cuatro niveles (`none`, `low`, `high`, `xhigh`), con las etiquetas think activas por defecto.
- Comprensión de imagen y texto (pipeline `image-text-to-text`) mediante la torre de visión integrada, con modo `--vision dynamic`.
- Tool calling y function calling, con rendimiento medido en tareas de agente (943–1.020 tok/s en el test comparativo de drafter).
- Soporte de agentes y razonamiento multi-paso, verificado con clientes como OpenCode.
- APIs compatibles: OpenAI Chat Completions, OpenAI Responses y Anthropic Messages, incluido el endpoint `count_tokens`.
- Decodificación especulativa con DFlash 2 (Prexon v9) y MTP (multi-token prediction) para acelerar la generación.
- Formato JSON estructurado, con el mayor throughput medido (787–815 tok/s).
- Capacidades multilingües: no detalladas en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo sostiene conversaciones multi-turno de hasta 262.144 tokens de contexto, por lo que puede cargar historiales extensos o bases de conocimiento del cliente sin truncar, y se expone mediante la API compatible con OpenAI Chat Completions, lo que simplifica la integración con plataformas existentes.
- Agentes de código autónomos en pipelines de CI/CD: la combinación de tool calling, razonamiento multi-paso y 724–1.020 tok/s en tareas de código y edición de archivos permite integrarlo como agente que modifica ficheros y ejecuta comandos en entornos controlados; el cliente OpenCode es compatible con el servidor Basalt.
- Análisis de documentos e imágenes combinados: la torre de visión y la ventana de 262K permiten procesar capturas, diagramas o facturas escaneadas junto con el contexto textual de un expediente completo en una sola petición; con 139K tokens el tiempo hasta el primer token es de 4,6 s y con 260K de 10,9 s.
- Generación de JSON estructurado en backends de extracción: el modelo alcanza 787–815 tok/s en salida JSON, lo que lo hace adecuado para servicios que parsean solicitudes o extraen datos tabulares de texto libre a alta tasa.
- Servicio de inferencia multi-usuario en una sola GPU: con 8 peticiones concurrentes el throughput agregado es de 1.173–1.356 tok/s (153–352 tok/s por petición), suficiente para servir a un equipo pequeño sobre una RTX 5090 de 32 GB con KV cache en int8.
- Asistente de escritura o documentación técnica con razonamiento opcional: el esfuerzo de razonamiento configurable permite activar las etiquetas think para tareas complejas y desactivarlo para respuestas rápidas de prosa (508 tok/s con razonamiento `low` y drafter Prexon v9).
- Prototipado de asistentes de voz o visión en entornos sin restricciones de censura: al ser un checkpoint "uncensored" bajo Apache-2.0, permite explorar dominios sensibles (seguridad, ficción, conversación abierta) sin filtros de contenido del modelo, siempre asumiendo la responsabilidad legal del despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos disponibles son mediciones de rendimiento en inferencia sobre una RTX 5090 32 GB, 8 vCPU y 64 GB de RAM, con Basalt v0.7.1 para la primera tabla y v0.11.0 para la comparativa de drafter. Cada medida es la media de tres ejecuciones tras un calentamiento, con 1.024 tokens de salida y esfuerzo de razonamiento `low`.

Decodificación en un único flujo (tok/s):

| Prosa | Código | JSON |
|---:|---:|---:|
| 402 | 548 | 787 |

Concurrencia:

| Peticiones | Total tok/s | Por petición (tok/s) |
|---:|---:|---:|
| 4 | 862 | 233–588 |
| 8 | 1.173 | 153–352 |

Prompts largos (una petición):

| Prompt | Tiempo al primer token | Lectura de prompt | Decodificación |
|---:|---:|---:|---:|
| 35K tokens | 1,2 s | ~30K tok/s | 398 tok/s |
| 139K tokens | 4,6 s | ~30K tok/s | 366 tok/s |
| 260K tokens | 10,9 s | ~24K tok/s | 364 tok/s |

Comparativa de layout de cabeza (Basalt v0.11.0, RTX 5090, tok/s):

| Layout | Prosa | Código | JSON | 4 en paralelo |
|---|---:|---:|---:|---:|
| int8 head (este archivo) | 414 | 655 | 815 | 858 |
| Draft-vocabulary head | 367 | 521 | 739 | 747 |

Comparativa de drafter (Basalt v0.11.0, RTX 5090, tok/s):

| Trabajo | RadixArk | Prexon v9 | Cambio |
|---|---:|---:|---:|
| Agente, tool calls | 943 | 1.020 | +8% |
| Código | 695 | 724 | +4% |
| Edición de archivos | 963 | 990 | +3% |
| Prosa | 494 | 508 | +3% |
| 4 peticiones a la vez, total | 1.083 | 1.082 | 0% |
| 8 peticiones a la vez, total | 1.344 | 1.356 | +1% |

Arranque en frío desde cero hasta listo: 3 min 23 s (incluye creación del sandbox, descarga de 34 GB y carga del modelo).

## Requisitos de hardware

- VRAM: el archivo pesa 34,3 GB, por lo que requiere una GPU con al menos 32 GB (la RTX 5090 y la RTX PRO 6000 son las referencias indicadas). Con KV cache en int8 y 262.144 tokens de contexto, el presupuesto de memoria debe cubrir además el estado de la caché y la torre de visión.
- GPU recomendadas: NVIDIA Blackwell con sm_120 (RTX 5090, RTX PRO 6000). No hay soporte indicado para Ampere, Ada ni Hopper en esta versión.
- GPU de consumo: sí, cabe en una RTX 5090 de 32 GB; no cabe en tarjetas de 24 GB o menos.
- Sistema: Linux x64 con glibc 2.38 o superior (p. ej. Ubuntu 24.04), CUDA 13, Python 3.12–3.14 con `uv`, y unos 40 GB de disco libre. Las pruebas usaron 64 GB de RAM y 8 vCPU.
- Despliegue: motor Basalt v0.11.0 (binario `basalt-v0.11.0-linux-x64`), con `basalt serve` exponiendo OpenAI Chat Completions, OpenAI Responses y Anthropic Messages. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que el formato `.basalt` es específico del motor.
- Red y seguridad: por defecto escucha en `127.0.0.1:8080`; para acceso externo se requiere `--host 0.0.0.0 --api-key-file key.txt`.
- Latencia y throughput: 402–787 tok/s en decodificación a un único flujo; 1.173 tok/s agregados con 8 peticiones; tiempo al primer token de 1,2 s con 35K tokens de prompt y 10,9 s con 260K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-Basalt (este) | 35B totales / 3B activos | 262K | 402–787 tok/s un flujo; 1.173 tok/s con 8 peticiones | Apache-2.0 | Hub, archivo `.basalt` de 34,3 GB |
| Qwen4-35B-A3B base (referencia de familia) | 35B / 3B | no disponible | no disponible | no disponible | no disponible |
| Checkpoint NVFP4 sin drafter (variante previa de este repo, commit `5f04d0a`) | 35B / 3B | 262K | 494–963 tok/s según tarea (con drafter RadixArk) | Apache-2.0 | Hub, historial del repo |
| Qwen4-35B-A3B-NVFP4-DFlash2 (Prexon v9) | Drafter de bloques, no modelo completo | no aplica | Mejora +3–8% sobre RadixArk | Apache-2.0 | Hub (`prexon-ai/Qwen4-35B-A3B-NVFP4-DFlash2`) |
| Qwen4-35B-A3B-Dflash2 (RadixArk) | Drafter de bloques, no modelo completo | no aplica | Línea base de la comparativa de drafter | no disponible | Hub (`RadixArk/Qwen4-35B-A3B-Dflash2`) |

No se dispone de datos de modelos comparables de otros fabricantes en la mismo rango (MoE de ~35B con 3B activos y contexto de 256K) en la información proporcionada; la comparación se limita a variantes del propio ecosistema Qwen4 y a los drafters asociados.

## Limitaciones y advertencias

- Alucinación: como todo LLM generativo, puede inventar hechos; no se han publicado tasas de alucinación ni evaluaciones de fidelidad.
- Modelo "uncensored": el checkpoint elimina la censura del modelo base, por lo que no aplica filtros de contenido propios; el operador debe implementar sus propios controles y asumir la responsabilidad legal del uso.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales en la model card, aunque conviene verificar las condiciones del modelo base Qwen4 del que deriva.
- Dependencia total del motor Basalt: el formato `.basalt` no es portable a vLLM, llama.cpp u otros runtimes; la versión probada es v0.11.0 y se requiere una GPU Blackwell (sm_120), lo que excluye hardware Ampere/Hopper/Ada.
- Idiomas soportados no documentados: la lista de idiomas figura como no disponible, por lo que la calidad multilingüe más allá del inglés no está verificada.
- Benchmarks limitados: las cifras publicadas son solo de rendimiento (tok/s) y latencia sobre una configuración concreta; no hay evaluaciones de calidad (MMLU, HumanEval, GSM8K) ni comparaciones con modelos de referencia.
- Configuración del servidor: sin `--fit-max-tokens`, clientes que piden el contexto completo como salida (p. ej. OpenCode) reciben un 400 cuando el prompt crece; el servidor escucha solo en localhost salvo que se configure `--host` y una API key.
- Tamaño en disco: el repo ocupa 68,6 GB y el archivo único 34,3 GB; el arranque en frío medido es de 3 min 23 s.
- La comparativa de drafter se basa en un único lote de 8 peticiones por tipo de trabajo; el propio autor advierte que los cambios del 3–4% son aproximados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanu360/Qwen4-35B-A3B-Heretic-Basalt
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Release Basalt v0.11.0: https://github.com/jesdga95/basalt/releases/download/v0.11.0/basalt-v0.11.0-linux-x64.tar.gz
- Drafter Prexon v9: https://huggingface.co/prexon-ai/Qwen4-35B-A3B-NVFP4-DFlash2
- Drafter RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Documentación de uv: https://docs.astral.sh/uv/
- Imagen CUDA 13 de referencia: `nvidia/cuda:13.0.2-runtime-ubuntu24.04` (Docker Hub)
