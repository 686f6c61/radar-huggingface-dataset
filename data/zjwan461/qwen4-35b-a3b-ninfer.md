# zjwan461/Qwen4-35B-A3B-NInfer

## Resumen

Qwen4-35B-A3B-NInfer es un artefacto de cuantizacion y empaquetado del modelo Qwen4-35B-A3B (familia Flash-Next, arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos) creado por el usuario zjwan461. No es un modelo nuevo: es una conversion del checkpoint base a un contenedor propietario `.ninfer` v3 pensado para el motor de inferencia `ninfer`, un runtime en C++/CUDA para un solo dispositivo.

El repositorio publica dos variantes del mismo modelo base: una derivada del GGUF `UD-IQ4_XS` de Unsloth (33,16 GB, recomendada) y otra recuantizada desde safetensors con expertos Q4/Q5 y tablas fp8 (43,94 GB). Ambas incluyen el backbone de texto, la cabeza MTP de decodificacion especulativa, la cabeza de propuesta, la tabla n-gram/PLE y la torre de vision de 27 capas en un unico archivo autocontenido.

Su relevancia es acotada pero concreta: demuestra un flujo de decodificacion especulativa con MTP y n-gram sobre un MoE multimodal de contexto largo (la etiqueta del repo indica 1m-context) en una GPU de consumo, con velocidades de decode de 240-265 tok/s en una RTX 4080 SUPER. La licencia del artefacto es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida (familia Flash-Next; `Qwen4ExpForCausalLM`, `model_type: qwen4_exp_text`), con Gated DeltaNet, QSA, hyper-connections, MTP y torre de vision |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | 3B (segun el nombre del modelo base) |
| Longitud de contexto | 1M (etiqueta `1m-context`); en los ejemplos de ejecucion se limita a 16.384 tokens con `--max-context 16384` |
| Tipos de cuantizacion | IQ4_XS (gate/up de expertos), Q4_K (down de expertos), Q5_K, Q6_K, Q8_0, IQ4_NL (tabla n-gram/PLE), bf16 (norm, router, embeddings, torre de vision); variante secundaria con Q4/Q5 por expertos y tablas fp8 |
| Idiomas soportados | No disponible (la informacion del repo no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.ninfer` v3 (no compatible con safetensors, GGUF, vLLM, sglang, llama.cpp ni transformers) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Flash-Next de Qwen y combina una mezcla de expertos con atencion hibrida: Gated DeltaNet (GDN), QSA y matrices de hyper-connections, ademas de una cabeza MTP (multi-token prediction) para decodificacion especulativa. El artefacto conserva 40 capas de 256 expertos enrutados y anade en el mismo contenedor una tabla n-gram/PLE de 160.003.584 filas por 128 dimensiones (11,52 GB en formato IQ4_NL, 72 bytes por fila) y una torre de vision de 27 capas en bf16.

La conversion no reentrena ni recalibra: copia los bloques GGUF del `UD-IQ4_XS` de Unsloth tal cual, con 1.171 tensores y 1.191 objetos en el contenedor, y anade una cabeza de propuesta (`--proposal`) para que el motor genere candidatos de decodificacion especulativa. El proceso completo de conversion tarda 78 segundos en CPU. Los datos de entrenamiento del modelo base (tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en un MoE de 35B con 3B activos por token.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`) mediante la torre de vision de 27 capas incluida en el contenedor; en las pruebas del autor el modelo lee correctamente el texto "QWEN 42" de una imagen PNG renderizada.
- Decodificacion especulativa nativa: cabeza MTP con 7 borradores por ronda, modo adaptativo (`--adaptive-mtp`), cabeza de propuesta para shortlist de candidatos y tabla n-gram/PLE residente en RAM.
- Contexto largo: la etiqueta del repositorio indica 1M de tokens; las pruebas se ejecutan con 16.384 tokens de contexto y KV en int8.
- Concurrencia con cache compartida de prefijos: en las pruebas del autor se miden tasas de acierto de prefijo del 87,6 % y 96,0 %.
- No hay informacion sobre soporte de tool calling, function calling, modo agente o capacidades de audio en la informacion proporcionada.

## Casos de uso

- Inferencia local multimodal en GPU de consumo: el contenedor IQ4_XS ocupa 20,15 GiB de pesos en dispositivo y deja margen para KV en una RTX 4080 SUPER de 32 GB, permitiendo ejecutar un MoE de 35B con vision sin servidor externo.
- Servicio de chat con contexto largo en una sola GPU: con `--max-context 16384` y KV int8 (32.768 tokens de capacidad, 3,40 GiB de runtime), el motor atiende conversaciones multi-turno con prefijos compartidos y TTFT de 144-202 ms en los casos medidos.
- Procesamiento de documentos con imagenes: el pipeline image-text-to-text permite extraer texto de capturas, diagramas o formularios usando la torre de vision integrada, con decode de 265,4 tok/s y TTFT de 113 ms en el ejemplo del autor.
- Despliegue en Windows con CUDA sm_89: el motor `ninfer` se compila con `-DCMAKE_CUDA_ARCHITECTURES=89` y se ejecuta en GPUs Ada Lovelace, lo que cubre estaciones de trabajo con RTX 4080/4090.
- Evaluacion de tecnicas de decodificacion especulativa: el artefacto expone MTP, cabeza de propuesta y tabla n-gram como componentes separados, util para investigar tasas de aceptacion de borradores (42,5 %-52,5 % medidas) y su efecto en throughput.
- Prototipado de inferencia de bajo nivel: al ser un contenedor binario con un motor C++ sin runtime Python, sirve para estudiar gestion de residencia de expertos (`device`/`host`), residencia de tablas (`ram`/`disk`) y presupuestos de KV en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica mediciones de rendimiento del motor en una RTX 4080 SUPER (32 GB, sm_89, CUDA 13.4), con KV int8, expertos en dispositivo, tabla en RAM y MTP con 7 borradores adaptativos:

| Escenario | Resultado |
|---|---|
| Carga del modelo | 14 s; 20,15 GiB de pesos en dispositivo |
| Prompt corto (29 tokens / 128 de salida) | decode 262,0 tok/s; aceptacion de borradores 48,0 % (71/148) |
| Prompt de 3.273 tokens / 128 de salida | prefill 6,33k tok/s; decode 244,7 tok/s; aceptacion 52,5 % |
| Prompt de 6.129 tokens / 192 de salida | prefill 6,41k tok/s; decode 239,7 tok/s; aceptacion 42,5 %; TTFT 958 ms |
| Vision (PNG con "QWEN 42") | respuesta correcta; decode 265,4 tok/s; TTFT 113 ms |
| Concurrencia con prefijo compartido | acierto 87,6 % / 96,0 %; TTFT 202 / 144 ms; decode 232-237 tok/s |
| Memoria | KV 32.768 tokens int8; runtime 3,40 GiB; 5,84 GiB libres |

Comparativa interna entre las dos variantes del mismo repositorio en la misma GPU:

| Variante | Tamano | Decode | Prefill |
|---|---|---|---|
| IQ4_XS (recomendada) | 33,16 GB | 240-265 tok/s | 6,4k tok/s |
| q4v (Q4/Q5 + fp8) | 43,94 GB | 181-198 tok/s | 3,3-4,0k tok/s |

## Requisitos de hardware

- VRAM: 20,15 GiB de pesos en dispositivo para la variante IQ4_XS; el runtime anade 3,40 GiB en el caso medido (32.768 tokens de KV int8). La tabla n-gram/PLE (11,52 GB) debe residir en RAM del host con `--ngram-residency ram`.
- GPU recomendadas: RTX 4080 SUPER 32 GB (configuracion medida). Por arquitectura `sm_89`, encajan GPUs Ada Lovelace; no hay datos de rendimiento en A100, H100 ni en GPUs de 24 GB.
- GPU de consumo: cabe en tarjetas con al menos ~24-25 GB libres de VRAM en la variante IQ4_XS; no hay mediciones publicadas en RTX 4090 ni en GPUs de 24 GB. La variante q4v (43,94 GB) no cabe en una GPU de consumo de 24 GB.
- Despliegue: solo mediante el motor `ninfer` (repositorio `iamwavecut/ninfer-all`, compilacion con CMake y CUDA, objetivos `ninfer-serve` y `ninfer`). No es compatible con vLLM, sglang, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: prefill 6,33-6,41k tok/s y decode 239,7-265,4 tok/s en los escenarios medidos; TTFT de 113 ms (vision, prompt corto) a 958 ms (prompt de 6.129 tokens).
- Avisos de configuracion del autor: `--ngram-residency ram` es obligatorio (con `disk` el decode cae a ~23 tok/s); `--expert-residency host` exige `--max-concurrency 1`; `--kv-capacity auto` llena la VRAM hasta dejar solo `--kv-headroom-mib` (1 GiB por defecto).

## Comparativa con modelos similares

No hay datos de benchmarks que permitan comparar el rendimiento del modelo base frente a alternativas. La unica comparativa disponible es entre las dos variantes del mismo repositorio, ya mostrada en la seccion de benchmarks. Como referencia estructural:

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NInfer (IQ4_XS) | 35B totales / 3B activos | 1M (tag); 16k en pruebas | `.ninfer`, motor ninfer | Apache 2.0 | Hugging Face, 157 descargas |
| Qwen4-35B-A3B-NInfer (q4v) | 35B totales / 3B activos | 1M (tag); 16k en pruebas | `.ninfer`, motor ninfer | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible en la informacion | Safetensors (presumible por el base_model) | Apache 2.0 (heredada) | Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ4_XS) | 35B totales / 3B activos | No disponible en la informacion | GGUF | Apache 2.0 (heredada) | Hugging Face |

No se dispone de datos de modelos de terceros (por ejemplo, otras familias MoE de ~30-40B) en la informacion proporcionada, por lo que no se incluyen comparaciones de rendimiento con ellos.

## Limitaciones y advertencias

- Formato propietario: el contenedor `.ninfer` solo lo lee el motor `ninfer`; no hay runtime Python ni compatibilidad con el ecosistema estandar (transformers, vLLM, llama.cpp, Ollama). La version antigua del fork (`Qwen4Moe*`) tampoco puede leerlo.
- Dependencia de una bifurcacion concreta: el autor indica que se necesita el motor upstream o la rama `feat/qwen4-upstream-engine` de su fork; el proyecto no tiene el respaldo de un ecosistema amplio.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad, sesgos ni tasas de alucinacion en la informacion disponible.
- Idiomas: el repositorio no declara idiomas soportados; no se puede asumir cobertura multilingue.
- Restricciones de uso comercial: la licencia Apache 2.0 del artefacto permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del GGUF de Unsloth del que deriva.
- Configuracion fragil: omitir `--ngram-residency ram` degrada el decode de ~240 tok/s a ~23 tok/s; combinaciones de residencia de expertos en host con concurrencia mayor que 1 fallan; `--kv-capacity auto` puede agotar la VRAM y bloquear el arranque.
- Tamano del repositorio: 178,7 GB en total, con dos artefactos de 33,16 GB y 43,94 GB; el espacio en disco y el ancho de banda de descarga son un factor practico.
- Adopcion muy baja: 157 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de las cifras de rendimiento publicadas por el autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zjwan461/Qwen4-35B-A3B-NInfer
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor ninfer (fork del autor): https://github.com/iamwavecut/ninfer-all
- GGUF de origen (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
