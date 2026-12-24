# Spark-NYX/Spark-X-Qwen4-35B-Ternary

## Resumen

Spark-X-Qwen4-35B-Ternary (denominado SparkQ1-Beta en su model card) es una distribucion cuantizada del modelo Qwen4-35B-A3B, un MoE de 256 expertos con arquitectura hibrida DeltaNet + QSA, publicada por Spark-NYX. El modelo se ofrece en formato propietario `.q4core` con cuantizacion `Q2_64` (2,50 bits por peso, bloques asimetricos de 64 elementos, derivada de pesos `Q8_0`) y ocupa 11,19 GB en disco.

Su relevancia radica en que demuestra inferencia de un MoE de 35B parametros con contexto de hasta 65.536 tokens sobre una GPU de portatil de 8 GB (RTX 4060 Laptop, `sm_89`), manteniendo los 256 expertos sin poda. Para ello depende de un motor CUDA propio, `q4engine-cuda` V6.1, que implementa kernels especificos (`__dp4a`, deduplicacion Pair-MoE, DeltaNet en 64 KB de SMEM, Split-K Flash-Decoding y cache KV hibrida `K8V4`). No es compatible con llama.cpp, Ollama ni vLLM.

La ficha refleja datos del autor; no se han encontrado enlaces externos verificables mas alla del repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de 256 expertos, hibrida DeltaNet + QSA (base Qwen4-35B-A3B) |
| Parametros totales | Modelo base Qwen4-35B-A3B; numero exacto de parametros no disponible |
| Parametros activos | No disponible (denominacion A3B en el modelo base sugiere ~3B activos, no confirmado en la model card) |
| Longitud de contexto | Hasta 65.536 tokens (`--ctx 65536 --kv-type k8v4`) |
| Tipos de cuantizacion | `Q2_64` (2,50 bpw asimetrico, bloque 64, origen `Q8_0`) |
| Idiomas soportados | Ingles (`en`) e indonesio (`id`) segun metadatos |
| Licencia | Apache-2.0 |
| Formato de pesos | `.q4core` propietario (incompatible con safetensors, GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer de mezcla de expertos con 256 expertos y atencion hibrida que combina DeltaNet (atencion lineal de estado recurrente) con QSA. Spark-NYX conserva integramente los 256 expertos y aplica cuantizacion asimetrica `Q2_64` sobre los pesos `Q8_0` del modelo original. Incluye un cabezal de decodificacion especulativa MTP (`blk.40`) con tasa de aceptacion declarada del 85-91 % y rollback de KV en rechazo.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si el modelo base empleo RLHF o DPO. La model card no documenta procesos de ajuste adicionales por parte de Spark-NYX; se trata de una cuantizacion y empaquetado con motor de inferencia personalizado.

El motor `q4engine-cuda` aporta innovaciones tecnicas propias: cache KV por bloques de 32 con formato hibrido `K8V4` (claves INT8, valores asimetricos de 4 bits, 9,28 KiB por token), Flash-Decoding Split-K con 64 bloques, prefill con GQA compartido en memoria compartida, muestreo Top-256 en GPU con penalizacion de repeticion de 256 tokens, pre-tokenizador BPE oficial de Qwen4 con 247.587 fusiones y un detector de bucles n-grama a nivel de token que cierra etiquetas think tras 16 tokens repetidos.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (con etiquetas think y muestreo recomendado `temp=0.60, top_p=0.95, top_k=20, min_p=0.05`).
- Generacion de codigo en Python y C++ (evaluado con pruebas unitarias y compilacion `g++ -O2`).
- Depuracion y parcheo de codigo (5/5 en la evaluacion del autor).
- Soporte nativo de tool calling con API compatible con OpenAI (`tools` / `tool_calls`) y coercion estricta de tipos JSON.
- Razonamiento agentico de multiples pasos y cache de estado de prefijo (`StateSnapshot`).
- Recuerdo en contexto largo (evaluado a ~13,5K tokens con 3/3 aciertos verbatim).
- Multilingue limitado a ingles e indonesio segun metadatos.
- Decodificacion especulativa MTP integrada (`blk.40`).
- Tokenizacion UTF-8 completa con pre-tokenizador Qwen4 que evita la fragmentacion de tokens en CSS, HTML, JS y rutas de fichero.

## Casos de uso

- Asistente de codigo en portatil con GPU de 8 GB: el modelo cabe con 64K de contexto y ~51 % de expertos residentes en VRAM, lo que permite autocompletado y generacion de funciones en Python y C++ sin depender de servicios en la nube.
- Depuracion automatica en pipelines de CI: la evaluacion declara 5/5 en correccion de errores en primer intento, adecuado para tareas de parcheo automatico previas a revision humana.
- Agentes con tool calling: la API compatible con OpenAI facilita integrarlo en frameworks de agentes existentes usando el endpoint `q4_server_cuda`, con coercion estricta de enteros para parametros como `start_line` y `end_line`.
- Analisis de repositorios medianos: con 65.536 tokens de contexto cabe un modulo completo o varios ficheros relacionados, util para preguntas de arquitectura y refactorizacion.
- Automatizacion de edicion CSS/HTML/JS: el pre-tokenizador Qwen4 preserva tokens nativos de propiedades como `-family`, `-sizing` y rutas, lo que reduce errores de generacion en ficheros de estilo y scripts de front-end.
- Prototipado offline en entornos sin conexion: la licencia Apache-2.0 y el empaquetado local permiten ejecutar el modelo en estaciones de trabajo sin acceso a internet.
- Atencion al cliente en ingles o indonesio: soporte multilingue limitado a esos dos idiomas y contexto largo para conversaciones multi-turno.

## Benchmarks y rendimiento

Evaluacion de calidad del autor (`eval_v4_results.json`, `temperature=0.0`, `--ctx 16384`):

| Categoria | Resultado | Notas |
|---|---|---|
| Coding Pass@1 (Python y C++) | 8/12 (66,7 %) | 5/8 Python, 3/4 C++ |
| Debugging y parcheo | 5/5 (100 %) | Correccion en primer intento |
| Agentic tool calling (`tools`) | 6/8 (75,0 %) | 8/8 JSON valido; coercion estricta corregida |
| Recuerdo en contexto largo (~13,5K tokens) | 3/3 (100 %) | Needles al inicio, medio y final |
| Total | 22/28 (78,6 %) | 21/28 (75,0 %) antes de la correccion de coercion |

Rendimiento en RTX 4060 Laptop (8 GB GDDR6, `sm_89`), prompt de 1.546 tokens, modo Auto Max Speed (`7.505,9 MiB` VRAM, 56,8 % expertos en GPU):

| Configuracion | Prefill | Decode | Aceptacion MTP | Cache hit |
|---|---|---|---|---|
| V4 No-MTP | 2.491,4 ms (620,5 tok/s) | 57,30 tok/s | — | 83,5 % |
| V4 MTP `blk.40` | 2.405,2 ms (642,8 tok/s) | 74,91 tok/s | 29/34 (85,3 %) | 91,5 % |

Comprobacion en contexto de 64K con KV `K8V4`: `7.506 MiB` de VRAM total, `5.332/10.496` expertos residentes y 44,17 tok/s de decode a 13.916 tokens. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo completo ocupa 11,19 GB en disco, pero con descarga por capas cabe en 8 GB de VRAM con contexto de 64K usando KV `K8V4` (594 MiB a 64K; `q8`: 748 MiB; `q4`: 440 MiB).
- GPU recomendadas: RTX 4060 Laptop 8 GB validada por el autor (`sm_89`); GPUs Ampere o superiores con soporte `__dp4a` y cuBLAS FP16 Tensor Core. No se documentan pruebas en A100/H100.
- Cabe en GPU de consumo: si, en RTX 4060 Laptop 8 GB y previsiblemente en cualquier RTX serie 30/40 con 8 GB o mas; requiere al menos 15 GiB de RAM del sistema en el caso validado.
- Despliegue: exclusivamente `q4engine-cuda` V6.1 (codigo fuente en `engine/`). No compatible con llama.cpp, Ollama ni vLLM.
- Latencia y throughput: prefill 642,8 tok/s con prompt de 1.546 tokens; decode 74,91 tok/s en modo MTP y 44,17 tok/s a ~14K de contexto en RTX 4060 Laptop.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Motor |
|---|---|---|---|---|---|
| Spark-X-Qwen4-35B-Ternary | 256-expert MoE (Qwen4-35B-A3B) | 65.536 tokens | `.q4core` | Apache-2.0 | `q4engine-cuda` |
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos (no confirmado) | No disponible | safetensors (presumible) | No disponible | vLLM, TGI, llama.cpp |
| Otras cuantizaciones Q2 de MoE 35B en GGUF | 35B | Depende del modelo base | GGUF | Segun autor | llama.cpp, Ollama |

La ventaja diferencial de Spark-X es la combinacion de cuantizacion Q2_64 con un motor CUDA de bajo nivel que permite 64K de contexto en 8 GB de VRAM. Su desventaja principal es la dependencia exclusiva de un motor propietario sin ecosistema de terceros.

## Limitaciones y advertencias

- Formato `.q4core` propietario: no funciona con llama.cpp, Ollama, vLLM ni otras herramientas estandar; exige compilar `q4engine-cuda`.
- Repositorio recien creado (diciembre de 2026) con 0 descargas y 1 like; sin validacion independiente de los resultados declarados por el autor.
- Los benchmarks son propios y de muestra pequena (28 pruebas); no sustituyen a evaluaciones estandar como HumanEval o MMLU.
- Cobertura linguistica limitada a ingles e indonesio; el rendimiento en castellano u otros idiomas no esta evaluado.
- Cuantizacion Q2 extremadamente agresiva: riesgo de degradacion en tareas de razonamiento complejo o generacion precisa de codigo frente a pesos de mayor precision.
- Riesgo de alucinacion inherente a modelos cuantizados a baja precision; el autor mitiga bucles con un detector n-grama, pero no elimina el riesgo.
- Licencia Apache-2.0 permite uso comercial, pero el motor `q4engine-cuda` incluido en el repositorio debe revisarse por separado en cuanto a su propia licencia y condiciones de redistribucion.
- La model card no documenta el dataset ni el proceso de entrenamiento del modelo base; sesgos heredados no cuantificados.
- Nomenclatura ambigua: el repositorio se llama Spark-X-Qwen4-35B-Ternary mientras la model card lo denomina SparkQ1-Beta, lo que puede generar confusion en la integracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Spark-NYX/Spark-X-Qwen4-35B-Ternary
- No se han encontrado otros enlaces relevantes (paper, blog, repositorio) en la busqueda web; los resultados obtenidos correspondian a productos no relacionados (Spark Mail, Apache Spark).
