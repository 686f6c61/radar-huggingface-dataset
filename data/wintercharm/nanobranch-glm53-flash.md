# WinterCharm/nanobranch-glm53-flash

## Resumen

NanoBranch v0.1.0 para GLM-5.3-Flash es un paquete de decodificacion especulativa ("pack") desarrollado por WinterCharm (Fouzan Alam) que implementa un predictor de ramas a nivel de token, denominado Token-Primitive Branch Predictor (TPBP), para el modelo base zai-org/GLM-5.3-Flash. No es un modelo de lenguaje en si: es un artefacto de 11,34 MiB que propone tokens candidatos para acelerar la decodificacion sin alterar la salida del modelo objetivo.

El pack se apoya en dos estructuras: un DAWG canonico de BPE minimizado (2,58 MiB, reduccion de 344.491 a 75.209 nodos, factor 4,58x) y un BP-DAG en formato NBD1 v2 (11,34 MiB, 124.032 portales, 312.400 nodos, 29.876 compartidos y 3.077 uniones canalizadas). Todo se mapea en memoria en CPU (L2/SLC), con una latencia de consulta de 2,54 microsegundos en p50 y 3,17 microsegundos en p95 sobre un Apple M5 Max, sin consumir VRAM ni ancho de banda de GPU.

Su relevancia radica en que ofrece decodificacion especulativa matematicamente sin perdidas (100,000 % identica bit a bit en modo greedy y rechazo exacto de masa puntual en muestreo) con un coste de memoria minimo, y en que se integra con llama.cpp, TensorFold, mlx-vlm y Exo/mlx-lm. Incluye verificacion de seguridad de vocabulario mediante 16 centinelas FNV-1a, todos verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pack de prediccion de ramas (TPBP: DAWG de BPE + BP-DAG NBD1 v2) para un modelo objetivo Hibrido KDA + MLA/DSA MoE (320B/18B) con native_mtp=True |
| Parametros totales | No aplica al pack (0 parametros de red neuronal); el modelo objetivo GLM-5.3-Flash declara 320B |
| Parametros activos | No aplica al pack; el modelo objetivo declara 18B activos (MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica (artefacto de prediccion, no pesos); funciona con cuantizaciones del modelo objetivo, incluidos quants sin MTP |
| Idiomas soportados | No disponibles (el corpus de entrenamiento incluye prosa en EN, FR, DE, ES, IT, PT y ZH, mas codigo y SQL/JSON) |
| Licencia | Apache-2.0 (incluye concesion de patentes de la seccion 3 y retaliacion defensiva) |
| Formato de pesos | No aplica; formatos del pack: `.nbdag` (NBD1 v2) y `.dawg.npz` |
| Tamano del pack | 11,34 MiB (BP-DAG) + 2,58 MiB (DAWG); repositorio HF de 0,0 GB |
| Vocabulario objetivo | 154.856 tokens (154.820 base + 36 especiales); tokenizer `hf_tokenizer_json` (gpt2_bytelevel) |
| IDs de tokens think | (154841, 154842) |
| Huella del tokenizer | sha256: 19e773648cb4e65de8660ea6365e10acca112d42a854923df93db4a6f333a82d |
| Centroles NBD1 | 16/16 verificados (FNV-1a) |
| Latencia de consulta | 2,54 us p50 y 3,17 us p95 (C, Apple M5 Max) |
| Memoria adicional en GPU | 0 (mmap en CPU L2/SLC, ~11,34 MiB) |
| Libreria | nanobranch |
| Modelo base | zai-org/GLM-5.3-Flash |

## Arquitectura y entrenamiento

El pack no contiene una red neuronal, sino dos estructuras de datos compiladas a partir de un corpus: (1) un DAWG canonico de BPE minimizado que reduce 344.491 nodos a 75.209 (factor 4,58x, 2,58 MiB) manteniendo una biyeccion de 5161/5161, y (2) un BP-DAG en NBD1 v2 con 124.032 portales, 312.400 nodos, 29.876 nodos compartidos y 3.077 uniones canalizadas (11,34 MiB). Los portales se clasifican en P_LEX3, P_HYB_MID, P_HYB_LEFT y P_LEX2, cada uno con precision de primer paso y aceptacion media por acierto distintas. El diseno se denomina Token-Primitive Branch Predictor (TPBP) y busca anticipar continuaciones a nivel de token antes de que el modelo objetivo ejecute su paso autoregresivo, de forma analoga a un predictor de ramas en microarquitectura.

El corpus de compilacion, con 0 % de fuga estricta (0 coincidencias de 12-gramas entre train y held-out), suma 29.420.002 tokens: 25.126.061 de entrenamiento y 4.293.941 de validacion. Procede de 111.431.689 caracteres y 34.945 documentos de datos publicos: biblioteca estandar de CPython (PSF), 27 repositorios OSS permisivos en GitHub (entre ellos flask, fastapi, pydantic, pytest, mlx, llama.cpp, TensorFold, tokio, vite, svelte, OpenAPI-Specification y mlx-lm), 7 datasets publicos de HF (s1K-1.1, Bespoke-Stratos-17k, hermes_reasoning_tool_use, hermes-function-calling-v1, NuminaMath-CoT shard 0, synthetic_text_to_sql y finance-alpaca), clasicos de Project Gutenberg en EN/FR/DE/ES/IT/PT/ZH y extractos de Wikipedia CC-BY-SA. No se usan plantillas sinteticas ni datos privados.

Mecanica de decodificacion: el pack propone tokens candidatos que se encadenan delante del MTP nativo del modelo o se usan sobre cuantizaciones sin MTP. La verificacion se delega al modelo objetivo, lo que garantiza perdida nula en greedy y rechazo de masa puntual exacto en muestreo. Los 16 centinelas FNV-1a rechazan tokenizers no coincidentes antes de proponer candidatos.

Metricas de validacion en held-out (0 % de solapamiento): hit = 5,63 %, s1_prec = 66,9 %, acc/hit = 1,03, acc/100 = 5,81, wake_prec = 86,1 %. Desglose por portal: P_LEX3 con 6.832 aciertos (67,7 % de precision, 1,10 aceptados por acierto), P_HYB_MID con 814 (50,2 %, 0,75), P_HYB_LEFT con 1.092 (61,7 %, 0,93) y P_LEX2 con 2.473 (72,6 %, 0,99).

## Capacidades

- Decodificacion especulativa sin perdidas para GLM-5.3-Flash: sugerencia de tokens candidatos con verificacion exacta por parte del modelo objetivo.
- Predictor de ramas a nivel de token (TPBP) con portales lexicos y hibridos (P_LEX3, P_HYB_MID, P_HYB_LEFT, P_LEX2).
- Funciona encadenado delante del MTP nativo (`native_mtp=True`) o como sustituto en quants sin MTP.
- Verificacion automatica de seguridad de vocabulario mediante 16 centinelas FNV-1a antes de proponer candidatos.
- Ejecucion con huella nula en GPU: mmap en CPU L2/SLC, sin VRAM adicional ni ancho de banda de GPU.
- Integraciones con llama.cpp (compilacion con `-DLLAMA_NANOBRANCH=ON`), TensorFold (`-Dnanobranch=true`, con `propose()` lineal y `proposeTree()` de 2 ramas), mlx-vlm y Exo/mlx-lm.
- Soporte de dos formatos de artefacto: `.nbdag` (BPDAG NBD1 v2) y `.dawg.npz` (DAWG de BPE).
- No es un modelo generativo: no tiene capacidades propias de chat, vision, audio ni razonamiento; contribuye unicamente a la eficiencia de la decodificacion del modelo base.

## Casos de uso

- Servicio de inference de GLM-5.3-Flash en llama.cpp: compilar con `-DLLAMA_NANOBRANCH=ON` y pasar `--spec-type nanobranch,ngram-mod --model-draft ./packs/nanobranch-glm53-flash.nbdag` para sumar especulacion con un sobrecoste de 11,34 MiB en CPU y sin restar VRAM al modelo, lo que permite ejecutar quants sin MTP a mayor velocidad.
- Despliegue local en Apple Silicon: el pack esta optimizado para MLX (mencionado en integraciones mlx-vlm y Exo/mlx-lm) y su latencia de 2,54 us p50 encaja en bucles de generacion sobre chips de la serie M, incluido el M5 Max sobre el que se midio.
- Cuantizaciones sin MTP: cuando MTP ha sido eliminado del quant para reducir tamano, el pack actua como draft sustituto gracias a su corpus centrado en codigo y tool calling (hermes_reasoning_tool_use, hermes-function-calling-v1).
- Pipelines de generacion de codigo y SQL: el corpus incluye CPython stdlib, 27 repositorios OSS y datasets de text-to-SQL (synthetic_text_to_sql), por lo que los portales lexicos tienden a acertar continuaciones de codigo y consultas SQL con mayor precision (P_LEX2 y P_LEX3 superan el 67 % de precision de primer paso).
- Razonamiento y matematicas en CoT: con datos de NuminaMath-CoT y Bespoke-Stratos-17k en el entrenamiento, el pack propone continuaciones en cadenas de razonamiento y LaTeX, reduciendo pasos de verificacion en el modelo objetivo.
- Encadenamiento con MTP en produccion con TGI o vLLM: el pack se puede usar delante del MTP nativo del modelo en entornos que ya sirven GLM-5.3-Flash, sin modificar la arquitectura del servidor, ya que la verificacion la hace el modelo objetivo.
- Evaluacion y benchmark de decodificacion especulativa: sirve como referencia reproducible para medir hit rate, precision de primer paso y aceptacion por acierto en condiciones controladas (0 % de fuga de 12-gramas), gracias a las metricas publicadas en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para el modelo objetivo GLM-5.3-Flash (MMLU, HumanEval, GSM8K u otros). Si se han publicado metricas internas de validacion del pack, que se recogen a continuacion:

| Metrica | Valor |
|---|---|
| Hit rate en held-out (0 % overlap) | 5,63 % |
| Precision de primer paso (s1_prec) | 66,9 % |
| Aceptacion por acierto (acc/hit) | 1,03 |
| Aceptacion por 100 tokens (acc/100) | 5,81 |
| Precision de activacion (wake_prec) | 86,1 % |
| Latencia de consulta C (p50) | 2,54 us |
| Latencia de consulta C (p95) | 3,17 us |

| Portal | Aciertos | Precision primer paso | Aceptados/acierto |
|---|---:|---:|---:|
| P_LEX3 | 6.832 | 67,7 % | 1,10 |
| P_HYB_MID | 814 | 50,2 % | 0,75 |
| P_HYB_LEFT | 1.092 | 61,7 % | 0,93 |
| P_LEX2 | 2.473 | 72,6 % | 0,99 |

## Requisitos de hardware

- VRAM adicional en GPU: 0 MiB; el BP-DAG se mapea en memoria de CPU (L2/SLC) con un tamano de 11,34 MiB y el DAWG ocupa 2,58 MiB.
- Requisitos de CPU: soporte de mmap eficiente; el autor reporta 2,54 us p50 y 3,17 us p95 de consulta en C sobre Apple M5 Max.
- GPU recomendadas: no disponibles especificamente para el pack (al no usar GPU); el modelo objetivo GLM-5.3-Flash, con 320B totales y 18B activos, requiere despliegues de gama alta (A100/H100 o multi-GPU) para cuantizaciones grandes, dato no disponible en la informacion proporcionada.
- Consumer GPU: no cabe por el modelo base; el pack en si no anade requisitos, por lo que la viabilidad viene determinada por el quant del modelo objetivo (no disponible).
- Opciones de despliegue confirmadas: llama.cpp (`-DLLAMA_NANOBRANCH=ON`), TensorFold (`-Dnanobranch=true`, con `propose()` y `proposeTree()`), mlx-vlm, Exo/mlx-lm y uso en Python via `nanobranch` (`NanoBranchBPDAG.open_mmap`, `NanoBranchPredictor`, `download_pack`).
- Descarga: CLI con `hf download WinterCharm/nanobranch-glm53-flash nanobranch-glm53-flash.nbdag --local-dir ./packs`, y verificacion de integridad contra `SHA256SUMS.txt`.
- Latencia y throughput: el pack declara 2,54 us p50 / 3,17 us p95 de consulta; no se publican cifras de throughput de generacion (tokens/s) en la informacion disponible.

## Comparativa con modelos similares

No hay datos publicados para comparar el pack frente a alternativas equivalentes en prestaciones (por ejemplo, drafters n-gram, EAGLE o variantes de MTP). Tabla con lo disponible:

| Aspecto | NanoBranch GLM-5.3-Flash | Draft n-gram de llama.cpp (`ngram-mod`) | MTP nativo del modelo base | No disponible |
|---|---|---|---|---|
| Parametros | 0 (pack de datos) | 0 (estadistica) | Redes auxiliares del MTP | — |
| Contexto | No aplica | No aplica | No disponible | — |
| Memoria | 11,34 MiB + 2,58 MiB en CPU | No disponible | Integrada en el modelo | — |
| Perdida | 100 % sin perdidas (greedy) | Sin perdidas (verificado por modelo) | Sin perdidas (verificado por modelo) | — |
| Licencia | Apache-2.0 | MIT (llama.cpp) | No disponible | — |
| Estado | 0 descargas, 0 likes; creado 2026-12-30 | Ampliamente desplegado | Depende del quant | — |

Nota: llama.cpp se cita como referencia tecnica de integracion (se usa con `--spec-type nanobranch,ngram-mod`); la comparativa de rendimiento frente a otras tecnicas de especulacion no esta cuantificada en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera, razona ni responde por si mismo; depende de GLM-5.3-Flash y de su tokenizer exacto.
- Requiere coincidencia exacta de tokenizer (sha256 publicado y 16 centinelas FNV-1a); un tokenizer distinto invalida la propuesta de candidatos y estos se rechazan.
- Metrica de cobertura baja: hit rate de 5,63 % en held-out; solo propone continuacion en una fraccion pequena de posiciones, aunque cuando lo hace la precision de primer paso es del 66,9 %.
- Aceptacion media por acierto de 1,03 tokens, muy por debajo de los 3-5 habituales de drafters neuronales; el beneficio estimado en throughput no se publica.
- La latencia reportada es sobre Apple M5 Max con implementacion en C; el rendimiento en x86, ARM convencional o con mmap lento no esta medido en la informacion disponible.
- Corpus de entrenamiento concentrado en codigo (CPython, repositorios OSS) y en siete datasets de razonamiento/SQL/finanzas; el dominio generalista y las lenguas distintas de las listadas tienen cobertura no especificada (idiomas oficialmente no disponibles).
- Recien publicado: 0 descargas y 0 likes en el momento de la consulta; la madurez del ecosistema (issues, soporte de plataformas) no esta documentada.
- Verificacion de integridad obligatoria: la model card pide contrastar los archivos descargados con `SHA256SUMS.txt`; no se han publicado firmas adicionales.
- Licencia Apache-2.0 con seccion 3 de concesion de patentes y clausula de retaliacion defensiva; el uso comercial esta permitido siempre que se cumplan las condiciones (aviso de licencia y NOTICE).
- No se publican benchmarks end-to-end del modelo objetivo ni del pack en tareas de calidad (MMLU, HumanEval, GSM8K); hay que medir el rendimiento real en el entorno de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WinterCharm/nanobranch-glm53-flash
- Modelo base GLM-5.3-Flash: https://huggingface.co/zai-org/GLM-5.3-Flash
- Repositorio de codigo de NanoBranch: https://github.com/wintercharm/nanobranch
- Integracion para llama.cpp: https://github.com/wintercharm/nanobranch/tree/main/integrations/llama.cpp
- Integracion para TensorFold: https://github.com/wintercharm/nanobranch/tree/main/integrations/tensorfold
- Pack hermano Qwen3.8-Flash-Next / Qwen4: https://huggingface.co/WinterCharm/nanobranch-qwen38-qwen4
- Pack hermano DeepSeek-V4.1-Flash-1214: https://huggingface.co/WinterCharm/nanobranch-deepseek-v4.1-flash-1214
- Pack hermano Mistral 5 Nano / Mistral 5 Flash: https://huggingface.co/WinterCharm/nanobranch-mistral5
- Datasets publicos citados: simplescaling/s1K-1.1, bespokelabs/Bespoke-Stratos-17k, interstellarninja/hermes_reasoning_tool_use, NousResearch/hermes-function-calling-v1, AI-MO/NuminaMath-CoT, gretelai/synthetic_text_to_sql, gbharti/finance-alpaca (disponibles en https://huggingface.co/datasets)
- Citacion: https://github.com/wintercharm/nanobranch/blob/main/CITATION.cff
