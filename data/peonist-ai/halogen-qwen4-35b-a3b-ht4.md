# peonist-ai/halogen-qwen4-35b-a3b-ht4

## Resumen

halogen-qwen4-35b-a3b-ht4 es una cuantización de 4 bits del modelo Qwen4-35B-A3B (un transformer de mezcla de expertos de 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura del ID) publicada por peonist-ai en formato propietario `.hgn`, diseñado para un motor de inferencia también propio llamado halogen. No es un modelo entrenado desde cero: el repositorio empaqueta los pesos cuantizados del modelo base junto con una tabla de búsqueda de n-gramas, un cabezal de borrador entrenado para decodificación especulativa, un segundo borrador de bloques y una torre de visión opcional.

El interés de esta ficha es doble: por un lado, es una de las pocas cuantizaciones de un MoE de 35B pensada específicamente para el APU AMD Strix Halo (gfx1151) y su subsistema ROCm, con cifras de rendimiento medidas por el autor; por otro lado, su formato `.hgn` implica que **no se puede cargar con transformers, vLLM ni llama.cpp**, lo que reduce drásticamente su portabilidad y ata al usuario al servidor halogen.

El repositorio ocupa 41 GB e incluye siete archivos `.hgn`, de los que el checkpoint principal pesa 18,4 GB. El servidor halogen expone una API compatible con OpenAI en el puerto 8731 con el identificador `halogen-qwen4-35b-a3b`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), según tags `moe` y `mixture-of-experts` del modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (según la nomenclatura del ID del modelo base) |
| Parametros activos | 3.000 millones (según la nomenclatura `A3B` del ID) |
| Longitud de contexto | 262.144 tokens (valor por defecto del servidor halogen para este checkpoint) |
| Tipos de cuantizacion | 4 bits por peso en formato HT de halogen (pesos con codificación trellis-coded); existe una variante de 5 bits en halogen-qwen4-35b-a3b-ht5, unos 5 GB más grande; el borrador de bloques es mixto 4/8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (el borrador de bloques tiene una licencia propia, LICENSE-DFlash2) |
| Formato de pesos | `.hgn` (formato propietario de halogen); no compatible con transformers, vLLM ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos. El repositorio no documenta ni el número de tokens de entrenamiento ni la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden a la ficha del modelo base, no disponible aquí.

La aportación de peonist-ai se limita a la cuantización y al empaquetado para su motor: el tronco y los expertos enrutados se almacenan con pesos trellis-coded a 4 bits por peso (formato HT). Además del checkpoint se distribuyen cinco artefactos auxiliares: una tabla de búsqueda de n-gramas de 20,5 GB que el modelo lee en la capa 1 a través de la caché de ficheros del sistema (no se mantiene residente en memoria), un cabezal de borrador entrenado (`drafter-v2`, 510 MB) para decodificación especulativa hasta 8 flujos, un borrador anterior (`drafter-v1`, 56 MB) para versiones 0.22.0 a 0.22.3, un borrador de bloques mixto de 4/8 bits (305 MB, activable con `HALOGEN_DRAFTER=block`) y una torre de visión opcional (893 MB, activable con `HALOGEN_VISION_TOWER=1`). El autor destaca también el "prompt lookup", que funciona bajo muestreo y preserva exactamente la distribución de salida.

## Capacidades

- Generación de texto con modo de razonamiento ("thinking") y sin él, con los niveles de `reasoning_effort` de la plantilla del propio modelo.
- Llamada a herramientas (tool calling): según el autor, "tool calls work".
- Procesamiento de imágenes: requiere colocar `qwen4-35b-a3b-vision.hgn` junto al checkpoint y activar `HALOGEN_VISION_TOWER=1`; disponible desde halogen 0.22.2.
- Decodificación especulativa con cabezal de borrador entrenado, hasta 8 flujos concurrentes.
- Modo de concurrencia activado por defecto: 17 a 64 flujos decodifican en una sola pasada.
- API compatible con OpenAI en el puerto 8731, con identificador de modelo `halogen-qwen4-35b-a3b`.
- Idiomas soportados: no disponible.

## Casos de uso

- Atención al cliente y asistentes conversacionales multi-turno: el servidor admite hasta 64 sesiones simultáneas con un pool de KV configurable y un contexto por defecto de 262.144 tokens, lo que permite conversaciones largas sin reindexar historial.
- Agentes y razonamiento multi-paso: el modelo soporta tool calling y modo de razonamiento con `reasoning_effort`, adecuado para bucles de agente que encadenan llamadas a herramientas.
- Generación de código en un flujo local de desarrollo: el propio autor midió la decodificación con prompts de conversaciones de código y de agentes (3.840 tokens de entrada), lo que indica un uso previsto para asistencia de programación en local.
- Despliegue en escritorio o estación de trabajo con AMD Strix Halo: con 128 GB de memoria unificada, el checkpoint de 18,4 GB más el pool de KV de unos 25 GiB cabe holgadamente, permitiendo LLM local sin GPU discreta.
- Procesamiento de documentos con imágenes: activando la torre de visión se pueden atender peticiones con capturas o escaneos dentro de un mismo servicio OpenAI-compatible.
- Servicio multi-usuario de bajo coste en un solo equipo: los 436 tok/s agregados con 64 flujos (greedy) permiten dar servicio a un equipo pequeño sobre una única máquina Ryzen AI Max+ 395.
- Prototipado de aplicaciones OpenAI-compatibles: al exponer la misma superficie de API, se pueden reutilizar SDK y clientes existentes apuntando a `http://localhost:8731`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de rendimiento del motor, medidas en una máquina Ryzen AI Max+ 395 (128 GB) con la imagen 0.22.0, cabezal de borrador activado, `HALOGEN_KV_SLOTS=64` y `HALOGEN_KV_POOL_POSITIONS=393216`, sobre el socket interno del motor (sin front end HTTP):

| Escenario | tok/s |
|---|---|
| 1 flujo, decodificación (greedy) | 161 |
| 1 flujo, decodificación (muestreo) | 134 |
| 8 flujos, decodificación total (greedy) | 238 |
| 8 flujos, decodificación total (muestreo) | 219 |
| 64 flujos, decodificación total (greedy) | 436 |
| 64 flujos, decodificación total (muestreo) | 408 |
| Prefill con 32k tokens | 3.300 |

Medición de decodificación con prompts de 3.840 tokens procedentes de conversaciones de código y agentes, con un prompt distinto por flujo.

## Requisitos de hardware

- Hardware objetivo: AMD Strix Halo (gfx1151), es decir, APUs de la familia Ryzen AI Max+ 395 con memoria unificada (el autor midió sobre una máquina de 128 GB).
- VRAM/memoria: 18,4 GB para el checkpoint, hasta 20,5 GB de caché de ficheros para la tabla de n-gramas (no residente) y 510 MB para el cabezal de borrador. Con los ajustes por defecto (4 slots y 262.144 tokens de contexto), el servidor fija unos 17 GiB de pesos y reserva unos 25 GiB para el pool de KV y memoria de trabajo, más la caché de ficheros de la tabla.
- GPU recomendadas: AMD Ryzen AI Max+ 395 / Strix Halo con ROCm configurado; no se documentan otras GPU compatibles.
- GPU de consumo: sí cabe en un Strix Halo de 128 GB; no disponible para RTX 4090 u otras GPU de consumo porque el motor halogen está dirigido a gfx1151.
- Despliegue: servidor halogen en contenedor (`ghcr.io/peonist-ai/halogen-flash-server:0.24.1`) con Podman o Docker y los dispositivos `/dev/kfd` y `/dev/dri`. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de la sección de benchmarks; el prefill a 32k tokens es de 3.300 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halogen-qwen4-35b-a3b-ht4 | 35B totales / 3B activos (MoE) | 262.144 tokens | `.hgn` / halogen 0.22.0+ | Apache 2.0 | Hugging Face, solo para Strix Halo |
| Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos (MoE) | no disponible en esta ficha | safetensors y formatos estándar (no especificado) | Apache 2.0 | Hugging Face, Qwen/Qwen4-35B-A3B |
| halogen-qwen4-35b-a3b-ht5 | 35B totales / 3B activos (MoE) | no disponible | `.hgn` 5 bits / halogen 0.24.0+ | Apache 2.0 | Hugging Face, unos 5 GB más grande y más fiel al original |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los pesos están en formato `.hgn` y **no cargan en transformers, vLLM ni llama.cpp**; el uso queda atado al servidor halogen y a hardware AMD Strix Halo (gfx1151).
- Al ser una cuantización de 4 bits trellis-coded, cabe esperar cierta pérdida de calidad frente al modelo base; el autor ofrece la variante de 5 bits precisamente como opción más fiel.
- No hay datos publicados de benchmarks de calidad que permitan cuantificar esa pérdida.
- Idiomas soportados no documentados en esta ficha.
- El borrador de bloques tiene una licencia propia distinta (LICENSE-DFlash2) que conviene revisar antes de uso comercial, aunque el checkpoint principal es Apache 2.0.
- La tabla de n-gramas añade hasta 20,5 GB de uso de caché de ficheros en disco, además de la memoria reservada por el servidor.
- La torre de visión no se carga por defecto: sin `HALOGEN_VISION_TOWER=1` el servidor ignora las imágenes.
- Las cifras de rendimiento publicadas se midieron sobre el socket interno del motor y sin front end HTTP, por lo que la latencia real extremo a extremo será mayor.
- Riesgo de alucinación y sesgos: no documentados específicamente para esta cuantización en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4
- Variante de 5 bits: https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht5
- Repositorio del motor halogen: https://github.com/peonist-ai/halogen-flash-server
- Guía de configuración del host: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/host-setup.md
- Documentación de imágenes: https://github.com/peonist-ai/halogen-flash-server/blob/main/docs/images.md
- Imagen de contenedor: ghcr.io/peonist-ai/halogen-flash-server:0.24.1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
