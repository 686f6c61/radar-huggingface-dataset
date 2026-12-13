# UraionLabs/MiniCPM5-2B-oQ3e

## Resumen

MiniCPM5-2B-oQ3e es una cuantización de precisión mixta en formato MLX del modelo OpenBMB/MiniCPM5-2B, publicada por Uraion Labs. El modelo original, desarrollado por OpenBMB, es un transformer denso de tipo `LlamaForCausalLM` con 2.516.756.480 parámetros totales (1.981.982.720 no de embedding), 42 capas, atención con Grouped-Query Attention (16 cabezas Q, 2 cabezas KV, dimensión de cabeza 128) y una ventana de contexto nativa de 131.072 tokens. Está entrenado con el curriculum UltraData de OpenBMB e incorpora capacidades específicas de tool calling, generación de código y razonamiento agéntico.

Esta variante concreta aplica el flujo de cuantización oMLX oQe con asignación de sensibilidad guiada por matriz de importancia: parte de una base de 3 bits y eleva 31 capas a 5 bits y 7 capas a 6 bits (38 overrides en total), manteniendo la cabeza de salida (`lm_head`) en 3 bits y el resto de tensores no cuantizados (LayerNorm, escalas y sesgos de embedding) en BF16. El resultado es un checkpoint de 1,08 GB con un coste efectivo de aproximadamente 3,5 bits por peso, pensado para inferencia local en Macs con Apple Silicon mediante oMLX o mlx-lm.

La relevancia de esta ficha está en que permite ejecutar un modelo de 2,5B con contexto de 131k en hardware de consumo Apple con un peso inferior a 1,1 GB, algo que las cuantizaciones uniformes de 4 bits no logran sin degradar proyecciones sensibles. Es una opción realista para asistentes locales, agentes de código y procesamiento de documentos largos en portátiles y Mac mini, sin depender de GPU dedicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `LlamaForCausalLM` (transformer denso, GQA) |
| Parámetros totales | 2.516.756.480 (~2,52B) |
| Parámetros activos | No aplica (modelo denso) |
| Parámetros no de embedding | 1.981.982.720 (~1,98B) |
| Capas | 42 |
| Configuración de atención | GQA: 16 cabezas Q / 2 cabezas KV, dimensión de cabeza 128 |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantización | Precisión mixta 3/5/6 bits (31 capas a 5 bits, 7 capas a 6 bits); `lm_head` a 3 bits; modo affine con group size 64; tensores no cuantizados en BF16 |
| Bits efectivos por peso | ~3,5 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors |
| Tamaño del checkpoint | 1,08 GB (1.110,44 MB) |
| Runtime objetivo | Apple Silicon macOS (`omlx`, `mlx-lm`) |
| Modelo base | openbmb/MiniCPM5-2B |
| Dataset de calibración | `oqe_code_multilingual` (294 muestras) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso estándar `LlamaForCausalLM` de 42 capas con atención GQA de 16 cabezas de consulta y 2 de clave/valor, lo que reduce el coste de caché KV en contextos largos. Esta arquitectura estándar permite ejecutar el modelo sin adaptaciones en runtimes de inferencia convencionales. El entrenamiento del modelo original sigue el curriculum UltraData de OpenBMB, que incluye Ultra-FineWeb, UltraX-Preview, Ultra-FineWeb-L3, UltraData-Math, UltraData-Code, UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609; es decir, combina datos web filtrados, matemáticas, código, ajuste supervisado y aprendizaje por refuerzo orientado a agentes.

La innovación de esta variante no está en el entrenamiento sino en la cuantización: el flujo oQe de oMLX asigna precisión por capa según una matriz de importancia derivada de un conjunto de calibración multilingüe de código. Las proyecciones más sensibles se preservan a 5 o 6 bits mientras el grueso del modelo queda a 3 bits, y la cabeza de salida se mantiene a 3 bits para maximizar la compresión. La model card no detalla el número exacto de tokens de entrenamiento del modelo base ni la composición porcentual del dataset; esos datos no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento y resolución de problemas, incluyendo matemáticas, según los datasets de entrenamiento declarados (UltraData-Math, UltraData-RL).
- Generación y razonamiento sobre código, con entrenamiento específico en UltraData-Code y calibración de cuantización sobre código multilingüe.
- Tool calling y function calling, con soporte para salidas estructuradas.
- Flujos agénticos y razonamiento multi-paso, reforzados mediante UltraData-SFT-Agent y UltraData-RL.
- Capacidades multilingües limitadas a inglés y chino.
- Ejecución local en Apple Silicon mediante oMLX y mlx-lm.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido con etiquetas think en la información disponible.

## Casos de uso

- Asistente de código local en Mac: el modelo puede autocompletar y explicar fragmentos en un IDE o terminal, aprovechando su entrenamiento en UltraData-Code y su ventana de 131k tokens para razonar sobre varios ficheros de un repositorio sin salir del portátil.
- Agente de automatización con tool calling: se puede integrar en un bucle agéntico que invoque APIs, ejecute comandos o consulte bases de datos, ya que el modelo base fue ajustado específicamente para function calling y salidas estructuradas.
- Procesamiento de documentos largos: informes, contratos o transcripciones de hasta 131k tokens pueden resumirse o consultarse en una sola pasada, algo viable gracias a la ventana nativa y a la caché KV reducida por GQA.
- Chat de atención al cliente en local: despliegue de un asistente conversacional en una Mac mini o portátil para entornos con requisitos de privacidad, sin enviar datos a la nube, con un peso de solo 1,08 GB.
- Prototipado rápido de aplicaciones LLM: investigadores que necesiten iterar sobre prompts, evaluaciones o pipelines en Apple Silicon pueden cargar el modelo en mlx-lm en segundos y con huella de memoria mínima.
- Asistente de análisis de código en CI: integración en pipelines para revisar diffs, generar descripciones de cambios o detectar patrones, aprovechando el contexto largo y la naturaleza estándar de la arquitectura Llama.
- Educación y experimentación con cuantización: sirve como caso de estudio de cuantización de precisión mixta guiada por importancia, comparando su comportamiento frente a las variantes oQ4e, oQ5e u oQ8e del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente menciona que el modelo base alcanza una media de 53,9 en el conjunto de evaluación propio de OpenBMB, sin desglose por tarea ni comparación numérica con otros modelos. No se dispone de datos de MMLU, HumanEval, GSM8K ni de evaluaciones de la variante cuantizada.

## Requisitos de hardware

- VRAM/unified memory estimada: el checkpoint ocupa 1,08 GB; con caché KV para 131k tokens y overhead de runtime, se recomienda al menos 4-6 GB de memoria unificada libre, y 8 GB para trabajar con comodidad en contextos largos.
- GPU recomendadas: cualquier Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No es compatible con CUDA ni con GPUs NVIDIA/AMD mediante MLX.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; también en Macs con 8 GB de memoria unificada para contextos moderados.
- Opciones de despliegue: oMLX (runtime de alto rendimiento para MLX) y mlx-lm. No es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin conversión previa a otro formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Tamaño | Licencia | Runtime |
|---|---|---|---|---|---|---|
| MiniCPM5-2B-oQ3e (esta ficha) | 2,52B | 131.072 | Mixta 3/5/6 bits | 1,08 GB | Apache-2.0 | MLX (Apple Silicon) |
| MiniCPM5-2B-oQ4e | 2,52B | 131.072 | Mixta 4/5/6 bits | 1,38 GB | Apache-2.0 | MLX (Apple Silicon) |
| MiniCPM5-2B-oQ5e | 2,52B | 131.072 | Mixta 5/6/8 bits | 1,67 GB | Apache-2.0 | MLX (Apple Silicon) |
| MiniCPM5-2B-oQ8e | 2,52B | 131.072 | Uniforme 8 bits | 2,49 GB | Apache-2.0 | MLX (Apple Silicon) |

La comparación más directa es con las otras variantes de cuantización del mismo autor: oQ3e ofrece el menor tamaño junto a oQ2e y oQ2.7e, a costa de una mayor agresividad en la compresión. No se dispone de datos de benchmarks que permitan comparar la calidad de salida entre estas variantes ni con modelos de otros autores.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La cuantización a 3 bits en el grueso del modelo y en `lm_head` puede degradar la coherencia en tareas de razonamiento complejo o generación de código largo; no hay evaluaciones publicadas que cuantifiquen esa pérdida.
- Riesgo de alucinación inherente a modelos de 2,5B, especialmente en contextos muy largos donde la atención se diluye.
- El modelo solo funciona en Apple Silicon mediante MLX; no es portable a CUDA sin reconversión.
- Aunque la licencia es Apache-2.0 y permite uso comercial, conviene verificar las condiciones del modelo base y de los datasets de entrenamiento antes de desplegarlo en producción.
- La ventana de 131k tokens exige memoria proporcional al contexto; en Macs con 8 GB puede provocar swapping y latencias altas.
- No se declaran mecanismos de seguridad, filtros de contenido ni evaluaciones de sesgo; el despliegue en producción requiere capas adicionales de moderación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ3e
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Variante oQ8e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ8e
- Variante oQ6e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ6e
- Variante oQ5e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ5e
- Variante oQ4e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ4e
- Variante oQ3.5e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ3.5e
- Variante oQ2.7e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ2.7e
- Variante oQ2e: https://huggingface.co/UraionLabs/MiniCPM5-2B-oQ2e
- Runtime oMLX: https://github.com/jundot/omlx
- mlx-lm: https://github.com/ml-explore/mlx-examples/tree/main/llms/mlx_lm
- Paper referenciado (arXiv 2506.07900): https://arxiv.org/abs/2506.07900
- Paper referenciado (arXiv 2602.09003): https://arxiv.org/abs/2602.09003
- Sitio del autor de la cuantización: https://www.uraionlabs.com
