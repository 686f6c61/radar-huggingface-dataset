# Vatigu/Hy4.1-flash-Unbound-v1.0-FULLMUL1-8bpw-dense-EXL3-3.5bpw-DFly2.1-Basalt

## Resumen
Hy4.1-flash-Unbound-v1.0 FULLMUL1-8bpw-dense-EXL3-3.5bpw-DFly2.1-Basalt es un pack de cuantización en un único archivo `.basalt` (130,61 GiB) para el motor basalt, construido por Vatigu a partir de `nokeepai/Hy4.1-flash-Unbound-v1.0`, una versión abliterada y sin censura del MoE multimodal `tencent/Hy4.1-flash`. El modelo subyacente combina 220B parámetros totales con 11,3B activos en un MoE de 41 capas y 512 expertos enrutados, más 63,5B de memoria Engram y un codificador visual SigLIP2; el pack añade además un borrador especulativo DFly2.1 (1,7 GB). La licencia es la de Tencent (`tencent-hy-license`), heredada del modelo raíz.

Este repositorio **no es una nueva abliteración**: la abliteración la realizó nokeep labs y aquí solo se repackean y cuantizan los pesos. Los expertos enrutados se almacenan en EXL3 mul1 a 3,5 bits por peso (tipo 167, blob de 3.115.008 bytes, 41 capas × 512 expertos) y 430 tensores densos en EXL3 mul1 8 bpw (idénticos byte a byte al pack hermano HYBRID). El resultado es el pack más pequeño y con menor huella cargada (68,16 GiB) de los dos publicados, a costa de un prefill algo más lento que la variante NVFP4. Su relevancia práctica es que permite ejecutar un modelo de 220B con multimodalidad y decodificación especulativa en una única GPU de 96 GB (RTX PRO 6000 Blackwell), con soporte de contexto de hasta 4M tokens mediante pool de KV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal con memoria Engram y visión SigLIP2 (41 capas, 512 expertos enrutados) |
| Parametros totales | 220B (modelo base, según la model card de nokeep labs) |
| Parametros activos | 11,3B (MoE) + 63,5B de Engram |
| Longitud de contexto | Hasta 4M tokens (pool de KV; kv nvfp4 ocupa 21,62 GiB, kv fp8 32,36 GiB) |
| Tipos de cuantizacion | EXL3 mul1 3,5 bpw (expertos enrutados), EXL3 mul1 8 bpw (densos), Q8_0 (contenedor denso), E4M3 (Engram), BF16 (cabeza `lm_head` y pesos stock) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | other / tencent-hy-license (enlace: LICENSE) |
| Formato de pesos | `.basalt` single-file pack (librería basalt); no se usó GGUF de llama.cpp |

## Arquitectura y entrenamiento
El modelo raíz `tencent/Hy4.1-flash` es un transformer MoE con 41 capas y 512 expertos enrutados, complementado por un módulo Engram de 63,5B parámetros almacenado en E4M3 nativo y un codificador de visión SigLIP2 para entrada image-text-to-text. El pack conserva intactos los pesos no cuantizados (embeddings, cabezas de atención K/V, compresores del indexer, `engram_kv`, normas F32 y router F32), mantiene `lm_head` en BF16 (el motor la convierte a Q8_0 al cargar) y añade un borrador especulativo DFly2.1 de 1.704.241.544 bytes para decodificación especulativa.

Los detalles de entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no se detallan en la información disponible. Respecto al proceso de este repositorio: los 430 tensores densos EXL3 8 bpw se copiaron byte a byte desde el checkpoint `/home/vatig/exl3-store/hy41-abl-exl3-35-8`; los expertos se extrajeron con `extract_experts_exl3.py` desde los shards safetensors (trellis sin cambios, tiles transpuestos a output-major, marcador mul1 `0x83dcd12d` verificado, cota fp16 máxima 37,7 < 65504) y se ensamblaron con `assemble_mul1_full_pack.py`. La verificación (`verify_fullmul1.json`) confirma layout v5 con 41 filas, tipos 167/167, 24 expertos / 72 matrices bit-identificadas al checkpoint EXL3 y NMSE medio frente al maestro BF16 del 1,07% (gate 1,107%, up 1,107%, down 0,989%, coseno mínimo 0,9923). El motor requiere los commits `e0ddfca7e` y `fe59c4431`.

## Capacidades
- Generación de texto, razonamiento (modo thinking, con etiquetas think), código, matemáticas y escritura creativa.
- Procesamiento de imagen junto a texto (pipeline image-text-to-text, visión SigLIP2).
- Tool calling / function calling y soporte de agentes y razonamiento multi-paso.
- Multilingüe limitado a inglés y chino.
- Modelo abliterado y sin censura (tags uncensored, abliterated, not-for-all-audiences, nsfw), orientado también a roleplay y conversación.
- Decodificación especulativa mediante el borrador DFly2.1 incluido en el pack.

## Casos de uso
- Asistentes de código en producción: el modelo admite tool calling y razonamiento multi-paso, por lo que puede integrarse en pipelines de CI/CD para revisión de parches, generación de tests y resolución de incidencias con contexto de repositorio largo.
- Atención al cliente automatizada en inglés o chino: el pool de KV de hasta 4M tokens permite mantener conversaciones multi-turno extensas sin reentrenar promps ni truncar historial.
- Análisis de documentos e imágenes: al ser image-text-to-text, puede extraer información de capturas, formularios o diagramas y responder preguntas sobre ellos en un mismo flujo conversacional.
- Investigación sobre seguridad y alineamiento: al ser una versión abliterada, sirve para auditar comportamientos sin rechazos de un MoE de 220B y comparar su degradación de capacidades frente al modelo original.
- Generación de contenido creativo y roleplay de nicho: el modelo está explícitamente orientado a escritura creativa sin restricciones de contenido, con contexto largo para mantener personajes y tramas.
- Despliegue en servidor único para razonamiento con memoria extensa: con 68,16 GiB cargados y prefill de 4356-5245 t/s en una RTX PRO 6000, es viable servir consultas de razonamiento y QA sobre corpus grandes sin infraestructura multinodo.
- Evaluación de cuantización EXL3: el pack y su JSON de verificación permiten medir fidelidad NMSE y rendimiento de EXL3 3,5 bpw frente a NVFP4 en el mismo hardware.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| HumanEval-164 (este pack FULL-MUL1) | No ejecutado, no se reclama resultado |
| HumanEval-164 (pack hermano HYBRID-MUL1dense-NVFP4) | 159/164 = 97,0% |
| Prefill 8k (kv nvfp4) | 4356 t/s |
| Prefill 32k (kv nvfp4) | 5245 t/s |
| Prefill 128k (kv nvfp4) | 5188 t/s |
| Prefill 8k / 32k / 128k (HYBRID, kv fp8) | 4800 / 6729 / 6608 t/s |
| NMSE frente a maestro BF16 (gate/up/down) | 1,107% / 1,107% / 0,989% |
| Coseno mínimo frente a maestro BF16 | 0,9923 |

Mediciones realizadas en una única máquina con una RTX PRO 6000 Blackwell de 96 GB, protocolo temp 1.0, max 512 y primera pasada de prefill. No hay otros benchmarks (MMLU, GSM8K, etc.) publicados en la información disponible.

## Requisitos de hardware
- VRAM cargada: 68,16 GiB (67,8 GiB en cuda0 + 0,4 GiB en RAM), según medición del autor.
- Tamaño de archivo: 140.243.024.556 bytes (130,61 GiB); repo de 140,2 GB en Hugging Face.
- GPU recomendada: RTX PRO 6000 Blackwell 96 GB (única configuración medida); se requiere una GPU con al menos ~70 GiB libres de VRAM.
- No cabe en GPU consumer (RTX 4090 de 24 GB ni similares), ni en configuraciones de 48 GB.
- Despliegue: motor basalt (commits `e0ddfca7e` + `fe59c4431`) con librería `basalt`; no se espera compatibilidad directa con vLLM, llama.cpp, Ollama o TGI, ya que el pack no usa GGUF de llama.cpp y está empaquetado en el formato propietario `.basalt`.
- Throughput medido: prefill 4356 t/s (8k), 5245 t/s (32k) y 5188 t/s (128k) con KV en nvfp4; la latencia de generación no se proporciona (la decodificación especulativa DFly2.1 está incluida, pero sin cifras de tokens/s en la información disponible).
- Memoria de KV: con pool de 4M tokens, 21,62 GiB en nvfp4 frente a 32,36 GiB en fp8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (FULLMUL1, EXL3 3,5 bpw) | 220B totales / 11,3B activos + 63,5B Engram | Hasta 4M (pool KV) | Prefill 4356-5245 t/s; HumanEval no ejecutado; NMSE 1,07% | tencent-hy-license (other) | 103 descargas, 1 like; archivo 130,61 GiB, cargado 68,16 GiB |
| Pack hermano HYBRID-MUL1dense-NVFP4 | Mismos parámetros | Hasta 4M | Prefill 4800-6729 t/s; HumanEval-164 97,0% | tencent-hy-license | Archivo 147,55 GiB, cargado 85,1 GiB |
| Modelo base `nokeepai/Hy4.1-flash-Unbound-v1.0` (BF16) | Mismos parámetros | No disponible | No disponible | tencent-hy-license | Disponible en Hugging Face, sin cuantizar |
| `tencent/Hy4.1-flash` (original) | Mismos parámetros | No disponible | No disponible | tencent-hy-license | Disponible en Hugging Face |

## Limitaciones y advertencias
- Al ser una versión abliterada y "uncensored", elimina las salvaguardas del modelo original; puede generar contenido NSFW, ofensivo o inseguro y no es apta para productos orientados al público general sin filtros adicionales.
- Riesgo de alucinación estándar en un MoE de 220B; no hay benchmarks de fiabilidad publicados para este pack.
- Idiomas limitados a inglés y chino: no está entrenado ni evaluado en castellano, por lo que su rendimiento en ese idioma es incierto.
- La licencia `tencent-hy-license` es "other": es necesario revisar el enlace LICENSE antes de cualquier uso comercial; el autor no otorga permisos adicionales.
- El pack solo funciona con el motor basalt y requiere commits concretos (`e0ddfca7e` + `fe59c4431`); no se usó GGUF y no hay rutas de despliegue alternativas en la información disponible.
- La cuantización EXL3 3,5 bpw introduce un error NMSE medio del 1,07% y coseno mínimo de 0,9923, por lo que tareas sensibles a precisión pueden degradarse.
- `lm_head` permanece en BF16 en el contenedor denso; una cabeza mul1 requeriría cambios en el motor y en el borrador DFly2.1.
- Las mediciones de rendimiento proceden de una única máquina y no han sido replicadas de forma independiente; HumanEval no se ejecutó en este pack.
- Se excluyen del pack los scripts de construcción (solo se referencian por ruta), de modo que la reproducibilidad completa depende de herramientas no publicadas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Vatigu/Hy4.1-flash-Unbound-v1.0-FULLMUL1-8bpw-dense-EXL3-3.5bpw-DFly2.1-Basalt
- Modelo base abliterado (nokeepai): https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0
- Modelo original (Tencent): https://huggingface.co/tencent/Hy4.1-flash
- Pack hermano HYBRID-MUL1dense-NVFP4: https://huggingface.co/Vatigu/Hy4.1-flash-Unbound-v1.0-HYBRID-MUL1dense-NVFP4-Basalt
- nokeep labs: https://nokeep.ai
- Licencia: enlace LICENSE en el repositorio-archivo indicado por la model card
