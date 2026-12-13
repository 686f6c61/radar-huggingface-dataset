# sunkencity/Qwen4-35B-A3B-OBLITERATED-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-OBLITERATED-NVFP4-Basalt es un empaquetado de inferencia del modelo Qwen4-35B-A3B de Qwen, en su variante "abliterated" (sin mecanismos de rechazo) y cuantizada en formato NVFP4 para GPUs NVIDIA Blackwell. Lo publica el usuario sunkencity como parte de la familia OBLITERATED, que ofrece el mismo checkpoint sin censura en tres formatos de servicio: safetensors FP8 con cabeza MTP para vLLM/SGLang, GGUF para llama.cpp y este pack nativo de Basalt para GPUs Blackwell. El modelo base es un MoE de 35B parámetros totales con aproximadamente 3B activos, licencia Apache-2.0.

El interés de esta ficha reside en dos factores. Primero, el formato: NVFP4 es un tipo de coma flotante de 4 bits que los tensor cores de Blackwell ejecutan de forma nativa, lo que permite servir el modelo en unos 19,5 GiB de VRAM con decodificación especulativa integrada en el propio archivo. Segundo, el motor: Basalt es un motor de inferencia open source diseñado específicamente para Blackwell, que sirve el modelo desde un único archivo `.basalt` que contiene pesos, tokenizer, protocolo de chat, torre de visión y dos borradores de decodificación especulativa.

Las cifras publicadas por el autor son notables: 566 tok/s de decodificación media en un solo flujo sobre una RTX 6000 Pro Blackwell Workstation, con un TTFT de 0,06 a 0,46 s y un prefill de 35,3K tok/s para un prompt de 13,4K tokens. El autor compara con un despliegue vLLM FP8+MTP del mismo checkpoint que decodifica a ~242 tok/s. La contrapartida es clara: el pack solo funciona en hardware Blackwell y el modelo solo declara inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con cabeza MTP y borrador DFlash2 |
| Parametros totales | 35B (aproximado, segun nombre del modelo base) |
| Parametros activos | ~3B (aproximado, segun nombre del modelo base) |
| Longitud de contexto | 131.072 tokens configurados en el benchmark |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (proyecciones densas y cabeza de salida), IQ4_NL (tabla de embeddings n-gram) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | Basalt `.basalt` (pack unico; el autor no detalla safetensors internos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos por token, con 256 expertos por capa según la model card. Sobre esa base se aplicó "abliteration": eliminación de la dirección de rechazo proyectándola fuera de los pesos, sin fine-tuning posterior. Después se cuantizó el tronco a block-FP8 en el formato exacto de la release oficial y se le injertó de nuevo la cabeza de predicción multi-token (MTP) que la abliteration había eliminado. Esta conversión final a Basalt v2 se hizo con la herramienta de conversión de Basalt v0.7.3, con los parámetros `--ple-q iq4_nl --dense-i8 only --head-i8 --drafter RadixArk/Qwen4-35B-A3B-Dflash2`.

La innovación técnica principal es el empaquetado: el archivo `.basalt` incluye pesos, tokenizer, protocolo de chat Qwen4, torre de visión y dos borradores de decodificación especulativa (la capa MTP propia del modelo y el borrador de bloques DFlash2 de RadixArk, de 5 capas y ~0,4B parámetros, que propone 8 tokens por paso de verificación). La decodificación es draft-then-verify, de modo que la salida greedy es idéntica bit a bit con o sin borrador; el borrador solo afecta a la velocidad. El autor no detalla en la información disponible el número de tokens de entrenamiento del modelo base ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Capacidades de visión: la torre de visión viaja dentro del pack, según la model card.
- Decodificación especulativa integrada con dos borradores seleccionables: DFlash2 (por defecto) y MTP (`--drafter mtp`); se puede desactivar con `--spec 0`.
- Modo sin censura: los mecanismos de rechazo han sido eliminados de los pesos mediante abliteration.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (no se menciona explícitamente).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Contexto largo: ventana configurada de 131.072 tokens en el benchmark del autor.

## Casos de uso

- Servicio de inferencia de un solo flujo en estación de trabajo Blackwell: el pack está optimizado para `--max-running 1`, con 566 tok/s de decodificación media, lo que lo hace adecuado para asistentes interactivos de baja latencia en una RTX 6000 Pro Blackwell o RTX 50-series.
- Generación de texto creativo sin restricciones de contenido: la variante abliterated elimina los rechazos del modelo base, útil en entornos de investigación sobre comportamiento de modelos o generación de ficción sin filtros.
- Procesamiento de documentos largos: con 131.072 tokens de contexto y un prefill de 35,3K tok/s para 13,4K tokens, el modelo puede resumir o extraer información de documentos extensos en una sola pasada.
- Evaluación comparativa de motores de inferencia: al ser el mismo checkpoint que las variantes FP8-MTP y GGUF de la familia OBLITERATED, permite medir Basalt frente a vLLM o llama.cpp con idénticos pesos.
- Investigación sobre decodificación especulativa: el pack incluye dos borradores (DFlash2 y MTP) conmutables por línea de comandos, lo que facilita experimentos sobre velocidad de decodificación sin cambiar de checkpoint.
- Prototipado en DGX Spark / GB10: el pack está diseñado para hardware Blackwell de gama baja de datacenter, con un footprint de ~19,5 GiB de VRAM que cabe en esos sistemas.
- Análisis de imágenes en local: la torre de visión incluida en el pack permite tareas multimodales sin descargar componentes adicionales, siempre que el motor Basalt exponga esa ruta.

## Benchmarks y rendimiento

Datos medidos por el autor el 2026-12-13 en una RTX 6000 Pro Blackwell Workstation (96 GB), Linux x64, Basalt v0.7.3, un solo flujo (`--max-running 1`), `--kv int8`, contexto configurado de 131.072 tokens:

| Metrica | DFlash2 (por defecto) | Sin borrador (`--spec 0`) | vLLM FP8+MTP (referencia) |
|---|---|---|---|
| Decodificacion, bateria de 16 tareas a temp 0.4 | 566 tok/s media (rango 398–799) | no disponible | ~242 tok/s |
| Decodificacion, ensayo greedy de 900 tokens | 507–527 tok/s | 363–376 tok/s | 242 tok/s |
| TTFT, prompt corto en caliente | 0,06–0,46 s | 0,06–0,41 s | ~3,25 s |
| TTFT, prompt de 13,4K tokens | 0,38 s | 0,38 s | no disponible |
| Prefill, prompt de 13.370 tokens | 35,3K tok/s | 35,3K tok/s | 25,8K tok/s |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. El autor tampoco detalla la metodología completa de la batería de 16 tareas más allá de la temperatura empleada.

## Requisitos de hardware

- VRAM estimada: ~19,5 GiB según la medición del autor, incluyendo el pack y el estado de inferencia con KV en int8.
- GPU compatibles: exclusivamente Blackwell, es decir, RTX 50-series, RTX 6000 Pro Blackwell, DGX Spark / GB10 y partes de datacenter Blackwell (compute capability 12.0/12.1). No funciona en Ada (RTX 40-series), Hopper ni arquitecturas anteriores, porque las instrucciones de tensor core NVFP4 no existen allí.
- Cabe en GPU de consumo: sí, en RTX 50-series con al menos ~20 GiB de VRAM disponibles; el autor no especifica qué modelos concretos de la gama han sido probados.
- Opciones de despliegue: Basalt v0.7.3 o superior es el único motor que sirve el formato `.basalt`. Para otros motores, la familia OBLITERATED ofrece las variantes FP8-MTP (vLLM/SGLang) y GGUF (llama.cpp, LM Studio, Apple Silicon).
- Latencia y throughput medidos: 566 tok/s de decodificación media, TTFT de 0,06–0,46 s en prompt corto y 0,38 s en prompt de 13,4K tokens, prefill de 35,3K tok/s, carga desde caché de disco caliente en ~6,6 s.
- La tabla de embeddings n-gram en IQ4_NL se transmite desde SSD por defecto, por lo que no consume VRAM ni RAM, según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-NVFP4-Basalt (este) | 35B totales / ~3B activos | 131.072 | `.basalt` NVFP4 | Apache-2.0 | Solo Blackwell |
| Qwen4-35B-A3B-OBLITERATED-FP8-MTP | 35B totales / ~3B activos | no disponible | safetensors block-FP8 + MTP | Apache-2.0 | vLLM / SGLang (amplio) |
| Qwen4-35B-A3B-OBLITERATED-MTP-GGUF | 35B totales / ~3B activos | no disponible | GGUF Q8_0 / Q4_K_M | Apache-2.0 | llama.cpp, LM Studio, Apple Silicon |
| Qwen/Qwen4-35B-A3B (base, con censura) | 35B totales / ~3B activos | no disponible | safetensors | Apache-2.0 | Amplio |

Las tres variantes OBLITERATED comparten el mismo checkpoint subyacente; la diferencia es el formato de servicio y, por tanto, el hardware y el motor compatibles. El pack Basalt es el más rápido en un solo flujo según las mediciones del autor, pero el más restrictivo en hardware. No se dispone de datos de benchmarks comparativos con modelos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- Hardware restringido: solo funciona en GPUs Blackwell (compute capability 12.0/12.1); no arranca en Ada, Hopper ni anteriores.
- Motor único: requiere Basalt v0.7.3 o superior; no es compatible con vLLM, llama.cpp, TGI ni Ollama.
- Idioma: la model card solo declara inglés; el rendimiento en castellano no está evaluado.
- Sin censura: la abliteration elimina los rechazos del modelo base, lo que implica riesgo de generar contenido dañino, ilegal o inexacto sin filtros; el autor no documenta evaluaciones de seguridad de esta variante.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual para esta variante; el proceso de abliteration y cuantización puede alterar el comportamiento del modelo base.
- Cuantización agresiva: los expertos en NVFP4 y las proyecciones densas en int8 pueden degradar la calidad frente al modelo en FP16/BF16; el autor no publica comparativas de calidad (perplejidad, benchmarks) entre formatos.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad sobre el contenido generado recae en el desplegador.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-13; no hay evidencia de uso en producción por terceros.
- El borrador DFlash2 se almacena redondeado dentro del pack; el autor no detalla el impacto de ese redondeo en la tasa de aceptación de tokens especulativos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-NVFP4-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante abliterated original: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Variante FP8-MTP: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-FP8-MTP
- Variante GGUF: https://huggingface.co/sunkencity/Qwen4-35B-A3B-OBLITERATED-MTP-GGUF
- Borrador DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
