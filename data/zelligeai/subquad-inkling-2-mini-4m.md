# ZelligeAI/SubQuad-Inkling-2-Mini-4M

## Resumen

SubQuad-Inkling-2-Mini-4M es un fine-tune de Inkling-2-Mini (Thinking Machines) desarrollado por ZelligeAI que amplia la ventana de contexto del modelo base de 1M a 4 millones de tokens. El modelo mantiene la arquitectura original de 24 capas (20 con sliding window de 1.024 tokens y solo 4 de atencion global) y anade una actualizacion de pesos LoRA de 794.624 parametros aplicada sobre las 10 proyecciones globales en BF16, mas un plugin de atencion dispersa (`subq_s2_plugin`) con un indexer destilado de 2,13M parametros y un arbol semantico causal de dos niveles.

La propuesta tecnicamente relevante es operar a 3,93M de tokens con prefill casi plano (3.880 tok/s en una AMD MI325X, ~2,31x frente a extrapolacion densa) y sin modificar los pesos base ni requerir un fork de vLLM: el plugin se instala como paquete estandar `vllm.general_plugins` y funciona tanto en CUDA como en ROCm.

Es relevante ahora porque ataca directamente el cuello de botella de la atencion cuadratica en escenarios de agentes de codigo multi-repo y recuperacion multi-salto, donde las ventanas de 1-2M obligan a compactacion frecuente. El modelo esta publicado bajo Apache-2.0, en safetensors, con la mayoria de sus pesos en 8 bits (tag `modelopt`), y el repo ocupa 20,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida: 24 capas (20 con sliding window de 1.024 tokens + 4 capas de atención global); plugin de atención dispersa con indexer destilado y árbol semántico causal de dos niveles |
| Parametros totales | No disponible (el tag de parámetros del repo es de recuento sin verificar; el modelo base indica `Inkling-2-Mini` sin cifra publicada en la información disponible) |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | 4.000.000 tokens (4x respecto al modelo base, que soporta 1M) |
| Tipos de cuantizacion | Pesos base en 8 bits (`modelopt`), proyecciones globales actualizadas en BF16; plugin soporta cuantización de KV en host RAM con `wht_int4` o `int8` vía BasinKV |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 20,2 GB); artefactos adicionales: `distilled_indexer_s2_v2.pt` (8,5 MB), `subq_s2_plugin`, `serve_subq_s2.sh`, `merge_receipt.json` |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini` (commit `5703cc20`) y conserva su layout de 24 capas: veinte capas aplican una ventana deslizante fija de 1.024 tokens y solo cuatro capas mantienen atención global que crece con la longitud de secuencia. La actualización a 4M se realiza con LoRA de rango 16 sobre 10 proyecciones globales BF16 (794.624 parámetros), fusionada en FP32 y convertida a BF16; las capas de sliding window, los expertos cuantizados, los pesos de visión y la cabeza draft DSpark no se tocan. El receptor de fusión está documentado en `merge_receipt.json`.

Sobre esas cuatro capas globales se sustituye la lectura densa de campo lejano por un esquema de atención dispersa implementado en `subq_s2_plugin`, un plugin en Python puro para vLLM (CUDA y ROCm, sin fork ni compilación C++). Dicho plugin incorpora un indexer destilado de 2,13M parámetros (`distilled_indexer_s2_v2.pt`) y un árbol semántico causal de dos niveles. Existe también un modo denso equivalente que no requiere el plugin. La model card no detalla el volumen de tokens de entrenamiento ni composición del dataset, y se refiere a un post de investigación de Zellige para metodología, ablaciones y caveats experimentales.

## Capacidades

- Generación de texto y conversación multiturno en inglés.
- Manejo de contextos extremos: hasta 4M de tokens, con resultados validados a 3,93M en recuperación multi-salto.
- Recuperación multi-salto: pasa 6/7 tareas de formato libre a 3,93M tokens en modo disperso, incluyendo una cadena de 3 saltos hacia 3,65M tokens atrás.
- Agentes de codigo: ejecuta tool calling nativo multi-turno (dos turnos verificados) y redujo los turnos de corrección de dialecto SQLGlot un 48% (182 vs 352) sin compactaciones en tres ejecuciones multi-repo.
- Razonamiento con etiquetas think (parser `inkling` en vLLM) y function calling nativo (`--enable-auto-tool-choice --tool-call-parser inkling`).
- Extracción estructurada de alta fidelidad: 26/26 campos JSON exactos en archivos Python recuperados a 3,71M tokens en modo denso.
- Soporte de despliegue en vLLM con plugin en CUDA (H200) y ROCm (MI325X), con offload de KV a RAM del host opcional.

## Casos de uso

- Refactorización multi-repo: cargar el árbol de código completo de varios repositorios en una sola ventana de 4M sin compactar. El modelo evita reseteos de contexto y reduce los turnos de corrección en un 48% según la medicion del autor, lo que ahorra tambien llamadas a la API.
- Agentes de codigo de larga duracion: con tool calling y parser de razón de `inkling`, mantener estado de una sesión agentica de horas sin compactación forzada. Útil cuando el historial de herramientas crece rápido por respuestas JSON de gran tamaño.
- Recuperación de evidencia en corpus masivos: localizar y encadenar hechos a 3,5M tokens de distancia con modo disperso; permite búsqueda multi-salto sobre logs, expedientes o bienes documentales que no caben en 256K.
- Auditoría y extracción estructurada de archivos: recuperar campos JSON exactos (verificado 26/26) sobre documentos largos de codigo o configuracion a 3,7M tokens.
- Asistentes de analisis de codigo legacy: procesar un monorepo completo en una sola pasada en lugar de fragmentarlo, manteniendo coherencia entre definiciones y usos a larga distancia.
- Investigación sobre atencion dispersa: por su plugin abierto y por el modo denso de referencia, sirve como base para comparar esquemas de recuperacion diferencial en atencion global sin reentrenar el modelo base.
- Servicio con offload a RAM: con BasinKV (`wht_int4`/`int8`) desplegar una ventana de 4M en una unica H100 de 80 GB reubicando KV lejana en memoria de host.

## Benchmarks y rendimiento

| Benchmark / tarea | Resultado | Condiciones |
|---|---|---|
| Prefill a 3,93M tokens (disperso) | 3.880 tokens/s, casi plano (~2,31x frente a extrapolación densa) | AMD MI325X, `g=64` fijo |
| Prefill a 3,93M tokens con routing adaptativo | 2.913 tokens/s | AMD MI325X, `SUBQ_S2_ADAPTIVE_SPLIT_G=16` |
| Tareas libres a 3,93M (multi-salto y tool use) | 6/7 | Modo disperso |
| Recuperación exacta JSON (archivo Python a 3,71M) | 26/26 campos | Modo denso atencion global |
| Turnos de corrección SQLGlot (3 ejecuciones multi-repo) | 182 vs 352 del base (+48% menos) con 0 compactaciones | Frente al base 1M con compactación (que pasó 49/66 tests vs 38/66) |
| Needle live 1,06M en H100 (con BasinKV) | 3.439 tokens/s, 40,8 GiB VRAM pico y 22,1 GiB RAM host | `wht_int4` offload |
| Smoke test vLLM | H200 CUDA hasta 167,9K tokens; MI325X ROCm hasta 115,7K tokens | Modo eager, entorno real |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Sin offload de KV, una ventana completa de 4M exige al menos 122 GiB de KV cache; el autor recomienda una GPU clase 256 GB.
- Recomendaciones explicitas: H200 (141 GB) con `SUBQ_S2_MAX_MODEL_LEN=2000000` o `--max-model-len 2000000` en denso; MI325X para entorno ROCm; H100 80 GB con BasinKV y `GPU_MEMORY_UTILIZATION=0.33 MAX_NUM_SEQS=1 MAX_NUM_BATCHED_TOKENS=2048` arranca un servidor configurado a 4M en 25,6 GiB de VRAM.
- En consumer GPU no hay datos publicados de ejecución de una ventana de 4M; el repo pesa 20,2 GB, por lo que en tarjetas de 24 GB habría que recurrir a modo reducido y cuantización adicional, no documentada en la ficha.
- Despliegue: vLLM (con el plugin `subq_s2_plugin` o en modo denso), script `serve_subq_s2.sh`, BasinKV ≥0.2.1 para offload de KV a RAM; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill medido entre 2.913 y 3.880 tok/s según modo; no hay cifras de decoding publicadas en la información disponible.

## Comparativa con modelos similares

No se han encontrado modelos comparables con datos publicados en la información disponible que permitan una tabla rigurosa. La referencia natural es el propio modelo base:

| Aspecto | SubQuad-Inkling-2-Mini-4M | Inkling-2-Mini (base) |
|---|---|---|
| Contexto | 4M (ampliado 4x) | 1M |
| Capas | 24 (20 SW + 4 global) | 24 (misma estructura) |
| Licencia | Apache-2.0 | Apache-2.0 (segun el repo, que lo cita como licencia base) |
| Atención | Plugin disperso opcional o denso | Densa |
| Coste de turnos SQLGlot | 182 | 352 (con compactación) |

## Limitaciones y advertencias

- Solo inglés: la model card declarara unicamente `en`, por lo que un uso multilingüe no está respaldado.
- El modo disperso degrada respecto al denso: 6/7 tareas frente a 26/26 campos JSON en exactitud densa; para aplicaciones de precisión estricta conviene el camino denso y memoria de 256 GB.
- La ventana de contexto cubre prompt y completion; hay que reservar `max_tokens` para las trazas de razonamiento.
- Las mediciones son del autor y verificadas en entornos acotados (hasta 167,9K tokens en CUDA y 115,7K en ROCm en modo eager), no con una ventana de 4M completa en GPU; la extrapolación a 3,93M es experiment可她 con las configuraciones documentadas.
- El repositorio tiene solo 2 descargas y 0 likes; no hay validación comunitaria todavía.
- Las cuantizaciones del plugin (`wht_int4`, `int8`) introducen pérdida en la KV lejana; el autor no publica una cuantificación del impacto por tarea.
- El artefacto `distilled_indexer_s2_v2.pt` es un formato propio de Zellige y exige instalar el plugin con `--no-deps --no-build-isolation`; una instalación de vLLM que cambie de versión puede romper la compatibilidad.
- Aunque la licencia es Apache-2.0, la kabellia de pesos base y los pesos de visión/expertos cuantizados heredan las condiciones del modelo original; revisar su model card antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/ZelligeAI/SubQuad-Inkling-2-Mini-4M
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper: https://zellige.ai/research/subquad-4m
- BasinKV v0.2.1: https://github.com/zellige-ai/basinkv/releases/tag/v0.2.1
- Ficha de fusión: https://huggingface.co/ZelligeAI/SubQuad-Inkling-2-Mini-4M/blob/main/merge_receipt.json
