# wolframko/Kordon-0.6B-Full

## Resumen

Kordon-0.6B-Full es un detector de datos personales (PII) y secretos en texto, desarrollado por Roman Khomutov (Winvestor) y Artem Parshin (DSTU), y publicado bajo el usuario wolframko. Se trata de un ajuste completo (full fine-tuning) de 12 capas bidireccionales sobre la arquitectura Qwen3.5 Hybrid —concretamente 6 bloques GatedDeltaNet y 6 bloques GQA, con 239,3 millones de parametros no asociados a embeddings— seguido de una capa CRF lineal BIOES para etiquetado de secuencias. El modelo resuelve la tarea de token-classification sobre 18 clases de PII y 73 etiquetas BIOES, y se distribuye como destilacion 1:1 de un ensemble profesor de 9B con tres arquitecturas (`Kordon-3Ens`).

Su relevancia actual radica en que combina precision alta con un despliegue extremadamente ligero: en GPU BF16 calibrado alcanza un 97,70 % de Macro AnyF1 y 94,38 % de StrictF1, mientras que en CPU sin VRAM (modo AVX2 con cuantizacion `Q8_G128`, 480 MiB) mantiene un 97,28 % de Macro AnyF1 con una caida de solo 0,42 puntos. En la variante Q4 (366 MiB) procesa un documento en 22,3 ms con 32 hilos y alcanza 2.023 tok/s en 20 nucleos Broadwell, lo que lo situa como un candidato realista para filtrado de privacidad en produccion sin GPU. El soporte de idiomas se limita a ruso e ingles, y la licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 Hybrid bidireccional de 12 capas (6 GatedDeltaNet + 6 GQA) + CRF lineal BIOES |
| Parametros totales | 239,3 M de parametros no-embedding (tamano de checkpoint BF16: 942 MB) |
| Parametros activos | No aplica (no es MoE; aunque la familia incluye un modelo MoE separado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, `Q8_G128` (480 MiB), `Q4_G128` (366 MiB) en formato `.pplxbin` para CPU AVX2 |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repositorio de 1,9 GB) y `.pplxbin` para inferencia CPU |

## Arquitectura y entrenamiento

El modelo parte de `perplexity-ai/pplx-embed-v2-late-0.6b` (MIT), un backbone de 0,6B con arquitectura hibrida Qwen3.5 que combina capas GatedDeltaNet —un mecanismo de atencion lineal con estado recurrente— y capas GQA (Grouped Query Attention) clásicas. Sobre esa base se aplica un ajuste completo bidireccional de las 12 capas y se acopla una cabeza CRF lineal BIOES de 73 etiquetas, lo que permite decodificacion estructurada de secuencias con fusion O(T·L) para el calculo de la funcion de perdida y la inferencia. El autor reporta que la cabeza CRF y el ajuste completo requieren calibracion posterior: en modo BF16 sin calibrar el modelo da 96,22 % de Macro AnyF1 con 1,38 % de FPR, mientras que en modo calibrado sube a 97,70 %.

El entrenamiento combina destilacion 1:1 desde un ensemble profesor de tres arquitecturas de 9B (`Kordon-Teacher-9B`, `Kordon-Teacher-BGE` y un tercer componente con pesos 0,45/0,30/...), sobre el corpus bilingue `wolframko/Kordon-Corpus-159K` (167.230 documentos en Parquet, 18 clases de PII, 73 etiquetas BIOES, protocolo strict de 0 fugas). Ademas de la destilacion, el autor menciona tecnicas de GRPO a nivel de documento (aplicadas en la variante MoE de la familia) y kernels AVX2 optimizados para hardware de CPU. Destaca el comportamiento frente a cuantizacion: el ajuste completo sufre una caida de 2,63 pp bajo cuantizacion 4-bit ingenua (95,07 % frente a 97,70 %), por lo que el autor recomienda `Q8_G128` o el modelo hermano `Kordon-Probe-12M` para despliegue Q4 en produccion.

## Capacidades

- Token-classification para deteccion de PII: 18 clases (nombres, direcciones, identificadores, telefonos y similares) y 73 etiquetas BIOES.
- Deteccion de secretos: credenciales, claves de API y cadenas con entropia sospechosa; el informe reporta 98,6 % / 0,0 % de FPR en el conjunto eGemma Secrets.
- Reconocimiento de entidades nombradas (NER) bilingue ruso-ingles.
- Clasificacion a nivel de token, sin generacion de texto: el modelo no es conversacional ni sigue instrucciones.
- Soporte de guardrails de privacidad como paso previo a pipelines de almacenamiento o moderacion.
- Modo CPU sin VRAM con cuantizacion `Q8_G128` (97,28 % de Macro AnyF1) y `Q4_G128` (366 MiB, maxima velocidad).
- Calibracion disponible: dos configuraciones de umbral (raw y calibrated) para equilibrar precision y FPR.
- No soporta tool calling, function calling, agentes, vision ni audio (la tarea es exclusivamente de etiquetado de secuencias).

## Casos de uso

- **Desanonimizacion previa al envio a modelos externos**: antes de pasar texto de usuarios a un LLM de terceros, Kordon-0.6B-Full etiqueta tokens con 73 etiquetas BIOES y permite enmascarar o sustituir nombres, direcciones, telefonos e identificadores. La precision del 97,7 % y el bajo FPR (1,38 % en modo raw) son adecuados para filtros de guardrails en tiempo real.
- **Filtrado de secretos en repositorios y logs**: el modelo detecta credenciales y claves con 98,6 % de F1 y 0,0 % de falsos positivos en el conjunto eGemma Secrets, por lo que se puede integrar como pre-commit hook o en un pipeline de CI/CD que bloquee commits o enmascare logs antes de almacenarlos.
- **Cumplimiento RGPD en atencion al cliente**: en transcripciones o tickets con texto en ruso o ingles, el modelo se ejecuta sin GPU (480 MiB Q8, 22,3 ms por documento en 32 hilos), lo que permite anonimizar en el momento de la ingesta sin coste de inferencia. La ventana de contexto no esta documentada, así que debe validarse con documentos largos antes de produccion.
- **Deteccion de PII en grandes volumenes de documentos**: con 2.023 tok/s en 20 nucleos Broadwell, el modelo puede procesar millones de documentos en un cluster CPU exclusivamente, sin necesidad de reservar GPU, algo critico para migraciones de datos historicos.
- **Procesamiento en entornos con aislamiento de red o sin GPU**: el despliegue AVX2 con `.pplxbin` no requiere CUDA; encaja en servidores on-premise con CPU x86-64 y AVX2, habituales en banca o administracion publica.
- **Preprocesamiento de datasets de entrenamiento**: como sistema de etiquetado masivo para anotar o depurar corpus bilingues ruso/ingles, sirve para generar o limpiar conjuntos tipo Kordon-Corpus-159K.
- **Segunda pasada de guardrails combinada con reglas**: al ser un modelo de clasificacion de tokens, se puede encadenar con expresiones regulares y diccionarios para reducir falsos positivos en entidades de baja frecuencia.

## Benchmarks y rendimiento

| Precision / modo | Huella | CastelStudio RU (F1 / FPR / ??) | eGemma Secrets | Hivetrace | RedMadRobot | Macro AnyF1 |
|---|---:|---|---|---|---|---:|
| BF16 GPU (raw) | 942 MB | 99,0 / 8,2 / 0,0 | 98,6 / 2,8 / 0,0 | 95,9 / 8,6 / 0,3 | 91,4 / 16,9 / 5,2 | 96,22 % (FPR 1,38 %) |
| BF16 GPU (calibrado) | 942 MB | 99,7 / 0,5 / 5,0 | 98,6 / 2,1 / 0,0 | 97,6 / 4,0 / 1,6 | 94,9 / 6,1 / 8,6 | 97,70 % (Strict 94,38 %) |
| `Q8_G128` CPU (`KordonCPU`) | 480 MiB | 99,7 / 0,5 / 5,0 | 98,6 / 2,1 / 0,0 | 97,5 / 4,1 / 1,6 | 93,3 / 11,1 / 11,7 | 97,28 % (−0,42 pp) |
| `Q4_G128` CPU (`KordonCPU`) | 366 MiB | 98,1 / 11,4 / 12,5 | 98,3 / 2,8 / 0,0 | 94,8 / 9,8 / 2,9 | 89,1 / 22,3 / 11,3 | 95,07 % (−2,63 pp) |

Nota: las tres cifras por celda corresponden a la notacion del autor (precisión/recall u otras metricas por conjunto); la model card no detalla la definicion de cada columna, por lo que deben interpretarse como el informe literal del autor. No se han publicado resultados de MMLU, HumanEval ni GSM8K porque el modelo no realiza esas tareas.

Latencia medida por el autor en CPU: 22,3 ms por documento a 32 hilos, 31,9 ms a 64 hilos y 63,3 ms a 128 hilos en el modo Q4; 2.023 tok/s en 20 nucleos Broadwell.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 1 GB (checkpoint de 942 MB mas estado de la cabeza CRF y overhead de ejecucion). En Q8 y Q4 el modelo se ejecuta en CPU sin VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria para BF16 (RTX 3060, RTX 4090, A10, L4, A100, H100). No se han publicado recomendaciones especificas por modelo de GPU.
- Cabe holgadamente en GPU consumer: si, en cualquier GPU con 2 GB o mas de VRAM. Para despliegue sin GPU, funciona con CPU x86-64 con AVX2 (requisito explicito, no funciona sin instrucciones AVX2).
- Opciones de despliegue: formato `.pplxbin` con el runtime propietario KordonCPU que acompaña al repositorio para AVX2; pesos Safetensors para cargar con `transformers`/`tokenizers` en GPU. No hay confirmacion de soporte en vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 22,3 ms por documento a 32 hilos en Q4, 2.023 tok/s en 20 nucleos Broadwell. No hay cifras publicadas de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Arquitectura / rol | Huella | Macro AnyF1 | Modo de servicio | Licencia |
|---|---|---:|---:|---|---|
| Kordon-0.6B-Full | FT completo 12 capas Qwen3.5 Hybrid + CRF | 239 M act. / 480 MiB Q8 / 366 MiB Q4 | 97,70 % BF16 / 97,28 % Q8 | GPU o CPU AVX2 | Apache-2.0 |
| Kordon-Probe-12M | `pplx-0.6b` congelado + BiGRU 2 capas + CRF | 12,5 MB cabeza / 372 MiB Q4 | 97,80 % BF16 / 97,55 % Q4 | GPU compartida o CPU sin VRAM | Apache-2.0 |
| Kordon-MoE-GRPO | MoE disperso de 50M activos + GRPO a nivel de documento | 1.016 MiB Q4_0 | 97,03 % solo / 97,10 % hibrido | CPU sin VRAM | Apache-2.0 |
| Kordon-Teacher-9B | `pplx-9b` con LoRA r=64 + CRF | 307 MB adaptador | 97,73 % | Profesor (GPU) | Apache-2.0 |
| Kordon-Shared128 | Cabeza BiGRU+CRF sobre embedding congelado de 128 dimensiones L2 | 3,9 MB | 96,83 % (0.6B) / 95,80 % (9B zero-shot) | Cabeza compartida entre escalas | Apache-2.0 |

Comparativa con detectores PII genericos (Presidio, GLiNER u otros) no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre ruso e ingles; el uso en otros idiomas no esta soportado y los resultados no son extrapolables.
- Longitud de contexto no documentada: en documentos largos puede requerir fragmentacion manual y hay riesgo de perder entidades en los cortes.
- El modo raw presenta hasta 16,9 % de FPR en el conjunto RedMadRobot; es imprescindible calibrar los umbrales o usar el modo calibrated para entornos con alto volumen.
- El ajuste completo es sensible a la cuantizacion: Q4 cae 2,63 pp (95,07 %) y degrada notablemente en RedMadRobot (89,1 / 22,3 / 11,3). Para produccion en 4 bits el autor recomienda `Kordon-Probe-12M`.
- Al ser un clasificador de secuencias, no genera texto ni razona; no puede usarse para tareas de conversacion, agentes ni tool calling.
- Riesgo de alucinacion entendido como falsos positivos y falsos negativos sobre entidades poco frecuentes; el modelo fue entrenado con 18 clases concretas, por lo que PII fuera de ese catalogo no se detectaran correctamente.
- Restricciones de licencia: Apache-2.0 no es copyleft pero obliga a conservar `LICENSE` y `NOTICE` en redistribuciones (seccion 4(d)), y a citar a los autores en trabajos derivados.
- En produccion conviene combinarlo con reglas deterministicas y una revision humana para entidades de baja confianza.
- Requiere CPU con AVX2 para el modo offline; no hay soporte confirmado con optimizadores como llama.cpp o vLLM.
- No se dispone de informacion sobre sesgos demograficos, linguisticos o rendimiento en dominios distintos a los cuatro conjuntos de evaluacion publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wolframko/Kordon-0.6B-Full
- Coleccion Kordon: https://huggingface.co/collections/wolframko/kordon-6b1957975888c954eca76f64
- Modelo hermano Kordon-Probe-12M: https://huggingface.co/wolframko/Kordon-Probe-12M
- Articulo tecnico (PDF): https://huggingface.co/wolframko/Kordon-Probe-12M/blob/main/paper/kordon_paper.pdf
- Dataset Kordon-Corpus-159K: https://huggingface.co/datasets/wolframko/Kordon-Corpus-159K
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b
- Autor principal: https://huggingface.co/wolframko
- Coorganizacion: https://winvestor.ru/
- Coorganizacion: https://huggingface.co/apararti
