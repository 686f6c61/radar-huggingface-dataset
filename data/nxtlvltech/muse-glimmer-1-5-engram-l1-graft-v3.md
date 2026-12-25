# nxtlvltech/Muse-Glimmer-1.5-Engram-L1-Graft-V3

## Resumen

Muse-Glimmer-1.5-Engram-L1-Graft-V3 es un adaptador de memoria aumentada ("engram graft") de 156,08 MiB publicado por nxtlvltech (Mark Abass) bajo licencia Apache-2.0. Su funcion es conectar una tabla de consulta ("lookup table") de tipo Engram congelada, procedente de la capa 1 de DeepSeek-V4.1-Flash-1214, sobre el modelo base Muse-Glimmer-1.5-30B de meta-models, sin redistribuir ni modificar los pesos de ninguno de los dos modelos.

El adaptador no incluye pesos derivados de terceros: el repositorio solo distribuye los pesos del adaptador (proyeccion de capa 1 y puerta dispersa, entrenados en regimen clean-room), un generador de manifiestos (`make-engram-json.py`) y un runner independiente en PyTorch (`run_engram_pytorch.py`). Para ejecutarlo, el usuario debe aportar localmente tanto el modelo Muse-Glimmer-1.5-30B como el shard de la capa 1 de DeepSeek-V4.1 (94,6 GiB, formato FP8 E4M3 + UE8M0) y su `tokenizer.json`.

Es relevante ahora porque propone una via de inyeccion de conocimiento condicional de bajo coste (un unico hook en la capa 1, con interruptor exacto mediante `--engram-graft-alpha 0.0`) que funciona en GPU Intel Arc Pro B70/B60 via SYCL nativo (141-223 tok/s, +0,30 ms por paso) y en cualquier otra GPU (CUDA, ROCm, XPU, MPS o CPU) mediante PyTorch. Se trata de una version preliminar `v1.5.0-rc1` con 260 descargas y 8 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de acoplamiento sobre transformers: proyeccion residual y puerta dispersa ("sparse gate") en la capa 1, conectadas a una tabla Engram de memoria condicional por sufijo causal UTF-8 |
| Parametros totales | No disponible para el adaptador; fichero de 163.656.600 bytes (156,08 MiB). El modelo base declarado es Muse-Glimmer-1.5-30B (30B segun su nombre) y el donante DeepSeek-V4.1-Flash-1214 |
| Parametros activos | No disponible |
| Longitud de contexto | 16.384 tokens (valor usado en la configuracion de ejemplo del servidor `bline-server`) |
| Tipos de cuantizacion | El shard donante esta en FP8 E4M3 + UE8M0; los runners admiten BF16 e int8 (KV cache `--kv int8`); el pipeline SYCL cita pesos W4G32 y drafter int4. No se documentan GGUF ni AWQ/GPTQ para el adaptador |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`muse_engram_l1_graft_v3.safetensors`) |

## Arquitectura y entrenamiento

El componente distribuido es un adaptador ligero que actua como puente de la tabla de consulta Engram de la capa 1 de DeepSeek-V4.1 hacia el modelo Muse-Glimmer-1.5-30B congelado. Tecnicamente se compone de una proyeccion residual de capa 1 y una puerta dispersa ("sparse gate") que selecciona entradas de la tabla condicional de memoria, indexada por sufijos causales UTF-8 deterministas. La consulta a la tabla del donante se hace con `os.pread` en tiempo O(1), sin copiar a RAM el shard completo de 94,6 GiB (el runner PyTorch declara menos de 50 MB de RAM de host adicional). El efecto es inyectar senales de memoria condicional en la capa 1 sin modificar los pesos base.

No se proporcionan datos sobre volumen de entrenamiento, composicion del dataset ni uso de RLHF o DPO. El autor destaca que los pesos del adaptador son clean-room (no redistribuyen pesos de DeepSeek ni de Meta) y que el acoplamiento puede desactivarse de forma exacta con `--engram-graft-alpha 0.0` (delta de logits 0,0; 5/5 de paridad codiciosa en chat y 20/20 en QA segun la model card). El shard donante debe obtenerse aparte de `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revision `8108c1f477ea07125394e8be834696f6f9b13cfe`, licencia MIT).

## Capacidades

- Generacion de texto en ingles sobre el modelo base Muse-Glimmer-1.5-30B, con recuperacion de conocimiento condicional mediante la tabla Engram inyectada en la capa 1.
- Interruptor de activacion limpio (`--engram-graft-alpha 0.0`), que permite comparar la respuesta con y sin adaptador de forma reproducible.
- Ejecucion multi-backend: SYCL nativo en Intel Arc Pro B70/B60 (ESIMD XMX BF16 DPAS), PyTorch/transformers en CUDA, ROCm, XPU, MPS y CPU.
- Decodificacion especulativa integrada en el servidor B-Line mediante un drafter del modelo base (opciones `--drafter`, `--drafter-tree`, `--drafter-int4`).
- Compatibilidad con cuantizacion int8 de KV cache y pesos W4G32 en el pipeline SYCL, con cache de filas LFU de 8 GiB en disco con `O_DIRECT`.
- Soporte de plantilla de chat del modelo base en el runner PyTorch (`--chat`).
- No se documentan tool calling, capacidades multimodales, de audio ni modo de razonamiento explicito.

## Casos de uso

- Recuperacion de conocimiento especifico de dominio sin reentrenar: al inyectar una tabla Engram ya entrenada en la capa 1, el modelo recupera respuestas tecnicas concretas (por ejemplo, el metodo de biselado de CadQuery, `bevelEdges()` frente a `chamfer`) sin actualizar el modelo de 30B.
- Evaluacion comparativa de adaptadores de memoria: el interruptor `alpha` permite ejecutar sin cambios de codigo tres condiciones (base sin hook, `alpha=0.0` y `alpha=1.0`) en una sola pasada con `--compare-base`, util en pipelines de validacion.
- Inferencia en estaciones con GPU Intel Arc Pro B70/B60: el servidor B-Line en SYCL ofrece 141-223 tok/s con +0,30 ms por paso, adecuado para despliegues de baja latencia en hardware Intel sin CUDA.
- Investigacion en modelos aumentados por memoria condicional: el codigo de consulta con `os.pread` en O(1) (<50 MB de RAM de host) permite explorar tablas de 94,6 GiB en maquinas con 16-32 GB de RAM.
- Prototipado rapido en portatiles con Apple Silicon o AMD: el runner `run_engram_pytorch.py` auto-detecta MPS, ROCm o CUDA y permite validar el efecto del adaptador en BF16 antes de pasar a produccion.
- Servicios de chat en ingles con ventana de 16.384 tokens: configuracion del servidor con una ranura, KV en int8 y decodificacion especulativa para escenarios conversacionales o de QA tecnico.
- Diagnostico de deriva de estilo: el adaptador corrige fisuras de parada observadas en el modelo base (la model card cita la eliminacion de la fuga `.assistant to=user` en preguntas sobre el efecto Compton).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo reporta verificaciones cualitativas y paridades:

| Comprobacion | Resultado declarado |
|---|---|
| Paridad bit-exacta con `alpha=0.0` frente a transformers sin hook | 4/4 coincidencias exactas (`exact_match=True`) en 2x Intel B70 XPU, BF16 |
| Paridad en chat codicioso con `alpha=0.0` | 5/5 identicas |
| Paridad en QA con `alpha=0.0` | 20/20 identicas |
| Throughput en Intel Arc Pro B70/B60 con B-Line SYCL | 141-223 tok/s, +0,30 ms por paso |
| Sobre coste del hook | `FAULT_DELTA = 0` reportado |
| Correcciones con `alpha=1.0` | `bevelEdges()` a `chamfer`, `heliopause`, efecto Compton, `use_nodes` |

## Requisitos de hardware

- Adaptador: 156,08 MiB en disco, carga minima en GPU; los pesos base de Muse-Glimmer-1.5-30B no se incluyen y determinan el grueso de la VRAM.
- Shard donante de DeepSeek-V4.1: 94,6 GiB en disco (no en RAM; la lectura es con `os.pread` y consumo de host por debajo de 50 MB).
- GPU objetivo principal: Intel Arc Pro B70/B60 con SYCL nativo y 8 GiB reservados como `RowCache` en disco con `O_DIRECT`.
- Otras GPU: NVIDIA CUDA, AMD ROCm, Intel XPU y Apple MPS via `run_engram_pytorch.py`; tambien funciona en CPU.
- No se especifica VRAM total minima para el modelo de 30B en BF16 en la informacion disponible; no se confirma compatibilidad con GPU de consumo en los datos proporcionados.
- Despliegue: servidor `bline-server` (C++20/SYCL, B-Line v1.5.0-rc1) o `run_engram_pytorch.py` con PyTorch + transformers + safetensors. No se listan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 141-223 tok/s con +0,30 ms por paso en 2x B70 con las opciones de la model card.

## Comparativa con modelos similares

No hay datos de modelos comparables publicados en la informacion disponible. La tabla recoge solo los datos conocidos de los dos modelos base referenciados; el resto de campos no esta disponible.

| Modelo | Rol | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B | Modelo base de 30B (segun su nombre); no se exige redistribucion | No disponible | No disponible en la informacion | Requiere copia local del usuario |
| DeepSeek-V4.1-Flash-1214 | Donante de la tabla Engram de capa 1 y del tokenizer | No disponible | MIT | Checkpoint completo con 48 shards; solo se necesita `model-00047-of-00048.safetensors` (94,6 GiB) |
| Muse-Glimmer-1.5-Engram-L1-Graft-V3 | Adaptador de 156,08 MiB sobre los dos anteriores | 16.384 tokens (configuracion de ejemplo) | Apache-2.0 | Hugging Face, 260 descargas |

## Limitaciones y advertencias

- Estado pre-release `v1.5.0-rc1` opt-in: puede cambiar sin aviso y no se recomienda para produccion critica.
- Requiere que el usuario descargue y gestione por su cuenta 94,6 GiB del shard de DeepSeek-V4.1 y la copia local del modelo de 30B; el repositorio no es autosuficiente.
- Solo admite ingles; no hay soporte multilingue documentado.
- La ventana de contexto documentada en la configuracion de ejemplo es de 16.384 tokens, inferior a lo habitual en modelos de 30B de ultima generacion.
- Riesgo de dependencia de la revision exacta del shard donante (`8108c1f...`): otros shards o revisiones podrian no coincidir con el manifiesto generado por `make-engram-json.py`.
- El adaptador inyecta conocimiento condicional de un dominio concreto (procedente de la tabla Engram); fuera de ese dominio el efecto puede ser nulo o introducir sesgos, y no se documenta evaluacion sobre alucinacion.
- Las verificaciones reportadas (4/4, 5/5, 20/20 y cuatro correcciones) son de muestra pequena y autoinformadas; no sustituyen a una evaluacion de benchmarks estandar.
- La licencia Apache-2.0 aplica solo a los pesos del adaptador; el uso de los modelos base y donante queda sujeto a sus licencias respectivas (MIT en el caso de DeepSeek-V4.1).
- La configuracion SYCL cita pesos W4G32 del modelo base y un drafter int4: la calidad de la combinacion cuantizada no esta medida en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-Engram-L1-Graft-V3
- Modelo donante DeepSeek-V4.1-Flash-1214: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Modelo base Muse-Glimmer-1.5-30B: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Release del servidor B-Line v1.5.0-rc1: https://github.com/nxtlvlyt/b-line/releases/tag/v1.5.0-rc1
