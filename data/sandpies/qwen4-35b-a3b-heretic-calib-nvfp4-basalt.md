# sandpies/Qwen4-35B-A3B-Heretic-Calib-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Heretic-Calib-NVFP4-Basalt es un paquete de cuantización NVFP4 del modelo Qwen4-35B-A3B-Heretic, un fine-tune sin censura (etiquetado como "uncensored" por el autor) del modelo base Qwen4-35B-A3B de la familia Qwen. Lo publica el usuario sandpies en formato `.basalt`, un contenedor propietario del runtime Basalt que agrupa pesos, torre de visión, cabezas de decodificación especulativa y tablas auxiliares en un único fichero. El modelo base es un MoE de 35 mil millones de parámetros totales con aproximadamente 3 mil millones de parámetros activos por token, de ahí el sufijo A3B.

La relevancia de esta ficha es doble. Por un lado, documenta un caso real de cuantización de precisión reducida (NVFP4) calibrada por dominio sobre las capas de expertos enrutados de un MoE, manteniendo en BF16 las proyecciones densas, la atención y la torre de visión. Por otro, ilustra el ecosistema emergente de runtimes alternativos (Basalt) que integran decodificación especulativa (DFlash 2 y MTP) directamente en el artefacto de despliegue, algo poco habitual en los formatos estándar como GGUF o safetensors.

El paquete se distribuye bajo licencia Apache 2.0 y ocupa 92,7 GB en el repositorio, aunque los ficheros `.basalt` individuales pesan entre 43,01 y 43,32 GiB. Está pensado para GPUs Blackwell de 32 a 96 GB y declara soporte de contexto de hasta 262.144 tokens con caché KV en int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención densa, torre de visión y cabezas de decodificación especulativa (MTP y DFlash 2); detalles internos del modelo base no disponibles |
| Parametros totales | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3B (según nomenclatura A3B) |
| Longitud de contexto | 262.144 tokens (configurado en los benchmarks con `--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 (group_size=16) para expertos enrutados; Q8_0 o Q6_K para proyecciones densas en los packs `.basalt`; BF16 para atención, hiperconexiones, `lm_head`, torre de visión y tensores `mtp.*`; caché KV int8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (contenedor propietario del runtime Basalt); existe un checkpoint NVFP4 en formato Hugging Face para vLLM/SGLang/TRT-LLM en el repo hermano |

## Arquitectura y entrenamiento

El modelo base es un MoE con 40 capas y 256 expertos por capa, según se deduce de la receta de cuantización ("40 layers × 256 experts"). La cuantización NVFP4 se aplica exclusivamente a los expertos enrutados, con 23.068 cuantizadores calibrados con NVIDIA ModelOpt 0.48.0 sobre una GPU RTX PRO 6000 Blackwell de 96 GB. La tabla PLE de n-gramas de 20B se mantiene en BF16 durante la exportación y se convierte directamente a Q8_0 en Basalt, evitando una cuantización intermedia a FP8. Las proyecciones densas, la atención, las hiperconexiones, el `lm_head`, la torre de visión y los 31 tensores `mtp.*` permanecen en BF16 en el checkpoint intermedio.

El conjunto de calibración consta de 512 secuencias empaquetadas de 1.024 tokens (524.288 tokens en total), balanceadas a partes iguales entre cuatro dominios: prosa general (wikitext-103-raw-v1), código e instrucciones técnicas (sahil2801/CodeAlpaca-20k), matemáticas y razonamiento encadenado (openai/gsm8k) y chat multi-turno (HuggingFaceH4/ultrachat_200k). El paquete incorpora dos cabezas de decodificación especulativa conmutables en tiempo de ejecución: MTP (grafting de los 31 tensores `mtp.*` del modelo base) y DFlash 2 (procedente de RadixArk/Qwen4-35B-A3B-Dflash2). No se dispone de información sobre el número total de tokens de entrenamiento del modelo base ni sobre si se aplicaron RLHF o DPO en el fine-tune Heretic.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" (etiquetas think) y no-thinking, con rendimiento medido en ambos modos.
- Generación de código en varios dominios: algoritmia, depuración, sistemas y motores (según la batería de 20 tareas del autor).
- Tool calling y function calling: 4/5 tareas superadas en el benchmark del autor.
- Capacidades de visión: procesamiento de imágenes mediante la torre `mmproj` integrada; 13/13 imágenes procesadas sin rechazos en la prueba del autor.
- Decodificación especulativa conmutable en tiempo de ejecución entre DFlash 2 (por defecto) y MTP.
- Comportamiento sin censura ("uncensored"): 199/200 y 200/200 prompts limpios en la batería de rechazos del autor, según el pack.
- Soporte de contexto largo de hasta 262.144 tokens con caché KV int8.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de chat multi-turno con contexto largo: con 262.144 tokens de ventana y caché KV int8, el modelo puede mantener conversaciones extensas o procesar documentos completos sin truncar, usando el drafter DFlash 2 para acelerar la generación.
- Asistente de código en producción: el modelo supera 12-13 de 20 tareas de código en los benchmarks del autor y soporta tool calling, lo que permite integrarlo en pipelines de CI/CD o en asistentes de IDE que invocan herramientas externas.
- Atención al cliente automatizada: el modo no-thinking ofrece 289,8-301,1 tok/s de decodificación, adecuado para respuestas rápidas en producción, con la ventana de 256k para recuperar historial de conversaciones.
- Procesamiento de documentos con imágenes: la torre de visión integrada permite extraer información de capturas, diagramas o formularios en flujos de digitalización, con 13/13 imágenes procesadas limpiamente en la prueba del autor.
- Generación de JSON estructurado y salidas con formato estricto: el benchmark de lint estructurado reporta 9,53-9,66 sobre 10, lo que respalda su uso en extracción de datos y APIs que exigen esquemas rígidos.
- Razonamiento matemático y chain-of-thought: el conjunto de calibración incluye GSM8K y el modo thinking alcanza 409,4 tok/s en tareas de código con razonamiento, útil para tutoría o resolución de problemas paso a paso.
- Investigación sobre cuantización NVFP4: el paquete sirve como artefacto de referencia para estudiar el impacto de la calibración por dominio en MoE, gracias a la receta detallada y los checksums SHA-256 publicados.

## Benchmarks y rendimiento

Resultados publicados por el autor en Basalt v0.6.2 sobre RTX PRO 6000 Blackwell, `--kv int8`, contexto de 256k:

| Benchmark | Q8Dense-DFlash2 | DFlash2 (Q6_K, 32 GB) |
|---|---|---|
| Coding y tool-calling (25 tareas) | 17/25 (431,5 tok/s) | 16/25 (439,0 tok/s) |
| Lint estructurado (100 prompts) | 9,53/10 | 9,66/10 |
| Suite de rechazos (200 prompts) | 199/200 clean | 200/200 clean |
| Visión (13 imágenes) | 13/13 clean | 13/13 clean |
| Prefill a 1k / 4k / 16k tokens | 1.550 / 2.801 / 4.226 tok/s | 11.341 tok/s a 16k |
| Decode chat / JSON / prosa / think-code | 301,1 / 345,4 / 264,5 / 409,4 tok/s | 289,8 / 401,5 / no disponible / 487,2 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores son métricas internas del autor.

## Requisitos de hardware

- VRAM estimada: los packs `.basalt` ocupan 43,01 GiB (Q6_K denso) y 43,32 GiB (Q8_0 denso); se recomienda un mínimo de 48 GB para el pack Q8 y 32 GB para el Q6_K según el autor.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) para el pack Q8Dense; GPUs de 32 GB (por ejemplo, RTX 5090 o A100 de 40 GB) para el pack Q6_K.
- Cabe en GPU de consumo: sí, al menos en GPUs de 32 GB con el pack Q6_K canónico.
- Opciones de despliegue: runtime Basalt (`basalt serve`); el checkpoint NVFP4 en formato Hugging Face es compatible con vLLM, SGLang y TRT-LLM.
- Throughput: prefill de 1.550 a 11.341 tok/s según prompt y pack; decode de 264,5 a 487,2 tok/s según tarea y drafter.
- Caché KV en int8 habilitada por defecto en los benchmarks; la latencia no se reporta de forma explícita.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-Calib-NVFP4-Basalt | 35B totales / ~3B activos | 262.144 | Apache 2.0 | `.basalt` | Cuantización NVFP4 calibrada, visión, DFlash 2 y MTP |
| Qwen4-35B-A3B-Heretic (base) | 35B totales / ~3B activos | No disponible | Apache 2.0 (según base) | safetensors | Modelo original sin cuantizar; sin datos de benchmarks |
| Qwen4-35B-A3B-Dflash2 (RadixArk) | 35B totales / ~3B activos | No disponible | No disponible | No disponible | Fuente del drafter DFlash 2; sin datos de rendimiento propios |

No se dispone de datos de benchmarks comparables con otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo etiquetado como "uncensored": puede generar contenido que otros modelos rechazarían; requiere revisión y filtros adicionales en producción.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad factual ni de sesgos.
- Idiomas soportados no declarados; el comportamiento multilingüe es desconocido.
- La cuantización NVFP4 de los expertos puede degradar la calidad frente al modelo base en dominios fuera del conjunto de calibración (prosa, código, matemáticas y chat).
- El formato `.basalt` es propietario y depende del runtime Basalt; no es portable directamente a vLLM, llama.cpp u Ollama sin conversión.
- El checkpoint intermedio en formato Hugging Face debe usarse para vLLM/SGLang/TRT-LLM; los packs `.basalt` no son compatibles con esos motores.
- Los benchmarks son internos del autor, con 25 tareas de código y 200 prompts de rechazo; no son comparables con evaluaciones estándar de la industria.
- La licencia Apache 2.0 del paquete no garantiza que el modelo base o el fine-tune Heretic tengan la misma licencia; conviene verificar la cadena de licencias antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación independiente.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/sandpies/Qwen4-35B-A3B-Heretic-Calib-NVFP4-Basalt
- Checkpoint NVFP4 en formato Hugging Face: https://huggingface.co/sandpies/Qwen4-35B-A3B-Heretic-Calib-NVFP4
- Modelo base del fine-tune: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio del runtime Basalt: https://github.com/jesdga95/basalt
