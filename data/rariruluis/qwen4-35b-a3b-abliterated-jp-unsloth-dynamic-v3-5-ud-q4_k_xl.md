# rariruluis/Qwen4-35B-A3B-Abliterated-JP-unsloth-dynamic-v3.5-UD-Q4_K_XL

## Resumen
Este repositorio distribuye una versión GGUF cuantizada de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con capacidad de visión, que ha sido ajustado al japonés y sometido a un proceso de "abliteration" (eliminación de rechazos). El autor del paquete es rariruluis, e integra el trabajo de Unsloth (cuantización dinámica UD-Q4_K_XL), Huihui-ai (parche de abliteración) y una afinación al japonés basada en el método de Aikimi. El modelo base original es Qwen4-35B-A3B, de Qwen.

Resuelve el problema de desplegar un modelo MoE de 35B con entrada de imagen en GPU de consumo o placas de datacenter de gama media mediante cuantización a 4 bits con imatrix, manteniendo calidad aceptable en japonés e inglés. Es relevante ahora porque combina razonamiento (modo think configurable con effort xhigh), visión y ejecución local con llama.cpp en un solo paquete, con benchmarks de rendimiento medidos en una CMP 170HX.

El paquete ocupa 37,6 GB (dos shards GGUF más un proyector de visión F16) y la licencia es Apache 2.0, lo que permite uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de visión multimodelo |
| Parámetros totales | 35B nominales (56.376.690.560 todos en el Hub, incluyendo proyector y embeddings) |
| Parámetros activos | 3B (por la nomenclatura A3B) |
| Longitud de contexto | Hasta 81.920 tokens en la configuración de ejemplo (20.480 por slot con --parallel 4) |
| Tipos de cuantización | GGUF UD-Q4_K_XL dinámica (con tabla de embeddings IQ4_NL); proyector de visión en F16 |
| Idiomas soportados | Japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en 2 shards + mmproj-F16.gguf |
| Pipeline | image-text-to-text |
| Herramientas | llama.cpp (b13759 probado), 1CatRT parcheado |
| Modo razonamiento | `--reasoning-format deepseek`, `--reasoning-effort xhigh` |
| Datasets de ajuste | CohereForAI/aya_dataset, OpenAssistant/oasst1, SkelterLabsInc/JaQuAD, kunishou/databricks-dolly-15k-ja |
| Repo | 37,6 GB; descargas: 0; likes: 0; creado 2026-12-29 |

## Arquitectura y entrenamiento
El modelo es una mezcla de expertos (MoE) de tipo transformer con 35B de parámetros totales y 3B activos por token, del linaje Qwen4. Incluye una torre de visión que permite entrada image-text-to-text. La cuantización es Unsloth Dynamic v3.5 en formato UD-Q4_K_XL, cuantización adaptativa por capa generada con imatrix; el shard 2 contiene la tabla de embeddings en IQ4_NL, indispensable también para inferencia solo texto.

Sobre el modelo base de Qwen se aplicó el parche de abliteración de Huihui-ai que reemplaza 87 tensores en los bloques 3 a 31 (atención y otros módulos), emparejados por nombre, forma y tipo GGML. Posteriormente se realizó una afinación al japonés siguiendo una implementación independiente del método de Aikimi, con ejemplos, vocabulario e hiperparámetros propios. No se indica número total de tokens de entrenamiento ni si hubo RLHF, DPO u otras etapas de alineamiento adicionales. Sí se emplean datasets conversacionales como aya, oasst1, JaQuAD y dolly-15k-ja.

## Capacidades
- Generación de texto conversacional multi-turno en japonés e inglés.
- Entrada de imagen (image-text-to-text): descripción de colores, OCR y razonamiento sobre contenido visual.
- Razonamiento extenso en modo think controlable, con niveles de effort (xhigh probado) y formato de razonamiento estilo deepseek.
- Escritura creativa y redacción de artículos largos (se probaron 52 prompts) en japonés.
- Conteo y razonamiento numérico sobre texto (18/18 en la prueba text-only del paquete).
- Servidor compatible con API OpenAI (`/v1/chat/completions` con partes `image_url` y `text`).
- Abliteration: se eliminan rechazos, lo que puede afectar a la alineación de seguridad.
- No se documenta soporte de tool calling/function calling en la información disponible.

## Casos de uso
- Atención al cliente en japonés: gracias al contexto de hasta 81.920 tokens y el ajuste al japonés, el modelo sostiene conversaciones multi-turno largas con clientes.
- Procesamiento de documentos con OCR: con el proyector F16 y la capacidad vision, permite extraer texto de capturas o páginas escaneadas; la prueba interna reporta 5/9 en OCR, lo que aconseja verificación humana.
- Generación de artículos y contenidos editoriales en japonés: se validaron 15/20 solicitudes de artículo, con un caso defectuoso documentado, por lo que se requiere supervisión.
- Investigación en seguridad y modelos sin rechazos: útil para estudiar alineación, red-teaming y evaluación de modelos abliterados con Apache 2.0.
- Despliegue local en GPU única de gama alta/media (CMP 170HX o A100/H100) para prototipos de asistentes multimodales bilingües.
- Inferencia servida con llama-server en paralelo: la configuración probada con `--parallel 4` y 20.480 tokens por slot sirve para batches pequeños de peticiones concurrentes.
- Generación de texto solo con GGUF sin proyector: pipelines de texto en japonés/inglés con `--reasoning on` para respuestas razonadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Sí hay mediciones de rendimiento de inferencia y una batería cualitativa en la información del paquete:

| Prueba (una CMP 170HX 64 GB, MTP off, KV FP16, temp 0, effort xhigh) | Resultado |
|---|---:|
| Prefill agregado, 8 peticiones, input 512 | 759,97 tok/s |
| Decode agregado 8 peticiones decodificando, input 512 | 299,47 tok/s |
| Rate end-to-end 8 peticiones, input 512 | 168,25 tok/s |
| Prefill agregado, 8 peticiones, input 4.096 | 731,18 tok/s |
| Decode agregado, input 4.096 | 291,51 tok/s |
| Prefill single-request, input 512 | 796,53 tok/s |
| Decode single-request, input 512 | 115,69 tok/s |
| TTFT mediano, input 512 | 0,643 s |
| Prefill single-request, input 4.096 | 790,33 tok/s |
| Decode single-request, input 4.096 | 112,22 tok/s |
| TTFT mediano, input 4.096 | 5,183 s |

Prueba cualitativa de 105 solicitudes (hasta 16.384 tokens de salida): completó 50/52 prompts en japonés y 15/20 de artículos; 28/33 en pruebas de imagen y números (5/6 colores, 5/9 OCR, 18/18 texto solo). De 8.192 tokens generados en la prueba de velocidad, 8.177 fueron tokens de razonamiento.

## Requisitos de hardware
- VRAM: el paquete completo (dos shards UD-Q4_K_XL + proyector F16) suma 37,52 GB en disco; en GPU entra con holgura en tarjetas de 40-48 GB o más con KV en FP16 y contexto reducido.
- Probado en una NVIDIA CMP 170HX de 64 GB a 180 W, con `-ngl 999` (todos los niveles en GPU).
- Compatible también con A100 40/80 GB, H100 y placas de consumo de 48 GB si se reduce contexto o se cuantiza KV a Q8/Q4 (la configuración documentada usa `-ctk f16 -ctv f16`).
- No cabe en RTX 4090 (24 GB) con todos los shards y contexto amplio; requeriría contextos pequeños o cuantizaciones más agresivas no publicadas en este repo.
- Despliegue: llama.cpp (llama-server, b13759 probado); también 1CatRT con el fix PLE/NextN. No se documenta soporte de vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: ver tabla anterior (TTFT ~0,64 s con 512 tokens de entrada; ~115 tok/s de decodificación en una única petición; ~299 tok/s agregados con 8 en paralelo).
- El proyector `mmproj-F16.gguf` es opcional para inferencia solo texto (omitir `--mmproj`).

## Comparativa con modelos similares
No se dispone de datos de rendimiento de benchmarks de modelos comparables en la información proporcionada. A nivel de ficha, la comparación se limita a parámetros públicos:

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| rariruluis Qwen4-35B-A3B-Abliterated-JP-UD-Q4_K_XL | 35B totales / 3B activos | hasta 81.920 en ejemplo | Apache 2.0 | GGUF Q4_K_XL + mmproj F16 | Abliterado, ajuste japonés, visión |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B / 3B | no disponible | no disponible en la búsqueda | GGUF | Solo abliteración, sin ajuste japonés |
| unsloth/Qwen4-35B-A3B-GGUF | 35B / 3B | no disponible en la búsqueda | no disponible en la búsqueda | GGUF UD-Q4_K_XL | Cuantización dinámica original |
| Qwen/Qwen4-35B-A3B | 35B / 3B | no disponible en la búsqueda | no disponible en la búsqueda | safetensors/GGUF | Modelo original sin abliterar |

Rendimiento comparado: no disponible (no hay benchmarks publicados en la información).

## Limitaciones y advertencias
- La abliteration degrada la alineación de seguridad; el modelo puede producir contenido que el modelo original rechazaría.
- Riesgo de alucinación propia de un MoE cuantizado a 4 bits y de los modelos abliterados; además, un artículo generado terminó solo con un titular de 41 caracteres.
- Rendimiento de OCR limitado: 5/9 en la prueba interna, insuficiente para producción sin validación.
- Idiomas efectivos: solo japonés e inglés; el ajuste al japonés puede degradar sutilmente la calidad en inglés respecto al original.
- Modo de razonamiento xhigh consume muchos tokens (8.177 de 8.192 fueron de razonamiento en la prueba de velocidad); debe tenerse en cuenta el coste y latencia.
- Requiere dos shards GGUF: el segundo contiene los embeddings IQ4_NL y es obligatorio incluso para solo texto.
- El campo `general.name` incrustado sigue siendo `Qwen4-35B-A3B`, por lo que conviene usar `--alias` para distinguir la API.
- Licencia Apache 2.0: uso comercial permitido, pero conviene verificar las condiciones del modelo base de Qwen y de las licencias de los datasets empleados (oasst1, aya, JaQuAD, dolly-ja).
- El repositorio tiene 0 descargas y 0 likes, y se publicó el 2026-12-29; no hay validación comunitaria.
- Los parámetros del Hub (56.376.690.560) superan los 35B nominales; la cuenta incluye proyector y embeddings, por lo que no debe leerse como "56B".

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/rariruluis/Qwen4-35B-A3B-Abliterated-JP-unsloth-dynamic-v3.5-UD-Q4_K_XL
- Shards GGUF: https://huggingface.co/rariruluis/Qwen4-35B-A3B-Abliterated-JP-unsloth-dynamic-v3.5-UD-Q4_K_XL/tree/main/UD-Q4_K_XL
- Proyector de visión: https://huggingface.co/rariruluis/Qwen4-35B-A3B-Abliterated-JP-unsloth-dynamic-v3.5-UD-Q4_K_XL/resolve/main/mmproj-F16.gguf
- Checksums: https://huggingface.co/rariruluis/Qwen4-35B-A3B-Abliterated-JP-unsloth-dynamic-v3.5-UD-Q4_K_XL/blob/main/SHA256SUMS
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/b068eeccbecff93347583944ec4d42bca763b8ce/UD-Q4_K_XL
- Parche de abliteración Huihui: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated-GGUF/tree/cd4a6a66a2fa23be677e1fca1a415361aa894ecb/patch-unsloth
- Método Aikimi (ajuste japonés): https://note.com/aikimi/n/n41d67a9760a5
- Fix PLE/NextN de 1CatRT: https://github.com/1CatAI/1CatRT/pull/2413
- Release de llama.cpp b13759: https://github.com/ggml-org/llama.cpp/releases/tag/b13759
