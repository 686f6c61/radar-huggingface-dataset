# vwdubb/NemoChonk-Nano-95B-A7B-Uncensored-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-Basalt es un paquete de pesos en formato `.basalt` publicado por el usuario vwdubb a partir del checkpoint `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored`, una version "abliterated" (sin las capas de rechazo) del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Se trata de un modelo Mistral de arquitectura `mistral5` con mezcla de expertos (MoE) y 95.000 millones de parametros totales, de los que 7.000 millones estan activos por token ("A7B"), con soporte multimodal (torre de vision) y un bloque MTP (multi-token prediction) para decodificacion especulativa.

El paquete destaca por ser un reempaquetado sin perdida del release sin censura: los 14.336 expertos enrutados en precision MXFP4, la torre de vision y el drafter MTP son identicos byte a byte al modelo base oficial de Mistral, y solo 72 tensores residuales densos (bloques 8-35) fueron modificados por el proceso de abliteration. El repositorio ocupa 59,2 GB e incluye un unico archivo `.basalt` con secciones de expertos (46,2 GiB), tensores densos en MXFP8/BF16/F32 (8,9 GiB), tokenizer y metadatos.

Su relevancia radica en que permite ejecutar un modelo MoE de 95B con contexto de hasta 1.048.576 tokens y vision en una sola GPU, con el motor Basalt (v0.10.0 o superior) y cuantizacion nativa MXFP4 para los expertos, sin recomprimir ni degradar los pesos del release original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido denso+MoE (`mistral5`), 28 capas MoE, con torre de vision y bloque MTP |
| Parametros totales | 95B (segun nombre del modelo; desglose exacto no disponible) |
| Parametros activos | 7B (A7B, segun nombre del modelo) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, E2M1 + escalas UE8M0), MXFP8 (tensores densos, atencion dispersa y expertos compartidos), BF16 (embeddings, routers, vision tower), F32 (normas) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`other`) |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt); el checkpoint fuente en safetensors no esta incluido en este repo |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE hibrido denso+MoE de la familia `mistral5`, con 28 capas MoE y 14.336 expertos enrutados en precision MXFP4 (nibbles E2M1 con escalas UE8M0). Incluye una torre de vision para entrada de imagen y un bloque MTP (multi-token prediction) integrado en el propio release, que actua como drafter para decodificacion especulativa controlada por el flag `--spec`. La cache KV nativa es FP8 (por defecto) o INT8, con un consumo aproximado de 6,4 KB por posicion de pool, lo que hace viable el contexto de 1.048.576 tokens.

El proceso de abliteration del modelo base afecta solo a 72 tensores residuales densos (bloques 8-35); el resto de pesos (expertos, router, vision tower, MTP, embeddings y normas) es byte-identico a `mistralai/NemoChonk-Nano-95B-A7B-Preview`. La conversion a `.basalt` se realizo con el conversor oficial `jesdga95/basalt` v0.10.0 y se verifico con `convert.py --verify`: todas las secciones SHA-256 OK, 49.627.004.928 bytes de expertos repetidos del release y 1.048 tensores GGUF comparados byte a byte sin diferencias. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO. El autor indica los parametros de muestreo recomendados: temperature 1.0, top_p 1.0, min_p 0.005.

## Capacidades

- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`).
- Entrada multimodal texto+imagen mediante la torre de vision, que se carga desde el propio paquete con `--vision dynamic`.
- Decodificacion especulativa nativa gracias al bloque MTP incluido en el release (controlada con `--spec`).
- Contexto muy largo de hasta 1.048.576 tokens, con cache KV FP8/INT8 de bajo coste por posicion.
- Ejecucion MoE de 95B con 7B activos por token, apta para una sola GPU o modo `--gpu-mode split`.
- Modelo "uncensored"/abliterated: no aplica las capas de rechazo del modelo base en los bloques 8-35.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Analisis de documentos extensos: el contexto de 1.048.576 tokens permite procesar libros completos, expedientes o bases de codigo en una sola pasada, con cache KV FP8 de ~6,4 KB por posicion.
- Procesamiento de imagenes con texto: la torre de vision integrada permite describir, clasificar o extraer informacion de imagenes combinadas con instrucciones largas.
- Generacion de codigo y asistencia tecnica: el modelo MoE de 95B con 7B activos ofrece capacidad de razonamiento a coste de inferencia reducido, adecuado para tareas de codigo en entornos con una sola GPU.
- Investigacion sobre modelos sin censura: util para estudiar el efecto de la abliteration en 72 tensores residuales frente al modelo base de Mistral, ya que el resto de pesos es byte-identico.
- Despliegue en produccion con decodificacion especulativa: el bloque MTP integrado y `--spec` permiten reducir latencia en generacion autoregresiva sin un drafter externo.
- Evaluacion comparativa de cuantizacion MXFP4: al ser un repack sin perdida, sirve como referencia para medir el impacto real de MXFP4 en expertos frente a otros formatos.
- Razonamiento de alto esfuerzo: los modos `low`/`high`/`max` permiten ajustar el coste computacional segun la tarea (por ejemplo, `max` para problemas complejos y `low` para respuestas rapidas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete pesa 59,2 GB en disco (46,2 GiB de expertos MXFP4 + 8,9 GiB de tensores densos/sparse/vision); se necesita al menos una GPU con ~60-64 GB de VRAM para cargar el modelo completo en una sola tarjeta, mas el espacio de cache KV (FP8, ~6,4 KB por posicion de pool).
- GPU recomendadas: H100 80GB, A100 80GB o GPUs con >=64 GB de VRAM para una sola tarjeta; el motor admite `--gpu-mode split` para repartir entre varias GPUs sin necesidad de peer.
- Cabe en consumer GPU: no en tarjetas de 24 GB (RTX 4090) con el modelo completo; el reparto entre varias GPUs consumer no esta documentado en la informacion disponible.
- Opciones de despliegue: motor Basalt v0.10.0 o superior (`basalt serve --model ...`), con `--gpu-mode split`, `--vision dynamic`, `--spec` y cache KV `fp8` (por defecto) o `int8`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-Basalt | 95B totales / 7B activos | 1.048.576 | Mistral 5 Ecosystem Open-Weight | `.basalt` | Repack sin perdida del release uncensored, con vision y MTP |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B / 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | safetensors (checkpoint Mistral) | Modelo base directo, con 72 tensores abliterated |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos | no disponible | Mistral 5 Ecosystem Open-Weight | safetensors (checkpoint Mistral) | Release oficial de Mistral, sin abliteration |

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration en 72 tensores residuales (bloques 8-35), lo que elimina o reduce los mecanismos de rechazo; puede generar contenido inapropiado o danino y requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones; como cualquier modelo generativo de gran escala, puede producir informacion falsa con apariencia plausible.
- Idiomas soportados no disponibles; no se puede garantizar calidad multilingue.
- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones de uso comercial; es necesario revisar `LICENSE.md` antes de desplegar en produccion.
- El formato `.basalt` solo es compatible con el motor Basalt v0.10.0 o superior; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- El modelo no esta afiliado a OpenUncensored ni a Mistral AI, segun el propio autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validacion por la comunidad.
- El contexto de 1.048.576 tokens es el maximo teorico; el rendimiento real con contextos extremos no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/vwdubb/NemoChonk-Nano-95B-A7B-Uncensored-Basalt
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base oficial: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Conversor Basalt: https://github.com/jesdga95/basalt
