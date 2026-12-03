# njutbao3/Ornith-1.5-9B-uncensored-zh-en-mtp-GGUF

## Resumen

Ornith-1.5-9B-uncensored-zh-en-mtp-GGUF es una cuantización GGUF de la familia Ornith-1.5-9B, un modelo de lenguaje de aproximadamente 8.356 millones de parámetros derivado de Qwen3.5-9B (arquitectura híbrida de 32 capas con atención lineal Gated DeltaNet). El autor de esta versión es njutbao3, que parte de los pesos "uncensored/abliterated" de junafinity y del modelo base original de ornith-ai, y los reempaqueta específicamente para ejecutarse en una PlayStation 5 mediante el proyecto cobanov/PS5LM sobre llama.cpp con backend Vulkan (RADV NAVI21).

El objetivo declarado del autor es encajar el modelo en el reducido pool de memoria unificada de la PS5 (12,19 GiB disponibles). Para ello elimina las 333 matrices visuales, recorta el vocabulario de 248.320 a 145.664 tokens (conservando chino, inglés, código, símbolos matemáticos y fallback UTF-8) y recupera los 15 tensores MTP nativos que las conversiones comunitarias previas habían perdido, lo que permite activar decodificación especulativa (`draft-mtp`) sin modelo borrador externo.

La relevancia de esta ficha es doble: documenta un caso práctico de optimización extrema para hardware de consumo y sirve como referencia de despliegue de un modelo de 9B con contexto de hasta 256k tokens en un entorno con menos de 13 GiB de VRAM compartida. La licencia es Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido basado en Qwen3.5-9B: 32 capas con atención lineal Gated DeltaNet y capa de atención completa; incluye cabezas MTP (multi-token prediction) |
| Parámetros totales | 8.356.135.936 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 256k tokens (probado en 64k, 128k, 192k y 256k) |
| Tipos de cuantización | GGUF: `i1-Q5_K_M-outQ8` (output.weight en Q8_0), `i1-Q4_K_M`, `i1-Q4_K_S`; calibración con imatrix |
| Idiomas soportados | Chino (zh) e inglés (en); vocabulario recortado a estos dos idiomas más código y símbolos |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, requiere build b9180 o superior) |

Datos adicionales: el repositorio ocupa 16,2 GB; el vocabulario se redujo de 248.320 a 145.664 tokens; se eliminaron 333 tensores `model.visual.*`; no incluye `mmproj` (sin capacidades multimodales).

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Qwen3.5-9B: 32 capas que combinan atención lineal Gated DeltaNet con atención completa, e incluyen 15 tensores `mtp.*` para predicción multi-token. Esta versión GGUF no reentrena el modelo; parte de los pesos base de ornith-ai/Ornith-1.5-9B y de la variante abliterated de junafinity/Ornith-1.5-9B-uncensored. Sobre esos pesos el autor aplica cuatro transformaciones: eliminación de todos los tensores visuales, poda del vocabulario a 145.664 tokens, reinserción de los 15 tensores MTP nativos que se habían perdido en conversiones comunitarias previas, y calibración con `llama-imatrix` usando un corpus mixto de chino, inglés y código.

La innovación técnica principal es la combinación de decodificación especulativa nativa (`draft-mtp`) con muestreo n-grama (`ngram`), que en las pruebas del autor eleva la tasa de acierto del borrador hasta el 71-79 % y mejora la generación de 49,02 a 66,81 tok/s en el perfil `i1-Q5_K_M-outQ8`. El recorte de vocabulario reduce el ancho de banda de memoria del cálculo de logits de salida un 41,34 % y libera entre 550 y 700 MiB de VRAM. Además, el autor documenta el uso de `-ctxcp 4 -cram 448` para conservar hasta cuatro checkpoints del estado recurrente de Gated DeltaNet en memoria, lo que permite reutilizar prefijos largos (2.513 tokens reutilizados en el ejemplo de 3.000 tokens). No se dispone de información sobre el dataset de entrenamiento original, número de tokens, ni procesos de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno en chino e inglés.
- Generación de código (validado con C++17 en las pruebas del autor).
- Razonamiento en modo "deep thinking" (深度思考), con latencia y throughput medidos por el autor.
- Soporte de decodificación especulativa mediante cabezas MTP nativas.
- Reutilización de contexto largo: hasta 256k tokens con KV cache en `q4_0` o `q8_0` según el perfil.
- Modelo "uncensored/abliterated": los pesos derivan de una variante sin las restricciones de rechazo típicas del modelo alineado original.
- Capacidades multilingües limitadas a chino e inglés por el recorte de vocabulario.
- Sin capacidades de visión: los tensores visuales se eliminaron y no se incluye `mmproj`.
- No se documenta soporte de tool calling ni de function calling en la información disponible.

## Casos de uso

- Inferencia local en PlayStation 5: despliegue mediante PS5LM v0.11.0 sobre llama.cpp con Vulkan; el autor reporta 66,81 tok/s en chino y 62,18 tok/s en código con el perfil `i1-Q5_K_M-outQ8` a 128k de contexto, lo que lo hace viable para uso interactivo en consola.
- Asistente conversacional de contexto largo en hardware de consumo: con 128k-256k tokens de ventana y reutilización de prefijos vía `-ctxcp 4 -cram 448`, se puede mantener un system prompt extenso (por ejemplo, documentación de proyecto de 3.000 tokens) y responder preguntas sucesivas con latencias de primer token de 217,6 ms en reutilización y 1.374,6 ms al cambiar de pregunta.
- Generación de código en estaciones de trabajo modestas: los perfiles `i1-Q4_K_S` e `i1-Q4_K_M` alcanzan 80,13 y 66,44 tok/s respectivamente en generación de código a 64k, suficiente para autocompletado y generación de funciones en editores integrados vía llama.cpp.
- Procesamiento de documentación técnica bilingüe chino-inglés: el vocabulario recortado conserva ambos idiomas y símbolos de código, por lo que es adecuado para resumir y extraer información de manuales técnicos y repositorios.
- Investigación sobre cuantización y decodificación especulativa: el repositorio documenta de forma reproducible el impacto de imatrix, el recorte de vocabulario, las cabezas MTP y el ajuste de `-b/-ub`, lo que lo convierte en una referencia para estudiar optimizaciones de inferencia.
- Despliegue en entornos con VRAM muy limitada (menos de 13 GiB): el perfil `i1-Q4_K_S` deja 4,25 GiB libres a 64k con KV `q8_0`, lo que permite coexistir con otros procesos o servir en GPUs de gama media.
- Experimentación con modelos sin censura en investigación de alineación: la variante abliterated permite estudiar comportamientos sin rechazo, siempre con las cautelas éticas y legales correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones de rendimiento de inferencia en PS5 (CFI-1018A, PS5LM v0.11.0, RADV NAVI21, 12,19 GiB de pool, temperatura 0.0):

| Perfil | Contexto | KV | VRAM libre | TTFT (50 tok) | Chino (tok/s) | Código (tok/s) | Prefill 2.800 tok |
|---|---|---|---|---|---|---|---|
| i1-Q5_K_M-outQ8 | 64k | q8_0 | 3,09 GiB | 397,2 ms | 54,75 | 61,03 | 6.274,4 ms (446,73 tok/s) |
| i1-Q5_K_M-outQ8 | 128k | q8_0 | 1,52 GiB | 299,1 ms | 66,81 | 62,18 | 6.273,5 ms (446,80 tok/s) |
| i1-Q5_K_M-outQ8 | 192k | q4_0 | 1,94 GiB | 395,9 ms | 53,78 | 65,00 | 6.539,5 ms (428,63 tok/s) |
| i1-Q5_K_M-outQ8 | 256k | q4_0 | 0,99 GiB | 394,7 ms | 54,04 | 59,03 | 6.555,1 ms (427,61 tok/s) |
| i1-Q4_K_M | 128k | q8_0 | 2,40 GiB | 290,0 ms | 72,40 | 59,84 | 6.057,2 ms (462,59 tok/s) |
| i1-Q4_K_S | 64k | q8_0 | 4,25 GiB | 318,7 ms | 71,39 | 80,13 | 5.909,7 ms (474,14 tok/s) |
| i1-Q4_K_S | 128k | q8_0 | 2,68 GiB | 386,9 ms | 62,40 | 71,87 | 5.917,9 ms (473,48 tok/s) |

Detalle del perfil `i1-Q5_K_M-outQ8` a 128k: TTFT de 299,1 ms en chino, 350,1 ms en modo razonamiento y 331,3 ms en código; tasa de acierto del borrador MTP del 71,19 %, 73,81 % y 69,14 % respectivamente. Prefill de 715 tokens: 1.724,9 ms (414,52 tok/s). Prefill de 2.803 tokens: 6.273,5 ms (446,80 tok/s). Reutilización de prefijo de 3.000 tokens: TTFT de 217,6 ms con 3.042 tokens en caché; al cambiar de pregunta, 1.374,6 ms con 2.513 tokens reutilizados. En modo razonamiento, `i1-Q4_K_M` alcanza 73,86 tok/s con 79,01 % de acierto del borrador y `i1-Q4_K_S` 71,13 tok/s con 75,86 %. Tiempo de carga en frío desde SSD interno: 80,3 s (`i1-Q5_K_M-outQ8`), 69,8 s (`i1-Q4_K_M`) y 64,7 s (`i1-Q4_K_S`).

## Requisitos de hardware

- VRAM: el perfil `i1-Q5_K_M-outQ8` necesita aproximadamente 9,1 GiB a 64k con KV `q8_0` y unos 11,2 GiB a 256k con KV `q4_0` (calculado a partir del pool de 12,19 GiB y el espacio libre reportado). `i1-Q4_K_S` deja 4,25 GiB libres a 64k, por lo que ocupa unos 8 GiB.
- GPU validadas: PlayStation 5 (RADV NAVI21) mediante Vulkan. No se documentan pruebas en GPU de escritorio.
- GPU de consumo: por tamaño (8-11 GiB en uso), es viable en tarjetas con 12 GiB o más (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090). No hay mediciones publicadas en estas GPU.
- Despliegue: llama.cpp build b9180 o superior (backend Vulkan validado); PS5LM v0.11.0 para PS5. No se mencionan vLLM, TGI ni Ollama.
- Ajustes recomendados por el autor: `-b 2048 -ub 512 -ctxcp 4 -cram 448` con `draft-mtp` y `ngram`; a 192k con `q8_0` en `i1-Q5_K_M-outQ8` se agota la memoria (`std::bad_alloc`), por lo que hay que bajar a `q4_0` y `-b 1024 -ub 256`.
- Throughput: 54-80 tok/s en generación y 414-474 tok/s en prefill según perfil, medido en PS5.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Ornith-1.5-9B-uncensored-zh-en-mtp-GGUF (este) | 8,36B | 256k | zh, en | Apache-2.0 | GGUF | Vocabulario recortado, MTP nativo, sin visión, optimizado para PS5 |
| ornith-ai/Ornith-1.5-9B (base) | 8,36B | no disponible | no disponible | Apache-2.0 (según este repo) | safetensors | Incluye torre visual y vocabulario completo de 248.320 tokens |
| junafinity/Ornith-1.5-9B-uncensored | 8,36B | no disponible | no disponible | no disponible | safetensors | Variante abliterated; perdió los tensores MTP en la conversión |
| Qwen/Qwen3.5-9B (raíz) | ~9B | no disponible | multilingüe | Apache-2.0 | safetensors | Arquitectura original de 32 capas híbridas |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored/abliterated": los filtros de rechazo están atenuados o eliminados, lo que aumenta el riesgo de generar contenido dañino, ilegal o inexacto. Requiere moderación externa en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; el recorte de vocabulario y la cuantización pueden degradar la calidad respecto al modelo original.
- Idiomas limitados a chino e inglés: el vocabulario se podó a 145.664 tokens y se eliminaron los tokens de otras lenguas, por lo que el rendimiento en castellano u otros idiomas será deficiente.
- Sin visión: se eliminaron los 333 tensores visuales y no hay `mmproj`; no admite entrada de imágenes.
- Contexto efectivo: aunque soporta 256k, a partir de 192k en el perfil de mayor calidad hay que bajar el KV a `q4_0` y reducir el batch, con la consiguiente pérdida de precisión en la caché.
- Dependencia de llama.cpp b9180+: versiones anteriores no cargarán correctamente los tensores MTP ni el vocabulario recortado.
- Licencia Apache-2.0 permite uso comercial, pero la naturaleza abliterated puede incumplir políticas de proveedores de servicios o normativas sectoriales; la responsabilidad recae en el desplegador.
- Las mediciones de rendimiento son específicas de PS5 con RADV; no son extrapolables directamente a CUDA u otras GPU.
- Repositorio con muy poca tracción (514 descargas, 1 like) y creado recientemente; no hay validación independiente de la calidad del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/njutbao3/Ornith-1.5-9B-uncensored-zh-en-mtp-GGUF
- Modelo base original: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Variante uncensored: https://huggingface.co/junafinity/Ornith-1.5-9B-uncensored
- Modelo raíz: https://huggingface.co/Qwen/Qwen3.5-9B
- Proyecto PS5LM: https://github.com/cobanov/PS5LM
