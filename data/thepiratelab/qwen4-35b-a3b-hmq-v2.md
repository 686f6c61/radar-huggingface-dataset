# thepiratelab/Qwen4-35B-A3B-HMQ-v2

## Resumen

Qwen4-35B-A3B-HMQ-v2 es un checkpoint preempaquetado del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parametros totales y 3 mil millones de parametros activos por token, desarrollado originalmente por Alibaba Qwen. Este paquete lo publica el usuario thepiratelab y no contiene pesos nuevos ni un ajuste fino adicional: es una recompresion de los pesos del modelo base en el formato propietario HeavyMetal Progressive HMQ v2 (cuantizacion afín de 6 y 8 bits con grupo de 64), disenado especificamente para inferencia nativa en Apple Silicon con Metal 4.1.

El objetivo del paquete es hacer viable la ejecucion local de un MoE multimodal de 35B en equipos Mac con memoria unificada, mediante una division en capas progresivas: un tronco base de 4 bits (20,83 GiB) y un refinamiento opcional de baja precision (8,61 GiB) que puede omitirse en maquinas de 64 GB. Ademas incluye una torre de vision ViT de 27 capas en BF16 exacto y una tabla PLE de n-gramas en BF16 que se mapea desde CPU sin consumir memoria de GPU.

Su relevancia es practica: demuestra que un modelo MoE multimodal de esta escala puede correr en hardware de consumo Apple con velocidades de decodificacion de 120 a 151 tokens por segundo y una ventana de contexto de hasta 1 millon de tokens comprimida en 5,67 GiB. La contrapartida es que depende por completo del runtime HeavyMetal, no es compatible con vLLM, llama.cpp ni TGI, y no hay datos publicados sobre el modelo base en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision), base Qwen4-35B-A3B; empaquetado en formato HeavyMetal Progressive HMQ v2 |
| Parametros totales | 35B (heredados del modelo base) |
| Parametros activos | 3B (heredados del modelo base, segun nomenclatura A3B) |
| Longitud de contexto | Hasta 1.000.000 tokens con Trellis-KV de 4 bits (L=12), 5,67 GiB |
| Tipos de cuantizacion | HMQ v2 afín 6b/8b con grupo de 64; tronco base de 4 bits (MSB); refinamiento de baja precision opcional |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .hmq (weights_base.hmq, weights_delta.hmq), ple.bin (BF16), manifest.json con checksums BLAKE3-256 |
| Tamano del repositorio | 72,6 GB |
| Tamano de archivos | weights_base.hmq 20,83 GiB; weights_delta.hmq 8,61 GiB; ple.bin 38,15 GiB; manifest.json 388 KiB |
| Modalidad | image-text-to-text (pipeline image-text-to-text) |
| Runtime | HeavyMetal (Metal 4.1, Apple Silicon) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 35B parametros totales y 3B activos, segun la nomenclatura del modelo base Qwen4-35B-A3B, e incluye una torre de vision de 27 capas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, ya que la model card del paquete no documenta el proceso de entrenamiento del modelo base.

La innovacion tecnica de este repositorio no esta en el entrenamiento sino en el empaquetado y la inferencia. El formato Progressive HMQ v2 divide los pesos en dos capas: un tronco base de 4 bits que contiene el tronco principal, MTP3, lm_head, embed_tokens y la torre de vision completa en BF16, y un delta de refinamiento que eleva la precision efectiva a 6/8 bits. Ambas capas comparten descarga sin duplicar RAM (+0 B de duplicacion), y los equipos de 64 GB pueden omitir el delta con `--lite-only`. El fichero ple.bin contiene una tabla de n-gramas PLE en BF16 sin perdida que se mapea en memoria desde CPU, sin ocupar memoria de GPU. La decodificacion usa decodificacion especulativa nativa MTP3 con K=3, y el contexto largo se gestiona con Trellis-KV de 4 bits (L=12) con un SQNR de 22,72 dB. El manifest incluye checksums BLAKE3-256 para verificar la integridad de los pesos.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B (capacidades especificas no documentadas en esta ficha).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de vision ViT de 27 capas en BF16, con 21,7 ms por imagen a 448x448.
- Contexto largo de hasta 1 millon de tokens mediante compresion Trellis-KV de 4 bits.
- Decodificacion especulativa nativa MTP3 con K=3, que acelera la generacion.
- Inferencia local en Apple Silicon con Metal 4.1 a traves del runtime HeavyMetal.
- Perfiles duales Full y Lite para adaptarse a equipos de 128 GB y 64 GB respectivamente.
- Soporte de tool calling, agentes, capacidades multilingues o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de 35B en Mac: un Mac con 128 GB puede ejecutar el perfil Full con 120,4 tok/s en decodificacion (C=1) y hasta 151,0 tok/s con concurrencia 8, sin depender de servicios en la nube.
- Analisis de documentos extensos: la ventana de 1M tokens comprimida en 5,67 GiB permite procesar libros, expedientes o bases de codigo completas en una sola pasada en un equipo de sobremesa Apple.
- Procesamiento de imagenes y texto combinados: la torre de vision en BF16 con 21,7 ms por imagen a 448x448 sirve para clasificacion, descripcion o extraccion de informacion de capturas y documentos escaneados.
- Prototipado y evaluacion de modelos MoE multimodales: investigadores sin acceso a clusters de GPU pueden medir el comportamiento de un MoE de 35B en hardware de consumo con calidad cercana a BF16 (KL 0,03210 frente al profesor exacto).
- Despliegue en estaciones de trabajo de 64 GB: el perfil Lite, que omite los 8,61 GiB del delta, reduce el consumo de memoria manteniendo el tronco base de 4 bits y la torre de vision.
- Generacion asistida por recuperacion con n-gramas: la tabla PLE de 38,15 GiB mapeada desde CPU puede usarse para acelerar la generacion en dominios con vocabulario repetitivo sin consumir memoria de GPU.
- Verificacion de integridad en pipelines de distribucion: los checksums BLAKE3-256 del manifest permiten validar los pesos tras la descarga en entornos automatizados.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| KL frente al profesor BF16 exacto | 0,03210 | 6x512, 6 dominios |
| Top-1 frente al profesor BF16 | 94,29% | 6x512, 6 dominios |
| Top-5 frente al profesor BF16 | 99,87% | 6x512, 6 dominios |
| Decodificacion C=1 | 120,4 tok/s | MTP3 K=3, Apple M5 Max 128 GB |
| Decodificacion C=4 | 131,8 tok/s | MTP3 K=3, Apple M5 Max 128 GB |
| Decodificacion C=8 | 151,0 tok/s | MTP3 K=3, Apple M5 Max 128 GB |
| Contexto maximo | 1M tokens en 5,67 GiB | Trellis-KV 4 bits L=12, SQNR 22,72 dB |
| Torre de vision | cos 0,999854 frente a PyTorch FP32 | 27 capas BF16, 21,7 ms a 448x448 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores son de calidad de cuantizacion y velocidad, no de capacidad del modelo.

## Requisitos de hardware

- Memoria: el perfil Full requiere aproximadamente 29,4 GiB de pesos en memoria (20,83 + 8,61 GiB) mas la tabla PLE de 38,15 GiB mapeada desde CPU; el perfil Lite se queda en 20,83 GiB de pesos.
- Hardware de referencia: Apple M5 Max con 128 GB de memoria unificada, segun las mediciones del autor.
- Equipos de 64 GB: el autor indica que pueden usar `--lite-only` para omitir el delta de 8,61 GiB.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este paquete, que depende de Metal 4.1 y Apple Silicon.
- Opciones de despliegue: exclusivamente el runtime HeavyMetal (`hm pull`), con los identificadores `qwen4-35b-a3b` y `qwen4-35b-a3b-lite`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 120,4 tok/s (C=1), 131,8 tok/s (C=4) y 151,0 tok/s (C=8) en M5 Max de 128 GB; 21,7 ms por imagen de 448x448 en la torre de vision.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | no disponible | safetensors, ecosistema estandar | no disponible en esta ficha | Hugging Face |
| Qwen4-35B-A3B-HMQ-v2 | 35B totales, 3B activos | 1M tokens (Trellis-KV 4 bits) | .hmq, HeavyMetal (Apple Silicon) | Apache 2.0 | Hugging Face |
| Alternativas de 35B MoE en formato GGUF | no disponible | no disponible | GGUF, llama.cpp | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que la comparacion se limita a formato, runtime y licencia.

## Limitaciones y advertencias

- Dependencia total del runtime HeavyMetal y de Metal 4.1: no es ejecutable en GPU NVIDIA, AMD ni en CPU fuera de Apple Silicon.
- El repositorio no aporta pesos nuevos ni ajuste fino; cualquier limitacion del modelo base Qwen4-35B-A3B se hereda sin cambios.
- La cuantizacion introduce una perdida medible: KL de 0,03210 y 94,29% de Top-1 frente al profesor BF16, aceptable pero no identica al modelo completo.
- El contexto de 1M tokens usa compresion Trellis-KV de 4 bits con SQNR de 22,72 dB; la degradacion en tareas de recuperacion de informacion a esa longitud no esta documentada.
- El fichero PLE de 38,15 GiB exige espacio en disco y ancho de banda de memoria del sistema, aunque no consuma memoria de GPU.
- El modelo no tiene descargas ni valoraciones en el momento de la consulta, y el autor es un particular, no el equipo oficial de Qwen; conviene verificar los checksums BLAKE3-256 antes de usarlo.
- Idiomas soportados, sesgos conocidos y riesgo de alucinacion: no disponible en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el formato de pesos y el runtime pueden imponer restricciones practicas de portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thepiratelab/Qwen4-35B-A3B-HMQ-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime HeavyMetal: https://github.com/kacper-daftcode/HeavyMetal
