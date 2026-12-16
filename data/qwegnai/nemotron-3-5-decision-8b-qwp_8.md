# qwegnai/Nemotron-3.5-Decision-8B-QWP_8

## Resumen

Nemotron-3.5-Decision-8B-QWP_8 es una cuantización en formato propietario QWP1 del modelo NVIDIA-Nemotron-3.5-Decision-8B-BF16 de NVIDIA, publicada por el usuario qwegnai para su motor de inferencia Qwegn, escrito en Swift 6.2 y Metal 4 para Apple Silicon. El modelo original es un transformer denso bidireccional de 8,49B parámetros con backbone ministral3 de 34 capas, ventana de contexto de 131.072 tokens mediante YaRN RoPE y un contrato de lectura estructurada (`decision.json`) orientado a tareas de decisión y clasificación.

La particularidad de esta ficha es que no se distribuye en safetensors, GGUF ni MLX, sino en el contenedor QWP1 (`model.qwp` + `decision.json` + `manifest.json`), con cuantización Hadamard de 8 bits (`HQ8_G32`, grupo 32, 9,00 bpw) en las 238 proyecciones lineales y pesos BF16 sin comprimir en embeddings, lm_head y las 69 RMSNorm. El pack ocupa 9,771 GiB y está pensado para ejecutarse de forma nativa en Macs con Apple Silicon M1–M6, sin dependencias de Python ni de runtime C.

Su relevancia radica en dos puntos: por un lado, ofrece lecturas calibradas de tipo binario (`noul`), elección entre hasta 256 etiquetas (`choice`) y puntuación ordinal (`score`) en una sola pasada, con hasta 512 preguntas y 1.024 candidatos por forward pass; por otro, demuestra que una cuantización de 8 bits con calibración cuidadosa puede igualar al BF16 de referencia en precisión de decisión (100% de acuerdo Top-1 en las suites de cualificación) reduciendo el uso de memoria unificada un 42,2%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso bidireccional (`ministral3` / `NemotronForDecision`), 34 capas con `is_causal = false`, hidden 4096, SwiGLU intermedio 14336, GQA con 32 cabezas Q y 8 KV de 128D, `rms_norm_eps = 1e-5`, vocabulario destrabado de 131.072, YaRN RoPE (`theta = 5.000.000`, `factor = 16.0`, `original_max_position_embeddings = 16384`, `llama_4_scaling_beta = 0.1`) |
| Parametros totales | 8.489.553.920 (8,49B): 7.415.529.472 en pesos lineales `HQ8_G32` + 1.074.024.448 en embed/head/norms en BF16 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (`max_input_tokens = 131072`, `max_position_embeddings = 262144`) |
| Tipos de cuantizacion | `HQ8_G32` (Hadamard 8-bit, grupo 32, 36 B/grupo, 9,00 bpw) en 238 proyecciones lineales; BF16 sin comprimir en `embed_tokens`, `lm_head` y 69 RMSNorm. 9,886 bpw globales |
| Idiomas soportados | Inglés (`en`) y multilingüe |
| Licencia | openmdw-1.1 |
| Formato de pesos | Contenedor QWP1 (`model.qwp`, `decision.json`, `manifest.json`); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo base es un transformer denso bidireccional de 34 capas con atención no causal (`is_causal = false`), lo que permite que cada token vea el contexto completo en ambas direcciones, algo poco habitual en modelos de decisión y clave para tareas de clasificación y lectura estructurada. El backbone sigue el diseño ministral3 con GQA (32 cabezas de consulta y 8 de clave/valor de 128 dimensiones), activación SwiGLU con dimensión intermedia de 14336 y normalización RMSNorm con epsilon 1e-5. El vocabulario está destrabado (131.072 entradas) y el modelo incluye tokens especiales de lectura (`readout token 100`, `state-end token 101`) y un layout de atención `state_sees_own_question`.

La extensión de contexto a 131.072 tokens se consigue mediante YaRN RoPE con theta 5.000.000, factor 16,0 sobre una ventana original de 16.384 posiciones, más `llama_4_scaling_beta = 0.1`. El contrato `decision.json` define lecturas calibradas de tipo `noul` (binaria), `choice` (hasta 256 etiquetas) y `score` (ordinal), con soporte de hasta 512 preguntas y 1.024 candidatos por forward pass y layouts empaquetados aislados (`throughput`), acoplados (`coupled`), de precisión (`accuracy`) y de permutación de opciones (`anti_bias`).

No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La cuantización QWP1 sí está documentada en detalle: se aplicó Hadamard 8-bit con grupo 32 a las 238 proyecciones lineales y se mantuvieron en BF16 los embeddings, la cabeza de salida y las normas para preservar la calibración de los logits del verbalizador. Una variante de 4 bits (`QWP-Mixed`, 6,43 GiB) fue descartada tras reducir el acuerdo Top-1 a 98,3% (118/120) con una desviación máxima de probabilidad de 0,3249.

## Capacidades

- Clasificación y decisión estructurada: lecturas binarias (`noul`), de elección múltiple (`choice`, hasta 256 etiquetas) y ordinales (`score`) en una sola pasada.
- Procesamiento por lotes de decisiones: hasta 512 preguntas y 1.024 candidatos por forward pass, con layouts empaquetados para maximizar throughput o aislar cada pregunta.
- Contexto largo: ventana nativa de 131.072 tokens con recuperación exacta verificada en pruebas de aguja a 4K, 16K y 32K (3/3 veredictos exactos, P >= 0,9982).
- Calibración de probabilidades: métricas ECE 0,08235 y Brier 0,03386 prácticamente idénticas a la referencia BF16 (ECE 0,08265, Brier 0,03382).
- Salida estructurada conforme al contrato `decision.json`, con layouts de permutación de opciones (`anti_bias`) para reducir sesgo posicional.
- Capacidades multilingües según la model card (inglés y multilingüe), aunque no se detallan los idiomas concretos.
- Soporte MCP (Model Context Protocol) mencionado en las etiquetas del repositorio.
- Modo de razonamiento "system-one": decisión rápida en una pasada, sin cadena de pensamiento explícita.
- Determinismo bit-exacto verificado en ejecuciones repetidas (SHA-256 idéntico en 3 ejecuciones consecutivas).

## Casos de uso

- Enrutamiento y clasificación de tickets de soporte: el modelo puede asignar cada incidencia a una de hasta 256 etiquetas (`choice`) en una sola pasada, con probabilidades calibradas que permiten fijar umbrales de confianza y escalar a revisión humana los casos dudosos.
- Moderación de contenido con decisión binaria: la lectura `noul` devuelve una probabilidad calibrada de cumplimiento o incumplimiento, adecuada para pipelines donde se necesita un veredicto rápido y consistente por documento.
- Evaluación ordinal de calidad: la lectura `score` permite puntuar respuestas, resúmenes o traducciones en escalas ordinales, útil en sistemas de evaluación automática o ranking de candidatos.
- Procesamiento de documentos largos: con 131.072 tokens de contexto y recuperación exacta verificada hasta 32K, el modelo puede leer contratos, informes o expedientes completos y emitir un veredicto estructurado sin trocear el documento.
- Clasificación por lotes en servidor: el endpoint `/v1/decisions/batch` procesa 8 peticiones coalescidas en 489,06 ms (61,1 ms por petición) en un M5 Max, lo que lo hace viable para servicios de clasificación de alto volumen en infraestructura Apple Silicon.
- Sistemas de decisión multi-pregunta: con hasta 512 preguntas por forward pass en layout `throughput`, se pueden evaluar formularios de compliance o cuestionarios de evaluación de riesgo completos en una sola llamada (25,3 ms por pregunta en el caso de 16 preguntas).
- Agentes con MCP: las etiquetas indican soporte de Model Context Protocol, por lo que el modelo puede integrarse como componente de decisión dentro de flujos de agentes que necesiten elegir herramientas o rutas de acción.

## Benchmarks y rendimiento

Los datos disponibles son de cualificación de la cuantización frente a la referencia BF16 y de latencia en Apple Silicon, no benchmarks académicos estándar (MMLU, HumanEval, GSM8K).

| Suite | Referencia | Nemotron-3.5-Decision-8B-QWP_8 | Resultado |
|---|---|---|---|
| 30 prompts PyTorch BF16 | ECE 0,08265 · Brier 0,03382 | Top-1 100% (30/30) · ECE 0,08235 · Brier 0,03386 · NLL 0,30184 | PASS (ΔECE 0,00030, ΔBrier 0,000043, max Δp 0,00916) |
| 120 ítems estratificados | Qwegn Metal BF16 (Brier 0,04263, NLL 0,33083) | Top-1 100% (120/120) · Brier 0,04255 · NLL 0,32990 | ΔBrier 0,000076, max Δp 0,0209 |
| Aguja en contexto largo 4K/16K/32K | Hechos plantados | 3/3 veredictos exactos (P >= 0,9982) + 4/4 en caché caliente | 100% recall, max Δp <= 2,5e-5 |
| Determinismo (3 ejecuciones) | — | SHA-256 idéntico | PASS |

Latencia medida en Apple M5 Max (18 CPU, 40 GPU, 128 GB UMA, 585 GB/s DRAM):

| Carga | Tokens | Latencia motor | Latencia wall | Notas |
|---|---|---|---|---|
| 1 pregunta (`noul`) | 203 | 67,06 ms | 67,64 ms | QKV fusionado zero-copy |
| 8 preguntas aisladas (`8q_thr`) | 730 | 214,29 ms | 215,24 ms | 26,8 ms/pregunta |
| 16 preguntas aisladas (`16q_thr`) | 1.350 | 404,92 ms | 406,06 ms | 25,3 ms/pregunta |
| 8 preguntas precisión (`8q_acc`) | 1.612 | 461,66 ms | 462,77 ms | Pasadas dedicadas por pregunta |
| Lote de 8 peticiones | 8 × req | 489,06 ms | 489,06 ms | 61,1 ms/petición |
| Documento 4K en frío (`4k_cold`) | 4.242 | 1.472,90 ms | — | Dato parcial en la información disponible |

## Requisitos de hardware

- Memoria unificada: el pack ocupa 9,771 GiB en disco y el modelo consume 9,89 GiB de RSS en ejecución (0,24% de error frente a la estimación UMA de 9,86 GiB), un 42,2% menos que los 17,10 GiB del BF16 original.
- GPU recomendadas: Apple Silicon M1–M6 con Metal 4 (y Metal 3.2 en M1–M4). El rendimiento de referencia se midió en un M5 Max con 40 núcleos GPU.
- Cabida en hardware de consumo: sí, en cualquier Mac Apple Silicon con al menos 16 GB de memoria unificada; con 16 GB el margen es ajustado, por lo que se recomienda 24 GB o más para trabajo concurrente.
- Opciones de despliegue: exclusivamente el motor Qwegn (Swift 6.2 + Metal 4), con servidor HTTP que expone `/v1/decisions/batch`. No es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX, ya que el formato QWP1 no es safetensors ni GGUF.
- Latencia y throughput: 67 ms para una decisión binaria de 203 tokens; 25–27 ms por pregunta en lotes empaquetados de 8–16 preguntas; 61 ms por petición en lotes de servidor de 8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nemotron-3.5-Decision-8B-QWP_8 (esta ficha) | 8,49B denso | 131.072 | QWP1 (solo Qwegn/Metal) | openmdw-1.1 | 9,89 GiB RSS, 8-bit calibrado, solo Apple Silicon |
| NVIDIA-Nemotron-3.5-Decision-8B-BF16 (base) | 8,49B denso | 131.072 | BF16 (safetensors presumiblemente) | openmdw-1.1 | 17,10 GiB RSS, referencia de precisión, portable |
| QWP-Mixed (variante 4-bit descartada) | 8,49B denso | 131.072 | QWP1 | openmdw-1.1 | 6,43 GiB RSS, Top-1 98,3%, descartada por pérdida de calibración |

No se dispone en la información proporcionada de comparativas con modelos de decisión de otros fabricantes ni con cuantizaciones GGUF o MLX del mismo modelo base.

## Limitaciones y advertencias

- Formato propietario: el contenedor QWP1 solo se carga en el motor Qwegn para Apple Silicon; no se puede usar en GPUs NVIDIA, AMD ni en entornos Linux/Windows sin ese runtime.
- Dependencia de plataforma: requiere macOS con Metal 4 (o Metal 3.2 en M1–M4) y Swift 6.2; no hay soporte para CUDA, ROCm ni CPU x86.
- Licencia openmdw-1.1: es necesario revisar sus términos antes de uso comercial, ya que impone condiciones específicas de atribución y distribución; no es equivalente a Apache 2.0 ni MIT.
- Riesgo de alucinación: aunque el modelo está orientado a decisión y clasificación más que a generación libre, las lecturas estructuradas pueden producir veredictos erróneos en dominios fuera de la distribución de entrenamiento; las probabilidades están calibradas pero no son garantía de corrección.
- Sesgo posicional y de etiquetas: el propio autor incluye layouts `anti_bias` de permutación de opciones, lo que indica que existe sensibilidad al orden de los candidatos; en producción conviene aplicar esas permutaciones o validar el sesgo.
- Idiomas: la model card declara inglés y multilingüe, pero no detalla la lista de idiomas ni el rendimiento por idioma; el español no está verificado explícitamente.
- Contexto largo: la recuperación exacta se verificó hasta 32K tokens, no hasta el máximo de 131K; el comportamiento en el extremo superior de la ventana no está documentado.
- Sin datos de entrenamiento: no se conoce el número de tokens, la composición del dataset ni si hubo RLHF/DPO, lo que dificulta evaluar sesgos heredados del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es un artefacto reciente y sin validación comunitaria independiente.
- Requiere código personalizado (`custom_code` en las etiquetas): la carga del modelo implica ejecutar código del autor, con el riesgo de seguridad que ello conlleva.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Nemotron-3.5-Decision-8B-QWP_8
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Repositorio del motor Qwegn: https://github.com/qwegnai/qwegn
