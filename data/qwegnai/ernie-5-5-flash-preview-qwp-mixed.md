# qwegnai/ERNIE-5.5-Flash-Preview-QWP-Mixed

## Resumen

ERNIE-5.5-Flash-Preview-QWP-Mixed es un empaquetado de pesos cuantizados del modelo base `baidu/ERNIE-5.5-Flash-Preview`, publicado por el usuario `qwegnai` para su motor de inferencia propietario Qwegn (Swift 6.2 + Metal 4), orientado exclusivamente a Apple Silicon. El modelo original es un transformer MoE de 280 000 millones de parametros totales con 14 000 millones activos por token, disenado para generacion de texto, razonamiento y codigo con una ventana de contexto nativa de 1 048 576 tokens.

El pack aplica una cuantizacion mixta (`HQ8_G32` en el tronco denso, atencion, expertos compartidos y cabeza de salida; `SHVQ15_G64` y `SHVQ3_G64` en los expertos enrutados del MoE) que reduce el modelo a 81,57 GiB en disco y 80,02 GiB de arena GPU, con una media de 2,52 bits por parametro. Incluye ademas un borrador especulativo `DSpark` (4,39 GiB) y un indice disperso `FlashIndexer` (3,00 MiB).

Su relevancia practica es acotada pero concreta: permite ejecutar un modelo de 280B con contexto de 1M de tokens completamente residente en memoria unificada de un Mac de 128 GB, algo inviable con los formatos habituales (safetensors en BF16 exigiria mas de 500 GB). El precio es la dependencia total del runtime Qwegn: no es un safetensors, ni GGUF, ni MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`ernie5_5_moe`): 43 capas (37 HCA 128:1 + SWA de 128 tokens + 6 MLA-DSA con decoupled-RoPE), 1 capa densa L0 + 42 capas MoE, 512 expertos enrutados con top-10 sigmoide + 1 experto compartido, mHC Sinkhorn-20 de 4 flujos, `MultiMax` lm_head |
| Parametros totales | 280 B |
| Parametros activos | 14 B |
| Longitud de contexto | 1 048 576 tokens (nativa) |
| Tipos de cuantizacion | Mixta: `HQ8_G32` (8,5 bpw), `SHVQ15_G64` (1,75 bpw), `SHVQ3_G64` (3,25 bpw), `SHVQ4_G32`, `BF16` y `F32`; media 2,52 bits/parametro |
| Idiomas soportados | Ingles (`en`) y chino (`zh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `QWP1` (`model.qwp`, `dspark.qwp`, `flashindexer.qwp`); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 43 capas: una capa densa inicial (L0) y 42 capas MoE (L1-L42) con 512 expertos enrutados, seleccion top-10 mediante doble sigmoide y un experto compartido de 2048 de dimension intermedia, con `moe_latent_size=2048`. La atencion combina 37 capas de Heavily Compressed Attention (HCA) con ratio 128:1 y ventana deslizante de 128 tokens, y 6 capas de MLA-DSA con decoupled-RoPE y un `FlashIndexer` de 64 cabezas con transformada de Walsh-Hadamard. La dimension oculta es 4096 y el vocabulario 201 216 tokens. Incorpora mHC Sinkhorn-20 de cuatro flujos y una cabeza de salida `MultiMax`.

El pack cuantizado distribuye los formatos por clase de tensor: 43 008 tensores de expertos enrutados (`gate_proj`, `up_proj`) en `SHVQ15_G64` (1,75 bpw con tabla esferica), 21 504 tensores (`down_proj`) en `SHVQ3_G64` (3,25 bpw), 398 tensores del tronco denso, expertos compartidos, proyecciones HCA/MLA y `lm_head` en `HQ8_G32` (8,5 bpw), y 265 tensores BF16 mas 430 F32 para embeddings, gates de router, normas y mHC. El borrador especulativo `DSpark` (86 tensores) usa `SHVQ4_G32`, `SHVQ15_G64` y `HQ8_G32` con un componente Markov. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO: esa informacion pertenece al modelo base y no aparece en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y modo de razonamiento configurable (`--reasoning low` u `off`), con etiquetas think en la plantilla `chatv2p3`.
- Generacion de codigo: 47/50 en HumanEval y 36/50 en MBPP segun las evaluaciones del autor del pack.
- Llamada a herramientas paralela mediante la etiqueta nativa `<ernie:tool_call>`.
- Razonamiento multi-paso y uso agentico (58/88 en la evaluacion agentica reportada).
- Contexto largo de hasta 1M de tokens con recuperacion de agujas verificada a 16K, 65K y 126K (3/3 en cada caso).
- Decodificacion especulativa integrada mediante el borrador `DSpark`, con hasta 7,38 tokens por paso en modo predictivo.
- Cache de prefijo con reutilizacion caliente (997,4x de aceleracion reportada).
- No se mencionan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Analisis de repositorios completos: con 1M de tokens de contexto y recuperacion verificada hasta 126K, el modelo puede ingerir un codebase entero y responder preguntas sobre el sin troceado ni RAG, siempre que se ejecute en un Mac con 128 GB de memoria unificada.
- Asistente de codigo local en Apple Silicon: el pack se integra en el motor Qwegn y ofrece 47/50 en HumanEval con tool calling nativo, adecuado para autocompletado y generacion de funciones en entornos sin conexion.
- Agentes con llamadas a herramientas: la etiqueta `<ernie:tool_call>` permite construir agentes que encadenan busquedas, ejecucion de codigo y consultas a APIs en varios pasos.
- Atencion al cliente bilingue ingles-chino: el soporte nativo de ambos idiomas y el contexto largo permiten mantener conversaciones multi-turno con historial extenso y documentacion adjunta.
- Procesamiento de documentos largos: resumen y extraccion de informacion sobre contratos, informes o expedientes de cientos de miles de tokens aprovechando la ventana de 1M y la cache de prefijo para consultas repetidas sobre el mismo documento.
- Servicio de inferencia local con baja latencia: la decodificacion especulativa `DSpark` alcanza 84,97 tokens/s en JSON y 94,9-104,8 tokens/s en modo predictivo, suficiente para asistentes interactivos en una sola maquina.
- Evaluacion de modelos en investigacion: el pack permite reproducir evaluaciones de un MoE de 280B en hardware de consumo profesional (Mac Studio o MacBook Pro de gama alta) sin infraestructura de datacenter.

## Benchmarks y rendimiento

Resultados reportados por el autor del pack en un Apple M5 Max (Mac17,6, 128 GB de memoria unificada, GPU de 40 nucleos, macOS 26.2+) con Qwegn v0.52.0+ y `--kv-mode q4 --temperature 0`:

| Metrica | Resultado |
|---|---|
| Prefill CLI (4,4K / 17,2K) | 1 367,5 tok/s GPU (1 359,1 wall) / 1 202,6 tok/s |
| Decodificacion serial CLI (`mtp=0`) | 35,82 tok/s |
| Decodificacion `DSpark` (128 tokens) | 84,97 tok/s en JSON sin perdidas (5,77 tok/ronda); 45,11 en codigo; 44,74 en prosa |
| Escalado de prefill (`llmprobe`, 514 a 65,6K) | 1 008 / 1 214 / 1 181 / 1 183 / 1 161 / 1 135 tok/s; 1 268,1 no visto, 179 ms TTFT |
| Escalado de decodificacion (`llmprobe`, 514 a 65,6K) | 56,0 / 50,9 / 50,7 / 50,6 / 54,6 / 50,8 tok/s; 94,9-104,8 tok/s predictivo |
| Cache de prefijo caliente | 997,4x (6 982 ms a 7 ms) |
| Conformidad de API | 291/291 (100%) |
| Capacidad | 36/36 (100%, strong) con `--reasoning low` |
| Fidelidad | 36/36 (100%), probabilidad top-1 media 0,9988 |
| Agentico | 58/88 |
| Code-100 | 83/100 (HumanEval 47/50, MBPP 36/50 en modo `off`) |
| Core-10 | 8/10 |
| Recuperacion de 3 agujas | 3/3 en 16K (991,5 tok/s), 65K (957,0) y 126K (881,8) |
| Law 28 QA | 9/9 PASS, 0 errores |

No se han publicado resultados de benchmarks estandar comparables (MMLU, GSM8K, etc.) en la informacion disponible; las cifras anteriores son mediciones del pack en el runtime Qwegn, no del modelo base en frameworks convencionales.

## Requisitos de hardware

- Memoria: 81,57 GiB para `model.qwp` (80,02 GiB de arena GPU) mas 4,39 GiB de `dspark.qwp` y 3,00 MiB de `flashindexer.qwp`; residencia completa reportada en 85,12-86,49 GiB de RAM con planificacion de 81,95 GiB a 1M de contexto.
- GPU recomendada: Apple M5 Max con 128 GB de memoria unificada (configuracion medida). No hay datos de rendimiento en M4 Max, M3 Ultra ni M2 Ultra.
- No cabe en GPU de consumo con VRAM dedicada (RTX 4090 de 24 GB, A100 de 80 GB, H100 de 80 GB): el pack esta disenado para memoria unificada de Apple Silicon y no existen pesos en GGUF ni safetensors para esas plataformas.
- Despliegue: exclusivamente mediante el motor Qwegn (v0.52.0+ recomendado, v0.41.0 minimo). No hay soporte en vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: prefill de 1 367,5 tok/s a 4,4K y decodificacion de 35,82 tok/s serial o 84,97-104,8 tok/s con `DSpark` en el hardware medido.
- Existe una variante `QWP-Mixed-Fast` (`HQ4_G32_M5`, 77,91 GiB) con prefill de 1 417,5 tok/s y decodificacion de 119,4 tok/s con `DSpark`, a costa de menor calidad en codigo y herramientas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ERNIE-5.5-Flash-Preview-QWP-Mixed | 280B totales / 14B activos | 1 048 576 | QWP1 (solo Qwegn) | Apache 2.0 | 60 descargas, 0 likes |
| ERNIE-5.5-Flash-Preview-QWP-Mixed-Fast | 280B totales / 14B activos | 1 048 576 | QWP1 (solo Qwegn) | Apache 2.0 | Variante del mismo autor, 77,91 GiB |
| baidu/ERNIE-5.5-Flash-Preview | 280B totales / 14B activos | 1 048 576 | safetensors (modelo base) | Apache 2.0 | Modelo base upstream |

No se dispone de datos de benchmarks comparativos frente a otros MoE de tamano similar (DeepSeek, Qwen, Mixtral) en la informacion proporcionada, ni de sus especificaciones verificadas en esta ficha.

## Limitaciones y advertencias

- Dependencia total del runtime Qwegn: el contenedor `QWP1` no carga en ningun otro framework; sin Qwegn v0.41.0+ el pack es inutilizable.
- Exclusivo de Apple Silicon con Metal 4; no hay ruta de despliegue en Linux, Windows ni GPUs NVIDIA o AMD.
- Requiere un Mac con 128 GB de memoria unificada para residencia completa; en configuraciones menores no se documenta comportamiento.
- Solo ingles y chino; no hay soporte declarado de castellano ni de otros idiomas.
- Riesgo de alucinacion no cuantificado: el autor reporta fidelidad de 0,9988 en top-1 sobre su propia bateria, pero no hay evaluaciones independientes de veracidad.
- Las cifras de rendimiento proceden de un unico equipo (M5 Max de 128 GB) y de la bateria de pruebas del propio autor; no hay replicacion independiente.
- La licencia Apache 2.0 se hereda del modelo base, pero el formato de pesos y el runtime son del autor del pack; conviene verificar los terminos de Qwegn antes de uso comercial.
- El modelo base es una version "Preview" de Baidu, sujeta a cambios y sin garantias de estabilidad.
- El pack tiene 60 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.
- La cuantizacion agresiva de los expertos enrutados (1,75 y 3,25 bpw) puede degradar tareas fuera de las evaluadas por el autor.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/qwegnai/ERNIE-5.5-Flash-Preview-QWP-Mixed
- Modelo base: https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview
- Variante Fast: https://huggingface.co/qwegnai/ERNIE-5.5-Flash-Preview-QWP-Mixed-Fast
- Motor Qwegn: https://github.com/qwegnai/qwegn
