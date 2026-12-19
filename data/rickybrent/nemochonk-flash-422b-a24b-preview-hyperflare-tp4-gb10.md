# rickybrent/NemoChonk-Flash-422B-A24B-Preview-HYPERFLARE-TP4-gb10

## Resumen

NemoChonk-Flash-422B-A24B-Preview HYPERFLARE (TP4, GB10) es un paquete de runtime precompilado por el usuario rickybrent para el modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`, un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) con 422.000 millones de parametros totales y 24.000 millones activos por token, desarrollado por Mistral AI. El paquete no es un modelo nuevo, sino una exportacion lista para desplegar sobre Hyperflare 0.7.7 (Orbit) en un cluster de cuatro NVIDIA DGX Spark (GB10, `sm_121`) con paralelismo tensorial TP4 sobre un anillo RoCEv2.

El modelo resuelve el problema de servir un MoE de gran escala con ventana de contexto de 1.048.576 tokens y vision nativa (Pixtral) en hardware de escritorio de NVIDIA, usando cuantizacion MXFP4 para los expertos enrutados, KV cache en FP8 con bloques de 128 y decodificacion especulativa adaptativa MTP-7. Su relevancia radica en que demuestra que un modelo de 422B puede ejecutarse con 71,17 GiB de memoria por nodo (259 GiB de paquete exportado) en cuatro DGX Spark, con throughput de 37-43 tok/s en decodificacion y 2.822 tok/s en prefill.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas Gated DeltaProduct (SSM/attention lineal), atencion Sparse MQA + DSA y vision Pixtral |
| Parametros totales | 422.000 millones (422B) |
| Parametros activos | 24.000 millones (24B) por token |
| Longitud de contexto | 1.048.576 tokens (paginas logicas de 64 tokens) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 (proyecciones GDP y draft head), FP8 block-128 (KV cache), BF16 (lm_head) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (Other) |
| Formato de pesos | Paquete de runtime Hyperflare (259 GiB, 229 archivos) sobre checkpoint `mistralai/NemoChonk-Flash-422B-A24B-Preview` |

## Arquitectura y entrenamiento

El modelo base combina 40 capas Gated DeltaProduct (mecanismo de atencion lineal/SSM), 12 capas de atencion Sparse MQA con KV en FP8 block-128 y atencion DSA de 8 cabezas con `topk=2048`, y 36 capas MoE con enrutamiento disperso de tipo Shortcut Latent en MXFP4. La vision es nativa mediante el codificador Pixtral, y el pipeline declarado es `image-text-to-text`. El paquete anade decodificacion especulativa adaptativa MTP-7 (hasta 7 tokens draft, anchuras 1, 2, 4 y 8) con draft head cuantizado en MXFP8.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. El paquete fue exportado con Hyperflare `v0.7.7`, FlashInfer `b12x`, PyTorch `2.14.1+cu132` y Triton `3.8.0`, y valida su `params.json` como byte-identico al del checkpoint upstream (revision `418b84aa0a1f4c912fe220f544f515a44b259389`).

## Capacidades

- Generacion de texto y razonamiento en modo `reasoning_effort` configurable (`low` y `high`).
- Aritmetica y matematicas: la validacion incluye `317*318-49 = 100757` con razonamiento correcto en `low` y `high`.
- Generacion de codigo: probado con implementaciones de LRU+TTL con tests y token bucket en Python.
- Vision nativa Pixtral: descripcion de imagenes (identificacion de color en PNG solido) y OCR (lectura de texto `FLARE-2026`).
- Tool calling paralelo: dos llamadas simultaneas (`get_weather`, `get_population`) validadas en una sola peticion.
- Salida estructurada con `json_schema` estricto y forwarding nativo de Jinja.
- Decodificacion especulativa adaptativa MTP-7 con aceptacion de drafts del 40-47 % en cargas de prosa y codigo.
- Contexto largo: needle-in-a-haystack sobre 13.479 tokens nuevos con recuperacion correcta de `DELTA-77319`.
- Capacidad multimodal image-text-to-text con 4 slots de imagen y concurrencia maxima de 16 peticiones.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 1.048.576 tokens de contexto, lo que permite mantener historiales extensos y documentacion de producto sin truncar, con tool calling paralelo para consultar sistemas internos.
- Generacion de codigo en produccion: soporta tool calling y salida JSON estricta, por lo que puede integrarse en pipelines de CI/CD para generar parches, ejecutar tests y devolver resultados estructurados con 42,69 tok/s en codigo Python.
- Analisis documental con OCR: la vision Pixtral permite extraer texto de imagenes y documentos escaneados (validado con OCR de `FLARE-2026` en 0,78 s), util para digitalizacion de facturas o formularios.
- Asistentes de razonamiento matematico: el modo `reasoning_effort="high"` produce cadenas de razonamiento mas largas (168 caracteres frente a 130 en `low`) para problemas aritmeticos y logicos, con 53,9 tok/s.
- Procesamiento de contexto largo en investigacion: la ventana de 1M tokens y el pool de KV de 4.194.304 tokens permiten analizar libros completos, repositorios o expedientes legales en una sola pasada, con prefill de 2.822,5 tok/s.
- Agentes multi-paso: la combinacion de tool calling paralelo, salida estructurada y especulacion MTP-7 reduce la latencia por paso (1,61 s en la prueba de dos herramientas), adecuada para agentes que encadenan llamadas.
- Despliegue en edge/escritorio de NVIDIA: cuatro DGX Spark con 71,17 GiB por nodo permiten servir el modelo en entornos sin acceso a centros de datos, con 117 s de arranque en frio.

## Benchmarks y rendimiento

Los datos disponibles son validaciones funcionales y de throughput del paquete exportado en 4x DGX Spark GB10 con `flare 0.7.7`, `seed=42` y temperatura fija 1.0:

| Prueba | Resultado | Latencia | Notas |
|---|---|---:|---|
| Razonamiento `low` (`317*318-49`) | PASS | 1,28 s | 100757, 47,4 tok/s, 37/66 drafts aceptados |
| Razonamiento `high` (`317*318-49`) | PASS | 1,55 s | 100757, 53,9 tok/s, 50/76 drafts aceptados |
| Tool calling paralelo | PASS | 1,61 s | 2 llamadas validas (Seattle, Tokyo) |
| Salida estructurada `json_schema` | PASS | 1,49 s | `{"animal":"fox","legs":4}` |
| Vision Pixtral (PNG rojo 64x64) | PASS | 1,49 s | "Red", 46,1 tok/s, 38/64 drafts |
| Vision Pixtral OCR (`FLARE-2026`) | PASS | 0,78 s | "FLARE-2026", 51,8 tok/s, 17/27 drafts |
| Prefill frio 13,5K + needle | PASS | 5,42 s | `DELTA-77319`, prefill 2.822,5 tok/s, decode 51,1 tok/s |

| Carga | Concurrencia | Tokens salida | Tiempo | E2E agg tok/s | Predicho tok/s | Aceptacion drafts |
|---|---:|---:|---:|---:|---:|---:|
| Prosa (512 tok) | C=1 | 512 | 13,53 s | 37,84 | 38,17 | 260/643 (40,4 %) |
| Python LRU+TTL+tests (512 tok) | C=1 | 512 | 11,99 s | 42,69 | 43,14 | 301/639 (47,1 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 71,17 GiB fijos por rank en el paquete TP4 (4 ranks), con 187,1 MiB de host mapeado y 0 B de peer views.
- GPU recomendadas: 4x NVIDIA DGX Spark (GB10, `sm_121`) conectadas por anillo RoCEv2 con ConnectX-7; el paquete esta compilado para `sm_121` y no es portable a otras arquitecturas sin reexportacion.
- Memoria de sistema: 116-117 GiB usados de 123 GiB por nodo, con 6,0-7,0 GiB libres.
- No cabe en GPU consumer estandar (RTX 4090, etc.) por el tamano del paquete (259 GiB) y la dependencia de `sm_121`.
- Opciones de despliegue: Hyperflare `v0.7.7` (Orbit) con `flare orbit run --roce-ring --roce-proxy --max-concurrency 16 --mtp-draft-tokens 7 --mtp-adaptive-verification`; requiere `flare >= 0.7.6` para las primitivas de frontend.
- Latencia y throughput: arranque en frio de 117 s hasta HTTP 200 en `/health`; decodificacion de 37-43 tok/s con concurrencia 1; prefill de 2.822,5 tok/s; pool de KV de 4.194.304 tokens (65.536 paginas x 64).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview (este paquete) | 422B totales / 24B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | Paquete Hyperflare TP4 para 4x DGX Spark |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B totales / 24B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | Checkpoint upstream en Hugging Face |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta compilado exclusivamente para `sm_121` (GB10 / DGX Spark); no funciona en A100, H100 ni GPUs consumer sin reexportacion.
- Requiere Hyperflare `>= 0.7.6` y `v0.7.7` recomendado; versiones anteriores no soportan `DELIMITED_ARGS_JSON`, `MAX_SIDE_PATCH_MERGE` ni el forwarding nativo de `json_schema`.
- La temperatura esta fijada a 1.0 por el contrato del modelo; no es configurable por peticion, lo que limita el control de determinismo.
- La licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" con terminos propios; es necesario revisar `LICENSE.md` antes de uso comercial.
- El repositorio no declara idiomas soportados; el soporte multilingue no esta verificado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; no hay evaluaciones de sesgo publicadas.
- El paquete ocupa 259 GiB en 229 archivos y requiere 4 nodos con 123 GiB de RAM cada uno, lo que limita su despliegue a infraestructura especifica.
- La concurrencia maxima es de 16 peticiones con 4 slots de imagen; cargas superiores requeriran escalado horizontal.
- El autor del repositorio (rickybrent) empaqueta trabajo upstream y no reclama autoria del modelo, la cuantizacion ni los kernels.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rickybrent/NemoChonk-Flash-422B-A24B-Preview-HYPERFLARE-TP4-gb10
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Resultados de benchmarks: carpeta `bench/` del repositorio
- Licencia: `LICENSE.md` en el repositorio
