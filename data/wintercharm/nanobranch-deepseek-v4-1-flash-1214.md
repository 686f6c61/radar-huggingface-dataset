# WinterCharm/nanobranch-deepseek-v4.1-flash-1214

## Resumen

NanoBranch v0.1.0 para DeepSeek-V4.1-Flash-1214 es un paquete de decodificacion especulativa basado en un predictor de ramas a nivel de token (TPBP, *Token-Primitive Branch Predictor*) publicado por el autor WinterCharm (Fouzan Alam). No es un modelo de lenguaje: es un artefacto auxiliar que se acopla al modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` para proponer tokens candidatos durante la decodificacion sin consumir VRAM adicional.

El paquete combina dos planos: un DAWG de BPE canonico minimizado (`2,16 MiB`) y un BP-DAG (`NBD1` v2, `11,42 MiB`) con `131.168` portales y `342.094` nodos. Todo se mapea en memoria desde CPU (L2/SLC) con una latencia de consulta medida de `2,46 µs` en percentil 50, lo que permite acelerar la generacion manteniendo una decodificacion codiciosa bit a bit identica al modelo original.

Su relevancia practica reside en que ofrece aceleracion sin coste de memoria GPU y con verificacion automatica de vocabulario mediante 16 hashes FNV-1a (`NBD1`), que rechazan tokenizadores incompatibles antes de empezar a redactar. El repositorio de Hugging Face tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de `0.0 GB`, lo que sugiere que los ficheros pueden no estar subidos o que la ficha acaba de publicarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paquete de decodificacion especulativa (TPBP + DAWG de BPE) sobre el modelo base CED + CSA2 + Engram MoE (`native_mtp=True`) |
| Parametros totales | No disponible (el paquete no contiene pesos del modelo; el modelo base no se detalla en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el paquete trabaja sobre pesos ya cargados del modelo base; no define cuantizacion propia) |
| Idiomas soportados | No disponibles (el corpus de entrenamiento del predictor incluye EN, FR, DE, ES, IT, PT y ZH) |
| Licencia | Apache-2.0 (incluye concesion de patentes de la seccion 3 y clausula de represalia defensiva) |
| Formato de pesos | `.nbdag` (Plane-2 BP-DAG, `NBD1` v2, `11,42 MiB`) y `.dawg.npz` (Plane-1 BPE DAWG, `2,16 MiB`) |
| Tamano del paquete | `~11,42 MiB` (BP-DAG) + `2,16 MiB` (DAWG) |
| Vocabulario objetivo | `129.283` tokens (`127.997` base + `1.283` especiales), tokenizador `hf_tokenizer_json` (`gpt2_bytelevel`) |
| IDs de etiquetas think | `(128821, 128822)` |
| Sentinels verificados | `16/16` (FNV-1a) |
| Latencia de consulta | `2,46 µs` p50 / `3,00 µs` p95 (medido en M5 Max) |

## Arquitectura y entrenamiento

El paquete implementa un predictor de ramas a nivel de token con dos estructuras compactas. El plano 1 es un DAWG de BPE canonico minimizado que reduccion de `274.130` a `62.729` nodos (`4,37×`), con biyeccion `5120/5120` y un tamano de `2,16 MiB`. El plano 2 es un BP-DAG `NBD1` v2 de `11,42 MiB` con `131.168` portales, `342.094` nodos, `32.174` nodos compartidos y `3.293` cruces canalizados (*piped junctions*). La consulta se resuelve con un mmap en CPU (L2/SLC) y sin ocupar memoria de GPU.

El corpus de entrenamiento tiene `29.541.167` tokens (`25.144.238` de entrenamiento y `4.396.929` reservados para validacion), con filtrado estricto de fuga (`0` coincidencias de 12-gramos). Se compila a partir de `111.431.689` caracteres y `34.945` documentos publicos, sin datos sinteticos ni archivos locales: codigo y documentacion tecnica (stdlib de CPython y 27 repositorios OSS permisivos como `flask`, `fastapi`, `llama.cpp`, `mlx`, `tinygrad`, `TensorFold`, `vite`, `svelte`), siete datasets publicos con licencia Apache-2.0/MIT (`simplescaling/s1K-1.1`, `bespokelabs/Bespoke-Stratos-17k`, `interstellarninja/hermes_reasoning_tool_use`, `NousResearch/hermes-function-calling-v1`, `AI-MO/NuminaMath-CoT`, `gretelai/synthetic_text_to_sql`, `gbharti/finance-alpaca`) y prosa multilingue (Project Gutenberg y extractos de Wikipedia CC-BY-SA).

Como innovacion tecnica, el predictor combina la propuesta de tokens con rechazo exacto *point-mass* en decodificacion muestreada, lo que garantiza perdida matematica nula. Las metricas en held-out son `hit=5,92%`, `s1_prec=68,1%`, `acc/hit=1,05`, `acc/100=6,22` y `wake_prec=86,6%`. El desglose por tipo de portal es: `P_LEX3` con `7.444` hits, `67,8%` de precision en paso 1 y `1,11` aceptados por hit; `P_HYB_MID` con `527`, `53,3%` y `0,81`; `P_HYB_LEFT` con `1.367`, `68,2%` y `0,92`; `P_LEX2` con `2.560`, `71,9%` y `0,99`.

## Capacidades

- Prediccion especulativa de tokens sobre el modelo base DeepSeek-V4.1-Flash-1214, con verificacion exacta del token aceptado.
- Decodificacion codiciosa sin perdida (identica bit a bit al modelo base) y rechazo exacto para decodificacion muestreada.
- Verificacion automatica de compatibilidad de tokenizador mediante `16/16` sentinels FNV-1a antes de habilitar el borrador.
- Integracion con `llama.cpp` (flag `--spec-type nanobranch,ngram-mod`), `TensorFold` (propuesta lineal y `proposeTree()` de 2 ramas), `mlx-vlm` y `Exo`/`mlx-lm`.
- Funcionamiento con huella de VRAM nula: la estructura reside en CPU y se consulta por mmap.
- No incorpora generacion, razonamiento, codigo ni vision por si mismo: todas esas capacidades dependen del modelo base DeepSeek-V4.1-Flash-1214.
- No soporta tool calling ni agentes de forma nativa (lo hereda, en su caso, del modelo base).

## Casos de uso

- Aceleracion de inferencia local con `llama.cpp`: cargar el paquete con `--spec-type nanobranch,ngram-mod` para reducir el numero de pasos de decodificacion del modelo base en entornos con GPU de memoria limitada, ya que el predictor no consume VRAM.
- Servicio de generacion en produccion con `TensorFold`: usar `proposeTree()` de 2 ramas junto con verificacion de sentinels para obtener decodificacion codiciosa determinista sin degradar la salida.
- Despliegue descentralizado con Exo / `mlx-lm` en equipos Apple Silicon: el predictor cabe en los `11,42 MiB` de mmap sobre L2/SLC y la latencia de consulta de `2,46 µs` p50 es compatible con modelos MLX sin competir por el ancho de banda de memoria unificado.
- Pipeline de evaluacion comparativa: ejecutar el mismo prompt con y sin NanoBranch para verificar que la salida codiciosa es bit a bit identica y cuantificar el ahorro de pasos.
- Flujos de codigo y SQL: el corpus de entrenamiento incluye documentos de `fastapi`, `pydantic`, `pytest`, `llama.cpp`, `vite`, `svelte`, `sqlfluff` y `OpenAPI`, ademas de `synthetic_text_to_sql`, lo que concentra los hits en vocabulario tecnico y sintaxis de herramientas.
- Herramientas de razonamiento con etiquetas think: el paquete conoce los IDs `(128821, 128822)` de las etiquetas think, lo que permite predecir correctamente el comienzo y el cierre de los bloques de razonamiento del modelo base.
- Integracion en frameworks propios: la libreria `nanobranch` expone `NanoBranchBPDAG.open_mmap`, `verify_vocab` y `NanoBranchPredictor`, lo que permite incrustar el borrador en un bucle de generacion a medida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento presentes son las metricas internas del predictor:

| Metrica | Valor |
|---|---|
| Corpus de entrenamiento | `29.541.167` tokens (`25.144.238` train + `4.396.929` held-out) |
| Fuga de 12-gramos | `0` |
| Hit rate en held-out | `5,92%` |
| Precision paso 1 (`s1_prec`) | `68,1%` |
| Tokens aceptados por hit | `1,05` |
| Aceptados por 100 tokens | `6,22` |
| Precision de despertar (`wake_prec`) | `86,6%` |
| Latencia de consulta p50 | `2,46 µs` (M5 Max) |
| Latencia de consulta p95 | `3,00 µs` (M5 Max) |
| Presupuesto de memoria GPU | `0` |

## Requisitos de hardware

- VRAM adicional: `0` (el predictor se mapea en CPU via L2/SLC, `~11,42 MiB` + `2,16 MiB` de DAWG).
- VRAM del modelo base: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible para el modelo base; el predictor de por si no requiere GPU y se midio a `2,46 µs` p50 en un Apple M5 Max.
- Cabe en consumer GPU: depende exclusivamente del modelo base; el paquete auxiliar no ocupa memoria en GPU.
- Opciones de despliegue: `llama.cpp` (compilacion con `-DLLAMA_NANOBRANCH=ON`), `TensorFold` (`-Dnanobranch=true`), `mlx-vlm`, `mlx-lm` y `Exo`.
- Latencia y throughput: `2,46 µs` p50 y `3,00 µs` p95 por consulta del predictor; no hay throughput de extremo a extremo publicado.
- Espacio en disco: unos `13,6 MiB` para los dos ficheros del pack.

## Comparativa con modelos similares

| Paquete | Modelo base objetivo | Tamano del pack | Licencia | Disponibilidad |
|---|---|---|---|---|
| nanoBranch DeepSeek-V4.1-Flash-1214 | deepseek-ai/DeepSeek-V4.1-Flash-1214 | `~13,6 MiB` (BP-DAG + DAWG) | Apache-2.0 | Hugging Face, 0 descargas |
| nanobranch-qwen38-qwen4 | Qwen3.8-Flash-Next / Qwen4 | No disponible | Apache-2.0 | Hugging Face |
| nanobranch-glm53-flash | GLM-5.3-Flash | No disponible | Apache-2.0 | Hugging Face |
| nanobranch-mistral5 | Mistral 5 Nano / Mistral 5 Flash | No disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento de los paquetes hermanos ni de otros predictores especulativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto auxiliar, no un modelo: no puede ejecutarse de forma autonoma y requiere cargar el modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`.
- El tokenizador debe coincidir exactamente (`blob sha1 6a15814dd25c934028034531da744c689f87ff21`). Cualquier cambio en el BPE del modelo base invalida el pack; los sentinels lo detectan y abortan el borrado, pero el usuario debe gestionar la comprobacion.
- El `hit=5,92%` y `acc/100=6,22` indican una tasa de aceptacion moderada sobre datos held-out; el ahorro de pasos puede ser menor en dominios fuera del corpus de entrenamiento.
- El autor indica que el blob SHA-1 del tokenizador coincide entre DeepSeek-V4.1-Flash-1017 y DeepSeek-V4.1-Flash-1214; en otras revisiones futuras habria que reverificar.
- La inferencia con decodificacion muestreada usa rechazo exacto *point-mass*: el muestreo se conserva sin perdida, pero la aceleracion efectiva depende de la tasa de aceptacion del predictor.
- No hay datos de sesgo, toxicidad ni alucinacion del paquete; esos riesgos recaen sobre el modelo base DeepSeek-V4.1-Flash-1214 y su model card no se incluye en la informacion disponible.
- El repositorio figura con `0.0 GB` de tamano y sin descargas ni likes: conviene verificar los ficheros y `SHA256SUMS.txt` tras la descarga antes de usarlo en produccion.
- Licencia Apache-2.0 permisiva para uso comercial; incluye concesion de patentes y clausula de represalia, pero es obligatorio mantener `LICENSE` y `NOTICE`.
- El soporte solo esta documentado para `llama.cpp`, `TensorFold`, `mlx-vlm` y `Exo`/`mlx-lm`; no hay integracion descrita con vLLM ni con TGI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WinterCharm/nanobranch-deepseek-v4.1-flash-1214
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Codigo e integraciones: https://github.com/wintercharm/nanobranch
- Integracion llama.cpp: https://github.com/wintercharm/nanobranch/tree/main/integrations/llama.cpp
- Integracion TensorFold: https://github.com/wintercharm/nanobranch/tree/main/integrations/tensorfold
- Citacion: https://github.com/wintercharm/nanobranch/blob/main/CITATION.cff
- Paquete hermano Qwen: https://huggingface.co/WinterCharm/nanobranch-qwen38-qwen4
- Paquete hermano GLM: https://huggingface.co/WinterCharm/nanobranch-glm53-flash
- Paquete hermano Mistral: https://huggingface.co/WinterCharm/nanobranch-mistral5
