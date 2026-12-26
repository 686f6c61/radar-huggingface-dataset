# Theunixroot/franken-qwen05b-fastfim-fd19b71f-25L-GGUF

## Resumen

franken-qwen05b-fastfim-fd19b71f-25L es un modelo derivado por "frankenmerge" evolutivo a partir de Qwen2.5-0.5B-Instruct (la variante instruct general) y Qwen2.5-Coder-0.5B-Instruct (la variante especializada en codigo), ambos de 24 capas y unos 494 millones de parametros. El autor, Theunixroot, lo ha publicado en formato GGUF con licencia Apache 2.0, orientado a tareas de rellenado en medio de codigo (Fill-In-the-Middle, FIM) y autocompletado de tabulador. El modelo tiene 25 capas y 508.945.152 parametros, y se distribuye con cuantizaciones BF16, Q8_0 y Q4_K_M dentro de un repositorio de 2,0 GB.

Su relevancia practica es que demuestra un proceso de mezcla y evolucion arquitectonica de coste cero (evolucionado en una GPU NVIDIA GeForce GTX 1050 de 2 GB VRAM con el framework franken-evo, sin llamadas a APIs), obtiene puntuaciones superiores a los dos modelos base en el holdout ciego G3 (43,2 % frente a 38,6 % y 36,4 %) y alcanza velocidades de decodificacion de hasta 102,65 tok/s en Q4_K_M sobre hardware de gama baja. Es un candidato util para autocompletado local en portatiles modestos, aunque con limitaciones claras de cobertura JSON y con una regresion de cuantizacion documentada en Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 con fusion frankenmerge de 25 capas, inmersion de capas lineales (LINEAR), un paso en bucle (loop_1) y una subcapa MLP podada a ceros |
| Parametros totales | 508.945.152 (unos 508,9 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (ejemplo de despliegue con `-c 4096`) |
| Tipos de cuantizacion | BF16, Q8_0 y Q4_K_M en GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio gemelo en safetensors BF16) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen2.5-Coder-0.5B-Instruct` como embebido y donante principal y de `Qwen2.5-0.5B-Instruct` como donante secundario. El linaje registrado es `base_coder` (24 capas) → `insert_loop` (25 capas) → `continuous_refine` → `blend_linear` → `prune_sublayer`. La anatomia final incluye 21 capas puras de Coder, 0 capas puras de Instruct, 4 fusiones lineales con proporcion t=0.778 (22,2 % Instruct + 77,8 % Coder) en las capas L18-L21 y una capa repetida (loop_1) en el paso 9. La subcapa MLP del paso 19 se poda a ceros exactos (`alpha_mlp = 0.0`, `down_proj`). Las capas 0, 1, 23 y 24 quedan protegidas como capas sumidero.

No hay entrenamiento con gradientes: el autor lo describe como un proceso "zero-gradient" de mezcla evolutiva guiada (evolucion de genomas con `franken-evo`). Se ejecuto sobre una GTX 1050 de 2 GB (Pascal, sm_61), con evaluacion local determinista (temperatura 0) y conjuntos de prueba aislados mediante AST para evitar fuga de datos. El modelo exporta una paridad exacta con los pesos FP32 (`max_abs_diff = 0.0`, `tokens_match = true`) con `trust_remote_code=False`. El prompt FIM usa los marcadores `<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>`.

## Capacidades

- Generacion y autocompletado de codigo con formato FIM en tres marcadores (prefijo, sufijo, medio).
- Autocompletado de tabulador en editors: el autor lo presenta como el "mejor candidato Tab-Autocomplete" de su familia.
- Generation de texto conversacional general (etiquetado `conversational` y `text-generation`).
- Tareas de razonamiento formal limitadas: supera al modelo base instruct en la categoria Formal del holdout G3 (7/14 frente a 6/14).
- Tareas JSON: limitada y con cobertura escasa (3/12 en G3); falla los tests de JSON estricto por intentar envolver la salida en bloques de markdown.
- No hay soporte documentado de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Autocompletado FIM local en un editor (VS Code con Continue.dev o similar): el modelo consume los tokens `<|fim_prefix|>`, `<|fim_suffix|>` y `<|fim_middle|>`, y en Q8_0 obtiene 9/18 en la categoria FIM del holdout G3, adecuado para entornos con privacidad estricta y sin API externa.
- Autocompletado en portatiles con GPU de gama baja: con Q8_0 (521,59 MiB) y 81,64 tok/s en una GTX 1050, entra en cualquier portatil con 1-2 GB de VRAM libre; ideal para desarrollo offline.
- Rellenado de plantillas y scripts en pipelines internos: puede servir como generador de codigo corto para completar funciones dadas su firma y un sufijo plausible, con 50 % en FIM G3.
- Asistente conversacional muy ligero embebido en una aplicacion local: con 508,9 M de parametros cabe en CPU o en GPU de 2 GB, utiles para chatbots minimos sin costes de inferencia.
- Evaluacion y comparacion de tecnicas de frankenmerge y evolucion arquitectonica: los artefactos (lineage, tabla de alphas por capa, scripts de evaluacion) sirven como banco de pruebas para investigacion en evolucion de modelos sin gradiente.
- Generacion de codigo fuente en entornos educativos o de juguete donde la licencia Apache 2.0 y el bajo coste importan, con la cautela de que los benchmarks son locales y modestos (43,2 % global en G3).
- Prototipos de FIM en servidores `llama-server` locales, invocando por ejemplo con `-c 4096 -ngl 99`, sin depender de modelos en la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor (evaluacion local determinista, temperatura 0, conjuntos Evo con N=84 y holdout ciego G3 con N=44):

| Modelo | Capas | Evo (84) | Evo FIM (36) | Evo JSON (26) | Evo Formal (22) | G3 (44) | G3 FIM (18) | G3 JSON (12) | G3 Formal (14) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct | 24 | 30/84 (35,7 %) | 0/36 (0,0 %) | 19/26 (73,1 %) | 11/22 (50,0 %) | 17/44 (38,6 %) | 2/18 (11,1 %) | 9/12 (75,0 %) | 6/14 (42,9 %) |
| Qwen2.5-Coder-0.5B-Instruct | 24 | 33/84 (39,3 %) | 23/36 (63,9 %) | 0/26 (0,0 %) | 10/22 (45,5 %) | 16/44 (36,4 %) | 8/18 (44,4 %) | 0/12 (0,0 %) | 8/14 (57,1 %) |
| franken-qwen05b-fastfim-fd19b71f-25L | 25 | 34/84 (40,5 %) | 14/36 (38,9 %) | 12/26 (46,2 %) | 8/22 (36,4 %) | 19/44 (43,2 %) | 9/18 (50,0 %) | 3/12 (25,0 %) | 7/14 (50,0 %) |

Velocidades en `llama.cpp b13723` con GTX 1050 CUDA 12.4 y `-ngl 99`:

| Fichero | Cuantizacion | Tamano (MiB) | pp512 (tok/s) | tg128 (tok/s) | Smoke FIM | Smoke JSON |
|---|---|---:|---:|---:|---|---|
| bf16.gguf | BF16 | 976,55 | no medida (archival/Ampere+) | no medida (archival/Ampere+) | no ejecutada en Pascal | no ejecutada en Pascal |
| q8_0.gguf | Q8_0 | 521,59 | 2845,88 ± 26,01 | 81,64 ± 0,40 | PASS | FAIL (markdown_fence_forbidden) |
| q4_k_m.gguf | Q4_K_M | 389,76 | 2591,59 ± 22,69 | 102,65 ± 0,31 | FAIL (off-by-one `range(2, n)`) | FAIL (markdown_fence_forbidden) |

## Requisitos de hardware

- VRAM estimada para inferencia: BF16 ~977 MiB, Q8_0 ~522 MiB, Q4_K_M ~390 MiB (cifras de pesos; anadir overhead de contexto y cache KV segun la ventana).
- GPU recomendadas: ninguna especifica por el autor; nvidia GeForce GTX 1050 (2 GB, sm_61) ha sido la plataforma de referencia. Cualquier GPU con 1-2 GB libres deberia servir en Q8_0 o Q4_K_M.
- Cabe holgadamente en GPUs de consumo: GTX 1050, GTX 1650, RTX 2050, RTX 3050, RTX 4060 y equivalentes; tambien en CPU mediante llama.cpp.
- Despliegue: llama.cpp (probado con `llama-server`, `-ngl 99`, `-c 4096`); el formato GGUF es compatible con Ollama y con la mayoria de frontends basados en llama.cpp. No hay pruebas publicadas de vLLM ni TGI.
- Rendimiento medido: 102,65 tok/s de decodificacion (tg128) en Q4_K_M y 81,64 tok/s en Q8_0 sobre GTX 1050; 2591,59 tok/s y 2845,88 tok/s respectivamente en procesamiento de prompt (pp512). El autor reporta una mejora de 1,14x en tg128 y 1,19x en pp512 respecto a su modelo hibrido de 30 capas (10f9e1eb174d3038).

## Comparativa con modelos similares

| Modelo | Parametros | Capas | Formato | Licencia | G3 total | Notas |
|---|---:|---:|---|---|---:|---|
| franken-qwen05b-fastfim-fd19b71f-25L | 508,9 M | 25 | GGUF, safetensors | Apache 2.0 | 43,2 % | Mejor G3 global del conjunto evaluado, pero JSON debil |
| Qwen2.5-0.5B-Instruct | ~494 M | 24 | safetensors | Apache 2.0 | 38,6 % | Muy superior en JSON (75 % en G3), nulo en FIM (11,1 %) |
| Qwen2.5-Coder-0.5B-Instruct | ~494 M | 24 | safetensors | Apache 2.0 | 36,4 % | Mejor en FIM del conjunto Evo (63,9 %), nulo en JSON (0 %) |
| franken-qwen05b-hybrid-10f9e1eb-30L | no disponible | 30 | GGUF | Apache 2.0 | no disponible | Recomendado por el autor para JSON estricto sin bloques de codigo |

## Limitaciones y advertencias

- Regresion de cuantizacion documentada en Q4_K_M: el smoke test FIM `fibonacci` falla por un off-by-one en `range(2, n)`. Para FIM estricto usar Q8_0.
- Fallo en JSON estricto: las pruebas de JSON rechazan las salidas porque el modelo envuelve el resultado en bloques markdown prohibidos. Para JSON estricto, el autor recomienda el modelo hibrido 10f9e1eb174d3038.
- Cobertura JSON muy baja (3/12 en G3) y cae por debajo de ambos modelos base.
- Idiomas no documentados; no hay evidencia de capacidades multilingues.
- Tamano de contexto no especificado por el autor; los ejemplos usan 4096 y probabilisticamente el modelo hereda el contexto de Qwen2.5 pero sin verificacion publicada.
- Benchmark modesto (N=44 en G3, N=84 en Evo) y ejecutado localmente, lo que introduce alta incertidumbre estadistica (1 caso = 2,27 puntos).
- Riesgo de alucinacion y salidas no validas en contexto de codigo por la naturaleza "franken" y la fusion parcial de capas; no hay evaluacion de seguridad ni de sesgo.
- Licencia Apache 2.0 permite uso comercial, pero hereda las condiciones de Qwen2.5 (Apache 2.0) y se recomienda revisar terminos de los modelos base.
- Recomendado no usar como sustituto de un Coder del mismo tamano para tareas FIM de alta precision; es mas un prototipo de bajo coste que un sustituto de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Theunixroot/franken-qwen05b-fastfim-fd19b71f-25L-GGUF
- Repositorio gemelo en BF16 safetensors: https://huggingface.co/Theunixroot/franken-qwen05b-fastfim-fd19b71f-25L
- Modelo hibrido recomendado para JSON estricto: https://huggingface.co/Theunixroot/franken-qwen05b-hybrid-10f9e1eb-30L-GGUF
- Framework franken-evo: https://github.com/TheUnixRoot/franken-evo
- Modelo base 1: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base 2: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
