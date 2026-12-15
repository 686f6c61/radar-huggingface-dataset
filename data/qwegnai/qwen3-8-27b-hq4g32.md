# qwegnai/Qwen3.8-27B-hq4g32

## Resumen

Qwen3.8-27B-hq4g32 es un paquete de pesos cuantizados del modelo Qwen3.8-27B de Qwen, publicado por el usuario qwegnai para su uso exclusivo con el motor de inferencia Qwegn, un runtime escrito en Swift y Metal 4 para Apple Silicon. El modelo subyacente es un transformer denso híbrido de 64 capas (48 capas Gated-DeltaNet y 16 de atención completa) con 27,78 mil millones de parámetros, ventana de contexto nativa de 262.144 tokens y extensión de inferencia probada cerca de 1M mediante YaRN y Latent Sparse Attention (LSA).

La relevancia de este paquete radica en su formato propietario QWP1 y en la cuantización HQ4_G32_M5 a 5,69 bits por parámetro, que reduce el peso del repositorio a 18,40 GiB y permite ejecutar el modelo completo en memoria unificada de Apple Silicon. El autor reporta cifras de rendimiento en un Apple M5 Max con 128 GB de memoria unificada, incluyendo decodificación especulativa con drafters DSpine-b16 y DFlash2 que alcanzan entre 148 y 154 tok/s.

Es importante señalar que este repositorio no contiene un checkpoint estándar: no es safetensors, ni GGUF, ni MLX, y solo carga en el motor Qwegn. Para cualquier otro runtime habrá que acudir al modelo base Qwen/Qwen3.8-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: 64 capas (48 Gated-DeltaNet + 16 full-attention), 5120 hidden, GQA 24Q/4KV, cabeza MTP, torre de visión |
| Parametros totales | 27,78 B |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; extensión de inferencia probada cerca de 1M con YaRN + LSA |
| Tipos de cuantizacion | HQ4_G32_M5 (5,69 bits/param) combinado con BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 (contenedor propietario de Qwegn; no es safetensors, GGUF ni MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura densa híbrida de 64 capas en la que 48 capas usan Gated-DeltaNet (un mecanismo de estado recurrente lineal) y 16 capas mantienen atención completa con GQA de 24 cabezas de consulta y 4 de clave/valor. Incluye una cabeza MTP (multi-token prediction) para decodificación especulativa y una torre de visión integrada. El paquete añade un sidecar `model.qlsa` que implementa Latent Sparse Attention: cada consulta de atención completa se restringe a tokens sink, a los bloques de 4 tokens más similares (k = 2048 tokens) y a una ventana adicional de 512 tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La cuantización HQ4_G32_M5 es obra del autor del paquete (qwegnai), no del equipo de Qwen, y se aplica sobre los pesos del modelo base en el commit `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`. La extensión de contexto más allá de 262.144 tokens es una extensión en tiempo de inferencia, no un reentrenamiento.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 262.144 tokens nativos y cerca de 1M con extensión YaRN + LSA.
- Razonamiento y matemáticas: el autor reporta 100% de capacidad y fidelidad en la evaluación `llmprobe --full`, con 76/88 (86,4%) en un bloque de evaluación de agentes.
- Generación de código: 75/100 en Code-100, con 44/50 (88%) en HumanEval y 31/50 en MBPP, medido con razonamiento desactivado.
- Soporte de API y tool calling: 291/291 (100%) en la evaluación de API reportada por el autor.
- Capacidades de agente y razonamiento multi-paso: evaluadas en el bloque de agentes de `llmprobe`.
- Capacidades de visión: torre ViT incluida, con codificación en Metal FP16 reportada en 812,2 ms (4,12× más rápida que en AMX).
- Recuperación en contexto largo: 3/3 en la prueba de tres agujas a 64K, 160K, 262K, 524K y 1M tokens.
- Decodificación especulativa sin pérdida mediante drafters DSpine-b16 y DFlash2.
- Modo de razonamiento desactivable (las evaluaciones de código se hicieron con razonamiento desactivado).

## Casos de uso

- Análisis de documentos extensos en local: con 262.144 tokens nativos y recuperación 3/3 a 1M, el modelo puede procesar contratos, informes o bases de código completas en un Mac con memoria unificada suficiente, sin enviar datos a la nube.
- Asistente de programación en Apple Silicon: la torre de visión y el rendimiento de 75/100 en Code-100 permiten integrarlo en flujos de revisión de código y explicación de capturas o diagramas dentro de un IDE local.
- Automatización de agentes con tool calling: el 100% en la evaluación de API reportada lo hace apto para orquestar llamadas a herramientas en pipelines internos, siempre que el runtime Qwegn exponga esa interfaz.
- Procesamiento de historiales largos de atención al cliente: la ventana de 262K tokens permite mantener conversaciones multi-turno con contexto acumulado de semanas sin truncar.
- Investigación sobre atención dispersa y decodificación especulativa: el paquete incluye sidecar LSA y soporte de drafters, lo que lo convierte en una plataforma de experimentación reproducible para estudiar el escalado de prefill y decode en contexto largo.
- Evaluación comparativa de cuantizaciones en hardware Apple: al fijar HQ4_G32_M5 a 5,69 bits/param y publicar métricas detalladas por rung de contexto, sirve como referencia para medir el impacto de la cuantización en calidad y velocidad.
- Generación de código en pipelines de CI/CD: con 88% en HumanEval y soporte de API, puede integrarse como generador de parches o tests en entornos donde el hardware sea Apple Silicon y no se requiera un checkpoint estándar.

## Benchmarks y rendimiento

Datos reportados por el autor en Apple M5 Max (128 GB de memoria unificada, GPU de 40 núcleos, 585 GB/s), macOS 26+, `llmprobe v0.6.16–v0.6.17`, `--kv-mode q4 --temperature 0`.

| Metrica | Resultado |
|---|---|
| Prefill 4K | 1.043 tok/s (mediana 993) |
| Prefill 64K (e-means) | 914 tok/s |
| Prefill 10K | 850 tok/s |
| TTFT en frio | 94–113 ms |
| TTFT con caché caliente | 6–29 ms (2,23M–2,33M tok/s a 65,5K) |
| Decode serial estándar | 31,2–32,9 tok/s |
| Decode especulativo (DSpine-b16) | 148,0 tok/s pico (144,1 en serve, 106,2 en CLI) |
| Decode especulativo (DFlash2) | 154,2 tok/s en serve (109,9 en CLI greedy, 96,2 en GPU T=1.0) |
| Prefill / decode a 1M (e-means-4096) | 831 / 35,6 tok/s |
| Recuperación de aguja 64K → 1M | 3/3 en todas las longitudes |
| Razonamiento / API / Código | 100% Cap, 100% Fid, 86,4% Ag, 100% API, 75/100 Code-100 |
| HumanEval / MBPP | 44/50 (88%) / 31/50 |
| Codificación ViT en Metal FP16 | 812,2 ms (4,12× vs AMX) |

Escalado de LSA frente a atención densa (prefill / decode en tok/s):

| Rung de contexto | Denso | LSA Ward-512 | LSA e-means-4096 | Ganancia e-means |
|---|---|---|---|---|
| 64K | 672 / 42,1 | 884,8 / 54,0 | 914,3 / 56,2 | +3,3% pre, +4,1% dec (1,36× vs denso) |
| 160K | 467,4 / 25,9 | 831,9 / 47,1 | 907,0 / 40,7 | +9,0% pre (1,94× vs denso) |
| 262K | 351,0 / 25,3 | 830,2 / 43,1 | 896,5 / 42,1 | +8,0% pre (2,55× vs denso) |
| 524K | — | 831,2 / 41,1 | 891,0 / 36,1 | +7,2% pre (-41,8 s TTFT) |
| 1M | — | 804,6 / 36,5 | 830,6 / 35,6 | +3,2% pre (-40,5 s TTFT, -270 MiB RSS) |

Nota del autor: las etiquetas de contexto son rungs nominales; las longitudes reales tokenizadas fueron 64.060, 120.673, 245.423, 544.656 y aproximadamente 1.037.119 tokens. La aceptación variacional puede alterar la salida respecto a la decodificación greedy exacta. Los resultados varían con la carga y la temperatura.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el paquete ocupa 18,40 GiB en disco; en inferencia con `--kv-mode q4` y contexto largo, la memoria residente se reduce en 270 MiB con LSA e-means a 1M. El autor midió en 128 GB de memoria unificada.
- GPU recomendadas: Apple M5 Max (Mac17,6, GPU de 40 núcleos, 585 GB/s) es la plataforma de referencia. No se han publicado mediciones en A100, H100 ni RTX 4090, y el formato QWP1 no carga en esas plataformas.
- Compatibilidad con GPU de consumo: no aplica en el sentido habitual; el paquete solo carga en el runtime Qwegn sobre Apple Silicon con Metal 4 y macOS 26+.
- Opciones de despliegue: exclusivamente el motor Qwegn (Swift + Metal 4). No es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: TTFT en frío de 94–113 ms; TTFT con caché caliente de 6–29 ms; decode serial de 31,2–32,9 tok/s; decode especulativo de hasta 154,2 tok/s con DFlash2 en serve.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-hq4g32 (este) | 27,78 B | 262.144 nativos, ~1M con extensión | QWP1 (solo Qwegn) | Apache 2.0 | Apple Silicon vía Qwegn |
| Qwen/Qwen3.8-27B (base) | 27,78 B | 262.144 nativos | safetensors (presumible) | Apache 2.0 | Multiplataforma |
| Qwen3.8-27B-DSpine-b16-QWP_4 | 27,78 B | 262.144 nativos | QWP1 | Apache 2.0 | Apple Silicon vía Qwegn |
| Qwen3.8-27B-DFlash2-QWP_4 | 27,78 B | 262.144 nativos | QWP1 | Apache 2.0 | Apple Silicon vía Qwegn |

No se dispone de datos de benchmarks comparativos frente a modelos de otros fabricantes de tamaño similar (por ejemplo, familias de 27B–32B de otros proveedores) en la información proporcionada.

## Limitaciones y advertencias

- Formato propietario: el contenedor QWP1 solo carga en el motor Qwegn; no es utilizable en vLLM, llama.cpp, Ollama, TGI ni MLX. Para otros entornos hay que usar el modelo base Qwen/Qwen3.8-27B.
- Plataforma restringida: requiere Apple Silicon con Metal 4 y macOS 26+; no hay soporte para GPU NVIDIA o AMD.
- Riesgo de alucinación: no se han publicado evaluaciones de calibración ni tasas de alucinación; como cualquier modelo generativo, puede producir contenido incorrecto con apariencia de veracidad.
- Sesgos: no disponibles; el autor no documenta análisis de sesgos ni de seguridad.
- Idiomas: no se especifican los idiomas soportados en la información disponible.
- Decodificación especulativa: el autor advierte que la aceptación variacional puede cambiar la salida respecto a la decodificación greedy exacta, lo que afecta a la reproducibilidad.
- Extensión de contexto: superar los 262.144 tokens es una extensión en tiempo de inferencia, no un entrenamiento adicional; la calidad más allá de esa longitud no está garantizada de forma general.
- Resultados de contexto largo: el 3/3 en recuperación de agujas es un ejercicio concreto de tres agujas, no una garantía de precisión general.
- Licencia: Apache 2.0 permite uso comercial, pero el formato QWP1 y el runtime Qwegn pueden imponer restricciones prácticas de despliegue no cubiertas por la licencia del modelo.
- Madurez: el repositorio tiene 123 descargas y 0 likes en el momento de la consulta; es un paquete reciente con poca validación comunitaria independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qwegnai/Qwen3.8-27B-hq4g32
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor Qwegn: https://github.com/qwegnai/qwegn
- Drafter DSpine-b16: https://huggingface.co/qwegnai/Qwen3.8-27B-DSpine-b16-QWP_4
- Drafter DFlash2: https://huggingface.co/qwegnai/Qwen3.8-27B-DFlash2-QWP_4
