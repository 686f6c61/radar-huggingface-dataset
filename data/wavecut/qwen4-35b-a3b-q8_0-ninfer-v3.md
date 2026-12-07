# WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-v3

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mixture of experts (MoE) desarrollado por el equipo Qwen (Alibaba). Con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, emplea una arquitectura hibrida de 40 capas que combina 30 capas Gated DeltaNet con 10 capas de atencion dispersa (QSA), 256 expertos enrutados por capa (ocho activos mas un experto compartido), un bloque de prediccion multi-token (MTP) y una torre de vision. El artefacto aqui descrito es una conversion al formato propietario NInfer v3 realizada por el usuario WaveCut a partir del GGUF Q8_0 publicado por Unsloth.

Este artefacto no es un modelo nuevo ni un fine-tuning: es un empaquetado del GGUF Q8_0 de Unsloth en un unico fichero `.ninfer` de 36,67 GiB, pensado para el motor NInfer-all (rama `master` del repositorio de iamwavecut). Conserva los bloques de cuantizacion ggml byte a byte por tensor y anade el bloque MTP con su cabeza de propuesta, la torre de vision en BF16 y una tabla de n-gramas referenciada externamente. Resulta relevante para quienes quieran ejecutar Qwen4-35B-A3B con decodificacion especulativa MTP en GPUs de consumo alto (RTX 3090, RTX A6000) usando este motor concreto.

La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, lo que confirma el soporte multimodal. El artefacto solo es utilizable con NInfer-all desde el commit `e626020593`; las compilaciones estandar de NInfer lo rechazan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas (30 Gated DeltaNet + 10 atencion dispersa QSA), 256 expertos enrutados por capa, 8 activos + 1 compartido; bloque MTP; torre de vision |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | ~3.000 millones (~3B) por token |
| Longitud de contexto | 32.768 tokens en el ejemplo de servicio (`--max-context 32768`); maximo nativo no disponible |
| Tipos de cuantizacion | Q8_0 en expertos, proyecciones y cabezas; BF16 en routers, indexer, normas, convolucion, `A_log`, `dt_bias` y torre de vision; FP32 en algunos controles GDN |
| Idiomas soportados | No disponible (la tabla de propuesta incluye 1.024 tokens rusos frecuentes, lo que sugiere cobertura multilingue, pero no se detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer v3); derivado de GGUF Q8_0 |
| Tamano del artefacto | 39.374.825.216 bytes (36,67 GiB) en un unico fichero |
| Repositorio | 78,5 GB (incluye shard de tabla de n-gramas y ficheros auxiliares) |
| Motor de inferencia | NInfer-all, commit `e626020593` o posterior |
| Modelo base | unsloth/Qwen4-35B-A3B-GGUF (revision `85a51187`) |
| Fuente de configuracion | Qwen/Qwen4-35B-A3B (revision `849378c8`) |

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de atencion en 40 capas: 30 capas Gated DeltaNet (un modelo de estado recurrente con compuertas, orientado a eficiencia en secuencias largas) y 10 capas de atencion dispersa QSA con indexer en BF16. El componente MoE consta de 256 expertos enrutados por capa, de los cuales se activan ocho mas un experto compartido por token, lo que da los ~3B parametros activos sobre los 35B totales. Incorpora ademas un embedding de n-gramas con hash (tabla publicada por separado, con filas Q8_0 y SHA-256 `3d2a20b5…`), un bloque MTP en la posicion 40 con matrices Q8_0, indexer y router en BF16, y una cabeza de propuesta de 131.072 filas extraidas de la cabeza de salida para la decodificacion especulativa.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La innovacion tecnica destacable del artefacto es la preservacion exacta de los bloques ggml de cuantizacion (el motor multiplica los bloques in situ, sin descompresion previa) y la integracion del bloque MTP con una cabeza de propuesta que permite generar dos tokens borrador por ronda, verificados despues por la cabeza de salida completa. La tabla de n-gramas se referencia por hash y geometria, de modo que el motor puede cargar cualquier tabla compatible.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de contexto de hasta 32.768 tokens en la configuracion de servicio documentada.
- Procesamiento de imagen y video: incluye torre de vision en BF16 (0,9 GB) con preprocesadores de imagen y video del release original.
- Decodificacion especulativa mediante bloque MTP y cabeza de propuesta: dos tokens borrador por ronda en servicio de una sola peticion.
- Soporte multilingue parcial: la cabeza de propuesta incluye 1.024 tokens rusos frecuentes, lo que indica cobertura al menos de ruso ademas de ingles; el resto de idiomas no esta documentado.
- Embedding de n-gramas con hash para mejorar la representacion de secuencias frecuentes.
- Capacidad de ejecucion con expertos en memoria de host page-locked (offloading parcial) segun el ejemplo de servicio del autor.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion disponible.

## Casos de uso

- Inferencia multimodal en estacion de trabajo: servir el modelo con `ninfer-serve --vision` en una RTX A6000 (48 GB) permite procesar imagenes y texto en un solo flujo, aprovechando la torre de vision en BF16 y los expertos Q8_0.
- Despliegue en RTX 3090 con offloading: el ejemplo del autor mantiene los expertos en memoria de host page-locked, lo que permite ejecutar un MoE de 35B en una GPU de 24 GB a costa de latencia adicional en el intercambio de expertos.
- Generacion de texto asistida por n-gramas: la tabla de n-gramas con hash acelera la representacion de secuencias frecuentes, util en tareas de continuacion de texto y autocompletado sobre dominios con vocabulario repetitivo.
- Prototipado de decodificacion especulativa: el bloque MTP con cabeza de propuesta sirve para experimentar con generacion de dos tokens borrador por ronda y medir la tasa de aceptacion en cargas de una sola peticion.
- Investigacion sobre arquitecturas hibridas SSM-atencion: las 30 capas Gated DeltaNet junto a 10 capas QSA permiten estudiar el comportamiento de modelos recurrentes-compuertados frente a atencion clasica en tareas de contexto largo.
- Evaluacion comparativa de cuantizacion Q8_0: al conservar los bloques ggml byte a byte, el artefacto sirve para medir la perdida de calidad de Q8_0 frente a BF16 en un MoE de 35B sin artefactos de reconversion.
- Servicio de inferencia local para equipos pequenos: con licencia Apache 2.0 y un unico fichero de 36,67 GiB, se puede desplegar en infraestructura propia sin dependencia de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 36,67 GiB; con contexto de 32.768 tokens y cache KV para 40 capas, se necesita espacio adicional. En una RTX A6000 (48 GB) cabe el modelo completo con vision y contexto moderado.
- GPU recomendadas: RTX A6000 (48 GB) para el modelo completo; RTX 3090 (24 GB) solo con offloading de expertos a memoria de host page-locked, como documenta el autor.
- Cabe en GPU de consumo: si, en RTX 3090 (24 GB) con offloading parcial; no cabe entero en GPUs de 24 GB o menos sin offloading.
- Opciones de despliegue: exclusivamente NInfer-all (commit `e626020593` o posterior) mediante `ninfer-serve`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.ninfer` y la familia de modelo solo existen en ese motor.
- Latencia y throughput: no disponibles. El autor menciona que en servicio de una sola peticion el motor genera dos tokens borrador por ronda con el bloque MTP, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato / motor | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (artefacto NInfer v3) | 35B / ~3B | 32.768 en servicio documentado | Apache 2.0 | `.ninfer`, solo NInfer-all | Hugging Face, 3.610 descargas |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B / ~3B | No disponible | Apache 2.0 | GGUF Q8_0, llama.cpp y derivados | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B / ~3B | No disponible | Apache 2.0 | Safetensors, transformers y ecosistema estandar | Hugging Face |

La comparativa se limita a las variantes del mismo modelo porque no se dispone de datos de benchmarks ni de especificaciones de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el artefacto solo funciona con NInfer-all desde el commit `e626020593`; las compilaciones estandar de NInfer lo rechazan. No es portable a otros motores.
- Dependencia de dos ficheros: el modelo requiere descargar por separado la tabla de n-gramas (`WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3`); sin ella el motor no puede cargar el componente n-gram.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad ni tasas de alucinacion para este artefacto.
- Sesgos: no se dispone de informacion sobre sesgos conocidos del modelo base ni del proceso de cuantizacion.
- Idiomas: la cobertura linguistica no esta documentada; solo se infiere presencia de ruso por los 1.024 tokens rusos de la cabeza de propuesta.
- Contexto: el maximo nativo no se especifica; el ejemplo de servicio usa 32.768 tokens, pero no se confirma si es el limite de la arquitectura.
- Rendimiento sin verificar: no hay benchmarks publicados; el rendimiento real de la decodificacion especulativa MTP y del offloading de expertos no esta cuantificado.
- Licencia: Apache 2.0 permite uso comercial, pero el motor NInfer-all se financia mediante patrocinios y su soporte a largo plazo no esta garantizado.
- Mantenimiento: el autor solicita patrocinio para costear las GPUs de desarrollo, lo que introduce riesgo de continuidad del proyecto.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-v3
- Tabla de n-gramas: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit de referencia del motor: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Pagina de releases del motor: https://github.com/iamwavecut/ninfer-all/releases
- Repositorio NInfer original: https://github.com/Neroued/ninfer
- Contacto del autor (patrocinio): https://selit.ski/#contact
