# philbert440/rivet-1-MLX-6bit

## Resumen

`rivet-1-MLX-6bit` es una cuantizacion de precision mixta en formato MLX del modelo `philbert440/rivet-1`, desarrollada por el mismo autor (philbert440) para su ejecucion en Apple Silicon. Se trata de un modelo multimodal image-text-to-text con arquitectura MoE (etiquetada como `qwen4_moe`), 55.964.637.075 parametros totales y un peso medio de 6,624 bits por parametro, empaquetado en 9 shards safetensors que suman 46,39 GB. La cuantizacion emplea `group_size=64` en modo affine y asigna 6 bits a 332 tensores (expertos enrutados del MoE, shards n-gram de PLE y bloques de vision) y 8 bits a 646 tensores (embeddings, `lm_head`, proyecciones GDN/QSA, gates del router, expertos compartidos, entre otros).

El modelo esta orientado a tareas de memoria de agente y toma de decisiones: la model card describe un "System 1 `/v1/decide`" con 264 slots JEV y un "System 2 Memory Worker" que produce JSON estricto con citas. La cuantizacion conserva la cabeza de decision (`decision_head.json`), la calibracion y el verbalizador, y el autor reporta una paridad de 18/18 (100%) en los 264 slots frente al BF16, con un KL por slot de 0,018469 y un 64,11% de masa en slot.

Es relevante ahora porque permite ejecutar en Macs de 64 GB, 96 GB o 128 GB un modelo de casi 56.000 millones de parametros con capacidades multimodales y de agente, manteniendo una fidelidad verificada frente al original BF16. Para equipos de 48 GB existe la variante de 4 bits (34,48 GB) del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta `qwen4_moe`), multimodal image-text-to-text, con modulos GDN/QSA, hyper-connections, PLE n-gram e `indexer.index_qk_proj` |
| Parametros totales | 55.964.637.075 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit mixed-precision (`6.624` avg bpw, `group_size=64`, `mode="affine"`); 6 bits en 332 tensores y 8 bits en 646 tensores |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (9 shards, 46,39 GB), libreria `mlx` |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `qwen4_moe`, es decir, un transformer con mezcla de expertos. Los tensores cuantizados a 6 bits incluyen las proyecciones `switch_mlp.{gate_proj,up_proj,down_proj}` de los expertos enrutados, los shards n-gram de PLE y los bloques de vision; los cuantizados a 8 bits incluyen `embed_tokens`, `lm_head`, las proyecciones GDN/QSA, las hyper-connections, los gates del router, los expertos compartidos, `ple.{key_proj,value_proj}` e `indexer.index_qk_proj`. La presencia de un `indexer` y de un cabezal de decision (`decision_head.json`) sugiere un diseno especifico para recuperacion y decision sobre memoria de agente.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card unicamente documenta el proceso de cuantizacion: se partio de la revision BF16 fijada `a3b6bb302b6428d85c63b0cf55ead5fa82ef5a1f` y se verifico con `mlx-vlm` una paridad de 18/18 en el endpoint `/v1/decide` de 264 slots, con un KL por slot de 0,018469 frente al BF16 y un 64,11% de masa en slot. Tambien se valido un "smoke check" del Memory Worker con salida JSON estricta y citas.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Procesamiento multimodal image-text-to-text (entrada de imagenes junto con texto).
- Memoria de agente: el modelo incorpora un sistema de decision (`/v1/decide`) con 264 slots JEV y un "Memory Worker" que produce JSON estricto con citas.
- Salida estructurada: la model card muestra la generacion de JSON con claves `title`, `summary` y `citations`.
- Modo de razonamiento con etiquetas think, tal y como aparece en el ejemplo de uso de la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades de vision: si, segun el pipeline `image-text-to-text` y los bloques de vision cuantizados a 6 bits.

## Casos de uso

- Memoria de agente en produccion: el modelo puede actuar como "Memory Worker" que recibe fragmentos citados (por ejemplo `[S1:T2]`) y devuelve JSON estricto con resumen y citas, lo que encaja en pipelines de agentes que necesitan trazabilidad de fuentes.
- Toma de decisiones sobre slots de memoria: el endpoint `/v1/decide` con 264 slots JEV permite clasificar y enrutar informacion recuperada en un sistema de memoria estructurada, con paridad verificada frente al BF16.
- Procesamiento de documentos con imagenes en Mac: al ser image-text-to-text y ejecutarse en Apple Silicon via MLX, sirve para extraer y resumir contenido de capturas, diagramas o documentos escaneados en flujos locales.
- Asistentes conversacionales multi-turno en local: la ventana de contexto no esta documentada, pero el diseno de memoria de agente sugiere sesiones largas con recuperacion externa; adecuado para despliegues privados en Mac Studio.
- Generacion de JSON estructurado para integracion con APIs: el ejemplo de la model card muestra salida JSON con claves fijas y temperatura 0,0, util para pipelines deterministas de extraccion de datos.
- Investigacion en cuantizacion de MoE multimodales: la receta de precision mixta (6 bits en expertos, 8 bits en embeddings y proyecciones) y las metricas de paridad publicadas sirven como referencia para estudiar el impacto de la cuantizacion en modelos MoE grandes.
- Prototipado de agentes con razonamiento explicito: el uso de etiquetas think en el prompt permite separar el razonamiento interno de la respuesta final en flujos de agente.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos de rendimiento disponibles son las metricas de paridad de la cuantizacion frente al BF16:

| Metrica | `rivet-1-MLX-6bit` | Notas |
|---|---|---|
| Tamano en disco / bpw medio | 46,39 GB (6,624 bpw) | 9 shards |
| Paridad System 1 `/v1/decide` 264 slots | 18/18 (100,0%) | KL por slot 0,018469; 64,11% de masa en slot |
| Smoke check System 2 Memory Worker | PASS (JSON estricto con citas) | Salida de ejemplo con `status`, `fix` y `citations` |

No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM (o memoria unificada) estimada: 46,39 GB de pesos; se recomienda al menos 64 GB de memoria unificada para dejar margen a KV cache y overhead.
- Equipos objetivo segun el autor: Macs Apple Silicon de 64 GB, 96 GB o 128 GB o superiores.
- Para Macs de 48 GB existe la variante `philbert440/rivet-1-MLX-4bit` (34,48 GB).
- GPU dedicadas (A100, H100, RTX 4090): el formato es MLX, especifico de Apple Silicon; para CUDA el autor ofrece otras variantes (NVFP4, AWQ, GGUF).
- Opciones de despliegue: `mlx-vlm` (libreria indicada en la model card); para otros entornos, las variantes NVFP4 (SGLang/vLLM) y GGUF (llama.cpp) del mismo autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `philbert440/rivet-1-MLX-6bit` | 55.964.637.075 | no disponible | MLX 6-bit mixed (46,39 GB) | apache-2.0 | Hugging Face |
| `philbert440/rivet-1-MLX-4bit` | mismo modelo base | no disponible | MLX 4-bit (34,48 GB) | apache-2.0 | Hugging Face |
| `philbert440/rivet-1` (BF16) | mismo modelo base | no disponible | safetensors BF16 | apache-2.0 | Hugging Face |
| `philbert440/rivet-1-NVFP4` | mismo modelo base | no disponible | NVFP4 (Blackwell / SGLang / vLLM) | apache-2.0 | Hugging Face |
| `philbert440/rivet-1-GGUF` | mismo modelo base | no disponible | GGUF (IQ4_XS–Q8_0, mmproj, MTP) | apache-2.0 | Hugging Face |
| `philbert440/rivet-1-AWQ` | mismo modelo base | no disponible | W4A16-AWQ | apache-2.0 | Hugging Face |

No se dispone de informacion sobre modelos de terceros comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no se especifica, lo que dificulta planificar despliegues con conversaciones o documentos largos.
- El numero de parametros activos del MoE no se publica, por lo que no se puede estimar con precision el coste computacional por token.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el diseno de citas del Memory Worker mitiga parcialmente este riesgo, pero no hay datos de fiabilidad fuera del smoke check publicado.
- Sesgos conocidos: no documentados.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y sus dependencias deben verificarse por separado.
- El formato MLX limita el despliegue a Apple Silicon; para produccion en CUDA o CPU hay que usar las variantes NVFP4, AWQ o GGUF.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-11; se trata de un artefacto muy reciente y poco validado por la comunidad.
- Las metricas de paridad (18/18, KL 0,018469) son autodeclaradas por el autor y se refieren exclusivamente a la fidelidad de la cuantizacion, no a la calidad del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philbert440/rivet-1-MLX-6bit
- Modelo base BF16: https://huggingface.co/philbert440/rivet-1
- Variante MLX 4-bit: https://huggingface.co/philbert440/rivet-1-MLX-4bit
- Variante NVFP4: https://huggingface.co/philbert440/rivet-1-NVFP4
- Variante GGUF: https://huggingface.co/philbert440/rivet-1-GGUF
- Variante AWQ: https://huggingface.co/philbert440/rivet-1-AWQ
- Embedder complementario: https://huggingface.co/philbert440/rh-embed-1
- Pagina del proyecto: https://rivethub.ai/rivet-1.html
