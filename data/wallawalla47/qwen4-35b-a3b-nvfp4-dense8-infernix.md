# wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix

## Resumen

Qwen4-35B-A3B-NVFP4-Dense8-Infernix es un artefacto de inferencia empaquetado por el usuario wallawalla47 para Infernix, un motor de inferencia en C++/CUDA desarrollado por el mismo autor. El modelo subyacente es Qwen4-35B-A3B, un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) de Qwen, en la cuantizacion NVFP4 publicada por RadixArk. El empaquetado permite ejecutar el modelo completo en una unica GPU consumer RTX 5090 de 32 GB, manteniendo todos los expertos enrutados residentes en VRAM.

El artefacto integra en un solo archivo el modelo de texto, la torre de vision, el borrador de decodificacion especulativa DFlash2 de RadixArk, la cabeza de propuesta para `--lm-head-draft`, las cabezas MTP (multi-token prediction) actualizadas por Qwen el 2026-12-07 y copias de 2 bits de las cabezas. La tabla n-gram de embeddings por capa (PLE) se distribuye como volumen separado en FP8, de 20,48 GB, y debe residir en una unidad NVMe.

La relevancia del artefacto es practica: demuestra que un MoE de 35B parametros totales con 3B activos puede servirse en hardware de consumo a velocidades de decodificacion de 272 tok/s en modo plano y de 926-1.200 tok/s con decodificacion especulativa DFlash2, segun las mediciones del autor. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, por lo que admite entrada multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4MoeForCausalLM) con torre de vision, MTP y decodificacion especulativa DFlash2 |
| Parametros totales | 35B (nombre del modelo; no confirmado en la informacion disponible) |
| Parametros activos | 3B (nombre del modelo; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados en 4 bits, `q4_g64_fp16`), proyecciones densas en 8 bits (`q8_g32_fp16`), tabla n-gram PLE en FP8, cabezas en 2 bits, MTP en 8/4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propio del motor Infernix), volumen `.ngram` separado |
| Tamano del artefacto | 24.018.005.248 bytes (~24 GB) |
| Tamano del volumen n-gram | 20.480.462.848 bytes (~20,5 GB, FP8) |
| Tamano total del repositorio | 68,6 GB |
| Libreria requerida | Infernix, build de GitHub `main` en commit `d592f0fab` o posterior |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de tipo Mixture of Experts con 35B parametros totales y 3B activos por token, segun la nomenclatura del modelo. Incluye una torre de vision que habilita el pipeline image-text-to-text, un modulo MTP (multi-token prediction) que actua como borrador especulativo y una tabla de embeddings por capa (PLE) de 160.003.584 filas que el motor consulta en bloques aleatorios de 4 KiB. El checkpoint original mantiene las proyecciones densas en BF16 y los expertos enrutados en NVFP4; esta conversion preserva los expertos NVFP4 y la tabla n-gram FP8 de RadixArk de forma bit-exacta, y almacena las proyecciones densas en 8 bits.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable del empaquetado es la integracion de dos mecanismos de decodificacion especulativa: DFlash2 con cabeza de propuesta, que el autor mide como mas rapido (926-1.200 tok/s), y MTP actualizado por Qwen el 2026-12-07, que acepta 3,36-4,96 tokens por ronda y decodifica 557-657 tok/s. El modo `--spec auto` selecciona DFlash2 por defecto.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text).
- Razonamiento y resolucion de problemas, incluyendo problemas verbales de tipo matematico segun las pruebas del autor.
- Generacion de codigo, con ejemplos de Python en las mediciones publicadas.
- Decodificacion especulativa con dos borradores intercambiables (DFlash2 y MTP) para acelerar la generacion.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no confirmado en la informacion disponible.
- Sidecar opcional de "refusal-cut" (`ablation/refusal-cut-v1-qwen4-35b-a3b/`) que modifica el comportamiento de rechazo del modelo.
- Adaptador de bucle opcional (Looped Qwen4-35B-A3B, de Jason Titus, licencia MIT) para ejecucion iterativa por capas.

## Casos de uso

- Inferencia local en una unica GPU consumer: el artefacto esta disenado para ejecutarse en una RTX 5090 de 32 GB con todos los expertos residentes en VRAM, lo que permite desplegar un MoE de 35B en una estacion de trabajo sin servidores multi-GPU.
- Prototipado de aplicaciones multimodales: al aceptar entrada image-text-to-text, sirve para construir demos de descripcion de imagenes, respuesta a preguntas sobre documentos visuales o asistentes que combinan texto e imagen.
- Generacion de codigo interactiva: las mediciones del autor incluyen prompts de codigo Python con velocidades de 557-1.200 tok/s, adecuadas para autocompletado o generacion en bucles de desarrollo.
- Evaluacion de decodificacion especulativa: el artefacto incluye dos borradores (DFlash2 y MTP) y permite comparar su impacto en velocidad y tasa de aceptacion, util para investigacion sobre tecnicas de aceleracion.
- Investigacion sobre cuantizacion NVFP4: al preservar los expertos NVFP4 bit-exactos de RadixArk y cuantizar solo las proyecciones densas, permite estudiar el impacto de la cuantizacion mixta en calidad (perplejidad 4,7177 medida por el autor con KV BF16).
- Experimentacion con el adaptador de bucle: el adaptador Looped Qwen4-35B-A3B permite ejecutar el modelo en modo iterativo por capas, util para estudiar tecnicas de profundidad recurrente.
- Ajuste del comportamiento de rechazo: el sidecar refusal-cut permite modificar las respuestas de rechazo del modelo para casos de uso donde se requiere un comportamiento mas permisivo, con las advertencias eticas correspondientes.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad de decodificacion en una RTX 5090 con KV INT8, peticion unica, greedy, 512 tokens y tres prompts cortos (problema verbal, codigo Python y ecuacion cuadratica), ejecutados dos veces cada uno:

| Modo | Tokens aceptados por ronda | Velocidad de decodificacion |
|---|---|---|
| Plano (sin especulacion) | no aplica | 272 tok/s |
| MTP (borrador nuevo, 2026-12-07) | 3,36-4,96 | 557-657 tok/s |
| MTP (borrador anterior, 2026-12-04) | 2,38-2,87 | 409-457 tok/s |
| DFlash2 con cabeza de propuesta | no disponible | 926-1.200 tok/s |

Comparativa con el artefacto bit-exacto del mismo autor (Qwen4-35B-A3B-NVFP4-Infernix), mismos prompts:

| Metrica | Dense8 (este artefacto) | Bit-exacto |
|---|---|---|
| Decodificacion plana | 272 tok/s | 213 tok/s |
| DFlash2 en problema verbal | 977-979 tok/s | 835-853 tok/s |
| Perplejidad (KV BF16) | 4,7177 | 4,7195 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: el artefacto de 24 GB mas el volumen n-gram de 20,5 GB no caben simultaneamente en 32 GB; el volumen n-gram se lee desde disco en bloques de 4 KiB, por lo que debe residir en una unidad NVMe.
- GPU recomendada: RTX 5090 de 32 GB (arquitectura Blackwell), unica GPU soportada explicitamente en las mediciones del autor.
- GPU consumer: si, en RTX 5090. No hay datos sobre otras GPU consumer.
- GPU de datacenter (A100, H100): no hay datos publicados; el motor Infernix esta orientado a Blackwell y CUDA.
- Despliegue: exclusivamente mediante el motor Infernix, compilado desde GitHub `main` en commit `d592f0fab` o posterior. No hay release de Windows que lo ejecute; builds anteriores rechazan el artefacto al no reconocer `Qwen4MoeForCausalLM`. El adaptador de bucle requiere `7faa18ab7` o posterior.
- Almacenamiento: se recomienda descargar a un directorio en NVMe (`hf download ... --local-dir <nvme dir>`).
- Latencia y throughput: 272 tok/s en modo plano, 557-657 tok/s con MTP y 926-1.200 tok/s con DFlash2, segun las mediciones del autor en RTX 5090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-Dense8-Infernix (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face, motor Infernix | 24 GB, 272 tok/s plano, 926-1.200 tok/s con DFlash2 |
| Qwen4-35B-A3B-NVFP4-Infernix (bit-exacto) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face, motor Infernix | Pesos identicos a RadixArk, 213 tok/s plano, 835-853 tok/s con DFlash2, perplejidad 4,7195 |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | Apache 2.0 (presumiblemente) | Hugging Face | Checkpoint NVFP4 original, sin empaquetar para Infernix |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | Hugging Face | Modelo base en BF16 de Qwen |

No se dispone de datos de benchmarks de calidad para comparar el rendimiento de estos modelos frente a alternativas de otros desarrolladores.

## Limitaciones y advertencias

- El autor declara explicitamente que el artefacto, la receta de conversion, el motor y la mayor parte de la model card fueron generados con IA (principalmente Claude Opus 5.5), y que es trabajo de aficionado que probablemente no sea completo ni exacto.
- Dependencia estricta del motor Infernix: no funciona con vLLM, llama.cpp, Ollama ni TGI. Requiere compilar desde GitHub `main` en un commit concreto y no hay release de Windows disponible.
- El volumen n-gram PLE debe estar en NVMe; la lectura aleatoria de bloques de 4 KiB desde disco condiciona el rendimiento y la latencia.
- El artefacto de 24 GB y el volumen de 20,5 GB no caben juntos en los 32 GB de la RTX 5090, por lo que el diseno depende de acceso a disco rapido.
- No hay informacion sobre sesgos, riesgo de alucinacion ni comportamiento multilingue del modelo base en la informacion proporcionada.
- No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K), solo mediciones de velocidad y perplejidad.
- El sidecar refusal-cut modifica el comportamiento de rechazo del modelo; su uso en produccion requiere evaluacion etica y legal.
- La licencia Apache 2.0 se aplica al empaquetado; deben verificarse las condiciones del modelo base Qwen4-35B-A3B y del checkpoint NVFP4 de RadixArk para uso comercial.
- El autor advierte que si se descargo el artefacto antes del 2026-12-07 debe descargarse de nuevo para obtener el borrador MTP actualizado (`artifact_id` `72a2ef967fdd4b38949b9355a78418b9`).
- La informacion sobre idiomas soportados, longitud de contexto y capacidades de tool calling no esta disponible.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Artefacto bit-exacto del mismo autor: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix
- Checkpoint NVFP4 base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Borrador DFlash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Infernix (GitHub): https://github.com/Wallawalla47/Infernix
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
