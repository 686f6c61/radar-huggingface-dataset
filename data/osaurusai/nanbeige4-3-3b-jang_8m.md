# OsaurusAI/Nanbeige4.3-3B-JANG_8M

## Resumen

OsaurusAI/Nanbeige4.3-3B-JANG_8M es una cuantizacion de 8 bits en formato MLX del modelo Nanbeige/Nanbeige4.3-3B, un transformer con arquitectura de bucles (Looped Transformer) de 4.169.800.704 parametros totales (3B no pertenecientes a embeddings) desarrollado por Nanbeige y empaquetado por OsaurusAI para ejecucion en Apple Silicon. El modelo base esta disenado para tareas de programacion, uso de terminal, tool calling y razonamiento, con soporte bilingue ingles-chino y una ventana de contexto de 524.288 tokens. Esta version cuantizada reduce el peso de 7,77 GiB (BF16) a 4,37 GiB manteniendo un 98,2% de acuerdo top-1 y una divergencia KL de 0,0019 sobre trazas de razonamiento nativas retenidas, lo que la hace practica para equipos con memoria unificada limitada.

La relevancia de esta ficha reside en que combina tres elementos poco habituales: una arquitectura con pesos compartidos ejecutada dos veces (profundidad efectiva de 44 capas sobre 22 fisicas), una cuantizacion afin de grupo 32 con escalas en bfloat16 disenada especificamente para evitar la promocion a float32 en kernels fusionados de Apple Silicon, y un contrato de servicio completo (modo thinking on/off, tool calls XML o JSON, plantilla de chat con tokens especiales definidos). Todo ello bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo se distribuye como un unico shard safetensors de 513 tensores y requiere el runtime Osaurus 1.0.19 o superior, o bien vmlx-swift, ya que la implementacion estandar de MLX no gestiona de forma nativa los 44 slots de cache KV derivados del bucle. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas presentadas son de fidelidad de cuantizacion frente al modelo BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (transformer decoder con pesos compartidos, num_loops=2, profundidad efectiva 44 sobre 22 capas fisicas) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 524.288 tokens (rope_theta = 120.000.000, NeoX half-rotation, head_dim = 128, 48 cabeceras Q / 8 cabeceras KV) |
| Tipos de cuantizacion | MLX affine, group size 32, 8 bits en atencion (q/k/v/o), MLP (gate/up/down), lm_head y embed_tokens; escalas, sesgos y norms en bfloat16; 9,00 bits/peso efectivos |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, un unico shard de 513 tensores, 4,37 GiB) |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B emplea una arquitectura de Looped Transformer: las mismas 22 capas decoder se ejecutan dos veces sobre pesos compartidos, lo que da una profundidad efectiva de 44. Esto implica que la cache KV debe mantener 44 slots (slot = layer_idx + loop_idx * num_hidden_layers) y que model.norm se aplica al final de cada bucle (skip_loop_final_norm = false), un detalle que los runtimes deben implementar de forma explicita. La atencion usa 48 cabeceras de consulta y 8 de clave-valor con head_dim de 128, y el RoPE utiliza theta de 120.000.000 con half-rotation estilo NeoX para sostener el contexto de 524.288 tokens. El modelo soporta modo thinking hibrido (activado por defecto) y tool calls nativos en XML.

Sobre el entrenamiento del modelo base no se proporcionan en la informacion disponible detalles de composicion del dataset, numero de tokens ni si hubo RLHF o DPO. La informacion disponible se centra en el proceso de cuantizacion: se capturaron 970.511 tokens de forward (905.370 de prompt y 65.141 generados nativos en BF16) renderizados con la plantilla de chat real, cubriendo 26 lenguajes de programacion, uso agéntico de herramientas XML, terminal/CLI, razonamiento y conversacion en ingles y chino, con una division del 54% thinking-on y 46% thinking-off. Cada tap lineal acumulo 1.941.022 filas de activacion (970.511 del bucle 0 y 970.511 del bucle 1, verificadas como invariantes al bucle). La calibracion combino escalado AWQ de potencia de dos plegado en input_layernorm, post_attention_layernorm y up_proj hacia down_proj, junto con busqueda de rango imatrix ponderada por activacion sobre la rejilla bfloat16 realizada, usando hessianos duales balanceados por traza.

## Capacidades

- Generacion de texto y razonamiento con modo thinking hibrido: enable_thinking=True por defecto (la plantilla abre etiquetas think y el modelo las cierra); enable_thinking=False rellena un bloque cerrado vacio para modo rapido sin razonamiento.
- Programacion: cubierto en calibracion con 26 lenguajes; validado funcionalmente con generacion de codigo Rust.
- Uso de terminal y CLI: dominio incluido en el conjunto de calibracion y evaluacion (3.275 posiciones retenidas, KL 0,0315, top-1 98,08%).
- Tool calling / function calling nativo: formato XML por defecto con estructura tool_call/function/parameter; tambien soporta tool_call_format="json". Los resultados de herramientas se devuelven como bloques tool_response dentro de un turno de usuario.
- Razonamiento agéntico multi-paso: preserve_thinking por defecto True, recomendado para uso multi-turno con herramientas y agentes de codigo.
- Capacidades multilingues: ingles y chino (conversacion zh+en evaluada con KL 0,0181 y top-1 97,48%).
- Matematicas: se menciona una puerta funcional de razonamiento matematico superada en la verificacion, sin detalle cuantitativo.
- Contexto largo: 524.288 tokens con cache multi-turno de 44 slots verificada.

## Casos de uso

- Agentes de codigo en local sobre Mac: el modelo puede ejecutar bucles de razonamiento y emitir tool calls XML para editar ficheros, ejecutar comandos y leer resultados, con preserve_thinking activado para mantener coherencia entre turnos. La cuantizacion de 4,37 GiB permite tenerlo residente en memoria unificada junto al resto del entorno de desarrollo.
- Automatizacion de terminal y CLI: dado su entrenamiento especifico en dominios de terminal (top-1 98,08% en el conjunto retenido), es adecuado para generar comandos, interpretar salidas y encadenar operaciones en scripts de administracion.
- Asistente de programacion bilingue en y zh: la ventana de 524.288 tokens permite cargar repositorios o ficheros largos en el contexto y alternar explicaciones en ingles y chino sin perder el hilo, util para equipos distribuidos.
- Razonamiento multi-paso con herramientas en flujos de investigacion: el modo thinking on por defecto y el soporte de tool_response permiten construir pipelines donde el modelo planifica, invoca funciones y sintetiza resultados en varias iteraciones.
- Prototipado de aplicaciones MLX en Apple Silicon: al ser un bundle MLX con escalas bfloat16 y group size 32, sirve como referencia para medir latencia y calidad en kernels fusionados de Apple, con 109 tok/s de decodificacion reportados en vmlx-swift.
- Evaluacion de fidelidad de cuantizacion: el paquete incluye metricas detalladas por dominio (KL y top-1) frente al BF16, lo que lo convierte en un caso de estudio util para quien disene esquemas de cuantizacion o compare metodos (AWQ con plegado frente a RTN sin calibrar).
- Despliegue de chat conversacional en ingles y chino con contexto largo: la ventana de 524.288 tokens y el modo sin thinking permiten respuestas rapidas en atencion al cliente o resumen de documentos extensos, con la salvedad de que el rendimiento fuera de en/zh no esta garantizado.

## Benchmarks y rendimiento

Los datos disponibles son de fidelidad de cuantizacion frente al modelo BF16 de referencia, no benchmarks estandar de capacidad.

| Bundle | Tamano | Bits/peso | KL retenido (menor mejor) | Top-1 retenido (mayor mejor) | KL trazas | Top-1 trazas | Decodificacion Swift |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nanbeige4.3-3B (BF16 referencia) | 7,77 GiB | 16,0 | 0 | 100% | 0 | 100% | no disponible |
| Nanbeige4.3-3B-JANG_8M | 4,37 GiB | 9,00 | 0,0261 | 97,28% | 0,0019 | 98,15% | 109,0 tok/s |
| Nanbeige4.3-3B-JANG_6M | 3,84 GiB | 7,90 | 0,0396 | 96,21% | 0,0029 | 97,67% | 114,8 tok/s |
| RTN 8M g64 sin calibrar (no publicado) | 4,13 GiB | 8,50 | 0,0743 | 94,83% | 0,0056 | 96,20% | no disponible |

Desglose por dominio para JANG_8M:

| Dominio | Posiciones | KL | Top-1 |
|---|---:|---:|---:|
| Razonamiento (retenido) | 9.691 | 0,0031 | 98,15% |
| Conversacion zh+en (retenido) | 14.316 | 0,0181 | 97,48% |
| Codigo (retenido) | 15.247 | 0,0253 | 97,57% |
| Terminal / CLI (retenido) | 3.275 | 0,0315 | 98,08% |
| Agentico / herramientas XML (retenido) | 18.076 | 0,0444 | 96,26% |
| Trazas de razonamiento nativas | 14.504 | 0,0019 | 98,15% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 4,37 GiB para el shard de pesos; a ello hay que sumar la cache KV para 44 slots, que crece con la longitud de contexto y no se cuantifica en la informacion disponible.
- Plataforma objetivo: Apple Silicon con memoria unificada; el runtime requerido es Osaurus 1.0.19 o superior, o vmlx-swift con soporte de NanbeigeModel y lectura del bloque jang_runtime de config.json.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este bundle, que es MLX y depende de kernels de Apple Silicon; no se dispone de informacion sobre conversion a otros formatos.
- Cabe en equipos consumer Apple: si, con 4,37 GiB de pesos mas cache KV; el limite practico lo marca la memoria unificada del chip y la longitud de contexto elegida.
- Opciones de despliegue: Osaurus 1.0.19+, vmlx-swift (BatchEngine, RunBench con BENCH_COHERENT=1 y BENCH_BATCH_CHAT=1), y verificacion funcional en Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este bundle.
- Latencia y throughput: 109,0 tok/s de decodificacion en vmlx-swift BatchEngine con JANG_8M; 114,8 tok/s con JANG_6M. No se proporcionan cifras de latencia por token ni de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-JANG_8M (este) | 4,17B totales (3B no embedding) | 524.288 | MLX safetensors, 8 bits | Apache-2.0 | Top-1 97,28% retenido, 109 tok/s |
| Nanbeige4.3-3B-JANG_6M | 4,17B totales | 524.288 | MLX safetensors, 7,90 bits/peso | Apache-2.0 | Top-1 96,21%, 114,8 tok/s, 3,84 GiB |
| Nanbeige/Nanbeige4.3-3B (BF16) | 4,17B totales | 524.288 | safetensors BF16 | Apache-2.0 | Referencia de calidad, 7,77 GiB |
| RTN 8M g64 sin calibrar (no publicado) | 4,17B totales | 524.288 | MLX, 8 bits | no disponible | Top-1 94,83%, 4,13 GiB |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros fabricantes del mismo tamano o categoria; no disponible.

## Limitaciones y advertencias

- Requiere runtime especifico: la arquitectura de bucle con 44 slots KV y norm al final de cada bucle no funciona en MLX estandar; sin Osaurus 1.0.19+ o vmlx-swift el modelo no se ejecuta correctamente.
- Solo Apple Silicon: el bundle esta pensado para kernels MLX de Apple; no hay informacion sobre su uso en CUDA u otras plataformas.
- Idiomas limitados a ingles y chino; el rendimiento en castellano u otros idiomas no esta evaluado y puede degradarse.
- La calidad se ha medido frente al BF16 en conjuntos retenidos, no frente a benchmarks de capacidad; el 97,28% de top-1 implica un 2,72% de discrepancias respecto a la referencia, con mayor divergencia en el dominio agentico XML (KL 0,0444, top-1 96,26%).
- Riesgo de alucinacion: no se documenta ninguna evaluacion especifica de veracidad o tasa de alucinacion en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Uso comercial permitido por Apache-2.0, pero el modelo base pertenece a Nanbeige y se recomienda conservar los avisos de atribucion.
- Detalles de plantilla criticos: tokenizar siempre con add_special_tokens=False, token de parada im_end (166101) y plantilla que ya emite im_start (166100); un manejo incorrecto rompe el contrato de generacion.
- Los valores de muestreo por defecto (temperature=0.6, top_p=0.95, top_k=20) difieren de la recomendacion del proveedor para cargas agenticas (temperature=1.0, top_p=0.95); conviene ajustarlos segun el caso.
- No hay datos publicados de benchmarks estandar, por lo que la comparacion con alternativas de la misma categoria queda limitada a las metricas de fidelidad de cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OsaurusAI/Nanbeige4.3-3B-JANG_8M
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante JANG_6M: https://huggingface.co/OsaurusAI/Nanbeige4.3-3B-JANG_6M
- Runtime Osaurus: https://osaurus.ai
- Contacto del autor de la cuantizacion: eric@osaurus.ai
