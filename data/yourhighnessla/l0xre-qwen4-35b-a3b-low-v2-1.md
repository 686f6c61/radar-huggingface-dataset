# YourHighnessLA/L0xRE-Qwen4-35B-A3B-Low-v2.1

## Resumen

L0xRE-Qwen4-35B-A3B-Low-v2.1 es una cuantización GGUF promovida por el usuario YourHighnessLA sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35B parámetros totales y 3B activos. El artefacto no es un modelo entrenado desde cero, sino un empaquetado optimizado para despliegue en hardware de consumo, con un cuerpo GPU reducido (menos de 9 GiB) y una tabla de embeddings n-grama PLE mapeada en host, lo que permite mantener todos los pesos en GPU dentro de 12 GB de VRAM incluso a 1M de contexto.

La relevancia de esta ficha reside en su enfoque de ingeniería de despliegue: incorpora decodificación especulativa mediante un drafter DFlash2 en Q6_K con verificación lineal (`n_max=3`), scoring disperso por tiles (QSA entrenado) y un proyector de visión BF16 cargado bajo demanda. Según la model card, el modelo alcanza 69,93 tok/s en narrativa y 106,76 tok/s en código sobre una RTX 3060 de 12 GB, con 11.217 MiB de VRAM pico.

No obstante, debe señalarse que el repositorio presenta cero descargas y cero likes, y que el dato de parámetros totales en safetensors (395.158.784) no concuerda con la denominación 35B-A3B del modelo base, lo que sugiere que dicho campo refleja un componente parcial o un error de metadatos. Toda la información técnica procede exclusivamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B), con QSA y scoring disperso por tiles |
| Parametros totales | 35B (denominacion del modelo base); 395.158.784 segun safetensors (dato no concordante) |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | 512K y 1M (verificados en la model card) |
| Tipos de cuantizacion | GGUF con cuerpo GPU + head, tabla PLE en Q5_1, drafter Q6_K, proyector vision BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split en 2 shards), safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token. Sobre esa base, el autor aplica un proceso de "promoción" a GGUF que reorganiza los pesos en dos artefactos: un cuerpo GPU+head de 10.675.505.472 bytes y una tabla PLE n-grama en Q5_1 de 15.360.344.256 bytes mapeada en host. La model card menciona QSA (atención con scoring disperso) entrenada dentro del modelo y scoring disperso por tiles, además de un split `per_layer_token_embd` (PLE) que separa los embeddings por capa del cuerpo principal.

El pipeline incluye decodificación especulativa con un drafter DFlash2 en Q6_K de 335.232.064 bytes, configurado con verificación lineal y `n_max=3`, y un proyector de visión BF16 de 902.822.144 bytes cargado bajo demanda. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; estos datos corresponden al modelo base y no se detallan en la model card del GGUF.

## Capacidades

- Generación de texto conversacional (tag `conversational` en Hugging Face).
- Razonamiento y generación de código, con throughput medido superior en código (106,76 tok/s) que en narrativa (69,93 tok/s) sobre RTX 3060.
- Procesamiento de visión mediante el proyector BF16 `mmproj`, cargado bajo demanda.
- Contexto largo verificado a 512K y 1M tokens.
- Decodificación especulativa integrada con drafter DFlash2 y verificación lineal.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos en una sola pasada: con 1M de contexto verificado, el modelo puede ingerir contratos, informes o bases de código completas sin fragmentación, manteniendo todos los pesos en una GPU de 12 GB.
- Asistencia de código en estación de trabajo local: el throughput de 106,76 tok/s en código sobre RTX 3060 permite autocompletado y generación de funciones en entornos de desarrollo sin depender de la nube.
- Procesamiento de capturas y diagramas técnicos: el proyector de visión BF16, cargado bajo demanda, habilita tareas de descripción de imágenes y extracción de información de diagramas de arquitectura.
- Despliegue en hardware de consumo para prototipado: al caber en 12 GB de VRAM, es viable en una RTX 3060 o RTX 4090 para pruebas de concepto y demos internas.
- Prellenado masivo de contexto en pipelines de indexación: los 1.261,88 tok/s de prellenado a 10K y 1.176,10 tok/s a 90K permiten procesar lotes de documentos largos con latencia controlada.
- Evaluación de cuantizaciones GGUF y decodificación especulativa: sirve como banco de pruebas para medir el impacto del drafter DFlash2 y del scoring disperso en calidad (PPL 7,7104 en WikiText-2) y velocidad.
- Servicio conversacional de baja concurrencia: la ventana de 512K y el formato GGUF permiten montar un asistente multi-turno con historial largo en una única GPU.

## Benchmarks y rendimiento

| Metrica | RTX 3060 12 GB | RTX 5090 |
|---|---|---|
| Perplejidad WikiText-2 | 7,7104 | no disponible |
| Decodificacion narrativa | 69,93 tok/s | no disponible |
| Decodificacion codigo | 106,76 tok/s | no disponible |
| Decodificacion 90K contexto | 90,02 tok/s | 114-145 tok/s |
| Prellenado 10K | 1.261,88 tok/s | no disponible |
| Prellenado 90K | 1.176,10 tok/s | 5.404-5.436 tok/s |
| VRAM pico | 11.217 MiB | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 11.217 MiB pico medidos en RTX 3060 12 GB con contexto de 1M, batch 2048 y `--spec-draft-n-max 3`. El cuerpo GPU+head ocupa menos de 9 GiB; la tabla PLE Q5_1 (15,36 GB) se mapea en host y no consume VRAM.
- GPU recomendadas: RTX 3060 12 GB (verificada), RTX 5090 (verificada), y por capacidad de VRAM cualquier GPU con 12 GB o más.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB y superiores.
- Despliegue: requiere el runtime L0xRE v0.1.8 o superior. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Almacenamiento: el repo ocupa 27,3 GB; los dos shards GGUF suman 26,04 GB y el drafter y proyector añaden 1,24 GB.
- Throughput: 69,93-106,76 tok/s en decodificación y 1.176-1.261 tok/s en prellenado sobre RTX 3060; 114-145 tok/s de decodificación y 5.404-5.436 tok/s de prellenado a 90K sobre RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| L0xRE-Qwen4-35B-A3B-Low-v2.1 | 35B totales / 3B activos | 1M | Apache 2.0 | GGUF | Cuantizacion con decodificacion especulativa y vision |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Otras cuantizaciones GGUF de Qwen4-35B-A3B | 35B totales / 3B activos | depende del empaquetado | Apache 2.0 | GGUF | Sin datos disponibles en esta ficha |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio registra cero descargas y cero likes, y fue creado el 2026-12-12; no hay evidencia de uso en producción ni validación comunitaria.
- El dato de parámetros totales en safetensors (395.158.784) no concuerda con la denominación 35B-A3B del modelo base, lo que indica metadatos inconsistentes que deben verificarse antes de confiar en ellos.
- Requiere el runtime propietario L0xRE v0.1.8 o superior; no se documenta compatibilidad con ecosistemas estándar como llama.cpp, vLLM u Ollama, lo que limita la portabilidad.
- La tabla PLE se mapea en host: el rendimiento depende del ancho de banda de memoria del sistema y del almacenamiento, no solo de la GPU.
- La perplejidad de 7,7104 en WikiText-2 corresponde a una cuantización agresiva; no se reportan métricas de calidad en tareas de razonamiento o código que permitan descartar degradación.
- No se especifican idiomas soportados ni sesgos conocidos; el comportamiento multilingüe es incierto.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de factualidad.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que los artefactos derivados (drafter, proyector, tabla PLE) hereden dicha licencia, ya que la model card no lo detalla explícitamente.
- El contexto de 1M está verificado en throughput, pero no se reportan métricas de recuperación de información a esa distancia (needle-in-a-haystack), por lo que la calidad efectiva a contexto largo es desconocida.

## Enlaces

- Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-Qwen4-35B-A3B-Low-v2.1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la información disponible enlaces adicionales a papers, blogs, repositorios o demos.
