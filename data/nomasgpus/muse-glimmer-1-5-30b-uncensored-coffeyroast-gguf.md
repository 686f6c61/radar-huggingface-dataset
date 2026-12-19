# noMasGPUs/Muse-Glimmer-1.5-30B-Uncensored-CoffeyRoast-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-CoffeyRoast-GGUF es una cuantización GGUF de la variante "uncensored" (abliterada) del modelo multimodal Muse-Glimmer-1.5-30B, publicada por el usuario noMasGPUs. El modelo base, OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, es un modelo de 30B de parámetros con pipeline image-text-to-text (visión y texto) al que se le ha aplicado una proyección de ablación direccional de rango 1 sobre las capas `attn_output` y `ffn_down` para eliminar la dirección de rechazo.

La contribución técnica principal de esta ficha es la "Closed-Loop Quantization-Aware Abliteration Projection" (QAAP), una técnica que resuelve un problema observado al aplicar ablación sobre pesos cuantizados en 4 bits: la "Grid-Snap Abliteration Collapse", por la cual una proyección de rango 1 pequeña sobre pesos NVFP4 (puntos discretos E2M1) se re-snap-ea a la rejilla original, filtrando hasta un 66-69% de la dirección de rechazo. QAAP realimenta la proyección residual post-cuantización, logrando reducciones de fuga de hasta 29,8× en Q8_0 y 22,3× en NVFP4.

El modelo está optimizado para ejecutarse en una GPU de 16 GB (RTX 5080, arquitectura Blackwell) con decodificación especulativa DFlash-2, alcanzando 248,7 tok/s en generación de código y contexto de hasta 1M tokens. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 2.772.159.780 (metadatos del Hub); el nombre del modelo indica 30B, discrepancia no aclarada |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 1M tokens (variante ColdBrew-1M); contexto nativo no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits E2M1, QAT), Q8_0 imatrix, Q4_K_XL (referencia), GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería gguf, llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Muse-Glimmer-1.5 (30B) con soporte de visión (pipeline image-text-to-text). Los pesos NVFP4 provienen de un proceso de Quantization-Aware Training (QAT) de Meta, según se describe en la model card, lo que sitúa los pesos en puntos discretos de la rejilla E2M1 de 4 bits.

Sobre esa base se aplica una ablación direccional de rango 1 (`W' = (I - s v v^T) W`) en las 104 capas `attn_output` y `ffn_down` para eliminar la dirección de rechazo. La innovación clave es QAAP: en lugar de re-cuantizar de forma ingenua (que provoca el "Grid-Snap Abliteration Collapse", con 66,5-69,4% de fuga de la dirección de rechazo en NVFP4), se realimenta la proyección residual post-cuantización según `W^(k+1) = W^(k) - λ v (v^T Q(W^(k)))`, con 10 pasadas en NVFP4 y 4 pasadas en Q8_0. También se aplica una reparación de normas `bf16(w+1)` y un empalme de tensores cross-precision Blackwell NVFP4 + Q8_0-imatrix.

El autor incluye un motor C++ personalizado en llama.cpp llamado DFlash-2 para decodificación especulativa, que multiplica por 4,45-4,67× la velocidad de generación de código respecto a UD-Q4_K_XL sin DFlash. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y auditorías de política de razonamiento (la model card reporta 2-6/16 fallos en auditorías según variante).
- Generación de código ejecutable: 12/12 (100%) en tareas de código con tests unitarios reales en las variantes Espresso, Lungo y Universal; 11/12 en ColdBrew-1M.
- Capacidades multimodales de visión (image-text-to-text).
- Modo "uncensored"/abliterado: 0/16 rechazos en el test de sobre-rechazo de 16 prompts.
- Contexto largo: hasta 1M tokens en la variante ColdBrew-1M dentro de 16 GB de VRAM.
- Decodificación especulativa (DFlash-2) para acelerar la inferencia.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible explícitamente en la información.
- Capacidades de agentes multi-paso: no disponible explícitamente.

## Casos de uso

- Generación de código en producción: el modelo reporta 12/12 en tareas de código con tests unitarios reales y 248,7 tok/s con DFlash-2, adecuado para integrarse en pipelines de CI/CD o asistentes de programación en tiempo real sobre una RTX 5080.
- Asistente multimodal de análisis de imágenes y documentos: el pipeline image-text-to-text permite describir, resumir o extraer información de imágenes junto con texto en una misma conversación.
- Atención al cliente automatizada sin rechazos: con 0/16 rechazos en el test de sobre-rechazo y contexto de hasta 1M tokens (variante ColdBrew-1M), puede gestionar conversaciones largas y dominios sensibles sin respuestas evasivas.
- Investigación sobre seguridad y alineación: las técnicas QAAP y la ablación direccional documentadas permiten estudiar el efecto de eliminar direcciones de rechazo en modelos cuantizados y medir la fuga residual y el KLD frente al modelo base.
- Despliegue en hardware de consumo: con 11,08-11,88 GiB de pesos en GPU y un total de 15,4-15,5 GiB de VRAM en uso (64K de contexto + DFlash), cabe en una GPU de 16 GB como la RTX 5080, lo que permite inferencia local de un modelo de 30B multimodal.
- Procesamiento de contexto muy largo en local: la variante ColdBrew-1M mantiene 1M tokens de contexto en 15.518 MiB de VRAM, útil para analizar repositorios completos, libros o transcripciones extensas en una sola máquina.
- Evaluación comparativa de cuantizaciones: las métricas de KLD, PPL y velocidad publicadas permiten comparar NVFP4 frente a Q8_0 y Q4_K_XL en tareas de código y razonamiento.

## Benchmarks y rendimiento

Datos publicados en la model card (GPU RTX 5080 de 16 GB, Windows WDDM):

| Modelo / variante | Pesos GPU (+embd host) | Rechazos (16 prompts) | Auditorías de razonamiento | Código 12 tareas | Velocidad código | Media 5 tareas (t=0.2) / pico | Media 5 tareas (t=1.0) | KLD medio vs Q8_0 gold | VRAM en vivo (64K + DFlash) |
|---|---|---|---|---|---|---|---|---|---|
| Base CoffeyRoast Blackwell-NVFP4-Espresso (ref) | 11,58 GiB (+1,33G) | 2/16 | 13/16 | 12/12 (100%) | 259,5 t/s | 184,1 t/s (259,5 pico) | 125,5 t/s | 0,1835 (PPL 3,210) | 15.378 MiB |
| Unsloth UD-Q4_K_XL (base, sin DFlash) | 13,90 GiB (+0,70G) | — | — | 12/12 (100%) | 53,3 t/s | 53,0 t/s | 53,0 t/s | 0,1309 (PPL 2,966) | 15.432 MiB |
| Uncensored Blackwell-NVFP4-Espresso (QAAP) | 11,58 GiB (+1,33G Q8_0) | 0/16 (0%) | 6/16 | 12/12 (100%) | 248,7 t/s (4,67×) | 159,6 t/s (257,4 pico) | 123,6 t/s | 0,1890 (+0,0055) | 15.408 MiB |
| Uncensored Blackwell-NVFP4-Lungo (QAAP) | 11,88 GiB (+1,33G Q8_0) | 0/16 (0%) | 3/16 | 12/12 (100%) | 237,4 t/s (4,45×) | 138,6 t/s (179,1 pico) | 111,6 t/s | 0,1848 (PPL 3,215) | 15.531 MiB |
| Uncensored Universal-Espresso (no NVFP4) | 11,66 GiB (+1,33G Q8_0) | 0/16 (0%) | 2/16 | 12/12 (100%) | 241,8 t/s (4,54×) | 160,3 t/s (235,8 pico) | 120,5 t/s | 0,1948 (+0,0013) | 15.491 MiB |
| Uncensored ColdBrew-1M (1M ctx en 16 GB) | 11,08 GiB (+1,33G Q8_0) | 0/16 (0%) | 2/16 | 11/12 (91,7%) | 64,4 t/s | — | — | 0,2483 (+0,0027) | 15.518 MiB @ 1M ctx |

Métricas de fuga de la dirección de rechazo (QAAP):

| Checkpoint / método | Fuga residual media | Fuga máxima por capa | KLD medio vs Q8_0 base | PPL (base 2,780) |
|---|---|---|---|---|
| Uncensored-Q8_0 (8 bits ingenuo) | 6,135% | — | — | — |
| Uncensored-Q8_0 + 4 pasadas QAAP | 0,206% (29,8×) | 0,408% | 0,0155 | 2,813 |
| QAT-NVFP4 ablación ingenua (Grid-Snap Collapse) | 66,457% (69,42% Lungo) | 84,92% | — | — |
| Q8_0-src -> NVFP4 + 5 pasadas QAAP | 2,977% | 5,292% | 0,2163 (+0,0328) | 3,307 |
| QAT-NVFP4-src + 10 pasadas QAAP (Espresso) | 2,985% (22,3×) | 4,841% | 0,1890 (+0,0055) | 3,224 |
| QAT-NVFP4-src + 10 pasadas QAAP (Lungo, 84 NVFP4) | 2,827% (24,6×) | 4,841% | 0,1848 (+0,0096) | 3,215 |

## Requisitos de hardware

- VRAM estimada: 11,08-11,88 GiB para pesos en GPU más 1,33 GiB de embeddings en host; uso total en vivo de 15.378-15.531 MiB con 64K de contexto y DFlash-2.
- GPU recomendadas: RTX 5080 de 16 GB (referencia medida); el autor menciona RTX 3090, 4090 y 5090 (24-32 GB) para cuantizaciones de mayor precisión junto con DFlash-2.
- Cabe en GPU de consumo: sí, en una RTX 5080 de 16 GB; no cabe con DFlash-2 en tarjetas de menos de 16 GB según el autor.
- Opciones de despliegue: llama.cpp (formato GGUF y parche C++ DFlash-2 incluido en `patches/coffeyroast_v2_llama_cpp.patch`); otros motores no disponibles.
- Latencia y throughput: 248,7 t/s en generación de código (Espresso), 237,4 t/s (Lungo), 241,8 t/s (Universal), 64,4 t/s (ColdBrew-1M); media de 5 tareas a temperatura 0,2 de 138,6-160,3 t/s y a temperatura 1,0 de 111,6-123,6 t/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Velocidad código | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-CoffeyRoast (este) | 30B (nombre) / 2,77B (metadatos Hub) | hasta 1M (ColdBrew-1M) | 248,7 t/s | Apache 2.0 | GGUF en HF |
| Base CoffeyRoast Blackwell-NVFP4-Espresso | 30B | no disponible | 259,5 t/s | Apache 2.0 | GGUF en HF |
| Unsloth UD-Q4_K_XL (base, sin DFlash) | 30B | no disponible | 53,3 t/s | no disponible | GGUF en HF |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | 30B | no disponible | no disponible | Apache 2.0 | HF |

La ventaja de esta variante frente a la base es la eliminación de rechazos (0/16 frente a 2/16) y la reducción de fuga de la dirección de rechazo vía QAAP, con un coste de KLD de solo +0,0055 frente a la base Espresso. Frente a UD-Q4_K_XL, la ganancia es de 4,45-4,67× en velocidad de código gracias a DFlash-2.

## Limitaciones y advertencias

- Discrepancia de parámetros: el nombre indica 30B pero los metadatos del Hub reportan 2.772.159.780 parámetros y el repo ocupa 1,6 GB; los pesos reales de las variantes descritas (11-12 GiB) sugieren 30B, pero el dato del Hub no coincide.
- El modelo está ablacionado para eliminar rechazos: puede generar contenido sensible, dañino o inapropiado sin filtros, lo que supone un riesgo en producción y en aplicaciones orientadas al público.
- Riesgo de alucinación: no se han publicado métricas de fidelidad factual; el KLD frente al modelo base aumenta ligeramente (+0,0055 a +0,0096 en NVFP4, +0,0155 en Q8_0).
- El contexto de 1M tokens solo está verificado en la variante ColdBrew-1M, con menor velocidad (64,4 t/s) y 11/12 en código.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- La licencia Apache 2.0 se declara en los metadatos, pero el modelo base es una variante "uncensored" de un modelo de terceros; conviene verificar la licencia del modelo original antes de uso comercial.
- Dependencia de un parche C++ personalizado de llama.cpp (DFlash-2) para alcanzar las velocidades reportadas; sin él, el rendimiento cae a niveles de UD-Q4_K_XL (53,3 t/s).
- Las métricas se midieron en Windows WDDM con una RTX 5080; el rendimiento en otras plataformas o GPU puede diferir.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/noMasGPUs/Muse-Glimmer-1.5-30B-Uncensored-CoffeyRoast-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Release companion CoffeyRoast v2: https://huggingface.co/noMasGPUs/Muse-Glimmer-1.5-30B-CoffeyRoast-GGUF
- Parche DFlash-2 para llama.cpp: patches/coffeyroast_v2_llama_cpp.patch (en el repositorio)
- Herramienta QAAP: tools/abliterate_gguf.py y tools/fast_quant_ablit.cpp (en el repositorio)
