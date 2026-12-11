# theideaisthere/Qwen4-35B-A3B-Unbound-Fast-MLX-Serve-4.9bpw

## Resumen

Qwen4-35B-A3B-Unbound-Fast-MLX-Serve-4.9bpw es un empaquetado cuantizado del modelo Qwen4-35B-A3B-Unbound, publicado por el usuario theideaisthere en Hugging Face. Se trata de una conversión al formato MLX (Apple Silicon) mediante la herramienta mlx-serve, con cuantización de 4 bits calibrada por imatrix (iQ-MLX) y un peso medio de 4,9 bits por parámetro. El modelo base es un MoE disperso de 36.342.803.091 parámetros totales, con 256 expertos enrutados y top-8, derivado de Qwen4-35B-A3B y modificado por nokeepai mediante ablación direccional de rango 3 y 11 adaptadores (la variante "Unbound", sin censura).

La relevancia de este pack concreto reside en tres decisiones técnicas: la calibración imatrix se recogió sobre los propios pesos BF16 del checkpoint (403.371 tokens, con un 24,9% de contenido de código), lo que ajusta las escalas de cuantización a las activaciones reales del modelo; se preserva la cabeza MTP (multi-token prediction) completa de 70 tensores; y se aplica encima el delta "Lucebox Fast" de razonamiento conciso, extraído de un GGUF Q8_0 y fusionado en BF16 antes de la conversión. El resultado ocupa 46,0 GB en disco pero solo 22,95 GB residentes en memoria, gracias a que la tabla n-grama (23,04 GB) se mapea en memoria en lugar de cargarse.

Está pensado exclusivamente para inferencia local en hardware Apple Silicon mediante mlx-serve ≥ 26.11.4, con licencia Apache 2.0 y pipeline image-text-to-text (incluye torre de visión).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen4_moe (transformer MoE híbrido: gated-delta linear attention + full attention con indexador QSA) |
| Parámetros totales | 36.342.803.091 |
| Parámetros activos | no disponible (top-8 sobre 256 expertos enrutados; el dato exacto de activos no se publica) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | iQ-MLX 4-bit g8 en expertos enrutados; 8-bit en no-expertos, embeddings, lm_head y expertos MTP; BF16 en trunk no cuantizado y torre de visión; 4,5 bpw en expertos, 4,91 bpw ponderado global |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) + sidecar `ngram_table.bin` |
| Capas | 40 (30 con linear attention gated-delta, 10 con full attention + indexador QSA) |
| Dimensión oculta | 2048 |
| Expertos | 256 enrutados, top-8 |
| Pesos cuantizados | 625 de 1.379 (754 permanecen en BF16) |
| Tamaño en disco | 46,0 GB (22,06 GB trunk en 23 shards, 0,89 GB visión, 23,04 GB tabla n-grama) |
| Memoria residente al cargar | 22,95 GB |
| Runtime requerido | mlx-serve ≥ 26.11.4 |

## Arquitectura y entrenamiento

El modelo es un MoE de 40 capas con dimensión oculta 2048 y 256 expertos enrutados con enrutamiento top-8. La arquitectura combina dos tipos de atención: 30 capas usan una ruta de linear attention de tipo gated-delta, y las 10 restantes emplean full attention con un indexador QSA (query-sparse attention). Incorpora además hiper-conexiones (hyper-connections) y embeddings n-grama como componentes del diseño. La cabeza MTP (multi-token prediction) de 70 tensores se conserva íntegra en el pack, lo que habilita decodificación especulativa.

El linaje parte de Qwen/Qwen4-35B-A3B en BF16 (1.466 tensores). nokeepai aplicó una ablación direccional de rango 3 más 11 adaptadores para producir la variante Unbound (sin censura), fusionada en BF16 (113,65 GB, 33 shards). Sobre esa base, theideaisthere aplicó un delta de razonamiento conciso ("Lucebox Fast") extraído del GGUF Q8_0 de Lucebox, reconvertido del layout `qwen4exp` de llama.cpp al layout HF, restado contra el stock y sumado en F32 con un único redondeo a BF16; 690 de los 996 tensores tocados son no nulos. Después se realizó la conversión iQ-MLX con cuantización afín ponderada por mínimos cuadrados, usando como pesos la activación media cuadrática por canal de entrada, recogida sobre el propio checkpoint BF16 en un corpus de 403.371 tokens (agent 100.193, code 100.383, prose 102.004, math 100.791), con holdout de cada décimo documento. No se documenta en la información disponible el entrenamiento original del modelo base (número de tokens, RLHF/DPO ni composición del dataset de preentrenamiento).

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Razonamiento conciso: el delta Lucebox Fast reajusta el estilo para reducir la verbosidad del razonamiento.
- Comprensión de imágenes: pipeline image-text-to-text con torre de visión de 333 tensores en BF16.
- Generación de código: la calibración imatrix incluye un 24,9% de tokens de código, lo que preserva mejor las activaciones de esa modalidad.
- Matemáticas: el corpus de calibración incluye un slice específico de math (100.791 tokens).
- Decodificación especulativa mediante la cabeza MTP de 70 tensores conservada.
- Embeddings n-grama con sidecar de 8 bits (tabla de 23,04 GB mapeada en memoria).
- Modo sin censura (variante Unbound): menor rechazo a peticiones que el modelo stock.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente multi-paso: el corpus de calibración incluye un slice de agent (100.193 tokens), lo que sugiere uso previsto en flujos agénticos, aunque no se documenta soporte formal.

## Casos de uso

- Asistencia de código en local sobre Apple Silicon: el pack está calibrado con un 24,9% de tokens de código, por lo que los expertos enrutados conservan mejor las activaciones de tool-call y generación de código; se ejecuta con `mlx-serve --serve` en un Mac con suficiente memoria unificada.
- Razonamiento conciso en producción: el delta Fast reduce la longitud de las cadenas de razonamiento, lo que abarata la latencia por respuesta en aplicaciones de chat o clasificación con justificación.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer y razonar sobre capturas, diagramas o documentos escaneados en un flujo local sin enviar datos a la nube.
- Investigación sobre cuantización: el pack documenta de forma reproducible la receta imatrix (corpus, alloc, sha256), lo que lo convierte en un caso de estudio para medir el impacto de la composición del corpus en la calidad de la cuantización 4-bit.
- Evaluación de modelos sin censura: la variante Unbound permite estudiar el comportamiento del modelo con menos rechazos en tareas de red teaming o análisis de sesgos, siempre bajo las advertencias de la sección de limitaciones.
- Prototipado de agentes con decodificación especulativa: la cabeza MTP intacta permite experimentar con decodificación especulativa en mlx-serve para acelerar la generación en flujos multi-paso.
- Despliegue de inferencia privada: al ejecutarse íntegramente en local con mlx-serve, es adecuado para entornos donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta métricas del proceso de cuantización (403.371 tokens de calibración, 32,9 minutos de recogida, 256/256 expertos alcanzados en 37 de las 40 capas, con las capas 9, 11 y 13 en 255/256, 254/256 y 255/256) y el tamaño resultante (45,99 GB en disco, 22,95 GB residentes), no métricas de calidad (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM/memoria unificada estimada: 22,95 GB residentes al cargar; el sidecar n-grama de 23,04 GB se mapea en memoria y no cuenta como residente, pero el sistema debe poder direccionarlo.
- Hardware objetivo: Apple Silicon exclusivamente (formato MLX). No es ejecutable en GPU NVIDIA ni AMD sin reconversión.
- Mac recomendados: equipos con 32 GB de memoria unificada como mínimo para el modelo residente; 64 GB o más para margen con el sidecar mapeado, contexto largo y el resto del sistema.
- No cabe en GPU de consumo tipo RTX 4090 en su formato nativo; requeriría otra conversión (GGUF) para llama.cpp u Ollama, no incluida en este repo.
- Opciones de despliegue: mlx-serve ≥ 26.11.4 (comando `mlx-serve --model theideaisthere/Qwen4-35B-A3B-Unbound-Fast-MLX-Serve-4.9bpw --serve`). No se documenta compatibilidad con vLLM, TGI, llama.cpp ni Ollama para este pack.
- Latencia y throughput: no disponibles. Las mediciones citadas en la model card son en modo greedy (temperatura 0) con `llmprobe`, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| Este pack (Qwen4-35B-A3B-Unbound-Fast-MLX-Serve-4.9bpw) | 36,3 B totales, MoE top-8/256 | no disponible | iQ-MLX 4,9 bpw | Apache 2.0 | MLX (Apple Silicon) |
| Qwen4-35B-A3B-Unbound-MLX-Serve-4.5bpw (mismo autor) | 36,3 B totales, MoE top-8/256 | no disponible | iQ-MLX 4,5 bpw | Apache 2.0 | MLX (Apple Silicon) |
| LuceQwen4-35B-Fast-GGUF (Lucebox) | 35 B clase, MoE | no disponible | GGUF Q8_0 | no disponible | llama.cpp |
| Qwen/Qwen4-35B-A3B (stock BF16) | 36,3 B totales, MoE top-8/256 | no disponible | BF16 | no disponible | multiplataforma |

La diferencia principal frente al pack 4.5bpw del mismo autor es el delta Fast de razonamiento conciso y el peso algo mayor (4,91 frente a 4,5 bpw). Frente al GGUF de Lucebox, este pack ofrece cuantización 4-bit mucho más compacta pero atada a MLX. Frente al stock BF16, incorpora la ablación Unbound y el reajuste Fast, a costa de una pérdida de precisión por cuantización no medida en benchmarks públicos.

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evidencia cuantitativa de la degradación de calidad respecto al BF16 ni al pack 4.5bpw.
- Cuantización agresiva en expertos (4-bit g8): aunque calibrada por imatrix, puede afectar a tareas fuera de la distribución del corpus de calibración (agent, code, prose, math).
- Variante sin censura: el modelo base Unbound reduce los rechazos, lo que aumenta el riesgo de generar contenido inapropiado o dañino; requiere filtros externos en producción.
- Riesgo de alucinación: no documentado ni mitigado explícitamente en la información disponible.
- Idiomas soportados no declarados: no se puede asumir un rendimiento multilingüe equilibrado.
- Longitud de contexto no especificada: planificar el despliegue sin asumir una ventana concreta.
- Dependencia de plataforma: solo MLX en Apple Silicon; el formato no es portable a CUDA sin reconversión.
- Dependencia de versión: requiere mlx-serve ≥ 26.11.4; versiones anteriores pueden fallar al cargar el sidecar o la cabeza MTP.
- Consumo de memoria: el sidecar n-grama de 23,04 GB debe poder mapearse, lo que en la práctica exige bastante más de 23 GB de memoria unificada disponible.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia del delta Fast y del modelo Unbound conviene verificarla en sus repositorios de origen antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Unbound-Fast-MLX-Serve-4.9bpw
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Pack 4.5bpw del mismo autor: https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Unbound-MLX-Serve-4.5bpw
- Delta Fast: https://huggingface.co/theideaisthere/Qwen4-35B-A3B-Fast-Delta
- GGUF de origen del delta: https://huggingface.co/Lucebox/LuceQwen4-35B-Fast-GGUF
