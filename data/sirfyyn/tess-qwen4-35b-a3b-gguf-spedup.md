# sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp

## Resumen

Tess v2 Qwen4-35B-A3B GGUF SpedUp es una cuantizacion GGUF optimizada para llama.cpp de un modelo Mixture-of-Experts (MoE) de 35.896.231.808 parametros totales, derivado de `ukisai/Swift-Qwen4-35B-A3B` (a su vez un post-entrenamiento de Qwen4-35B-A3B con atencion modificada y razonamiento mas corto). El autor, `sirfyyn`, aplica un LoRA sobre atencion, atencion lineal y el experto compartido, entrenado con trayectorias de agentes y herramientas puntuadas 4-5 sobre 5 por un juez, conversaciones en aleman y respuestas de DeepSeek-V4.1-Flash (MIT), con los pesos fusionados antes de cuantizar.

La relevancia practica esta en el objetivo declarado: ejecutar un MoE de ~36B en una sola GPU de consumo de 32, 24 o 16 GB con decodificacion especulativa mediante una cabeza MTP (multi-token prediction) y un motor propio, FLE 2.0 ("Marble"), que en Linux sobre NVIDIA Blackwell (sm_120) usa kernels Basalt. El autor reporta 297,5 tok/s en una tarjeta de 32 GB, 313,2 tok/s en 24 GB y 118,1 tok/s en 16 GB en tareas de agente, y afirma ser 1,6x mas rapido que llama.cpp con la cuantizacion de Unsloth del mismo tamano.

El repositorio ocupa 60,6 GB e incluye tres cuantizaciones (32 GB, 24 GB y 16 GB en dos partes), mas ficheros compartidos con Tess v1: tabla PLE en BF16 (38,1 GiB), proyector de vision BF16 (0,8 GiB, de bartowski), cabeza MTP Q8_0 (1,9 GiB) y vocabulario MTP. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion y atencion lineal, experto compartido y cabeza MTP para decodificacion especulativa; pipeline image-text-to-text |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor menciona prompts de agente de 8k a 33k tokens) |
| Tipos de cuantizacion | GGUF: `g23-hc16` (32 GB, learned rounding), `iq4xs-r6-hc16` (24 GB, learned rounding), `D` (16 GB, donante), PLE en BF16, MTP en Q8_0, proyector de vision en BF16 |
| Idiomas soportados | no disponible (se mencionan conversaciones en aleman en el entrenamiento) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros auxiliares `mmproj` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo base es `ukisai/Swift-Qwen4-35B-A3B`, un Qwen4-35B-A3B post-entrenado que se diferencia de Qwen4 en los pesos de atencion y que razona aproximadamente la mitad de tiempo. Sobre esa base, `sirfyyn` entrena un LoRA en la atencion, la atencion lineal y el experto compartido, con datos de trayectorias de agentes y uso de herramientas filtradas por un juez (puntuacion 4 o 5 sobre 5), conversaciones en aleman y respuestas generadas por DeepSeek-V4.1-Flash. El LoRA se fusiona en los pesos antes de cuantizar.

La cuantizacion no es uniforme: los tipos de tensor se eligen por tamano a partir de mediciones de divergencia KL, y para 32 y 24 GB se aplica redondeo aprendido (learned rounding). El autor reporta KL de 0,0226 para la receta de calidad (fichero de 24 GB con expertos en RAM) frente a 0,0676 para el fichero de 16 GB por defecto. La decodificacion especulativa usa una cabeza MTP (fichero `Tess-Qwen4-35B-A3B-MTPv2-Q8_0.gguf`) y una tabla n-gram PLE en BF16 leida por mmap desde disco. FLE 2.0 ("Marble") ejecuta los pasos de decodificacion y borrador de la cabeza MTP con kernels Basalt en Linux sobre NVIDIA Blackwell (sm_120); en otras GPU y en Windows FLE calcula por su cuenta con los mismos ficheros.

## Capacidades

- Generacion de texto conversacional y razonamiento en bloque de pensamiento (etiquetas think); el autor recomienda mantener el pensamiento activado.
- Entrada image-text-to-text mediante el proyector de vision BF16 (`mmproj-Qwen4-35B-A3B-BF16.gguf`), con la vision ejecutandose en CPU en las recetas de 24 y 16 GB.
- Soporte de agentes y trayectorias multi-paso con uso de herramientas, segun el entrenamiento declarado.
- Decodificacion especulativa con cabeza MTP y tabla n-gram PLE para acelerar la generacion.
- Capacidad multilingue no documentada de forma explicita; el entrenamiento incluye conversaciones en aleman.
- Compatible con endpoints (tag `endpoints_compatible`) y con llama.cpp.

## Casos de uso

- Agentes locales con uso de herramientas en una sola GPU de consumo: el modelo esta entrenado con trayectorias de agente puntuadas por un juez y las recetas de FLE Link ajustan el reparto entre VRAM y RAM segun la tarjeta (32, 24 o 16 GB), lo que permite ejecutar un MoE de ~36B sin servidor dedicado.
- Asistente de codigo con razonamiento en local: el autor reporta LiveCodeBench de 52 con pensamiento activado frente a 46 de Tess v1, por lo que es adecuado para tareas de programacion donde la latencia de una GPU de consumo es aceptable.
- Analisis de imagenes y documentos con texto: el pipeline image-text-to-text y el proyector de vision permiten describir o extraer informacion de imagenes, aunque la vision corre en CPU en las recetas de 24 y 16 GB.
- Automatizacion de flujos multi-paso con prompts largos: el autor mide tareas de agente con prompts de 8k a 33k tokens, escenario tipico de pipelines que acumulan contexto de herramientas.
- Despliegue en estaciones de trabajo con 32 GB de VRAM (RTX 5090, RTX PRO 4500 Blackwell): la receta `tess-35b-a3b` mantiene todo el modelo en la tarjeta y alcanza 297,5 tok/s segun el autor.
- Entornos con 16 GB de VRAM y 48 GB o mas de RAM: la receta `tess-35b-a3b-16gb-quality` carga el fichero de 24 GB con los expertos en memoria del sistema y una cache en la tarjeta, priorizando fidelidad (KL 0,0226) sobre velocidad de lectura de prompts.
- Experimentacion e investigacion sobre cuantizacion MoE: los ficheros con tipos de tensor por tamano y redondeo aprendido sirven para estudiar el compromiso entre divergencia KL y velocidad en llama.cpp.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Metrica | Valor |
|---|---|
| Decodificacion en tareas de agente, 32 GB | 297,5 tok/s |
| Decodificacion en tareas de agente, 24 GB | 313,2 tok/s |
| Decodificacion en tareas de agente, 16 GB | 118,1 tok/s |
| Velocidad frente a llama.cpp con cuantizacion de Unsloth del mismo tamano | 1,6x |
| LiveCodeBench, pensamiento activado | 52 (Tess v1: 46) |
| LiveCodeBench, sin pensamiento | 26 (Tess v1: 36) |
| Tokens de pensamiento frente a Tess v1 | -50 % |
| Tiempo por respuesta frente a Tess v1 | -29 % |
| KL divergencia, receta de calidad (24 GB, expertos en RAM) | 0,0226 |
| KL divergencia, fichero de 16 GB por defecto | 0,0676 |
| Lectura de prompts, receta de calidad frente a 16 GB por defecto | 429 frente a 2.088 tok/s |

Las mediciones de velocidad se hicieron con 24 tareas reales de agente, prompts de 8k a 33k tokens, temperatura 1,0 y ejecuciones emparejadas A-B-B-A, en Linux. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 32 GB para el fichero `Tess-v2-Qwen4-35B-A3B-32GB.gguf` (22,95 GiB); 24 GB para el fichero de 24 GB (19,06 GiB); 16 GB para el fichero de 16 GB (14,47 GiB en dos partes).
- RAM del sistema: 32 GB para la receta de 32 GB, 24 GB para la de 24 GB y 16 GB por defecto, y 48 GB o mas para la receta de calidad con expertos en RAM.
- Almacenamiento: NVMe rapido recomendado, necesario para la tabla n-gram PLE en BF16 (38,1 GiB) leida por mmap y para la tabla n-gram del fichero de 16 GB.
- GPU mencionadas: RTX 5090 y RTX PRO 4500 Blackwell (32 GB), RTX 4090 y RTX 3090 (24 GB), tarjetas de 16 GB.
- Aceleracion Basalt: requiere NVIDIA Blackwell (sm_120) bajo Linux; en otras GPU y en Windows FLE calcula sin esos kernels.
- Despliegue: FLE 2.0 con FLE Link (`./flelink run tess-35b-a3b`, `tess-35b-a3b-24gb`, `tess-35b-a3b-16gb`, `tess-35b-a3b-16gb-quality`) o `llama-server --recipe <receta> --recipe-models <carpeta>`; tambien compatible con llama.cpp en general.
- Latencia y throughput: los valores de decodificacion y de lectura de prompts citados en la seccion de benchmarks; el resto no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tess v2 Qwen4-35B-A3B GGUF SpedUp | 35,9B totales (MoE) | no disponible | 297,5 tok/s en 32 GB; LiveCodeBench 52 con pensamiento | Apache-2.0 | GGUF en Hugging Face, motor FLE 2.0 |
| Tess v1 Qwen4-35B-A3B FLE GGUF | 35,9B totales (MoE) | no disponible | LiveCodeBench 46 con pensamiento; 50 % mas de tokens de pensamiento y 29 % mas de tiempo que v2 | Apache-2.0 | GGUF en Hugging Face, FLE Link 0.1.x |
| Swift-Qwen4-35B-A3B (base) | 35,9B totales (MoE) | no disponible | no disponible | Apache-2.0 | Hugging Face (ukisai) |
| Qwen4-35B-A3B (base original) | 35,9B totales (MoE) | no disponible | no disponible | no disponible | no disponible |
| Cuantizacion de Unsloth del mismo tamano | 35,9B totales (MoE) | no disponible | 1,6x mas lenta que Tess v2 segun el autor | no disponible | no disponible |

## Limitaciones y advertencias

- Es una cuantizacion con perdida de un modelo afinado: no equivale a Qwen4 ni a Swift en BF16. La divergencia KL frente a los pesos BF16 propios es de 0,0226 en la receta de calidad y 0,0676 en el fichero de 16 GB por defecto.
- El autor desaconseja desactivar el pensamiento: sin el, LiveCodeBench baja a 26 frente a 52 con pensamiento activado, y el modelo es mas debil que Tess v1 en ese modo.
- Los kernels Basalt que aceleran la decodificacion y los pasos de borrador de la cabeza MTP solo funcionan en NVIDIA Blackwell (sm_120) bajo Linux; en Windows y otras GPU el rendimiento sera distinto al reportado.
- La vision se ejecuta en CPU en las recetas de 24 y 16 GB, lo que anade latencia en tareas con imagenes.
- La receta de calidad necesita 48 GB o mas de RAM y reduce la lectura de prompts de 2.088 a 429 tok/s.
- El proyector de vision no es obra del autor: proviene de `bartowski/Qwen4-35B-A3B-GGUF` (Apache-2.0).
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo afinado con datos filtrados por un juez, hereda los sesgos de la base y de los datos de entrenamiento.
- Idiomas soportados no documentados; el entrenamiento incluye aleman, pero no hay lista oficial de idiomas.
- Existe una linea paralela "Tess v2 SpedUp Abliterated" con nombres de fichero distintos; no mezclar recetas entre ambas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la fecha de creacion es 2026-12-18, por lo que la validacion comunitaria es inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Tess v1 (ficheros compartidos): https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-FLE-GGUF
- Tess v2 SpedUp Abliterated: https://huggingface.co/sirfyyn/Tess-Qwen4-35B-A3B-GGUF-SpedUp-Abliterated
- FLE 2.0 (releases): https://github.com/sirfyyn/FastLocalExperts/releases/tag/v2.0.0
- FLE Link: https://flelink.run
- Proyector de vision (bartowski): https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF
