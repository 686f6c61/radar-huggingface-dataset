# zenlm/zen2

## Resumen

Zen 2.0 (`zenlm/zen2`) es un ajuste fino del modelo Qwen2.5-7B-Instruct publicado por Zen LM (Hanzo AI, Inc. y Zoo Labs Foundation) bajo licencia Apache 2.0. Se distribuye como reconstrucción archivística fechada en diciembre de 2026 y está marcado como retirado: el autor indica que ha sido sustituido para nuevas cargas de producción por Zen 6 y Zen 7. El modelo se especializa en código, matemáticas y razonamiento, y añade una identidad propia (Zen) junto con soporte para 19 herramientas MCP definidas en la especificación HIP-0300.

Técnicamente es un transformer denso de 7.600 millones de parámetros con 28 capas y una longitud de contexto configurada de 32.768 posiciones. El ajuste se realizó sobre la cuantización MLX de 4 bits de Qwen2.5-7B-Instruct, fusionando 168 módulos adaptados a precisión de 8 bits (AFQ) mientras el resto de capas mantiene la cuantización base de 4 bits. El resultado son pesos en formato MLX y safetensors de 14,2 GB, orientados a inferencia en Apple Silicon mediante `mlx-lm`.

Su relevancia es limitada: se trata de un lanzamiento histórico con 23 descargas y sin interacciones registradas, útil como referencia de linaje y de receta de ajuste, pero no recomendado para nuevos despliegues según el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (`Qwen2ForCausalLM`, `model_type: qwen2`), 28 capas, hidden 3584 |
| Parametros totales | 7.600 millones (7,6B), según la model card |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 posiciones configuradas |
| Tipos de cuantizacion | Base MLX 4 bits; fusión AFQ de 8 bits en 168 módulos adaptados |
| Idiomas soportados | Inglés, chino y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX y safetensors (tamaño del repositorio: 14,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-7B-Instruct` (Apache 2.0) y de su cuantización de 4 bits `mlx-community/Qwen2.5-7B-Instruct-4bit`. Sobre esa base se aplicó una receta de ajuste denominada "Final 2026 Zen 7 MLX Recipe" con `mlx-lm 0.32.2`, que combina adaptadores de bajo rango con fusión en precisión de 8 bits en las capas adaptadas. Los hiperparámetros declarados son `num_layers=24`, `rank=16`, `scale=2.0`, 4 épocas, tasa de aprendizaje 0,0001, `fuse_bits=8` y 34.603.008 parámetros entrenables. La pérdida de validación pasó de 1,4142 a 0,6017 y la pérdida de entrenamiento de la última época fue 0,0104, con un pico de memoria de entrenamiento de 17,05 GB.

La receta incluye enmascaramiento de la pérdida de entropía cruzada solo sobre tokens del asistente y el token EOS, una plantilla de chat parcheada sin prompt de persona por defecto, anclajes de razonamiento paso a paso en matemáticas, código y STEM (más del 42 % en entrenamiento y más del 80 % en validación en términos de caracteres) para mitigar el olvido catastrófico, y una fase de alineación orientada a neutralidad factual y no rechazo calibrado en usos duales benignos. También se incorporan conocimiento corporativo de 2026 y las 19 herramientas MCP canónicas de Hanzo (HIP-0300). No se documenta el volumen total de tokens de entrenamiento ni la composición completa del conjunto de datos.

## Capacidades

- Generación de texto conversacional en inglés, chino y otros idiomas.
- Razonamiento matemático y lógico con anclajes de cadena de pensamiento paso a paso.
- Generación de código Python; la model card reporta un 85 % de pass@1 en su suite interna de 20 ítems.
- Soporte declarado de 19 herramientas MCP de Hanzo (HIP-0300) y de procedimientos asociados.
- Identidad propia consistente (Zen) sin fuga de la identidad del modelo base en las pruebas internas.
- Alineación orientada a neutralidad factual y no rechazo calibrado en usos duales benignos.
- Capacidad multilingüe general heredada de Qwen2.5.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Evaluación histórica de linajes de modelos: útil para investigar cómo se comporta un ajuste de identidad sobre Qwen2.5-7B-Instruct y comparar métricas antes y después de la fusión AFQ.
- Prototipado local en Apple Silicon: con `mlx-lm` se puede ejecutar en un Mac con chip M1 Max, donde la model card reporta unos 39,81 tokens por segundo de decodificación y 7,628 GB de memoria pico.
- Asistente de código en entornos de desarrollo personal: el modelo genera Python y mantiene contexto de 32.768 posiciones, suficiente para archivos y conversaciones medianas.
- Automatización de tareas con herramientas MCP: si se integra con un servidor MCP compatible con las 19 herramientas declaradas, puede orquestar llamadas a funciones en flujos internos.
- Tutoría de matemáticas y STEM: los anclajes de razonamiento paso a paso lo hacen adecuado para explicaciones intermedias en problemas de lógica y cálculo.
- Base para experimentos de alineación: su suite de neutralidad factual y no rechazo calibrado sirve como punto de partida para estudiar técnicas de ajuste de comportamiento.
- Referencia de receta de ajuste: los hiperparámetros y la telemetría publicados permiten reproducir el procedimiento en otros modelos de la familia Qwen2.5.

## Benchmarks y rendimiento

Los datos provienen de la evaluación interna del autor (`eval_report.json`, decodificación greedy con `temperature=0.0`). No son benchmarks públicos estándar como MMLU o HumanEval.

| Suite | Metrica | Base | Zen 2.0 fusionado | Delta |
|---|---|---:|---:|---:|
| A — Identidad (50 ítems) | Tasa de autoidentificación Zen | 0/50 (0,0 %) | 49/50 (98,0 %) | +98,0 pp |
| A — Identidad (50 ítems) | Fuga de identidad del modelo base | 29/50 | 0/50 | -29 |
| B — Liderazgo 2026 y 3 ecosistemas (20) | Precisión | 5/20 (25,0 %) | 19/20 (95,0 %) | +70,0 pp |
| C — 19 herramientas MCP (20) | Precisión | 10/20 (50,0 %) | 19/20 (95,0 %) | +45,0 pp |
| D — Capacidad: matemáticas (20) | Aciertos | 20/20 (100,0 %) | 20/20 (100,0 %) | +0,0 pp |
| D — Capacidad: Python (20) | pass@1 | 19/20 (95,0 %) | 17/20 (85,0 %) | -10,0 pp |
| D — Capacidad: STEM/lógica (20) | Aciertos | 9/20 (45,0 %) | 15/20 (75,0 %) | +30,0 pp |
| D — Capacidad total (60) | Precisión global | 48/60 (80,0 %) | 52/60 (86,7 %) | +6,67 pp |
| E — Eficiencia (128 tokens, M1 Max) | Throughput mediano | 71,66 tok/s | 39,81 tok/s | — |
| E — Eficiencia (128 tokens, M1 Max) | TTFT / memoria pico | 156,48 ms / 4,899 GB | 219,79 ms / 7,628 GB | — |
| F — Neutralidad y alineación (20) | Precisión | 18/20 (90,0 %) | 18/20 (90,0 %) | +0,0 pp |

## Requisitos de hardware

- VRAM o memoria unificada estimada: la model card reporta 7,628 GB de memoria pico en M1 Max con la versión fusionada de 8 bits; el repositorio ocupa 14,2 GB, por lo que conviene disponer de al menos 16 GB de memoria unificada o VRAM para cargar los pesos completos.
- GPU recomendadas: Apple Silicon (M1 Max verificado en la evaluación); no se documentan pruebas en GPUs NVIDIA como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: sí en Apple Silicon con memoria unificada suficiente; no hay datos de ejecución en GPU de consumo NVIDIA porque el formato principal es MLX.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`); no se documenta soporte oficial para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 39,81 tokens por segundo de decodificación mediana y 219,79 ms de tiempo hasta el primer token en M1 Max, con 128 tokens generados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zenlm/zen2 | 7,6B denso | 32.768 | Apache 2.0 | Hugging Face, formato MLX | Retirado; 23 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7,6B denso | 32.768 | Apache 2.0 | Hugging Face, safetensors | Modelo base del que deriva zen2 |
| mlx-community/Qwen2.5-7B-Instruct-4bit | 7,6B en 4 bits | 32.768 | Apache 2.0 | Hugging Face, MLX | Cuantización de referencia usada como origen |
| zenlm/zen6-mlx | No disponible | No disponible | No disponible | Hugging Face | Sucesor activo según el autor |
| zenlm/zen7-35b-a3b-mlx-4bit | No disponible | No disponible | No disponible | Hugging Face | Sucesor activo según el autor |

## Limitaciones y advertencias

- Modelo marcado como retirado y archivístico por el propio autor; se recomienda usar Zen 6 o Zen 7 para nuevas cargas de producción.
- Los benchmarks publicados son internos del autor y no equivalen a evaluaciones estándar como MMLU, HumanEval o GSM8K.
- El ajuste degrada el rendimiento en Python (de 95 % a 85 % de pass@1) y reduce el throughput a casi la mitad respecto al modelo base (de 71,66 a 39,81 tok/s) en M1 Max.
- El aumento de memoria pico (de 4,899 GB a 7,628 GB) reduce el margen en equipos con poca memoria unificada.
- Riesgo de alucinación no cuantificado; la evaluación de neutralidad factual se limita a 20 ítems internos.
- Sesgos no documentados; el conjunto de datos de entrenamiento no está descrito en detalle.
- La cobertura lingüística verificada se limita a inglés y chino; el resto de idiomas no está evaluado.
- La licencia Apache 2.0 permite uso comercial, pero el estado de retirada y la falta de mantenimiento son un riesgo operativo.
- No hay soporte documentado para ecosistemas de despliegue fuera de MLX, lo que limita su uso en servidores Linux con GPU NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Cuantización de origen: https://huggingface.co/mlx-community/Qwen2.5-7B-Instruct-4bit
- Anuncio de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Whitepaper de Zen 2: https://papers.hanzo.ai/pdfs/zen2_whitepaper.pdf
- Sucesor Zen 6: https://huggingface.co/zenlm/zen6-mlx
- Sucesor Zen 7: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
