# rororova/DGX-Spark-Qwen4-35B-A3B-Uncensored-Fastest

## Resumen

DGX-Spark-Qwen4-35B-A3B-Uncensored-Fastest es una cuantización de 4 bits del modelo Qwen4-35B-A3B en su variante sin censura (abliterated), empaquetada por el usuario rororova junto con un motor de inferencia propietario llamado Infernix, optimizado específicamente para el hardware NVIDIA DGX Spark (GB10). El modelo base es un mixto de expertos (MoE) de 35B parámetros totales con 3B activos por token, derivado de la familia Qwen4 y modificado por OpenUncensored para eliminar los mecanismos de rechazo.

El objetivo del repositorio no es solo distribuir pesos, sino entregar un stack completo de despliegue local: descarga, instalación en Docker y servidor compatible con la API de OpenAI en unos 25 minutos, sin privilegios de sudo. La propuesta de valor es el rendimiento: según el autor, alcanza 138 tok/s en generación de código y 115 tok/s en prosa con un solo usuario, frente a los ~50 tok/s de llama.cpp con Q8_0 sobre el mismo modelo, gracias a decodificación especulativa MTP, drafting por n-gramas y kernels afinados para GB10.

La relevancia actual reside en la combinación de tres factores poco habituales: cuantización NVFP4 de extremo a extremo (incluidas activaciones de expertos en 4 bits), un formato de pesos optimizado para un acelerador concreto (GB10) y la preservación de las capacidades multimodales y de tool calling del modelo original. El precio es un incremento medible de perplejidad (+1,7%) respecto a la referencia de 16 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal y decodificación especulativa MTP (según model card) |
| Parametros totales | 35B |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible (la model card menciona pruebas tras un documento de 8K tokens, pero no declara la ventana máxima) |
| Tipos de cuantizacion | NVFP4 (4 bits) en expertos enrutados con activaciones de 4 bits; FastQ 4 bits (Hadamard, grupos de 16) en capas densas; caché KV de 8 bits |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | motor propietario Infernix (no safetensors ni GGUF estándar); descarga de 43 GB |
| Hardware objetivo | DGX Spark / GB10 (ASUS Ascent GX10, Dell Pro Max GB10) con CUDA 13.0+ |
| Pipeline | image-text-to-text (multimodal) |
| API | compatible con OpenAI en http://127.0.0.1:8000/v1 |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B parámetros con 3B activos por token, perteneciente a la familia Qwen4. La model card menciona explícitamente capas de atención lineal junto con atención estándar, expertos enrutados y un experto compartido, además de un cabezal de drafting MTP (multi-token prediction) propio de Qwen4 que se emplea para decodificación especulativa. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

La modificación "uncensored" proviene de OpenUncensored: se reemplazaron únicamente los 78 tensores afectados por la edición de abliteration sobre los expertos NVFP4 calibrados de RadixArk, y se recuantizaron 26 capas de expertos con el mismo error de cuantización que la referencia (0,086). La innovación técnica del empaquetado es la cuantización integral a 4 bits: expertos enrutados en NVFP4 con activaciones también de 4 bits (parámetro `A4=1`), capas densas en FastQ 4 bits con rotación Hadamard en grupos de 16, caché KV de 8 bits y kernels ajustados a GB10. El motor Infernix combina el cabezal MTP del modelo con drafting por n-gramas para verificar varios tokens por pasada.

## Capacidades

- Generación de texto y razonamiento en inglés.
- Generación de código: 12/12 tareas de programación superan sus tests unitarios según el autor.
- Tool calling / function calling: 4/4 llamadas correctas en las pruebas declaradas.
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text).
- Comportamiento sin censura: 0/8 rechazos en prompts límite que el Qwen estándar rechaza.
- Servidor compatible con la API de OpenAI, apto para integración con clientes existentes.
- Decodificación especulativa MTP y drafting por n-gramas para acelerar la generación.
- Soporte multiusuario: el autor reporta 215 tok/s agregados con 4 usuarios en código.

## Casos de uso

- Asistencia de código en local: con 138 tok/s en generación de código y 12/12 tareas funcionales superadas, es adecuado para autocompletado y generación de funciones en un entorno de desarrollo sin conexión a la nube.
- Agentes con tool calling: las 4/4 llamadas correctas y la API compatible con OpenAI permiten conectarlo a frameworks de agentes (LangChain, LlamaIndex) apuntando a http://127.0.0.1:8000/v1 sin adaptadores.
- Procesamiento de documentos largos: el autor mide 121 tok/s tras un documento de 8K tokens, lo que lo hace viable para resumen y extracción sobre contextos medios en una sola máquina.
- Investigación sobre alineación y seguridad: al ser una variante abliterated, sirve para estudiar comportamiento sin rechazos, sesgos residuales y robustez frente a prompts límite en entornos controlados.
- Despliegue air-gapped: el stack completo (descarga, Docker, servidor) funciona sin sudo y sin dependencia de servicios externos, útil en entornos con requisitos de confidencialidad.
- Prototipado multimodal: al aceptar entrada imagen-texto, permite construir demos de descripción de imágenes o extracción de información visual en hardware de escritorio.
- Servicio multiusuario ligero: con 215 tok/s agregados para 4 usuarios en código, puede atender un pequeño equipo interno en una única DGX Spark.

## Benchmarks y rendimiento

Rendimiento de decodificación medido por el autor (temperatura 0, respuestas de 768 tokens, `tools/speedbench.py`, una DGX Spark):

| Configuración | Código (tok/s) | Prosa (tok/s) | Tras documento de 8K |
|---|---:|---:|---:|
| Este repo, 1 usuario (A4=1) | 138 | 115 | 121 |
| Este repo, 1 usuario (A4=0) | 126 | 106 | 111 |
| Este repo, 4 usuarios (total) | 215 | 161 | no disponible |
| Build Fast + High Quality, 1 usuario | 112 | 96 | 96 |
| llama.cpp Q8_0, 1 usuario | ~50 | ~50 | no disponible |

Calidad de cuantización (corpus de 261K tokens):

| Build | Perplejidad | KL medio | Coincidencia top-1 |
|---|---:|---:|---:|
| Referencia (expertos NVFP4, resto 16 bits, KV 16 bits) | 4,712 | no disponible | no disponible |
| NVFP4 exacto + KV 8 bits (suelo) | 4,713 | 0,0112 | 96,1% |
| Fast + High Quality | no disponible en el extracto | no disponible | no disponible |
| Este repo | +1,7% sobre referencia (+1,0% con A4=0) | no disponible | no disponible |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/GPU: exclusivamente DGX Spark o máquinas GB10 (ASUS Ascent GX10, Dell Pro Max GB10) con DGX OS o Ubuntu 24.04 y driver CUDA 13.0+. No es compatible con GPU consumer convencionales (RTX 4090, etc.) según la información disponible.
- Memoria: ~70 GB de memoria libre durante la ejecución; ~48 GB de disco libre para la descarga de 43 GB.
- No cabe en GPU consumer estándar: el motor Infernix está compilado para GB10.
- Despliegue: instalación vía `./install.sh` (Docker, ~20 min, sin sudo) y gestión con `./serve.sh start|stop|restart|status|logs`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este empaquetado; llama.cpp solo aparece como referencia comparativa con Q8_0.
- Latencia/throughput: 138 tok/s en código con un usuario; ~1-3 minutos hasta que el servidor está listo tras el arranque.
- Requisito de usuario en el grupo `docker`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Throughput en Spark | Licencia | Formato |
|---|---|---|---|---|---|
| Este repo (Qwen4-35B-A3B Uncensored Fastest) | 35B totales / 3B activos | no disponible | 138 tok/s (código, 1 usuario) | apache-2.0 | Infernix propietario |
| Fast + High Quality (mismo autor) | 35B / 3B | no disponible | 112 tok/s | apache-2.0 | Infernix propietario |
| Qwen4-35B-A3B con llama.cpp Q8_0 | 35B / 3B | no disponible | ~50 tok/s | según modelo base | GGUF |
| Qwen4-35B-A3B BF16 original | 35B / 3B | no disponible | no disponible (114 GB de pesos) | según modelo base | safetensors (presumible) |

La comparación con modelos de otros fabricantes (p. ej. Llama o Mistral de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La variante es abliterated: elimina los rechazos del modelo original, lo que implica riesgo de generar contenido dañino, ilegal o inseguro sin filtros. No apta para producción orientada al público sin capas de moderación externas.
- Solo declara soporte de inglés; el rendimiento en castellano no está verificado.
- Aumento de perplejidad del +1,7% respecto a la referencia de 16 bits; para drift cero hay que usar el build Fast + High Quality.
- La longitud máxima de contexto no se declara; las pruebas se limitan a 8K tokens.
- Dependencia de hardware muy específica (GB10) y de un motor propietario (Infernix): no hay portabilidad a otras GPU ni formatos estándar de pesos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo día: madurez y validación comunitaria inexistentes.
- El modelo base no está identificado con versión concreta de Qwen4; la trazabilidad del linaje de entrenamiento es limitada.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la ausencia de benchmarks académicos publicados.
- Aunque la licencia es apache-2.0, conviene verificar las condiciones del modelo base y del motor Infernix antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/rororova/DGX-Spark-Qwen4-35B-A3B-Uncensored-Fastest
- Build alternativo Fast + High Quality: https://huggingface.co/rororova/DGX-Spark-Qwen4-35B-A3B-Uncensored-Fast-HighQuality
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Release previo del mismo autor (Qwen3.8 DGX): https://huggingface.co/rororova/DGX-Qwen3.8-Flash-Next-NVFP4-Q8-HighSpeed-Inference
- Paper, blog o repositorio adicional: no disponible
