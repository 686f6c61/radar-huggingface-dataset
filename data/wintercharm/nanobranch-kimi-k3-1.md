# WinterCharm/nanobranch-kimi-k3.1

## Resumen

NanoBranch v0.1.0 — Kimi K3.1 es un paquete de predicción de ramas a nivel de token (Token-Primitive Branch Predictor, TPBP) en formato `NBD1` v2, acompanado de un DAWG BPE canonico minimizado, disenado para acelerar la decodificacion especulativa de `moonshotai/Kimi-K3.1-Pro` y `moonshotai/Kimi-K3`. Lo desarrolla el autor WinterCharm y se publica bajo licencia Apache 2.0 en Hugging Face.

No es un modelo de lenguaje en si: no contiene pesos de red neuronal. Es un artefacto auxiliar de 11,34 MiB que se mapea en memoria desde CPU (L2/SLC) y que propone tokens candidatos sin consumir VRAM ni ancho de banda de GPU. Su propuesta es una decodificacion especulativa matematicamente sin perdida (100,000 % identica en modo greedy y rechazo exacto de masa puntual en muestreo), con una latencia de consulta de 2,50 µs p50 medida en un Apple M5 Max.

Es relevante porque ataca el cuello de botella de memoria de la decodificacion autoregresiva en modelos MoE de contexto muy largo (la arquitectura objetivo declara 93 capas, 896 expertos con top-16 y 1M de contexto) sin anadir coste de memoria en GPU, integrándose con `llama.cpp`, TensorFold, `mlx-vlm` y Exo/`mlx-lm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal: predictor de ramas a nivel de token (TPBP) con BP-DAG `NBD1` v2 y DAWG BPE canonico minimizado. Modelo objetivo: híbrido KDA + AttnRes MoE (93 capas, 896 expertos top-16, contexto 1M) |
| Parametros totales | No disponible (el paquete no contiene pesos; 304.485 nodos y 126.632 portales en el BP-DAG, 80.915 nodos en el DAWG) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible para el paquete; el modelo objetivo declara 1M de tokens |
| Tipos de cuantizacion | No aplica (el paquete es un indice comprimido sin pesos; no se publican cuantizaciones del drafter) |
| Idiomas soportados | No disponibles de forma explicita en la ficha del paquete; el corpus incluye prosa multilingue (EN, FR, DE, ES, IT, PT, ZH) y Wikipedia |
| Licencia | Apache 2.0 (incluye concesion de patentes de la seccion 3 y represalia defensiva) |
| Formato de pesos | No aplica; formatos del paquete: `nanobranch-kimi-k3.1.nbdag` (`NBD1` v2, 11,34 MiB) y `nanobranch-kimi-k3.1.dawg.npz` (2,80 MiB) |

Datos adicionales de verificacion: tokenizador objetivo en formato `tiktoken_model` (`raw_bytes`) con `sha256` b6c497a7469b33ced9c38afb1ad6e47f03f5e5dc05f15930799210ec050c5103, vocabulario de 163.840 tokens (163.584 base + 256 especiales), IDs de token de razonamiento `(-1, -1)`, 16/16 centinelas FNV-1a `NBD1` verificados. Tamano del repositorio: 0,0 GB segun la ficha.

## Arquitectura y entrenamiento

El paquete se compone de dos planos. El plano 1 es un DAWG BPE canonico minimizado que reduce de 383.731 a 80.915 nodos (factor 4,74x, 2,80 MiB) con biyeccion 5112/5112 verificada. El plano 2 es un `NBD1` v2 (BP-DAG) de 11,34 MiB con 126.632 portales, 304.485 nodos, 30.520 compartidos y 2.809 uniones con tuberia. Los portales se clasifican en `P_LEX3`, `P_HYB_MID`, `P_HYB_LEFT` y `P_LEX2`, cada uno con su propia precision de primer paso.

No hay entrenamiento en el sentido habitual (no se optimizan pesos neuronales): el indice se compila a partir de un corpus publico de 29.510.609 tokens (25.195.213 de entrenamiento y 4.315.396 de retencion, con 0 coincidencias de 12-gramas), extraido de 111.431.689 caracteres y 34.945 documentos. La composicion incluye CPython stdlib, 27 repositorios OSS permisivos (flask, requests, fastapi, pydantic, pytest, httpx, rich, mlx, llama.cpp, TensorFold, vite, svelte, etc.), siete conjuntos de datos abiertos de SQL/JSON/matematicas/finanzas/razonamiento (s1K-1.1, Bespoke-Stratos-17k, hermes_reasoning_tool_use, hermes-function-calling-v1, NuminaMath-CoT, synthetic_text_to_sql, finance-alpaca) y prosa de Project Gutenberg y Wikipedia.

En retencion con 0 % de solapamiento, las metricas declaradas son hit = 5,81 %, precision de primer paso = 66,2 %, aceptados por impacto = 1,01, aceptados por cada 100 tokens = 5,89 y precision de activacion = 87,2 %. El modelo objetivo declara `native_mtp=False`, es decir, sin capas MTP nativas; el paquete usa etiquetas XTML de razonamiento multi-token en lugar de IDs especiales convencionales.

## Capacidades

- Prediccion especulativa de tokens a nivel de vocabulario completo (163.840 tokens) mediante grafos de decision en CPU.
- Decodificacion sin perdida: 100,000 % de coincidencia bit a bit en decodificacion greedy y rechazo exacto de masa puntual en decodificacion con muestreo.
- Verificacion automatica de vocabulario: los 16 centinelas FNV-1a `NBD1` rechazan tokenizadores incompatibles antes de iniciar el borrador.
- Consumo nulo de VRAM y de ancho de banda de GPU: residencia en CPU L2/SLC mediante `mmap` (aproximadamente 11,34 MiB).
- Propuesta lineal (`propose()`) y propuesta en arbol de dos ramas (`proposeTree()`) en la integracion con TensorFold.
- Integraciones de referencia con `llama.cpp` (`--spec-type nanobranch,ngram-mod`), TensorFold, `mlx-vlm`, Exo y `mlx-lm`.
- Latencia de consulta: 2,50 µs p50 y 3,00 µs p95 medidos en un Apple M5 Max.
- No incorpora capacidades de generacion, vision, audio ni tool calling propias: su funcion es unicamente acelerar la decodificacion del modelo objetivo.

## Casos de uso

- Aceleracion de inferencia local de Kimi K3/K3.1-Pro en Apple Silicon: el paquete se mapea desde CPU y se integra con `mlx-lm` y `mlx-vlm`, de modo que la decodificacion especulativa aprovecha el borrador sin restar memoria unificada al modelo principal.
- Servidores de alto rendimiento con cuantizacion agresiva: en despliegues MoE con top-16, el coste dominante es la lectura de expertos; un drafter de 11,34 MiB en CPU aporta aceptados adicionales sin competir por el ancho de banda de HBM.
- Generacion de codigo en produccion: el corpus esta cargado de CPython, FastAPI, pydantic, pytest, vite y svelte, por lo que los candidatos son utiles en pipelines de autocompletado y revision de codigo autoalojados.
- Texto a SQL y llamadas a herramientas: el indice se compilo sobre `synthetic_text_to_sql`, `hermes-function-calling-v1` y OpenAPI, lo que permite acelerar salidas estructuradas JSON/SQL en agentes.
- Razonamiento con etiquetas de razonamiento: el paquete soporta las etiquetas XTML multi-token del modelo objetivo, acelerando la fase de razonamiento donde las salidas son mas repetitivas y predecibles.
- Despliegue en nodos con VRAM muy ajustada: al ser un artefacto aparte sin pesos, puede anadirse a un despliegue `llama.cpp` existente con la opcion `--spec-type nanobranch,ngram-mod` sin cambiar el modelo servido.
- Entornos de investigacion sobre decodificacion especulativa: el formato abierto (`NBD1` v2) y el codigo de referencia permiten estudiar el compromiso entre precision del borrador y aceptados por paso con datos de retencion medibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible: el paquete no es un modelo generativo y no se evaluan tareas de conocimiento.

Metricas propias del mecanismo de especulacion publicadas por el autor (retencion con 0 % de solapamiento):

| Metrica | Valor |
|---|---|
| Tamano del corpus | 29.510.609 tokens (25.195.213 train + 4.315.396 held-out) |
| Coincidencias de 12-gramas | 0 |
| Tasa de impacto (hit) | 5,81 % |
| Precision de primer paso | 66,2 % |
| Aceptados por impacto | 1,01 |
| Aceptados por cada 100 tokens | 5,89 |
| Precision de activacion (wake_prec) | 87,2 % |
| Latencia de consulta C (M5 Max) | 2,50 µs p50 / 3,00 µs p95 |

Desglose por tipo de portal en retencion:

| Tipo de portal | Impactos | Precision paso 1 | Media aceptados / impacto |
|---|---:|---:|---:|
| `P_LEX3` | 7.088 | 65,7 % | 1,06 |
| `P_HYB_MID` | 816 | 53,4 % | 0,75 |
| `P_HYB_LEFT` | 1.243 | 64,5 % | 0,93 |
| `P_LEX2` | 2.440 | 72,7 % | 1,00 |

No se publican medidas de ganancia de throughput extremo a extremo (tokens/s) con el modelo objetivo en GPUs concretas.

## Requisitos de hardware

- VRAM de inferencia: 0 bytes adicionales; el paquete reside en CPU mediante `mmap` (aproximadamente 11,34 MiB de L2/SLC).
- Memoria en disco: 11,34 MiB (`.nbdag`) + 2,80 MiB (`.dawg.npz`).
- GPU compatibles: no se restringe ninguna; el drafter funciona en CPU, por lo que es agnostico respecto a la GPU que ejecute el modelo objetivo (A100, H100, RTX 4090, Apple Silicon, etc.).
- Cabe en cualquier equipo, incluidos portatiles sin GPU discreta, porque no necesita VRAM.
- Opciones de despliegue: `llama.cpp` compilado con `-DLLAMA_NANOBRANCH=ON` y la bandera `--spec-type nanobranch,ngram-mod --model-draft ./packs/nanobranch-kimi-k3.1.nbdag`; TensorFold con `-Dnanobranch=true` y `Drafter.init()`; `mlx-lm`, `mlx-vlm` y Exo mediante la libreria `nanobranch` (`NanoBranchBPDAG.open_mmap`, `NanoBranchPredictor`, `download_pack`).
- Latencia del drafter: 2,50 µs p50 y 3,00 µs p95 en Apple M5 Max; no se publican cifras para x86.
- Throughput extremo a extremo: no disponible en la informacion proporcionada.
- Requisito previo obligatorio: verificar los centinelas del vocabulario con `bpdag.verify_vocab()` frente al tokenizador objetivo antes de habilitar la especulacion, y comprobar la integridad de los ficheros con `SHA256SUMS.txt`.

## Comparativa con modelos similares

| Paquete / mecanismo | Modelo objetivo | Tamano | Enfoque | Licencia | Notas |
|---|---|---|---|---|---|
| NanoBranch `kimi-k3.1` | Kimi-K3.1-Pro / Kimi-K3 | 11,34 MiB | BP-DAG `NBD1` v2 + DAWG BPE, drafter en CPU | Apache 2.0 | Sin coste de VRAM; lossless verificado |
| NanoBranch `qwen38-qwen4` | Qwen3.8-Flash-Next / Qwen4 | No disponible | Mismo mecanismo | Apache 2.0 | Paquete hermano del mismo autor |
| NanoBranch `glm53-flash` | GLM-5.3-Flash | No disponible | Mismo mecanismo | Apache 2.0 | Paquete hermano del mismo autor |
| NanoBranch `deepseek-v4.1-flash-1214` | DeepSeek-V4.1-Flash-1214 | No disponible | Mismo mecanismo | Apache 2.0 | Paquete hermano del mismo autor |
| `ngram-mod` (en `llama.cpp`) | Cualquiera | No disponible | Borrador por n-gramas (modo ya combinado: `nanobranch,ngram-mod`) | MIT | Alternativa basica, sin verificacion de vocabulario |
| Capas MTP nativas | Modelos con MTP | Integradas en pesos | Prediccion multi-token entrenada | Segeun modelo | No disponible en Kimi K3 (`native_mtp=False`) |

No se dispone de datos comparativos de rendimiento entre estos mecanismos en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete no es un modelo de lenguaje: no genera texto por si solo y carece de capacidades de razonamiento, vision o tool calling propias.
- Tasa de impacto baja en retencion (5,81 %): la ganancia de velocidad depende del modelo objetivo, el dominio y la longitud de aceptacion; no debe asumirse una aceleracion alta en todos los casos.
- Riesgo de incompatibilidad silenciosa si no se verifica el vocabulario; la documentacion exige comprobar los 16 centinelas FNV-1a antes de habilitar la especulacion y confirmar los hashes con `SHA256SUMS.txt`.
- Solo se ha publicado latencia medida en Apple M5 Max; el rendimiento en x86 o ARM de servidor no esta documentado.
- Cobertura del corpus limitada a dominios concretos (codigo Python/JS/TS, SQL, JSON, matematicas, finanzas, prosa multilingue y Wikipedia); los dominios ausentes tendran predecibilidad menor.
- El uso de etiquetas XTML de razonamiento (`<|open|>think<|sep|>` y equivalente de cierre) esta acoplado al formato del tokenizador objetivo; un cambio de tokenizador invalida el paquete.
- Licencia Apache 2.0 con clausula de patentes y represalia defensiva: es compatible con uso comercial, pero conviene revisar la seccion 3 antes de integrarla en productos cerrados.
- El repositorio figura con 0,0 GB en la ficha y no tiene descargas ni likes; conviene tratar el paquete como version preliminar v0.1.0 sin validacion independiente publicada.
- El modelo de origen Kimi-K3/K3.1-Pro tiene su propia licencia: la licencia del paquete no exime de cumplir la del modelo base.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/WinterCharm/nanobranch-kimi-k3.1
- Repositorio de codigo: https://github.com/wintercharm/nanobranch
- Integracion `llama.cpp`: https://github.com/wintercharm/nanobranch/tree/main/integrations/llama.cpp
- Integracion TensorFold: https://github.com/wintercharm/nanobranch/tree/main/integrations/tensorfold
- Modelo base Kimi-K3.1-Pro: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Modelo base Kimi-K3: https://huggingface.co/moonshotai/Kimi-K3
- Paquete hermano Qwen: https://huggingface.co/WinterCharm/nanobranch-qwen38-qwen4
- Paquete hermano GLM: https://huggingface.co/WinterCharm/nanobranch-glm53-flash
- Paquete hermano DeepSeek: https://huggingface.co/WinterCharm/nanobranch-deepseek-v4.1-flash-1214
- Paquete hermano Mistral: https://huggingface.co/WinterCharm/nanobranch-mistral5
- Descarga CLI: `hf download WinterCharm/nanobranch-kimi-k3.1 nanobranch-kimi-k3.1.nbdag --local-dir ./packs`
