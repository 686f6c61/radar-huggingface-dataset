# zjwan461/Qwen4-35B-A3B-NInfer

## Resumen

Qwen4-35B-A3B-NInfer es un artefacto de cuantización y conversión de formato del modelo Qwen4-35B-A3B, publicado por el usuario zjwan461. No es un modelo nuevo ni un ajuste fino: se trata de una reempaquetado del checkpoint original de Qwen en el contenedor nativo `.ninfer` (v3) del motor de inferencia NInfer, pensado para ejecutar el modelo en una sola GPU con un motor C++/CUDA propio. El repositorio incluye tanto el backbone de texto como la cabeza de borrador MTP, la tabla n-gram/PLE y la torre de visión de 27 capas en un único archivo de 43,94 GB.

El modelo base pertenece a la familia Flash-Next (`Qwen4ExpForCausalLM`, `model_type: qwen4_exp_text`), con arquitectura MoE de 40 capas, hidden size 2048, 256 expertos enrutados con top-8 y vocabulario de 248 320 tokens. El artefacto mezcla cuantizaciones q4, q5, q6, q8, fp8 y bf16 según la sensibilidad de cada tensor, y está orientado a GPUs con arquitectura `sm_89` (RTX 4080 SUPER, RTX 4090) o superior. Su relevancia es práctica: demuestra cómo ejecutar un MoE multimodal con contexto declarado de 1M en hardware de consumo, con cifras medidas de decode en torno a 180-198 tok/s y prefill de 3,3-4,0k tok/s en una RTX 4080 SUPER.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4ExpForCausalLM (familia Flash-Next), MoE con atención híbrida (GDN + QSA), hyper-connections y MTP |
| Parametros totales | 35B (denominación del modelo base); el repositorio no desglosa el conteo exacto |
| Parametros activos | 3B (denominación A3B del modelo base) |
| Longitud de contexto | 1 048 576 posiciones declaradas en el checkpoint; el contexto efectivo lo fijan `--max-context` y la capacidad del KV cache |
| Tipos de cuantizacion | Mixta: q4_g64_fp16, q5_g64_fp16, q6_g64_fp16, q8_g32_fp16, fp8_e4m3fn_row_fp16 y bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor `.ninfer` v3 (no compatible con safetensors, GGUF, transformers, vLLM, sglang ni llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con hidden size 2048, 256 expertos enrutados con activación top-8 y vocabulario de 248 320 tokens. La familia Flash-Next combina atención híbrida con dos mecanismos: GDN (atención lineal) y QSA (atención dispersa/latente), además de hyper-connections. Según la model card, QSA se comporta como atención densa equivalente por debajo de 2048 tokens, lo cual es una propiedad de diseño y no una aproximación. El checkpoint también incluye una cabeza MTP (multi-token prediction) para decodificación especulativa y una tabla n-gram/PLE de 160 003 584 filas por 128 dimensiones.

La torre de visión tiene 27 capas de 1152 de ancho, patch de 16 y spatial merge de 2, y se empaqueta en el mismo contenedor que el texto. El repositorio no documenta el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO), porque se trata únicamente de una conversión de formato: los pesos son re-cuantizaciones del checkpoint original, sin destilación ni reentrenamiento. La conversión se realizó con la receta `qwen3_8_flash_next` del motor NInfer, en torch 2.11.0+cu130 sobre CUDA 13.0, con un tiempo de 37,7 minutos y `rows_per_chunk 65536`.

## Capacidades

- Generación de texto y razonamiento en el backbone MoE del modelo base.
- Decodificación especulativa mediante la cabeza MTP integrada (parámetros `--spec mtp`, `--draft-tokens`, `--draft-min-p`, `--adaptive-mtp`).
- Capacidad multimodal de imagen a texto: la torre de visión de 27 capas procesa imágenes y las integra en el prompt (pipeline `image-text-to-text`).
- Tabla n-gram/PLE de gran tamaño (20,8 GB en fp8) para acelerar la decodificación; requiere residencia en RAM.
- Contexto largo declarado de hasta 1 048 576 posiciones, sujeto a la configuración de `--max-context` y del KV cache.
- Concurrencia multi-request en el motor NInfer (hasta 2 peticiones con expertos en dispositivo; 1 con expertos en host).
- Cuantización mixta por tipo de tensor para equilibrar memoria y calidad.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Inferencia local en GPU de consumo: con 21,5 GiB de pesos residentes en dispositivo, el modelo cabe en una RTX 4080 SUPER de 32 GB y ofrece decode de 180-198 tok/s, adecuado para asistentes personales o prototipos de investigación en una sola máquina.
- Procesamiento de documentos largos: el contexto declarado de 1M posiciones permite cargar libros, informes o repositorios completos en una sola pasada, siempre que la capacidad de KV cache configurada lo permita.
- Análisis de imágenes con descripción textual: la torre de visión integrada permite tareas de image-to-text como OCR básico, descripción de capturas o extracción de datos de gráficos, con la salvedad de que la model card solo verifica un caso simple ("QWEN 42").
- Despliegue en Windows con CUDA: el motor NInfer compila con `sm_89` y funciona en Windows y Linux, lo que facilita estaciones de trabajo con RTX 4090 o 4080 SUPER sin depender de Python.
- Servicio HTTP local con concurrencia limitada: `ninfer-serve` expone una API en `127.0.0.1:8083` con hasta 2 peticiones concurrentes y reutilización de prefijo compartido del 99,5-99,6 %, útil para agentes o pipelines que repiten system prompts largos.
- Evaluación de cuantizaciones mixtas: el contenedor y su `conversion.json` permiten inspeccionar qué tensores van en q4, q5, q6, q8, fp8 o bf16, lo que sirve para estudiar el impacto de la cuantización por capa en calidad y latencia.
- Investigación sobre decodificación especulativa: la integración de MTP con draft tokens adaptativos permite medir ganancias de throughput frente a decode estándar en un MoE de 35B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos medidos son de rendimiento del motor en una RTX 4080 SUPER de 32 GB con `sm_89` y CUDA 13.4, KV int8, expertos en dispositivo, tabla n-gram en RAM y MTP activado:

| Escenario | Resultado |
|---|---|
| Prefill, prompt de 6 045 tokens | 3,30-4,01k tok/s |
| Decode, contexto de 6 045 tokens | 192-195 tok/s |
| Decode, prompt de 2 165 tokens / 256 de salida | 177,8-181,1 tok/s |
| Decode, prompt corto | 193,5-198,1 tok/s |
| Carga desde NVMe con page cache caliente | 4,3 s, 4,99 GiB/s |
| Carga desde disco mecánico | 3 min 8 s |
| 2 peticiones secuenciales concurrentes | 100 % éxito, reutilización de prefijo 99,5-99,6 %, TTFT 86,7-160 ms |
| Decode con tabla n-gram en disco | 23,1 tok/s (frente a 137,7 tok/s en RAM) |
| Visión | Imagen con "QWEN 42" respondida correctamente |

## Requisitos de hardware

- VRAM estimada: 21,5 GiB de pesos residentes en dispositivo con expertos en GPU y tabla n-gram en RAM. Con KV cache int8 de 32 768 tokens quedan unos 5,8 GiB libres en una tarjeta de 32 GB.
- GPU recomendadas: RTX 4080 SUPER 32 GB y RTX 4090 (arquitectura `sm_89`); también válidas GPUs con CUDA 12.8+ para `sm_89` o CUDA 13.1+ para `120a`. No se documentan pruebas en A100 ni H100.
- Cabe en GPU de consumo: sí, en tarjetas de 32 GB con expertos en dispositivo. En tarjetas de 16 GB hay que usar `--expert-residency host` y `--max-concurrency 1`, con contexto reducido (por ejemplo `--max-context 8192`).
- Memoria del sistema: se recomienda 64 GB de RAM porque la tabla n-gram/PLE de 20,8 GB debe residir en memoria (`--ngram-residency ram` es obligatorio en la práctica).
- Opciones de despliegue: únicamente el motor NInfer (repositorio `iamwavecut/ninfer-all`, binarios `ninfer-serve` y `ninfer`). No es compatible con vLLM, llama.cpp, Ollama, TGI, transformers ni sglang.
- Latencia y throughput: prefill de 3,3-4,0k tok/s y decode de 180-198 tok/s en RTX 4080 SUPER 32 GB; TTFT de 86,7-160 ms con reutilización de prefijo en dos peticiones secuenciales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NInfer (este) | 35B totales, 3B activos | 1M declarado | `.ninfer` v3 / NInfer | Apache-2.0 | Cuantización mixta q4-q8/fp8/bf16, multimodal, MTP |
| Qwen4-35B-A3B (original) | 35B totales, 3B activos | 1M declarado | Safetensors / transformers, vLLM, sglang | Apache-2.0 | Checkpoint sin cuantizar; requiere mucha más VRAM |
| Qwen4-35B-A3B fork antiguo (`qwen4_35b_a3b_q4e_q8.ninfer`) | 35B totales, 3B activos | No disponible | `.ninfer` (formato anterior) | Apache-2.0 | Arquitectura `Qwen4Moe*`; incompatible con este artefacto |

No se dispone de datos de benchmarks que permitan comparar calidad con alternativas de la misma categoría (por ejemplo, otros MoE de 30-40B con 3B activos), por lo que la comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- La decodificación especulativa con MTP no garantiza salida idéntica bit a bit: la verificación preserva la distribución, pero empates a nivel de ULP en bf16 pueden cambiar un token. Para reproducibilidad estricta hay que desactivar `--spec mtp`.
- El artefacto solo lo lee el motor NInfer; no hay runtime en Python ni compatibilidad con transformers, vLLM, sglang o llama.cpp.
- Los motores de forks antiguos de NInfer no reconocen este formato: la arquitectura `Qwen4Moe*` del fork previo es incompatible con `Qwen4ExpForCausalLM`.
- El contexto de 1M posiciones es una capacidad declarada del checkpoint, no una garantía: el contexto real depende de `--max-context` y de la capacidad del KV cache, que es lo que consume VRAM.
- La tabla n-gram/PLE de 20,8 GB debe residir en RAM; si se deja en disco, el decode cae de 137,7 tok/s a 23,1 tok/s.
- Con `--expert-residency host` la concurrencia máxima es 1; el motor rechaza `--max-concurrency 2` con el error `native host experts require concurrency 1`.
- `--kv-capacity auto` llena la VRAM hasta dejar solo `--kv-headroom-mib` (1 GiB por defecto), lo que puede provocar bloqueos de arranque si los expertos están en host y el contexto es grande; en ese caso se recomienda `--kv-headroom-mib 4096`.
- La model card no documenta sesgos, tasas de alucinación ni cobertura de idiomas del modelo base; no hay información disponible al respecto.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y la conversión no han sido auditados por el autor del repositorio más allá de la conversión de formato.
- La validación multimodal documentada es mínima (una única imagen con texto "QWEN 42"); no hay evaluación sistemática de visión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zjwan461/Qwen4-35B-A3B-NInfer
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor NInfer: https://github.com/iamwavecut/ninfer-all
- Rama del fork con soporte para Qwen4: `feat/qwen4-upstream-engine` en el repositorio anterior
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
