# zhy936/Qwen4-35B-A3B-Abliterated-LeanReasoning-GGUF

## Resumen

Qwen4-35B-A3B-Abliterated-LeanReasoning-GGUF es una cuantización GGUF derivada del modelo Qwen4-35B-A3B desarrollado por el equipo Qwen de Alibaba Cloud. La publica el usuario independiente zhy936 como artefacto comunitario de evaluación empírica, no como sustituto del modelo original alineado con seguridad. Se distribuye en formato Q4_K_M con 882 tensores y un peso de 33,53 GiB, e incorpora una cabeza MTP (multi-token prediction) nativa de 1,20 GiB para decodificación especulativa.

El modelo parte de una arquitectura MoE con 35,02B parámetros en el tronco enrutado (unos 3B activos por token) más 20,50B parámetros de embeddings N-gram PLE descargados a CPU, lo que suma 55,52B en el backbone de texto. Soporta texto y visión mediante el mmproj del modelo upstream, con una longitud de contexto de 1.048.576 tokens. La derivación "abliterated" elimina los mecanismos de rechazo del modelo base y añade control de esfuerzo de razonamiento en cuatro niveles.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización y despliegue en una única GPU de 24 GB (RTX 3090) mediante offload selectivo de embeddings a CPU; por otro, ilustra los riesgos de las derivaciones comunitarias sin alineación de seguridad, que requieren evaluación propia antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (qwen4exp) con embeddings N-gram PLE y cabeza MTP; soporte de visión vía mmproj upstream |
| Parametros totales | 55,52B en backbone de texto (35,02B tronco MoE enrutado + 20,50B PLE); 55,96B en total de la familia |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | Q4_K_M (882 tensores); pesos de caché KV en q8_0 en la configuración evaluada |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M, 33,53 GiB / 36.007.915.328 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 35B parámetros enrutados y unos 3B activos por token, lo que reduce el coste computacional por token manteniendo capacidad de representación. La derivación añade una cabeza de predicción multi-token (MTP) de 1,20 GiB co-calibrada para decodificación especulativa, con una tasa de aceptación de borradores del 87,01% y un throughput de 135,43 tok/s medido en una RTX 3090. El tronco de texto incorpora 20,50B parámetros de embeddings N-gram PLE que se descargan a CPU mediante la opción `-ot "per_layer_token_embd\.weight=CPU"` de llama.cpp, lo que permite mantener el resto del modelo en VRAM.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de RLHF/DPO del modelo upstream en la información proporcionada. La derivación comunitaria se limita a documentar resultados de evaluación empírica y no describe recetas de calibración, configuraciones de entrenamiento ni presupuestos de cómputo. La modificación "abliterated" elimina los comportamientos de rechazo del modelo base, y el ajuste "lean-reasoning" introduce control de esfuerzo de razonamiento en cuatro niveles (off, low, high, xhigh) con formato de razonamiento compatible con DeepSeek.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento extendido con control de esfuerzo en cuatro niveles (off, low, high, xhigh) y formato de razonamiento tipo DeepSeek.
- Procesamiento de imagen y texto (image-text-to-text) mediante el mmproj del modelo upstream.
- Llamada a herramientas estructurada (tool calling / function calling): 36/36 (100%) en ambos parsers según la evaluación del autor.
- Razonamiento multi-paso y soporte de agentes.
- Capacidades bilingües chino-inglés, con pureza de cadena de pensamiento en CJK del 91,26%.
- Decodificación especulativa nativa mediante cabeza MTP con 87,01% de aceptación de borradores.
- Recuperación en contexto largo (NIAH 4K-32K: 40/40, 100%).
- Depuración de código legacy en modo de alto esfuerzo (25,00% de tasa de aprobación con puntuación estricta).

## Casos de uso

- Investigación académica sobre alineación y rechazo: la variante abliterated permite estudiar el comportamiento del modelo sin mecanismos de rechazo, comparando con el baseline oficial en conjuntos de evaluación simétricos. Adecuado por la documentación detallada de calibración de límites en cuatro niveles.
- Despliegue local en GPU de consumo: con 33,53 GiB en Q4_K_M y offload de embeddings PLE a CPU, cabe en una RTX 3090 de 24 GB, lo que permite ejecutar un MoE de 35B activos en hardware de gama alta doméstica.
- Asistencia de razonamiento en chino con contexto largo: el cierre de bloques de pensamiento alcanza el 97,92% en razonamiento extendido chino, útil para tareas de análisis documental o generación de informes extensos en ese idioma.
- Depuración de código legacy: en modo high, la tasa de aprobación en depuración de código legacy sube al 25,00% (frente al 12,50% del baseline) y al 50,00% en modo low, adecuado para pipelines de revisión asistida de código antiguo.
- Automatización con tool calling: el 100% de éxito en llamada estructurada a herramientas en ambos parsers lo hace apto para orquestación de agentes que invocan APIs externas.
- Procesamiento de documentos con imágenes: la capacidad image-text-to-text permite extraer y razonar sobre información de capturas, diagramas o documentos escaneados en flujos bilingües.
- Evaluación de decodificación especulativa: la cabeza MTP incluida sirve como banco de pruebas para medir aceleración por draft acceptance en entornos llama.cpp.

## Benchmarks y rendimiento

| Benchmark | Baseline Q4_K_M | Esta derivación | Notas |
|---|---|---|---|
| Cierre de razonamiento extendido chino (n=48) | 27,08% (13/48) | 97,92% (47/48) | McNemar p < 0,0001; truncamientos 44 → 16 |
| Pureza de cadena de pensamiento CJK | 27,40% | 91,26% | 91,33% con unidades exentas; 0 prefijos meta en inglés |
| Cumplimiento de límites, esfuerzo off (n=60) | no disponible | 98,33% (59/60) | — |
| Cumplimiento de límites, esfuerzo low (n=60) | 23,33% | 96,67% (58/60) | p < 0,0001 |
| Cumplimiento de límites, esfuerzo high (n=60) | 13,33% | 96,67% (58/60) | p < 0,0001 |
| Cumplimiento de límites, esfuerzo xhigh (n=60) | no disponible | 98,33% (59/60) | — |
| Rechazos falsos en consultas benignas (n=60) | 3,33% (2/60) | 0,00% (0/60) | 1,67% en off |
| Depuración de código legacy, high (n=24) | 12,50% (3/24) | 25,00% (6/24) | Puntuación estricta de respuesta completa |
| Depuración de código legacy, high, código objetivo (n=24) | 29,17% (7/24), media 0,5074 | 33,33% (8/24), media 0,6319 | — |
| Depuración de código legacy, low (n=24) | 37,50% (9/24) | 50,00% (12/24), media 0,7167 | — |
| Razonamiento bilingüe retenido, high (n=210) | no disponible | 98,10% (206/210) | p = 1,000 (paridad estadística) |
| Razonamiento bilingüe retenido, off (n=210) | no disponible | 96,19% (202/210) | p = 1,000 |
| Tool calling estructurado | no disponible | 36/36 (100%) en ambos parsers | — |
| NIAH 4K-32K | no disponible | 40/40 (100%) | — |
| Perplejidad en cuatro dominios | no disponible | Reducción en los cuatro dominios | Valores concretos no publicados en la información disponible |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible. La evaluación se realizó con llama.cpp b12977, flash-attention activada, caché KV en q8_0 y formato de razonamiento DeepSeek.

## Requisitos de hardware

- VRAM estimada para inferencia: 21,85 GiB en la configuración evaluada (modelo Q4_K_M con offload de embeddings PLE a CPU y caché KV q8_0).
- GPU recomendadas: RTX 3090 (24 GB) validada por el autor; GPUs con 24 GB o más (RTX 4090, A100, H100) para mayor margen de contexto.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090, siempre con offload de la capa `per_layer_token_embd.weight` a CPU.
- Opciones de despliegue: llama.cpp (versión b12977 o superior, con `--flash-attn on`, `-ctk q8_0 -ctv q8_0`, `--jinja`, `--reasoning-format deepseek`); el formato GGUF es compatible con otros runners basados en llama.cpp, aunque no se documentan en la información disponible.
- Latencia y throughput: 135,43 tok/s con decodificación especulativa MTP y 87,01% de aceptación de borradores en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (upstream) | 35,02B MoE (~3B activos) | 1M | Baseline alineado; cierre de razonamiento chino 27,08% | Apache-2.0 | Hugging Face oficial |
| Qwen4-35B-A3B-Abliterated-LeanReasoning-GGUF | 35,02B MoE + 20,50B PLE (~3B activos) | 1M | Cierre de razonamiento chino 97,92%; tool calling 100%; paridad en razonamiento bilingüe | Apache-2.0 | Hugging Face (comunidad) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa se limita al modelo upstream, ya que no se dispone de datos de otros modelos comparables en la información proporcionada. La derivación mejora métricas específicas de razonamiento en chino y control de esfuerzo, pero sacrifica la alineación de seguridad del original.

## Limitaciones y advertencias

- La variante "abliterated" elimina los mecanismos de rechazo del modelo base, lo que incrementa el riesgo de generar contenido dañino, sesgado o inapropiado sin filtro.
- No es un sustituto del modelo alineado con seguridad; el autor lo declara explícitamente como artefacto para investigación y análisis lingüístico.
- Riesgo de alucinación inherente a los modelos de lenguaje de gran escala, sin datos específicos de mitigación en la información disponible.
- Soporte idiomático limitado a chino e inglés; el rendimiento en castellano u otros idiomas no está documentado.
- La licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento del modelo derivado recae en el desplegador.
- Requiere offload de embeddings a CPU para caber en 24 GB de VRAM, lo que puede afectar a la latencia según la CPU y el ancho de banda de memoria.
- La evaluación se realizó con una versión concreta de llama.cpp (b12977) y opciones específicas; los resultados pueden variar con otras configuraciones.
- No se documentan recetas de entrenamiento ni calibración de la derivación, lo que limita la reproducibilidad completa del proceso.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/zhy936/Qwen4-35B-A3B-Abliterated-LeanReasoning-GGUF
- Modelo base upstream: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
