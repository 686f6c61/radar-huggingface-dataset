# Polyvorn/Vorn-1.1-3B

## Resumen

Vorn-1.1-3B es un modelo de lenguaje de 3B parámetros desarrollado por Polyvorn como fine-tune de `master-is-six/Nanbeige4.3-3B-Uncensored` (a su vez derivado de `Nanbeige/Nanbeige4.3-3B`). Se presenta como una actualización centrada en idioma turco e ingeniería de software, con especial énfasis en reducir la fertilidad de tokens en turco y mejorar el rendimiento en generación de código y tool calling. La versión 1.1 introduce una cirugía de vocabulario (T10240) que recicla 10.240 slots CJK infrautilizados para añadir el carácter `Ğ` y 10.239 fusiones BPE incrementales en turco, sin deriva en tokenización de inglés o código.

El modelo emplea una arquitectura de transformer denso con bucle ("looped dense transformer"): 22 capas físicas ejecutadas dos veces, lo que da 44 capas efectivas, con 3,15B parámetros no-embedding y 4,17B totales. Se distribuye exclusivamente en formato GGUF cuantizado (Q4_K_M, Q5_K_M y Q6_K), con tamaños entre 2,40 y 3,19 GiB, orientado a inferencia en hardware de consumo y edge AI. La licencia es Apache-2.0.

Su relevancia actual radica en que combina tres elementos poco habituales en modelos de 3B: soporte nativo de turco con vocabulario optimizado, modo híbrido de razonamiento (Instant y Think mediante etiquetas think) y tool calling XML, todo ello en un paquete que cabe en 6-8 GB de VRAM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con bucle (looped transformer), 22 capas físicas × 2 pasadas = 44 capas efectivas, arquitectura Nanbeige |
| Parámetros totales | 4.169.800.704 (4,17B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (según ejemplo de configuración en la model card) |
| Tipos de cuantización | GGUF: Q4_K_M (imatrix), Q5_K_M (imatrix), Q6_K |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); checkpoint BF16 de origen no distribuido en el repo |

## Arquitectura y entrenamiento

El modelo parte de `Nanbeige4.3-3B-Uncensored` y mantiene la arquitectura Nanbeige de transformer denso con bucle: 22 capas físicas que se aplican dos veces (`num_loops = 2`), resultando en 44 capas efectivas. El vocabulario fijo es de 166.144 tokens, y la cirugía T10240 recicló 10.240 slots CJK muertos para introducir `Ğ` y 10.239 fusiones BPE turcas incrementales, con verificación de 0 discrepancias SentencePiece↔HuggingFace (508/508) y 0 deriva en inglés/código.

El entrenamiento se estructuró en tres fases. Primero, un warmup de 200 pasos con backbone congelado (26,2M tokens, `val_bpb` de 4,356 a 1,508). Después, un CPT bilingüe de pesos completos de 1.350 pasos con LR diferencial (177M tokens post-cirugía, equivalente a ~295M tokens antiguos), mezclando Wikipedia turca, FineWeb-2 TR, texto paralelo EN↔TR, replay de código Python/Rust y replay de razonamiento (val_bpb final 0,8678). Finalmente, SFT híbrido con etiquetas think sobre 33.589 filas verificadas (destilación de Mistral-Small-4-119B-2603, Gemma-4-26B-A4B y Muse-Glimmer-1.5-30B, Marul-SFT-TR, trayectorias XML de tool calling y replay de código/STEM), seguido de SimPO on-policy en FP32 con 213 pares y ancla NLL.

## Capacidades

- Generación de texto en turco e inglés con registro formal e informal (`sen`/`siz`).
- Razonamiento en dos modos: Instant (`enable_thinking=False`) y Think (`enable_thinking=True`) mediante etiquetas think.
- Generación de código, con rendimiento medido en Python (HumanEval+ y MBPP+).
- Tool calling y function calling con trayectorias XML, integrado en la plantilla de chat Jinja.
- Capacidad de agentes y razonamiento multi-paso mediante el modo Think y el tool calling.
- Tokenización optimizada para turco aglutinante (fertilidad de 1,903 tok/palabra frente a 3,155 en Vorn 1.0).
- Plantilla de chat bilingüe embebida que evita repeticiones de saludo en turnos 2+ y evita afirmar acciones de herramientas cuando no se ha llamado a ninguna.
- Modelo "uncensored" heredado de la base, sin filtros de contenido adicionales.

## Casos de uso

- Atención al cliente en turco: el modelo gestiona conversaciones multi-turno con 32.768 tokens de contexto y una plantilla de chat que suprime bucles de saludo en turnos avanzados, adecuado para chatbots de soporte en mercados turcos.
- Generación de código en producción: con HumanEval+ del 84,1% y MBPP+ del 80,7%, puede integrarse en pipelines de autocompletado o revisión de código Python, y su tool calling XML permite conectarlo a herramientas de CI/CD.
- Asistentes de desarrollo en turco: la reducción del 39,67% en fertilidad de tokens turcos abarata el coste por consulta y mejora la latencia en IDE plugins para desarrolladores turcófonos.
- Agentes locales en edge AI: con 2,40-3,19 GiB en GGUF, cabe en portátiles y móviles con 4-6 GB de VRAM, permitiendo asistentes offline con razonamiento en modo Think.
- Traducción EN↔TR asistida: entrenado con texto paralelo EN↔TR, puede usarse en pipelines de traducción técnica o localización de documentación.
- Razonamiento con herramientas en entornos sin conectividad: el modo Think combinado con tool calling XML permite flujos de análisis multi-paso en despliegues air-gapped.
- Prototipado de aplicaciones bilingües: al soportar turco e inglés con registro controlado, sirve para generar contenido o documentación en ambos idiomas desde un único modelo pequeño.

## Benchmarks y rendimiento

| Benchmark | Vorn-1.0-3B (Q6_K) | Vorn-1.1-3B (Q6_K) | Delta |
|---|---|---|---|
| HumanEval+ Python (164, EvalPlus) | 138/164 (84,1%) | 138/164 (84,1%) | Preservado |
| MBPP+ Python (378, EvalPlus) | 276/378 (73,0%) | 305/378 (80,7%) | +7,7 pp |
| `dogal80` turco natural, Think (juez 35B) | 14/80 (17,5%, 3,40/10) | 30/80 (37,5%, 4,80/10) | 2,1× tasa de aprobación |
| `dogal80` turco natural, Instant | — | 29/80 (36,3%, 4,72/10) | — |
| Fertilidad de tokens turcos | 3,155 tok/palabra | 1,903 tok/palabra | -39,67% |
| `val_bpb` turco held-out | — | 0,8678 (val_nll 2,309) | — |
| `register_ok` en `dogal80` | — | 68/80 (85%) | — |
| A/B ciego vs V1.0, Instant | — | 35W / 11L | — |
| A/B ciego vs V1.0, Think | — | 32W / 11L | — |

En el Q4_K_M, `dogal80` Instant obtiene 22/80 (27,5%, 4,38/10) y A/B ciego 27W/13L.

## Requisitos de hardware

- VRAM estimada: 2,40 GiB (Q4_K_M), 2,78 GiB (Q5_K_M), 3,19 GiB (Q6_K) solo para pesos; añadir overhead de contexto KV (con `-ctk q8_0 -ctv q8_0` a 32.768 tokens el consumo adicional es moderado).
- GPU recomendadas: cualquier GPU con 4-8 GB de VRAM; el autor indica 6-8 GB+ para Q6_K en escritorio y 4-6 GB para Q4_K_M.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 (8 GB), RTX 4070 y superiores; también en portátiles y móviles con Q4_K_M.
- Opciones de despliegue: llama.cpp (build b13368 o superior obligatorio por la arquitectura looped `num_loops = 2`), llama-server, Ollama, LM Studio; pasar siempre `--jinja` para thinking híbrido y tool calling XML.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de muestreo: usar DRY repetition control (`--repeat-penalty 1.0 --dry-multiplier 0.8 --dry-base 1.75 --dry-allowed-length 3`) en lugar de `repeat_penalty > 1.0`, que perjudica los sufijos aglutinantes turcos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Vorn-1.1-3B | 4,17B (3,15B no-embedding) | 32.768 | Apache-2.0 | GGUF | Turco + código, looped transformer |
| Vorn-1.0-3B | 4,17B | no disponible | Apache-2.0 | GGUF | Versión anterior; peor turco y MBPP+ |
| Nanbeige4.3-3B-Uncensored | ~3B | no disponible | Apache-2.0 | no disponible | Base directa del fine-tune |
| Nanbeige/Nanbeige4.3-3B | ~3B | no disponible | Apache-2.0 | no disponible | Modelo original de Nanbeige |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta turco e inglés; no hay evidencia de capacidades multilingües fuera de esos dos idiomas.
- Al ser un modelo "uncensored", no aplica filtros de seguridad por defecto; requiere moderación externa en producción.
- Riesgo de alucinación inherente a modelos de 3B; la plantilla de chat intenta mitigar afirmaciones falsas de tool calling, pero no las elimina.
- Requiere llama.cpp b13368 o superior; versiones anteriores no soportan la arquitectura `nanbeige` con `num_loops = 2`.
- El uso de `repeat_penalty > 1.0` degrada la calidad en turco; es necesario configurar DRY repetition.
- Los benchmarks de turco (`dogal80`) se evaluaron con un juez de 35B, no con métricas automáticas estándar; la comparabilidad con otros modelos es limitada.
- El checkpoint BF16 de origen no se distribuye en el repo; solo hay GGUF cuantizados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica adopción temprana y poca validación comunitaria.
- La fecha de creación indicada (2026-12-22) es posterior a la fecha actual; conviene verificar la disponibilidad real del repo.

## Enlaces

- Hugging Face: https://huggingface.co/Polyvorn/Vorn-1.1-3B
- Modelo base: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored
- Modelo original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Versión anterior: https://huggingface.co/Polyvorn/Vorn-1.0-3B
