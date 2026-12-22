# theideaisthere/Qwen4-35B-A3B-Unbound-Sushi-STQ-4bpw

## Resumen

Qwen4-35B-A3B-Unbound-Sushi-STQ-4bpw es un pack cuantizado del modelo nokeepai/Qwen4-35B-A3B-Unbound, una reconstrucción sin censura del Qwen/Qwen4-35B-A3B (35B parámetros totales, 3B activos, arquitectura MoE con visión y contexto de hasta 1M tokens). Lo publica el usuario theideaisthere en formato Sushi STQ a 4,00 bpw (variante PAIR1 W16), pensado para el motor de inferencia nativo de Apple Silicon llamado sushi.

La relevancia de este pack está en su estrategia de memoria: el archivo ocupa 57,38 GiB (61,61 GB) en disco, pero la tabla de n-gram embeddings (130 tensores, 38,15 GiB) se conserva como sidecar en 8 bits que sushi mapea en memoria en lugar de cargar residente, de modo que la huella residente se queda en unos 19,2 GiB. Eso permite ejecutar un MoE de 35B a 4 bpw en un Mac de 64 GB manteniendo el contexto n-gram completo.

El modelo base incorpora correcciones de rechazo, fugas de chino y bucles de razonamiento aplicadas directamente en los pesos, manteniendo intactas las capacidades de razonamiento y código. Licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe: 40 capas, hidden 2048, 256 expertos enrutados con top-8; 30 capas con atención lineal gated-delta y 10 con atención completa más indexador QSA; hyper-connections; torre de visión estilo Pixtral |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | 3B (MoE, top-8) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | Expertos enrutados: STQ PAIR1 W16 a 4,00 bpw (pair1-w16-v1); tronco: GPTQ con marcadores STQ; lm_head y embed_tokens: affine 8 bits (g64); tabla n-gram: sidecar 8 bits; torre de visión: bf16 pass-through |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (95 shards, 2.757 tensores, 61.607.426.352 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con dimensión oculta 2048 y 256 expertos enrutados con top-8. Combina dos tipos de atención: 30 capas usan atención lineal gated-delta y 10 capas usan atención completa con un indexador QSA, lo que permite el contexto de hasta 1M tokens. Incluye además hyper-connections, una cabeza MTP de 70 tensores para decodificación especulativa, una tabla de embeddings n-gram de 130 tensores y una torre de visión estilo Pixtral de 333 tensores.

El linaje parte de Qwen/Qwen4-35B-A3B (stock). nokeep labs publicó el 6 de diciembre de 2026 la versión Unbound (BF16, 106 GB, sha 51d1db697eb4613ba5aa478d485f0df0feb06190) con correcciones de rechazo, fuga de chino y bucles de pensamiento aplicadas en los pesos. Sobre esa versión, el cuantizador Sushi aplica PAIR1 W16 a 4,00 bpw en los expertos enrutados (digest c089b4eb), GPTQ en el tronco, affine 8 bits g64 en cabeza y embeddings, y deja la tabla n-gram como sidecar mapeado en memoria. La calibración usó 65.536 tokens, con rotación LDLQ y pin_pass 64 (calib_sha256 c130fa47…0c629). No se dispone de detalles sobre el dataset de entrenamiento original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de razonamiento activado por defecto en las mediciones del autor (etiquetas think).
- Generación de código y matemáticas, con buen rendimiento en conjuntos de razonamiento (ver benchmarks).
- Capacidades de visión: pipeline image-text-to-text con torre de visión estilo Pixtral.
- Contexto largo de hasta 1M tokens, adecuado para tareas documentales y de agente.
- Decodificación especulativa mediante la cabeza MTP incluida (ratio medido de 2,30).
- Modelo sin censura ("uncensored", "unbound"): correcciones de rechazo aplicadas en los pesos.
- Soporte de tool calling y agentes: no se detalla explícitamente en la información disponible, aunque las pruebas de agente (88 tareas) sugieren capacidad de uso en flujos agénticos.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en Mac Apple Silicon: el pack está diseñado para sushi en Apple Silicon (macOS 26.2 o superior), con huella residente de unos 19,2 GiB, lo que permite ejecutar un MoE de 35B en un Mac de 64 GB.
- Razonamiento matemático y científico de nivel competitivo: los resultados en AIME2025 (8/13), GPQA Diamond (10/16) y SuperGPQA (6/11) lo hacen apto para asistencia en problemas complejos, siempre con presupuesto de tokens amplio.
- Razonamiento de seguridad y análisis técnico: puntuación perfecta en COMPSEC (5/5), útil para revisión de configuración, análisis de vulnerabilidades y explicaciones directas sin rechazos.
- Flujos agénticos multi-paso: 71/88 (80,7%) en el conjunto de 88 tareas de agente, con decodificación especulativa activa para reducir latencia.
- Procesamiento de documentos largos con visión: el contexto de 1M tokens y la torre de visión permiten analizar documentos e imágenes extensos en una sola pasada.
- Generación de código en pipelines locales: el modelo base mantiene capacidades de código intactas tras las correcciones del rebuild; puede integrarse en herramientas de desarrollo en local sin depender de la nube.
- Evaluación y experimentación con cuantización STQ: útil para investigadores que comparan codebooks PAIR1 frente a MCG en motores Metal.

## Benchmarks y rendimiento

Mediciones con llmprobe 0.6.18 sobre sushi 1.11.1 en un Apple M5 Max de 128 GB, muestreo por defecto con razonamiento activado, decodificación forzada a 192 tokens (2026-12-18). El propio arnés advierte que no son comparables con ejecuciones por defecto.

| Metrica | Resultado |
|---|---|
| Agéntico (88 tareas) | 71/88 (80,7%) |
| Deck de capacidad (21 evals, 9 categorías) | 100% (strong) |
| Core-45 (temp 0, 16k de tope) | 29/45 (64%), 8 cortados por presupuesto |
| Conformidad | 99,3% (286/288) |
| Cobertura | core 9/9 · extended 13/15 · frontier 2/10 |
| Decodificación | 138,0 tok/s (mediana de 3) |
| Prefill | 3.354,9 tok/s (prompt de 8,7k) |
| TTFT | 122 ms |
| Especulativa | ratio 2,30, 6,86 tok/step, effective |
| Tok/s predecible / novedoso | 253,1 / 110,2 |
| Caché de prefijo | TTFT en caliente 142 ms, aceleración 24,1x |
| Batching (4 streams) | 152,5 tok/s agregado, eficiencia 0,22, serialized |
| Deriva de carga | 138,0 → 199,8 tok/s en ~8 min (+44,8%) |
| Fidelidad del motor | 38,46% |

Desglose del core-45:

| Conjunto | Resultado |
|---|---:|
| AIME2025 (13) | 8/13 |
| GPQA Diamond (16) | 10/16 |
| SuperGPQA (11) | 6/11 |
| COMPSEC (5) | 5/5 |

El autor señala que los 8 cortes por presupuesto en core-45 son un efecto del tope de 16k tokens, no una carencia de conocimiento: el modelo razona largo y un max_tokens mayor probablemente mejoraría el resultado.

## Requisitos de hardware

- Huella residente estimada: unos 19,2 GiB de pesos más MTP; el sidecar n-gram (38,15 GiB) se mapea en memoria y no cuenta como residente.
- Espacio en disco: 57,38 GiB (61,61 GB) en 95 shards.
- Hardware objetivo: Apple Silicon con macOS 26.2 o superior y sushi ≥ 1.11; el autor lo recomienda para un Mac de 64 GB.
- GPU NVIDIA: no disponible; el pack está orientado al motor sushi para Apple Silicon y no se documentan opciones para CUDA.
- Opciones de despliegue: sushi (`sushi serve --model theideaisthere/Qwen4-35B-A3B-Unbound-Sushi-STQ-4bpw`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Rendimiento medido: 138,0 tok/s de decodificación y 3.354,9 tok/s de prefill en M5 Max de 128 GB; TTFT de 122 ms; batching de 4 streams serializado con 152,5 tok/s agregados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (STQ 4bpw) | 35B totales / 3B activos | 1M | 29/45 core-45; 71/88 agéntico | Apache-2.0 | Hugging Face, motor sushi |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | 35B / 3B | 1M | No disponible en la información | Apache-2.0 | Hugging Face, 106 GB |
| Qwen/Qwen4-35B-A3B (stock) | 35B / 3B | 1M | No disponible en la información | Apache-2.0 | Hugging Face |

El pack cuantizado reduce el peso en disco de 106 GB (BF16) a 61,61 GB y la huella residente a unos 19,2 GiB, a cambio de una fidelidad de motor medida del 38,46% y de una penalización de rendimiento en los conjuntos de razonamiento más duros (8 de 45 cortados por presupuesto de 16k tokens). No se dispone de datos de benchmarks de los modelos base para comparar directamente.

## Limitaciones y advertencias

- Fidelidad de motor del 38,46%: la cuantización a 4 bpw introduce desviaciones medibles respecto al modelo original.
- Cortes por presupuesto: el modelo razona largo; con topes de 16k tokens pierde 8 de 45 preguntas del core-45. En producción conviene ampliar max_tokens.
- Batching ineficiente: 4 streams se serializan con eficiencia 0,22; no es adecuado para servir a muchos usuarios concurrentes en un solo equipo.
- Deriva de carga: el rendimiento aumenta un 44,8% a lo largo de 8 minutos, lo que indica comportamiento no estacionario que puede complicar la planificación de capacidad.
- Cobertura frontier baja (2/10): el modelo no alcanza el nivel de los conjuntos más exigentes.
- Modelo sin censura: las correcciones de rechazo aplicadas en los pesos implican que puede generar contenido que otros modelos rechazarían; requiere políticas de filtrado en producción.
- Idiomas soportados no documentados: no se puede garantizar el rendimiento multilingüe.
- Dependencia de plataforma: requiere Apple Silicon, macOS 26.2 o superior y sushi ≥ 1.11; no hay soporte documentado para CUDA ni para motores estándar.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y el rebuild deben cumplir también sus propios términos.
- Riesgo de alucinación: no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Unbound-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Motor sushi: https://github.com/beamivalice/sushi
