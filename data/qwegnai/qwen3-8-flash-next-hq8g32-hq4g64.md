# qwegnai/Qwen3.8-Flash-Next-hq8g32-hq4g64

## Resumen
Qwen3.8-Flash-Next-hq8g32-hq4g64 es un paquete de pesos cuantizados del modelo Qwen/Qwen3.8-Flash-Next publicado por el usuario qwegnai para el motor de inferencia Qwegn (v0.57.0 o superior), un runtime en Swift y Metal 4 orientado a Apple Silicon. El modelo base es un híbrido MoE de 48 capas con 128,80 B de parámetros en el backbone, 512 expertos (10 enrutados y 1 compartido activos), 12 capas de atención dispersa Query-Aware (QSA) y 36 capas Gated-DeltaNet (GDN), además de un tower de visión y una cabeza MTP-3.

La relevancia de este paquete radica en que consolida una cuantización mixta Tile16 (HQ4A8_G64 para los expertos MoE y las proyecciones densas, HQ8A8_G64 para capas seleccionadas por sensibilidad Hessiana/KL, y BF16 para embeddings, routers, normas y torre de visión) junto con una tabla PLE de n-gramas de 4 gramos cuantizada a 2 bits mediante e-means esférico. El resultado ocupa 97,05 GiB en disco y cabe íntegramente en la memoria unificada de un Mac de 128 GB, con una ventana nativa de 262.144 tokens verificada hasta 1.048.576 tokens.

El paquete no es un checkpoint en safetensors, GGUF ni MLX: usa contenedores propios QWP1 y QNGRAM v3, lo que condiciona por completo su despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 12 capas QSA + 36 capas GDN, 4 ramas Hyper-Connection, PLE de 4 gramos, cabeza MTP-3, torre de visión |
| Parametros totales | 128,80 B en el backbone `.qwp` (1.527 tensores) mas 320.001.536 filas de PLE por 160 columnas |
| Parametros activos | 10 expertos enrutados + 1 compartido por token (sobre 512 expertos totales) |
| Longitud de contexto | 262.144 tokens nativos; verificado hasta 1.048.576 tokens con QSA/LSA nativo (`model.qlsa` incluido) |
| Tipos de cuantizacion | Mixta Tile16: HQ4A8_G64 (95,66%, 4,50 bpw), HQ8A8_G64 (1,42%, 8,50 bpw), HQ_G64/HQ_G32 (2,02%), BF16 (0,90%); PLE en QNGRAM v3 VQ2_G32 (2 bits, 90 B/fila) |
| Idiomas soportados | No disponible en la informacion proporcionada (heredados del modelo base Qwen3.8-Flash-Next) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | Contenedores propios QWP1 (`model.qwp`, 69,92 GiB) + QNGRAM v3 (`ngram.bin`, 27,13 GiB); no compatible con safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento
El modelo base Qwen3.8-Flash-Next es un transformer híbrido MoE de 48 capas que alterna 12 capas de atención dispersa Query-Aware (QSA) con 36 capas Gated-DeltaNet (GDN), un diseño de atención lineal recurrente. Incorpora 512 expertos por capa (10 enrutados y 1 compartido activos), conexiones Hyper-Connection de cuatro ramas y una tabla Per-Layer Embedding (PLE) de n-gramas de 4 gramos con 320.001.536 filas de 160 dimensiones. Se completa con una cabeza MTP-3 para decodificación especulativa y un tower de visión. No consta en la información disponible el número de tokens de entrenamiento ni la composición del dataset ni si se aplicaron RLHF o DPO sobre el modelo base.

Sobre esa base, este paquete aplica la cuantización Tile16_IntNAX de Qwegn (disposición `16 x G64` con rotación Walsh-Hadamard de 32 puntos sobre activaciones, eliminando los tensores `q4g` heredados). Los expertos MoE y las proyecciones densas usan HQ4A8_G64; las capas seleccionadas por análisis de sensibilidad Hessiano/KL (top-20 capas GDN en `in_proj_qkvz` y `out_proj`, las capas Hyper-Connection `hc.down` y `hc.up`, las proyecciones del experto compartido y planos sensibles de atención) usan HQ8A8_G64. Los embeddings, la torre de visión, las normas y los routers quedan en BF16. La tabla PLE se cuantiza con un códec esférico de 2 bits (`VQ2_G32`, 90 B por fila).

## Capacidades
- Generación de texto conversacional y de base (pipeline `text-generation`).
- Razonamiento en contexto largo con ventana nativa de 262.144 tokens, ampliable a 1.048.576 tokens con QSA/LSA nativo.
- Procesamiento multimodal de entrada a través del tower de visión incluido en BF16 (desactivable con `--no-load-vision`).
- Decodificación especulativa mediante cabeza MTP-3 y el paquete complementario Qwen3.8-Flash-Next-DFlash2-QWP_8, con hasta 193,7 tok/s en predicción.
- Capacidades agénticas evaluadas con `llmprobe --full`: 77 de 88 casos superados (87,5%).
- Uso de tool calling y razonamiento multi-paso: heredado del modelo base; no se detalla de forma explícita en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Despliegue local en Apple Silicon de gama alta: el paquete cabe íntegro en la memoria unificada de un Mac de 128 GB (97,05 GiB) con 114,2 tok/s de decodificación sostenida, lo que permite ejecutar un modelo MoE de 128,80 B sin servidores GPU dedicados.
- Análisis de documentos extensos: la ventana de 262.144 tokens nativos (1.048.576 verificados con QSA/LSA) permite pasar contratos, informes o expedientes completos sin troceado, con recuperación verificada de 3 de 3 passkeys verbatim en 12K.
- Asistente conversacional de contexto largo: la tabla PLE de 4 gramos externa y la gestión de KV en q4 permiten mantener conversaciones multi-turno de decenas de miles de tokens con escalado estable (132,2-148,2 tok/s entre 8,2K y 65,5K tokens).
- Generación de código y matemáticas asistida por decodificación especulativa: con DFlash 2 se mide 178,2-184,4 tok/s en código y 177,1 tok/s en matemáticas en servidor emparejado, útil para autocompletado y agentes de edición.
- Flujos agénticos de varios pasos: el 87,5% (77/88) en la evaluación agéntica de `llmprobe` lo hace adecuado para tareas de planificación y ejecución de herramientas en local, aunque con margen de mejora frente a modelos dedicados.
- Investigación sobre cuantización: la comparación directa frente a QAT-QWP_4 con KL de 0,01539 frente a 0,04309 y 95,81% de coincidencia top-1 con BF16 lo convierte en una referencia reproducible para estudiar el impacto de esquemas mixtos HQ4A8/HQ8A8.
- Escenarios con memoria restringida: el modo `--stream-ngrams` libera 28,5 GiB de RAM al transmitir la tabla PLE desde NVMe, permitiendo ejecutar el modelo en máquinas con menos memoria a costa de latencia.

## Benchmarks y rendimiento

Mediciones de `llmprobe --full` en Apple M5 Max (Mac17,6, 128 GB de memoria unificada, GPU Apple10 de 40 núcleos, macOS 26.2+), con `--kv-mode q4 --no-stream-ngrams --mtp-backend dflash2 --mtp-drafts 7`:

| Metrica | Este paquete (Tile16 mixto) | QAT-QWP_4 heredado |
|---|---|---|
| KL de la capa 48 frente a BF16 (13.743 tokens) | 0,01539 (2,80x menor) | 0,04309 |
| Top-1 / Top-5 frente a BF16 | 95,81% / 99,97% | 92,37% / 99,90% |
| Conformidad `llmprobe --full` | 291/291 (100%) | 291/291 (100%) |
| Capacidad y fidelidad | 100% strong; 100% (36/36) | 100% strong; 100% (36/36) |
| Agéntico | 77/88 (87,5%) | 75/88 (85,2%) |
| Decodificación sostenida | 114,2 tok/s (114,2 a 117,0) | 105,3 tok/s (105,3 a 108,3) |
| Prefill (10,4K / sin ver) | 2.219,7 / 2.304,0 tok/s | 2.045,2 / 2.154,2 tok/s |
| Escalado de contexto (8,2K / 16,3K / 32,9K / 65,5K) | 136,7 / 138,2 / 132,2 / 148,2 tok/s | 113,3 / 106,4 / 107,3 / 132,1 tok/s |
| DFlash 2 predecible / novedoso | 193,7 / 89,8 tok/s (2,16x) | 161,2 / 87,1 tok/s (1,85x) |
| Servidor emparejado DFlash 2 (codigo / matematicas / pred) | 178,2-184,4 / 177,1 / 239,4 tok/s | 146,3 / 154,6 / 201,9 tok/s |
| Recuperacion 3-Needle Passkey en 12K | 3/3 verbatim (100%) | 3/3 verbatim (100%) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- Memoria: 97,05 GiB de disco y de carga completa (69,92 GiB de `model.qwp` más 27,13 GiB de `ngram.bin`). Requiere un Mac con al menos 128 GB de memoria unificada para la ejecución 100% residente en GPU.
- Modo de bajo consumo: `--stream-ngrams --no-load-vision --evict-prefill-scratch always` reduce el uso en 28,5 GiB al transmitir la tabla PLE desde NVMe, a costa de latencia adicional.
- GPU: diseñado y medido exclusivamente sobre Apple M5 Max (GPU Apple10 NAX de 40 núcleos). No soporta A100, H100 ni RTX 4090 al no ejecutarse sobre CUDA.
- Cabe en GPU de consumo: sí, en el sentido de Apple Silicon de gama alta; no cabe en GPUs consumer NVIDIA por falta de runtime compatible.
- Despliegue: motor Qwegn v0.57.0 o superior (https://github.com/qwegnai/qwegn). No es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato QWP1/QNGRAM v3.
- Rendimiento: 114,2 tok/s de decodificación sostenida y 2.304 tok/s de prefill; con DFlash 2, 193,7 tok/s predecibles y 89,8 tok/s en tokens novedosos.
- Requiere el paquete opcional Qwen3.8-Flash-Next-DFlash2-QWP_8 para explotar la decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Runtime | Licencia |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-hq8g32-hq4g64 (este) | 128,80 B backbone + PLE | 262.144 (1M verificado) | QWP1 + QNGRAM v3 | Qwegn (Apple Silicon) | Apache-2.0 |
| Qwen3.8-Flash-Next-QWP-Mixed (`Tile16`) | 128,80 B backbone + PLE | 262.144 (1M verificado) | QWP1 + QNGRAM v3 | Qwegn (Apple Silicon) | Apache-2.0 |
| Qwen3.8-Flash-Next-QAT-QWP_4 | No disponible | No disponible | QWP1 | Qwegn (Apple Silicon) | No disponible |
| Qwen/Qwen3.8-Flash-Next (base) | No disponible | No disponible | safetensors (presumible) | Cualquiera compatible con el base | Apache-2.0 |

La única comparación cuantitativa disponible es frente a QAT-QWP_4: este paquete mejora el KL en 2,80 veces, la coincidencia top-1 en 3,44 puntos porcentuales y el rendimiento en decodificación en un 8,5%. La relación con Qwen3.8-Flash-Next-QWP-Mixed no se detalla en la información disponible más allá de compartir el sufijo `hq8g32-hq4g64` en la identificación del repositorio.

## Limitaciones y advertencias
- Dependencia exclusiva de Qwegn v0.57.0 o superior: el formato QWP1 y QNGRAM v3 no es legible por safetensors, GGUF, MLX, vLLM, llama.cpp ni Ollama.
- Plataforma: solo Apple Silicon con Metal 4; no hay soporte CUDA, ROCm ni CPU documentado.
- Requisitos de memoria altos: 97,05 GiB en el modo residente; el modo `--stream-ngrams` mitiga la memoria pero aumenta la latencia.
- Licencia Apache-2.0, permisiva para uso comercial, pero heredada del modelo base; conviene verificar las condiciones del upstream Qwen/Qwen3.8-Flash-Next en el commit 7ecef55a2e549814c62143fcf8b5be457695e3b9.
- Fidelidad imperfecta: la coincidencia top-1 frente a BF16 es del 95,81%, lo que implica un 4,19% de divergencias en la predicción de la capa 48.
- Riesgo de alucinación: no hay evaluación específica ni datos de sesgo en la información disponible; debe asumirse el riesgo habitual del modelo base.
- Idiomas soportados no documentados en esta ficha; la cobertura depende íntegramente del modelo base.
- Evaluación agéntica imperfecta: 77 de 88 casos (87,5%), con 11 fallos, por lo que no es recomendable como agente autónomo sin supervisión.
- El modo de bajo consumo desactiva la torre de visión y expulsa el scratch de prefill, perdiendo capacidades multimodales.
- Los benchmarks disponibles son propios del autor (llmprobe) y no incluyen suites estándar como MMLU o HumanEval, lo que limita la comparación externa.

## Enlaces
- Repositorio del paquete: https://huggingface.co/qwegnai/Qwen3.8-Flash-Next-hq8g32-hq4g64
- Motor Qwegn: https://github.com/qwegnai/qwegn
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Paquete de draft DFlash 2: https://huggingface.co/qwegnai/Qwen3.8-Flash-Next-DFlash2-QWP_8
- Paquete QWP-Mixed de referencia: https://huggingface.co/qwegnai/Qwen3.8-Flash-Next-QWP-Mixed
- Imagen ilustrativa del repositorio: https://huggingface.co/qwegnai/Qwen3.8-Flash-Next-hq8g32-hq4g64/blob/main/media/qwegn_model_flash_next.png
