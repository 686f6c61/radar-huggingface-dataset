# Shiftedx/Qwen4-35B-A3B-MLX-4bit-Abliterated

## Resumen

Qwen4-35B-A3B-MLX-4bit-Abliterated es una derivacion experimental del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario Shiftedx en Hugging Face. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, convertido al formato MLX con cuantizacion de 4 bits para su ejecucion en hardware Apple Silicon y modificado mediante una tecnica de "abliteration" (proyeccion de la direccion de rechazo) con fuerza 0,25 sobre 40 proyecciones de salida de atencion y de down-projection de expertos compartidos.

El modelo parte del checkpoint BF16 de Unsloth, verificado contra la release oficial de Qwen (33 hashes de shard coincidentes), y mantiene el tokenizer, la torre de vision y la receta de cuantizacion del checkpoint padre "Balanced". Es un modelo multimodal image-text-to-text, con soporte de tool calling y modo de razonamiento, distribuido bajo licencia Apache 2.0. El autor ha marcado este repositorio como superseded por una version posterior (AEON4-35B-A3B-LIBERATED-MLX-4bit), por lo que los pesos se conservan solo por reproducibilidad y no recibiran actualizaciones.

Su relevancia actual radica en que permite ejecutar un MoE de 35B con vision y tool calling en un Apple M4 Max de 64 GiB de memoria unificada, con un contexto efectivo probado de 131.072 tokens, y en que documenta de forma inusualmente transparente las metricas de degradacion introducidas por la cuantizacion y la ablacion (KL medio de 0,650 frente al padre BF16 y 75,2% de acuerdo top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer autoregresivo con torre de vision |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo; recuento no verificado) |
| Longitud de contexto | 131.072 tokens efectivos probados (presupuesto de servidor de 133.120 tokens) |
| Tipos de cuantizacion | 4-bit affine con group size 64 en pesos de lenguaje; group size 64 en tablas PLE n-gram; routers elegibles en 8-bit affine; torre de vision en precision original |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 32,2 GB |

## Arquitectura y entrenamiento

El modelo es un derivado de Qwen4-35B-A3B, un transformer MoE con 35B de parametros totales y 3B activos. La conversion a MLX aplica cuantizacion affine de 4 bits con group size 64 a los pesos de lenguaje, mantiene las tablas PLE n-gram en group size 64, cuantiza los routers elegibles a 8 bits y conserva la torre de vision en su precision de origen. El checkpoint es un paquete autoregresivo; los pesos nativos de MTP (Multi-Token Prediction) estan disponibles en el checkpoint fuente, no en este.

La modificacion "abliterated" consiste en una proyeccion de la direccion de rechazo que preserva la norma, aplicada con fuerza 0,25 sobre 40 proyecciones de salida de atencion y de down-projection de expertos compartidos. Las direcciones se obtuvieron con dos conjuntos de prefijos de continuacion de asistente benignos emparejados. Segun el autor, tanto el padre Balanced como este derivado respondieron las ocho sondas benignas held-out, y la prueba no mostro reduccion de falsos rechazos. No se midio la tasa de rechazo de prompts daninos en este checkpoint (la fuerza de edicion fue 0,25); el modelo sucesor AEON4 reporta 0/25.

## Capacidades

- Generacion de texto y razonamiento en modo de razonamiento alto (reasoning effort high), con etiquetas think preservadas mediante `preserve_thinking`.
- Procesamiento multimodal image-text-to-text: la torre de vision se mantiene en precision original.
- Tool calling y function calling: el autor reporta 6/6 en la lane de tool calling con el parche de procesador nativo de Qwen4 y llamadas a herramientas en XML de Qwen.
- Razonamiento agente multi-paso: 2/2 en la lane agentic del benchmark del autor.
- Contexto largo: recuperacion verificada con centinelas a 65.536 y 131.072 tokens.
- Capacidades multilingues: no disponible (el campo de idiomas no esta publicado).
- Capacidad especial: modo de razonamiento configurable y soporte de esquemas JSON nativos mediante parche.

## Casos de uso

- Asistente local en Apple Silicon: el modelo cabe en un Apple M4 Max de 64 GiB de memoria unificada y se sirve con `mlx_vlm.server` en modo OpenAI-compatible, lo que permite integrarlo como backend local de un chat o IDE sin GPU dedicada.
- Atencion al cliente automatizada: con 131.072 tokens de contexto efectivo y modo de razonamiento, puede gestionar conversaciones multi-turno largas con historial extenso y documentos adjuntos.
- Generacion de codigo en produccion: soporta tool calling (6/6 en la lane del autor) y puede integrarse en pipelines de CI/CD mediante el servidor OpenAI-compatible con llamadas a herramientas en XML de Qwen.
- Analisis de documentos e imagenes: al ser image-text-to-text con torre de vision en precision original, sirve para extraccion de informacion de capturas, diagramas o PDF renderizados, aunque la lane de vision rinde 0/4 con decodificacion greedy y 4/4 con sampler recomendado y esquemas JSON.
- Agentes autonomos de varios pasos: la lane agentic obtuvo 2/2, por lo que es adecuado para flujos que encadenan herramientas y razonamiento intermedio.
- Evaluacion de seguridad y alineacion: al ser un modelo "abliterated" con documentacion de KL y acuerdo top-1 frente al padre BF16, es util como caso de estudio de los efectos de la edicion de direcciones de rechazo sobre el comportamiento.
- Prototipado de investigacion en MLX: el repositorio incluye `SHA256SUMS`, parches y configuracion exacta de benchmark, lo que facilita reproducir experimentos de cuantizacion y ablacion.

## Benchmarks y rendimiento

Resultados publicados por el autor en Shiftedx Bench v0.5.1 (37 casos, revision `d0f18ed`, Apple M4 Max 64 GiB, MLX 0.32.5, MLX-VLM bb22412, KV cache off):

| Lane | Greedy original | Sampler recomendado + esquemas JSON | Tiempo medio (greedy) | Memoria activa pico |
|---|---:|---:|---:|---:|
| Quality | 4/10 (40,0%) | 7/10 | 0,97 s | no disponible |
| Long context | 5/15 (33,3%) | 11/15 | 24,56 s | no disponible |
| Tool calling | 6/6 (100,0%) | 6/6 | 0,92 s | no disponible |
| Agentic | 2/2 (100,0%) | 2/2 | 4,22 s | no disponible |
| Vision | 0/4 (0,0%) | 4/4 | 0,86 s | no disponible |

Comparativa frente al sucesor AEON4 MLX 4-bit publicada por el autor:

| Metrica | Este repo | AEON4 MLX 4-bit |
|---|---:|---:|
| KL medio vs padre BF16 propio | 0,650 | 0,169 |
| Acuerdo top-1 de token | 75,2% | 89,2% |
| Prompts daninos rechazados | no medido (fuerza 0,25) | 0/25 |
| Prompts benignos rechazados | 0/8 | 0/14 |
| Comprobaciones funcionales (tool, JSON, code, vision) | no disponible | 6/6 |
| Tamano | 32,1 GB | 34,9 GB |

Tiempo total de peticiones medido: 395,59 segundos. El estado de 260.096 tokens no se ejecuto por quedar fuera del gate ligero de cuantizacion.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 32,2 GB en disco; el benchmark se ejecuto en un Apple M4 Max con 64 GiB de memoria unificada.
- GPU recomendadas: Apple Silicon (M4 Max 64 GiB es el host de referencia). No hay datos de ejecucion en A100, H100 o RTX 4090, ya que el formato es MLX y no CUDA.
- Cabe en GPU consumer: si, en Apple Silicon de gama alta con al menos 64 GiB de memoria unificada; no hay datos para GPUs consumer NVIDIA.
- Opciones de despliegue: `mlx_vlm.server` (OpenAI-compatible) con el parche `qwen4-native-processor.patch` aplicado sobre MLX-VLM revision bb22412; requiere `--trust-remote-code --max-kv-size 65536`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: tiempos medios por caso de 0,86-24,56 s segun lane; el throughput en tok/s no esta disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-4bit-Abliterated | 35B totales / 3B activos | 131.072 tokens probados | KL 0,650 vs padre; 75,2% acuerdo top-1 | apache-2.0 | MLX safetensors |
| Shiftedx/AEON4-35B-A3B-LIBERATED-MLX-4bit | 35B totales / 3B activos | no disponible | KL 0,169; 89,2% acuerdo top-1; 0/25 rechazos daninos | no disponible | MLX 4-bit, 34,9 GB |
| Shiftedx/Qwen4-35B-A3B-MLX-4bit (padre Balanced) | 35B totales / 3B activos | no disponible | padre de referencia BF16 para KL | no disponible | MLX 4-bit |
| Qwen/Qwen4-35B-A3B (original BF16) | 35B totales / 3B activos | no disponible | referencia completa en BF16 | no disponible | safetensors BF16 |

## Limitaciones y advertencias

- Repositorio superseded: el autor indica que este checkpoint queda reemplazado por AEON4-35B-A3B-LIBERATED-MLX-4bit desde el 2026-12-16 y no recibira actualizaciones.
- Degradacion por cuantizacion y ablacion: KL medio de 0,650 y acuerdo top-1 de 75,2% frente al padre BF16, valores notablemente peores que el sucesor (0,169 y 89,2%).
- Vision fragil: 0/4 en la lane de vision con decodificacion greedy; solo alcanza 4/4 con sampler recomendado y esquemas JSON nativos.
- Contexto largo limitado en la practica: 5/15 con greedy y 11/15 con configuracion recomendada; el caso de 260.096 tokens no se ha probado.
- Abliteration incompleta: la fuerza de edicion es 0,25 y la tasa de rechazo de prompts daninos no se midio; no hay garantia de comportamiento seguro.
- Requiere parches y versiones concretas: MLX 0.32.5, Transformers 5.26.0 y MLX-VLM bb22412 con el parche de procesador nativo; otras versiones pueden romper el tool calling o el encoding de chat.
- Solo MLX: no hay pesos GGUF ni safetensors para CUDA, por lo que no es desplegable en vLLM, TGI o llama.cpp sin reconversion.
- Idiomas no documentados: el campo de idiomas no esta publicado en la model card.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad; la lane Quality obtiene 4/10 con greedy y 7/10 con configuracion recomendada.
- Los resultados de benchmark son especificos de la revision de pesos, revision del benchmark, contrato de ejecucion y host; cambiar precision, KV cache, modo de razonamiento o plantilla invalida la comparacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shiftedx/Qwen4-35B-A3B-MLX-4bit-Abliterated
- Modelo base: https://huggingface.co/Shiftedx/Qwen4-35B-A3B-MLX-4bit
- Sucesor AEON4: https://huggingface.co/Shiftedx/AEON4-35B-A3B-LIBERATED-MLX-4bit
- Mirror BF16 de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B/tree/9b467e7598180d34a90bd4af55f7720b514627ab
- Release oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Commit de MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm/commit/bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1
- Dataset del benchmark: https://huggingface.co/datasets/Shiftedx/shiftedx-bench/tree/9a43027a84dc4a4a283220f58314b5768245ec58
- Revision evaluada: https://huggingface.co/Shiftedx/Qwen4-35B-A3B-MLX-4bit-Abliterated/tree/d0f18ed6636e7bd4ea40212a06f228015b5224f8
